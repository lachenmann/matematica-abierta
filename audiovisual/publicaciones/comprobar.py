#!/usr/bin/env python3
"""Comprueba el registro de videos y actualiza el índice del README.

    python3 audiovisual/publicaciones/comprobar.py            # comprueba
    python3 audiovisual/publicaciones/comprobar.py --indice   # comprueba y reescribe el índice

Solo usa la biblioteca estándar.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SITIO = "https://matematicaabierta.cl/"
OBLIGATORIOS = ("titulo", "youtube", "url", "estado", "publicado", "curso", "tipo",
                "duracion_segundos", "ficha", "subtitulos", "listas", "etiquetas")
PESADOS = {".mp4", ".mov", ".mkv", ".webm", ".wav", ".flac", ".mp3", ".m4a"}
MARCAS = ("<!-- indice:inicio -->", "<!-- indice:fin -->")


def segundos(marca):
    total = 0
    for parte in marca.split(":"):
        total = total * 60 + int(parte)
    return total


def revisar(carpeta):
    """Devuelve los metadatos, los errores y los avisos de un video."""
    errores, avisos = [], []
    try:
        v = json.loads((carpeta / "video.json").read_text(encoding="utf-8"))
        descripcion = (carpeta / "descripcion.txt").read_text(encoding="utf-8").strip()
    except (OSError, ValueError) as e:
        return None, [str(e)], []

    faltan = [c for c in OBLIGATORIOS if c not in v]
    if faltan:
        return v, ["faltan campos: " + ", ".join(faltan)], []
    if v["estado"] not in ("preparado", "publicado"):
        errores.append("el estado debe ser «preparado» o «publicado»")
    if v["estado"] == "publicado" and not (v["youtube"] and v["publicado"]):
        errores.append("un video publicado necesita identificador y fecha")
    if len(v["titulo"]) > 100:
        errores.append("el título supera los 100 caracteres de YouTube")
    if len(descripcion) > 5000:
        errores.append("la descripción supera los 5000 caracteres de YouTube")
    # YouTube cuenta las comas y pone comillas a las etiquetas con espacios.
    if sum(len(e) + (2 if " " in e else 0) for e in v["etiquetas"]) + max(len(v["etiquetas"]) - 1, 0) > 500:
        errores.append("las etiquetas superan los 500 caracteres de YouTube")

    marcas = [segundos(m) for m in re.findall(r"^(\d{1,2}(?::\d{2}){1,2}) ", descripcion, re.M)]
    if not marcas or marcas[0] != 0:
        errores.append("los capítulos deben empezar en 00:00")
    if marcas != sorted(set(marcas)) or (marcas and marcas[-1] >= v["duracion_segundos"]):
        errores.append("los capítulos no están en orden o pasan del final del video")

    if v["ficha"]:
        ruta = RAIZ / v["ficha"]
        pagina = ruta.parents[1] / "index.qmd"
        if not ruta.is_file():
            errores.append("no existe la ficha " + v["ficha"])
        elif not pagina.is_file() or "fichas/" + ruta.name not in pagina.read_text(encoding="utf-8"):
            errores.append("la página del curso no enlaza la ficha")
        if SITIO + v["ficha"] not in descripcion:
            avisos.append("la descripción no enlaza la ficha")
    elif v["tipo"] == "ejercicios":
        errores.append("un video de ejercicios necesita su ficha en PDF")
    return v, errores, avisos


def indice(videos):
    filas = ["| Publicado | Video | Duración | Ficha | Subtítulos |", "|---|---|---|---|---|"]
    for carpeta, v in sorted(videos, key=lambda x: (x[1]["publicado"] or "9999"), reverse=True):
        d = v["duracion_segundos"]
        fecha = v["publicado"][:10] if v["publicado"] else "Preparado"
        ficha = f"[PDF](../../{v['ficha']})" if v["ficha"] else "—"
        enlace = f"[{v['titulo']}](videos/{carpeta.name}/video.json)"
        filas.append(f"| {fecha} | {enlace} | {d // 60}:{d % 60:02d} | {ficha} | {v['subtitulos']} |")
    return "\n".join(filas)


def main():
    videos, fallos = [], 0
    for carpeta in sorted(p for p in (AQUI / "videos").iterdir() if p.is_dir()):
        v, errores, avisos = revisar(carpeta)
        for e in errores:
            print(f"ERROR  {carpeta.name}: {e}")
        for a in avisos:
            print(f"aviso  {carpeta.name}: {a}")
        fallos += len(errores)
        if v and not errores:
            videos.append((carpeta, v))
    seguidos = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", str(AQUI)],
                              cwd=RAIZ, capture_output=True, text=True, check=True).stdout.splitlines()
    for ruta in seguidos:
        if Path(ruta).suffix.lower() in PESADOS:
            print(f"ERROR  {ruta}: los videos y los audios no van en este registro")
            fallos += 1
    if not fallos:
        readme = AQUI / "README.md"
        texto = readme.read_text(encoding="utf-8")
        antes, resto = texto.split(MARCAS[0])
        nuevo = antes + MARCAS[0] + "\n" + indice(videos) + "\n" + MARCAS[1] + resto.split(MARCAS[1])[1]
        if "--indice" in sys.argv:
            readme.write_text(nuevo, encoding="utf-8")
        elif nuevo != texto:
            print("ERROR  el índice del README no está al día; usa --indice")
            fallos += 1
    print(f"{len(videos)} videos correctos, {fallos} errores")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
