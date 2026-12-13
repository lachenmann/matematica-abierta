"""Une las escenas de Manim y sincroniza las tomas en español.

Requiere ffmpeg y ffprobe en el PATH. Por defecto, lee los vídeos situados en
media/clips de la carpeta del episodio. Los resultados se escriben en exports/.
El montaje de referencia usa 1920 × 1080 a 24 fps en todos los clips.
"""

import argparse
import hashlib
import json
import struct
import subprocess as sp
import wave
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from configuracion import BASE, CLIPS, EXPORTS, MEDIA, RECURSOS, episodio, leer
from subtitulos import generar

FICHA = episodio()
NOMBRE = FICHA["archivo"]
HZ = 24000
ENTRADA = 7
CORTINA = RECURSOS / "intro-musica.wav"
TITULOS = [e["titulo"] for e in FICHA["escenas"].values()]


def pistas(archivo):
    salida = sp.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_streams",
            "-show_chapters",
            "-of",
            "json",
            archivo,
        ]
    )
    return json.loads(salida)


def duracion(pista):
    return int(pista["duration_ts"]) * Fraction(pista["time_base"])


def preparar(videos, carpeta):
    """Calcula inicios exactos en la base de tiempos de cada vídeo y de cada WAV."""
    lista = ["ffconcat version 1.0"]
    meta = [
        ";FFMETADATA1",
        "title=" + FICHA["titulo"],
        "comment=Animación en Manim y narración sintética en español.",
    ]
    meta += [
        "artist=Matemática Abierta",
        "description=Intro musical «Simple Piano Logo», _MC5_ · https://freesound.org/people/_MC5_/sounds/524847/ · CC BY 4.0 · https://creativecommons.org/licenses/by/4.0/ · WAV oficial de Matemática Abierta, 7 s con fundido final de 0,65 s. Ganancia de −18 dB.",
        "[CHAPTER]",
        "TIMEBASE=1/1000",
        "START=0",
        f"END={ENTRADA * 1000}",
        "title=Matemática Abierta",
    ]
    archivo_intro = videos / "IntroMA.mp4"
    principal = next(p for p in pistas(archivo_intro)["streams"] if p["codec_type"] == "video")
    if (principal["codec_name"], principal["width"], principal["height"], principal["nb_frames"]) != (
        "h264",
        1920,
        1080,
        "168",
    ):
        raise ValueError("La apertura requiere 168 fotogramas de 1920 x 1080.")
    if duracion(principal) != ENTRADA:
        raise ValueError("La intro debe durar exactamente siete segundos.")
    with wave.open(str(CORTINA), "rb") as w:
        if w.getparams()[:4] != (2, 2, 48000, 48000 * ENTRADA):
            raise ValueError("La cortina debe ser estéreo de 48 kHz, 16 bits y siete segundos.")
    nombre_intro = archivo_intro.resolve().as_posix().replace("'", "'\\''")
    lista += [f"file '{nombre_intro}'", f"duration {ENTRADA}.000000"]
    print(f"MA       0.000 –    {ENTRADA:.3f} s   Matemática Abierta", flush=True)
    tiempos = {}
    inicio = Fraction(0)
    fotogramas = int(principal["nb_frames"])
    cursor = 0
    with wave.open(str(carpeta / "voz.wav"), "wb") as voz:
        voz.setparams((1, 2, HZ, 0, "NONE", ""))
        for numero, titulo in enumerate(TITULOS, start=1):
            escena = f"P{numero:02d}"
            mp4 = videos / f"{escena}.mp4"
            pista = next(p for p in pistas(mp4)["streams"] if p["codec_type"] == "video")
            formato = tuple(pista[k] for k in ("codec_name", "width", "height", "pix_fmt", "time_base"))
            esperado = tuple(
                principal[k] for k in ("codec_name", "width", "height", "pix_fmt", "time_base")
            )
            if formato != esperado:
                raise ValueError(f"{mp4} tiene un formato distinto al de la primera escena.")
            fotogramas += int(pista["nb_frames"])
            fin = inicio + duracion(pista)
            ruta = mp4.resolve().as_posix().replace("'", "'\\''")
            us = round(fin * 1_000_000) - round(inicio * 1_000_000)
            lista += [f"file '{ruta}'", f"duration {us / 1_000_000:.6f}"]
            meta += [
                "[CHAPTER]",
                "TIMEBASE=1/1000",
                f"START={round((inicio + ENTRADA) * 1000)}",
                f"END={round((fin + ENTRADA) * 1000)}",
                f"title={titulo}",
            ]
            marcas = leer(MEDIA / "marcas" / f"{escena}.json")
            for clave, marca in sorted(marcas.items(), key=lambda par: par[1]["inicio"]):
                if not clave.startswith(escena[1:]) or not clave.isalnum():
                    raise ValueError(f"Clave fuera de escena: {clave}")
                if clave in tiempos:
                    raise ValueError(f"Toma repetida en {escena}: {clave}.")
                local = Fraction(str(marca["inicio"]))
                muestra = round((inicio + local) * HZ)
                with wave.open(str(BASE / "audio" / f"{clave}.wav"), "rb") as toma:
                    if toma.getparams()[:3] != (1, 2, HZ):
                        raise ValueError(f"{clave} debe ser PCM mono de 16 bits a {HZ} Hz.")
                    n = toma.getnframes()
                    if n != round(marca["duracion"] * HZ):
                        raise ValueError(f"Cambió la duración de {clave}. Vuelve a renderizar {escena}.")
                    if local < 0 or muestra + n > round(fin * HZ):
                        raise ValueError(f"La voz de {clave} sale de los límites de {escena}.")
                    if muestra < cursor:
                        raise ValueError(
                            f"{clave} se superpone a la voz anterior en {(cursor - muestra) / HZ:.4f} s."
                        )
                    voz.writeframesraw(bytes(2 * (muestra - cursor)))
                    senal = toma.readframes(n)
                    if len(senal) != n * 2 or not any(senal):
                        raise ValueError(f"Toma vacía o truncada: {clave}")
                    voz.writeframesraw(senal)
                    tiempos[clave] = {"inicio": (muestra + ENTRADA * HZ) / HZ, "duracion": n / HZ}
                    cursor = muestra + n
            print(
                f"{escena}   {float(inicio + ENTRADA):8.3f} – {float(fin + ENTRADA):8.3f} s   {titulo}",
                flush=True,
            )
            inicio = fin
        voz.writeframesraw(bytes(2 * (round(inicio * HZ) - cursor)))
    (carpeta / "lista.txt").write_text("\n".join(lista) + "\n", "utf-8")
    (carpeta / "capitulos.txt").write_text("\n".join(meta) + "\n", "utf-8")
    (carpeta / "tiempos.json").write_text(json.dumps(tiempos, indent=2) + "\n", "utf-8")
    return fotogramas, fin + ENTRADA


