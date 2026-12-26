"""Comprueba el guion, los capítulos, los cortes y las huellas con Python 3.11+."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
EPISODIO = AQUI.parent
PUBLICACION = AQUI / "edicion-ampliada"
MINIATURA = EPISODIO.parents[1] / "publicaciones/videos/divulgacion-hipaso"


def leer(p):
    return p.read_text(encoding="utf-8")


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def subtitulos():
    def ms(t):
        h, m, s, fr = map(int, re.split("[:,]", t))
        return ((h * 60 + m) * 60 + s) * 1000 + fr

    ultimo = 0
    for n, bloque in enumerate(leer(PUBLICACION / "subtitulos.srt").strip().split("\n\n"), 1):
        indice, reloj, *lineas = bloque.splitlines()
        inicio, fin = map(ms, reloj.split(" --> "))
        exigir(int(indice) == n and ultimo <= inicio < fin, f"Tiempo o índice del subtítulo {n}")
        ultimo = fin
        yield inicio, fin, " ".join(lineas)


def capitulos():
    fin = 0
    for cap in leer(AQUI / "capitulos.ffmeta").split("[CHAPTER]")[1:]:
        campos = dict(linea.split("=", 1) for linea in cap.strip().splitlines())
        inicio, anterior = int(campos["START"]), fin
        fin = int(campos["END"])
        exigir(campos["TIMEBASE"] == "1/24" and anterior == inicio < fin, cap)
        yield inicio, fin, campos["title"]


def marca(frame):
    minutos, segundos = divmod(frame // 24, 60)
    return f"{minutos:02d}:{segundos:02d}"


def cabecera(frame, nombre):
    return f"## {marca(frame)} · {nombre}"


def comprobar_archivo(p, dato):
    exigir(p.is_file() and p.stat().st_size == dato["bytes"], f"Falta o cambia el tamaño de {p}")
    with p.open("rb") as f:
        suma = hashlib.file_digest(f, "sha256").hexdigest()
    exigir(suma == dato["sha256"], f"Contenido diferente en {p}")


def comprobar(archivos):
    entrega = json.loads(leer(AQUI / "entrega.json"))
    registro = json.loads(leer(PUBLICACION / "video.json"))
    duracion = entrega["fotogramas"]
    exigir(entrega["fps"] == 24 and duracion == 39415, "Duración de la película")
    exigir(entrega["muestras_por_canal"] == duracion * 2000, "Duración del audio")
    exigir(registro["duracion_segundos"] == duracion // 24, "Duración de la ficha")
    plan = json.loads(leer(AQUI / "plan.json"))
    cine = json.loads(leer(EPISODIO / "cinematicas/plan.json"))
    exigir(plan == cine["insertos"] and cine["final"] == duracion, "Plan de cámara y cortes")
    offset = 0
    for letra, destino in [("A", (5730, 6796)), ("B", (8899, 10408))]:
        x = plan[letra]
        inicio = x["start"] + offset
        exigir((inicio, inicio + x["frames"]) == destino, f"Empalme {letra}")
        offset += x["frames"] - (x["end"] - x["start"])
    exigir(cine["base"] + offset == duracion, "Suma de cortes")
    caps = list(capitulos())
    exigir(len(caps) == 18 and caps[-1][1] == duracion, "Capítulos del máster")
    indice = [f"{marca(a)} {titulo}" for a, _, titulo in caps if a != 1044]
    descripcion = leer(PUBLICACION / "descripcion.txt").split("CAPÍTULOS\n")[1].split("\n\n")[0]
    exigir(indice == descripcion.splitlines() and len(indice) == 17, "Capítulos de YouTube")
    srt = list(subtitulos())
    exigir(len(srt) == 513 and srt[-1][1] * 24 <= duracion * 1000, "Pista SRT")
    secciones = re.split(r"(?m)^## ", leer(PUBLICACION / "GUION.md"))[1:]
    exigir(len(secciones) == len(caps), "Número de apartados del guion")
    contador = 0
    for (a, b, titulo), texto in zip(caps, secciones):
        encabezado, cuerpo = texto.split("\n", 1)
        exigir("## " + encabezado == cabecera(a, titulo), titulo)
        frases = [t for inicio, _, t in srt if a <= round(inicio * 24 / 1000) < b]
        contador += len(frases)
        if frases:
            exigir(cuerpo.split() == " ".join(frases).split(), f"Texto del guion en {titulo}")
        else:
            exigir(a in (1044, 39175) and cuerpo.strip().startswith("*"), titulo)
    exigir(contador == len(srt), "Subtítulos sin asignar")
    fichas = {r["archivo"]: r for r in entrega["archivos"]}
    for dato in fichas.values():
        if dato["uso"] == "publicacion":
            origen = MINIATURA if dato["archivo"] == "miniatura.jpg" else PUBLICACION
            comprobar_archivo(origen / dato["archivo"], dato)
    for p in archivos:
        exigir(p.name in fichas, f"Nombre fuera del inventario de entrega: {p.name}")
        comprobar_archivo(p, fichas[p.name])
    print(f"Guion y {contador} subtítulos coincidentes. 18 capítulos del máster, 17 en YouTube.")
    print(f"{duracion} fotogramas. Publicación y {len(archivos)} archivos externos verificados.")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("archivos", type=Path, nargs="*", help="Originales que se desea cotejar")
    comprobar(args.parse_args().archivos)
