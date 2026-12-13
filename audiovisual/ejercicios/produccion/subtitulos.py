"""Subtítulos en español de los ejercicios.

Ejecutar con Python 3 una vez que montaje.py haya creado exports/tiempos.json.
Solo se usa la biblioteca estándar. Cada fila contiene la clave de la toma,
su duración de referencia en segundos y la transcripción revisada. Una barra
separa líneas. Las marcas @ indican el inicio local del subtítulo siguiente.
Al regrabar, los cortes se ajustan a la duración de cada WAV. Si se cambia
el guion, hay que revisar las filas correspondientes y sus cortes.
"""

import hashlib
import json
import re
from itertools import pairwise

from configuracion import BASE, EXPORTS, episodio, leer


def sello(ms):
    horas, resto = divmod(ms, 3_600_000)
    minutos, resto = divmod(resto, 60_000)
    segundos, milesimas = divmod(resto, 1000)
    return f"{horas:02d}:{minutos:02d}:{segundos:02d},{milesimas:03d}"


def leer_cortes(texto_cortes):
    tomas = {}
    for fila in texto_cortes.strip().splitlines():
        clave, referencia, texto = fila.split(maxsplit=2)
        if clave in tomas:
            raise ValueError(f"Toma repetida en los subtítulos, {clave}.")
        partes = re.split(r" @([0-9.]+) ", texto)
        segundos = [0.0] + list(map(float, partes[1::2]))
        textos = [c.replace("/", "\n") for c in partes[::2]]
        if (
            float(referencia) <= 0
            or any(a >= b for a, b in pairwise(segundos))
            or segundos[-1] >= float(referencia)
        ):
            raise ValueError(f"Cortes inválidos en {clave}")
        for bloque in textos:
            lineas = bloque.splitlines()
            if not 1 <= len(lineas) <= 2 or any(not l.strip() or len(l) > 46 for l in lineas):
                raise ValueError(f"Revisar los saltos de línea en {clave}.")
        tomas[clave] = (float(referencia), list(zip(segundos, textos)))
    return tomas


def generar(carpeta=EXPORTS):
    ficha = episodio()
    guion = leer(BASE / "guion.json")
    tiempos = leer(carpeta / "tiempos.json")
    tomas = leer_cortes((BASE / "cortes.txt").read_text(encoding="utf-8"))
    if set(guion) != set(tomas) or set(tiempos) != set(tomas):
        raise ValueError("El guion, los tiempos y los subtítulos deben tener las mismas claves.")
    huella = hashlib.sha256(json.dumps(guion, sort_keys=True).encode()).hexdigest()
    if huella != ficha["guion_subtitulado_sha256"]:
        raise ValueError(
            f"Cambió el guion. Revisa los subtítulos y actualiza guion_subtitulado_sha256 a {huella}."
        )
    orden = sorted(tiempos, key=lambda k: tiempos[k]["inicio"])
    bloques = []
    anterior = -1
    for i, clave in enumerate(orden):
        inicio = tiempos[clave]["inicio"]
        duracion = tiempos[clave]["duracion"]
        referencia, trozos = tomas[clave]
        inicios = [round(1000 * (inicio + t * duracion / referencia)) for t, _ in trozos]
        # Mantener la última frase brevemente en pantalla si la pausa lo permite.
        fin = round(1000 * (inicio + duracion))
        if i + 1 < len(orden):
            fin = min(fin + 180, round(1000 * tiempos[orden[i + 1]]["inicio"]) - 40)
        finales = [t - 40 for t in inicios[1:]] + [fin]
        for a, b, (_, texto) in zip(inicios, finales, trozos):
            if not anterior < a < b or b - a < 900:
                raise ValueError(f"Duración insuficiente o solapamiento en {clave}.")
            bloques.append(f"{len(bloques) + 1}\n{sello(a)} --> {sello(b)}\n{texto}\n")
            anterior = b
    (carpeta / (ficha["archivo"] + ".srt")).write_text("\n".join(bloques) + "\n", encoding="utf-8")
    print(f"{len(bloques)} subtítulos en español para {len(orden)} tomas.")


if __name__ == "__main__":
    generar()
