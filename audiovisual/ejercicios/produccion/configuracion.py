"""Parámetros de un episodio de ejercicios. Ejecutar desde su directorio."""

import json
import re
from pathlib import Path

PRODUCCION = Path(__file__).resolve().parent
RECURSOS = PRODUCCION.parent / "recursos"
BASE = Path.cwd()
EXPORTS = BASE / "exports"
MEDIA = BASE / "media"
CLIPS = MEDIA / "clips"
AUDIO = BASE / "audio"
POLITICA = PRODUCCION.parents[1] / "narracion.json"


def leer(ruta):
    def sin_duplicados(items):
        resultado = {}
        for k, v in items:
            if k in resultado:
                raise ValueError(f"{ruta}: clave repetida {k}")
            resultado[k] = v
        return resultado

    return json.loads(ruta.read_text(encoding="utf-8-sig"), object_pairs_hook=sin_duplicados)


def validar_episodio(ficha, reglas):
    if ficha.get("tipo") != "ejercicio" or ficha.get("voz") != reglas["ejercicio"]["voz"]:
        raise ValueError(
            "Este flujo solo admite ejercicios con voz sintética. Las clases llevan la grabación del autor."
        )
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", ficha["archivo"]):
        raise ValueError("Nombre de exportación no válido.")
    for n, (clave, escena) in enumerate(ficha["escenas"].items(), 1):
        if clave != f"P{n:02d}" or not escena["modulo"].isidentifier():
            raise ValueError(f"Escena fuera de orden o módulo incorrecto en {clave}")
    return ficha


def episodio():
    if not (BASE / "episodio.json").is_file():
        raise SystemExit("Ejecuta el comando desde la carpeta que contiene episodio.json.")
    return validar_episodio(leer(BASE / "episodio.json"), leer(POLITICA))
