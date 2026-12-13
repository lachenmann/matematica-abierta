"""Genera los clips mudos. Las marcas y el audio se unen después, en montaje.py."""

import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from configuracion import BASE, CLIPS, MEDIA, PRODUCCION, episodio


def renderizar(nombre, escenas):
    entrada = nombre == "IntroMA"
    fuente = PRODUCCION / "intro24.py" if entrada else BASE / (escenas[nombre]["modulo"] + ".py")
    salida = CLIPS / (nombre + ".mp4")
    salida.unlink(missing_ok=True)
    temporal = MEDIA / nombre
    # Cada proceso usa una caché de TeX propia para evitar carreras entre escenas.
    entorno = os.environ.copy()
    entorno.pop("MUESTRAS", None)
    # TransformMatchingTex recorre conjuntos. Fijamos su orden al iniciar Python.
    entorno["PYTHONHASHSEED"] = str(escenas.get(nombre, {}).get("semilla_hash", 0))
    subprocess.run(
        [
            sys.executable,
            "-m",
            "manim",
            "-r",
            "1920,1080",
            "--fps",
            "24",
            "--disable_caching",
            "--media_dir",
            temporal,
            "-v",
            "ERROR",
            "--progress_bar",
            "none",
            fuente,
            nombre,
        ],
        env=entorno,
        check=True,
    )
    render = temporal / "videos" / fuente.stem / "1080p24" / salida.name
    if entrada:
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-i",
                render,
                "-c:v",
                "copy",
                "-bsf:v",
                "setts=pts=round(PTS/512)*512:dts=round(DTS/512)*512:duration=512",
                "-movflags",
                "+faststart",
                salida,
            ],
            check=True,
        )
    else:
        render.replace(salida)
    print(f"{nombre} listo", flush=True)


def main():
    escenas = episodio()["escenas"]
    nombres = ["IntroMA", *escenas]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("escenas", nargs="*", help="IntroMA, P01, P02… Sin argumentos se generan todas.")
    parser.add_argument("--procesos", type=int, default=1)
    args = parser.parse_args()
    elegidas = args.escenas or nombres
    if args.procesos < 1 or len(set(elegidas)) != len(elegidas) or set(elegidas) - set(nombres):
        parser.error("Elige escenas válidas sin repetir y al menos un proceso.")
    CLIPS.mkdir(exist_ok=True, parents=True)
    with ThreadPoolExecutor(max_workers=args.procesos) as pool:
        list(pool.map(lambda nombre: renderizar(nombre, escenas), elegidas))


if __name__ == "__main__":
    main()
