"""Verifica o recalcula los tiempos de la descripción a partir de un montaje."""

import argparse
import json
from pathlib import Path
import re
import subprocess

BASE = Path(__file__).resolve().parent


def actualizar(plantilla, mapa, capitulos, repasos=()):
    """Preserva los títulos editoriales y el resto de la descripción."""
    seleccion = [linea.split(" ", 1) for linea in mapa.splitlines() if linea.strip()]
    if not all(len(fila) == 2 and fila[0] in ("+", "-") for fila in seleccion):
        raise ValueError("Cada capítulo del mapa debe comenzar con '+ ' o '- '.")
    nombres = [c.get("tags", {}).get("title") for c in capitulos]
    if not nombres or nombres != [nombre for signo, nombre in seleccion]:
        raise ValueError("El nombre, orden o número de capítulos del MP4 difiere del mapa.")

    tiempos = [round(float(c["start_time"])) for (signo, _), c in zip(seleccion, capitulos)
               if signo == "+"]
    tiempos = sorted(tiempos + [round(t) for t in repasos])
    if len(tiempos) < 3 or tiempos[0] != 0:
        raise ValueError("Se necesitan al menos tres capítulos y el primero debe empezar en 00:00.")
    limites = tiempos + [float(capitulos[-1]["end_time"])]
    if any(b - a < 10 for a, b in zip(limites, limites[1:])):
        raise ValueError("Cada capítulo de YouTube debe durar al menos diez segundos.")

    marcador = "\nCAPÍTULOS\n"
    if plantilla.count(marcador) != 1:
        raise ValueError("Falta el encabezado único CAPÍTULOS.")
    inicio, cuerpo = plantilla.split(marcador)
    bloque, separador, resto = cuerpo.partition("\n\n")
    filas = bloque.splitlines()
    if len(filas) != len(tiempos):
        raise ValueError("Se necesita un título por cada capítulo seleccionado y por cada repaso.")
    resultado = []
    for fila, t in zip(filas, tiempos):
        m = re.fullmatch(r"(?:\d+:)?\d{2}:[0-5]\d (\S.*)", fila)
        if not m:
            raise ValueError(f"Marca o título inválido en {fila!r}.")
        horas, segundos = divmod(t, 3600)
        reloj = (f"{horas:02d}:" if horas else "") + f"{segundos // 60:02d}:{segundos % 60:02d}"
        resultado.append(f"{reloj} {m[1]}")
    texto = inicio + marcador + "\n".join(resultado) + separador + resto
    if len(texto) > 5000 or "<" in texto or ">" in texto:
        raise ValueError("La descripción supera 5000 caracteres o contiene < o >.")
    return texto


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--plantilla", type=Path, default=BASE / "Descripcion-YouTube-Inecuaciones.txt")
    parser.add_argument("--mapa", type=Path, default=BASE / "capitulos.txt")
    parser.add_argument("--salida", type=Path, help="Crea una descripción nueva en un archivo que no exista.")
    parser.add_argument("--tiempos", type=Path, help="Marcas globales de las tomas del montaje.")
    args = parser.parse_args()
    try:
        datos = subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_chapters", "-of", "json", args.video]
        )
        original = args.plantilla.read_text(encoding="utf-8-sig")
        ficha = json.loads((BASE.parent / "episodio.json").read_text(encoding="utf-8"))
        marcas = args.tiempos or args.video.with_name("tiempos.json")
        if not args.tiempos and not marcas.is_file():
            marcas = BASE.parent / "aprobado" / "tiempos.json"
        tiempos = json.loads(marcas.read_text(encoding="utf-8"))
        repasos = [tiempos[k]["inicio"] for k in ficha["repasos"]]
        nuevo = actualizar(original, args.mapa.read_text(encoding="utf-8-sig"),
                           json.loads(datos).get("chapters", []), repasos)
        if args.salida:
            with args.salida.open("x", encoding="utf-8", newline="\n") as archivo:
                archivo.write(nuevo)
            print(f"Propuesta guardada en {args.salida}.")
        elif original != nuevo:
            parser.error("Las marcas han cambiado. Usa --salida con un nombre nuevo.")
        else:
            print(f"Descripción verificada. {len(original)} caracteres. Las marcas coinciden con el MP4.")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
