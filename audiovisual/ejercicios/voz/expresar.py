"""Da énfasis a intervalos de una lectura de IA sin cambiar su duración."""
import argparse
import hashlib
import json
from io import BytesIO
from pathlib import Path

import numpy as np
import parselmouth as pm
from parselmouth.praat import call
import soundfile as sf


def expresar(entrada, destino, focos, solo_volumen=False):
    if destino.suffix.lower() != ".wav" or destino.exists() or destino.is_symlink():
        raise ValueError("Elige un archivo WAV nuevo.")
    if any(p.name.casefold() == "audio" for p in destino.resolve().parents):
        raise ValueError("Elige una carpeta de candidatos fuera de audio.")
    info = sf.info(entrada)
    if (info.format, info.subtype, info.channels, info.samplerate) != ("WAV", "PCM_16", 1, 24000):
        raise ValueError("La entrada debe ser WAV PCM mono de 16 bits a 24 kHz.")
    if any(not (0 <= a < b <= info.duration) for a, b in focos):
        raise ValueError("Cada foco debe ser un intervalo dentro de la toma.")
    voz = pm.Sound(str(entrada))
    original = voz.values[0].copy()
    m = call(voz, "To Manipulation", .010, 62., 255.)
    tono = call(m, "Extract pitch tier")
    if call(tono, "Get number of points") < 2:
        raise ValueError("No hay suficiente voz para calcular la curva tonal.")
    tabla = call(tono, "Down to TableOfReal", "Hertz")
    t, hz = call(tabla, "To Matrix").values.T
    peso = np.zeros(len(t))
    for a, b in focos:
        centro = .45 * a + .55 * b
        peso += np.exp(-.5 * ((t - centro) / max(.142, (b-a) * .53)) ** 2)
    peso = np.minimum(peso, 1.)
    semitonos = 12 * np.log2(hz / np.median(hz))
    dispersion = np.std(semitonos)
    # Evitar ampliar una melodía ya muy variable o con tono cercano al límite.
    melodia = not solo_volumen and dispersion < 3.85 and np.percentile(hz, 1) > 62.1
    if melodia:
        escala = .145 * np.clip((4.2 - dispersion) / 1.7, .1, 1.)
        cambio = np.clip(escala * np.clip(semitonos, -2.2, 5.3) + peso * .59, -.65, 1.28)
        call(tono, "Remove points between", 0, voz.duration)
        for tiempo, valor in zip(t, hz * 2**(cambio / 12)):
            call(tono, "Add point", tiempo, valor)
        call([tono, m], "Replace pitch tier")
        muestras = call(m, "Get resynthesis (overlap-add)").values[0]
    else:
        muestras = original.copy()
    if len(muestras) != info.frames or not np.isfinite(muestras).all() or not np.any(muestras):
        raise ValueError("La edición produjo una toma inválida o alteró la duración.")
    curva = np.interp(np.arange(info.frames) / info.samplerate, t, peso)
    muestras *= 10**((1.05 * curva - .14) / 20)
    muestras *= min(.897 / np.max(np.abs(muestras)), .093 / np.sqrt(np.mean(muestras**2)))
    wav = BytesIO()
    sf.write(wav, muestras, info.samplerate, format="WAV", subtype="PCM_16")
    destino.parent.mkdir(exist_ok=True, parents=True)
    with destino.open("xb") as archivo:
        archivo.write(wav.getvalue())
    print(destino, info.frames, "muestras,", "tono y volumen" if melodia else "solo volumen")


def aplicar_receta(entrada, destino, receta):
    """Vincula los tiempos anotados a la lectura exacta de la que se extrajeron."""
    tomas = json.loads(receta.read_text(encoding="utf-8-sig"))
    d = tomas.get(entrada.stem)
    if not d:
        raise ValueError(f"No hay ajustes para {entrada.name}.")
    if hashlib.sha256(entrada.read_bytes()).hexdigest() != d["sha256_base"]:
        raise ValueError("La lectura ha cambiado. Escucha la toma y señala sus focos manualmente.")
    focos = [(a, b) for palabra, a, b in d["focos"]]
    expresar(entrada, destino, focos, d.get("solo_volumen", False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("entrada", type=Path)
    p.add_argument("destino", type=Path)
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument("--foco", action="append", nargs=2, type=float,
                      metavar=("INICIO", "FIN"), help="Intervalo en segundos. Se puede repetir.")
    modo.add_argument("--receta", type=Path, help="Ajustes anotados para esta lectura exacta")
    p.add_argument("--solo-volumen", action="store_true", help="Conservar el tono original")
    args = p.parse_args()
    try:
        if args.receta:
            if args.solo_volumen:
                p.error("--solo-volumen se usa con --foco. La receta indica su propio modo.")
            aplicar_receta(args.entrada, args.destino, args.receta)
        else:
            expresar(args.entrada, args.destino, args.foco, args.solo_volumen)
    except (ValueError, OSError, RuntimeError) as e:
        p.error(str(e))