def nivelar(voz):
    """Mide antes de aplicar la ganancia para conservar la dinámica de la voz."""
    objetivo = "loudnorm=I=-17:TP=-1.5:LRA=9"
    informe = sp.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-i",
            voz,
            "-af",
            objetivo + ":print_format=json",
            "-f",
            "null",
            "-",
        ],
        check=True,
        stderr=sp.PIPE,
        encoding="utf-8",
    ).stderr
    datos = json.loads(informe[informe.rindex("{") : informe.rindex("}") + 1])
    return (
        objetivo + f":measured_I={datos['input_i']}:measured_TP={datos['input_tp']}"
        f":measured_LRA={datos['input_lra']}:measured_thresh={datos['input_thresh']}"
        f":offset={datos['target_offset']}:linear=true,aresample=48000"
    )


def subtitulos_a_demanda(ruta):
    """Desactiva la visualización inicial si FFmpeg activó la única pista de texto.

    En algunos multiplexores MP4, -disposition:s:0 0 no basta cuando hay una
    sola pista. Se limpia el bit track_enabled del encabezado de esa pista.
    """
    with ruta.open("r+b") as f:

        def cajas(tramo):
            pos, fin = tramo
            while pos + 8 <= fin:
                f.seek(pos)
                tam, tipo = struct.unpack(">I4s", f.read(8))
                if tam == 1:
                    tam = struct.unpack(">Q", f.read(8))[0]
                elif not tam:
                    tam = fin - pos
                if not f.tell() <= pos + tam <= fin:
                    raise ValueError("Estructura de MP4 inesperada.")
                yield tipo, (f.tell(), pos + tam)
                pos += tam

        raiz = dict(cajas((0, ruta.stat().st_size)))
        for tipo, tramo in cajas(raiz[b"moov"]):
            if tipo != b"trak":
                continue
            pista = dict(cajas(tramo))
            datos = dict(cajas(pista[b"mdia"]))
            f.seek(datos[b"hdlr"][0] + 8)
            if f.read(4) == b"sbtl":
                bit = pista[b"tkhd"][0] + 3
                f.seek(bit)
                flags = f.read(1)[0]
                if flags & 1:
                    f.seek(bit)
                    f.write(bytes([flags & 0xFE]))


