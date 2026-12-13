"""Reconstruye WAV de trabajo a partir de las tomas de IA aprobadas, sin usar TTS."""

import argparse
import re
import subprocess
import tempfile
import wave
from hashlib import sha256
from pathlib import Path

from configuracion import AUDIO, BASE, POLITICA, episodio, leer


def comprobar_pcm(datos, ficha):
    if len(datos) != 2 * ficha["muestras"] or sha256(datos).hexdigest() != ficha["pcm_sha256"]:
        raise ValueError("La señal PCM difiere de la toma aprobada.")


def restaurar(origen, destino, ficha, hz, reemplazar=False):
    if destino.exists() and not reemplazar:
        with wave.open(str(destino), "rb") as w:
            if w.getparams()[:3] != (1, 2, hz):
                raise ValueError(f"Formato incorrecto en {destino}")
            comprobar_pcm(w.readframes(w.getnframes()), ficha)
        return
    if sha256(origen.read_bytes()).hexdigest() != ficha["flac_sha256"]:
        raise ValueError(f"Archivo FLAC alterado en {origen}")
    pcm = subprocess.check_output(["ffmpeg", "-v", "error", "-xerror", "-i", origen, "-f", "s16le", "-"])
    comprobar_pcm(pcm, ficha)
    with tempfile.TemporaryDirectory(dir=destino.parent) as temporal:
        nuevo = Path(temporal) / destino.name
        with wave.open(str(nuevo), "wb") as w:
            w.setparams((1, 2, hz, 0, "NONE", ""))
            w.writeframes(pcm)
        nuevo.replace(destino)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tomas", nargs="*", help="Por defecto se restauran todas las tomas.")
    parser.add_argument(
        "--reponer", action="store_true", help="Reemplaza también WAV de trabajo modificados."
    )
    args = parser.parse_args()
    episodio()
    formato = leer(POLITICA)["ejercicio"]["formato"]
    if formato != {"canales": 1, "bits": 16, "hz": 24000}:
        raise ValueError("La versión 1 del restaurador usa PCM mono de 16 bits a 24 kHz.")
    sello = BASE / "aprobado"
    registro = leer(sello / "tomas.json")
    if set(registro) != set(leer(BASE / "guion.json")):
        raise ValueError("El inventario y el guion tienen distintas tomas.")
    claves = args.tomas or list(registro)
    if any(not re.fullmatch("[0-9]{2}[a-z]+", k) or k not in registro for k in claves):
        parser.error("Identificador de toma desconocido.")
    AUDIO.mkdir(exist_ok=True)
    for k in claves:
        try:
            restaurar(
                sello / "tomas" / f"{k}.flac",
                AUDIO / f"{k}.wav",
                registro[k],
                formato["hz"],
                args.reponer,
            )
        except ValueError as error:
            raise SystemExit(f"{k}: {error} Comprueba el archivo antes de usar --reponer.") from error
    print(f"{len(claves)} tomas comprobadas en {AUDIO}.")


if __name__ == "__main__":
    main()