def montar(videos, carpeta):
    fotogramas, fin = preparar(videos, carpeta)
    generar(carpeta)
    orden = [
        "ffmpeg",
        "-hide_banner",
        "-v",
        "warning",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        carpeta / "lista.txt",
        "-i",
        carpeta / "voz.wav",
        "-f",
        "ffmetadata",
        "-i",
        carpeta / "capitulos.txt",
        "-i",
        CORTINA,
    ]
    orden += ["-i", carpeta / f"{NOMBRE}.srt"]
    # La cortina solo suena durante la entrada. Se normaliza exclusivamente la voz.
    n = round((fin - ENTRADA) * 48000)
    filtro = (
        f"[1:a]{nivelar(carpeta / 'voz.wav')},aformat=channel_layouts=mono,"
        f"apad=whole_len={n},atrim=end_sample={n},asetpts=N/SR/TB,"
        "pan=stereo|c0=0.70710678*c0|c1=0.70710678*c0[voz];"
        "[3:a]volume=-18dB,asetpts=N/SR/TB[musica];"
        "[musica][voz]concat=n=2:v=0:a=1[mezcla]"
    )
    orden += [
        "-filter_complex",
        filtro,
        "-map",
        "0:v:0",
        "-map",
        "[mezcla]",
        "-map_metadata",
        "2",
        "-map_chapters",
        "2",
        "-c:v",
        "copy",
        "-c:a",
        "aac",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-b:a",
        "256k",
        "-metadata:s:a:0",
        "language=spa",
        "-metadata:s:a:0",
        "handler_name=Matemática Abierta · Narración en español",
    ]
    orden += [
        "-map",
        "4:s:0",
        "-c:s",
        "mov_text",
        "-metadata:s:s:0",
        "language=spa",
        "-metadata:s:s:0",
        "handler_name=Español",
        "-disposition:s:0",
        "0",
    ]
    salida = carpeta / f"{NOMBRE}.mp4"
    sp.run(orden + ["-movflags", "+faststart", salida], check=True)
    subtitulos_a_demanda(salida)
    informe = pistas(salida)
    streams = {p["codec_type"]: p for p in informe["streams"]}
    if (
        int(streams["video"]["nb_frames"]) != fotogramas
        or len(informe["chapters"]) != len(TITULOS) + 1
        or "subtitle" not in streams
        or any(abs(duracion(streams[k]) - fin) > 0.04 for k in ("audio", "video"))
    ):
        raise ValueError("El archivo final no coincide con las escenas o las pistas esperadas.")
    with salida.open("rb") as archivo_mp4:
        huella = hashlib.file_digest(archivo_mp4, "sha256").hexdigest()
    (carpeta / (salida.name + ".sha256")).write_text(
        huella + "  " + salida.name + "\n", encoding="utf-8"
    )
    for archivo in [salida.name, salida.name + ".sha256", NOMBRE + ".srt", "tiempos.json"]:
        (carpeta / archivo).replace(EXPORTS / archivo)
    print(f"{salida.name} · {float(fin):.3f} s · {fotogramas} fotogramas · {len(TITULOS) + 1} capítulos")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directorio", type=Path, nargs="?", default=CLIPS)
    args = parser.parse_args()
    EXPORTS.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=EXPORTS) as tmp:
        montar(BASE / args.directorio, Path(tmp))
