"""Aplica la dirección C a un lote de candidatos de ejercicios resueltos."""

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import parselmouth as pm
import soundfile as sf
from narrar import seleccionar, verificar
from parselmouth.praat import call

HZ = 24000


def leer(ruta):
    def sin_duplicados(pares):
        if len(dict(pares)) != len(pares):
            raise ValueError(f"Clave repetida en {ruta.name}.")
        return dict(pares)

    return json.loads(ruta.read_text(encoding="utf-8-sig"), object_pairs_hook=sin_duplicados)


def nivel(x):
    """Sonoridad integrada y pico real del PCM mono."""
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-f",
        "f32le",
        "-ar",
        str(HZ),
        "-ac",
        "1",
        "-i",
        "-",
        "-af",
        "ebur128=peak=true:framelog=verbose",
        "-f",
        "null",
        "-",
    ]
    r = subprocess.run(cmd, input=x.astype("<f4").tobytes(), stderr=subprocess.PIPE, check=True)
    informe = r.stderr.decode(errors="replace").split("Summary:")[-1]
    lu = re.search(r"I:\s+([\d.-]+) LUFS", informe)
    pico = re.search(r"Peak:\s+([\d.-]+)", informe)
    if not lu or not pico or float(lu[1]) <= -70:
        raise ValueError("No se ha podido medir la sonoridad de la frase.")
    return float(lu[1]), float(pico[1])


def reloj(ritmo, duracion):
    """Trapecios de área exacta. Cada ajuste se expresa en milisegundos."""
    puntos = [(0.0, 1.0)]
    for a, b, ms in ritmo:
        if not puntos[-1][0] < a < b < duracion:
            raise ValueError("Tramo fuera de la toma, desordenado o superpuesto.")
        borde = min(0.041, (b - a) * 0.215)
        factor = 1 + ms / (1000 * (b - a - borde))
        if not 0.55 < factor < 1.42:
            raise ValueError("Ajuste temporal excesivo para ese tramo.")
        puntos.extend([(a, 1.0), (a + borde, factor), (b - borde, factor), (b, 1.0)])
    puntos.append((duracion, 1.0))
    t, v = np.array(puntos).T
    salida = np.r_[0.0, np.cumsum((v[1:] + v[:-1]) * 0.5 * np.diff(t))]
    if abs(salida[-1] - duracion) > 1e-7:
        raise ValueError("Los ajustes de ritmo deben sumar cero milisegundos.")
    return t, v, salida


def nivelar(x, referencia):
    """Compensa el nivel integrado con atenuación local suave de las crestas."""
    objetivo, _ = nivel(referencia)
    techo = 10 ** (-1.40 / 20)
    for _ in range(4):
        lu, pico = nivel(x)
        if abs(lu - objetivo) <= 0.15 and pico <= -1.1:
            return x
        x *= 10 ** ((objetivo - lu) / 20)
        for _ in range(24):
            i = np.argmax(np.abs(x))
            if abs(x[i]) <= techo:
                break
            db = 20 * np.log10(abs(x[i]) / techo) + 0.045
            x *= 10 ** (-db * np.exp(-0.5 * ((np.arange(len(x)) - i) / (0.007 * HZ)) ** 2) / 20)
    return x


def inflexiones(tramos, duracion, t, muestras):
    """Interpola altura e intensidad entre apoyos de una frase en el reloj original."""
    semitonos = np.zeros_like(t)
    db = np.zeros_like(muestras)
    fin = 0.0
    for tramo in tramos:
        puntos = np.asarray(tramo["puntos"], dtype=float)
        if (tramo["funcion"] not in ("pregunta", "cierre") or
                puntos.ndim != 2 or puntos.shape[1] != 3 or len(puntos) < 3 or
                not np.isfinite(puntos).all()):
            raise ValueError("Se necesitan apoyos de tiempo, altura e intensidad.")
        tiempos, notas, niveles = puntos.T
        if (tiempos[0] < fin or tiempos[-1] > duracion or np.any(np.diff(tiempos) < 0.03)
                or np.any(puntos[[0, -1], 1:] != 0)
                or notas.min() < -3 or notas.max() > 6.5 or np.max(np.abs(niveles)) > 2.4):
            raise ValueError("Revisa los límites, el orden y los extremos de la inflexión.")
        fin = tiempos[-1]
        for eje, valores, destino in ((t, notas, semitonos), (muestras, niveles, db)):
            # Enlace de medio coseno para entrar y salir con pendiente nula.
            segmento = (eje >= tiempos[0]) & (eje < fin)
            u = eje[segmento]
            i = np.searchsorted(tiempos, u, side="right") - 1
            fase = (u - tiempos[i]) / (tiempos[i + 1] - tiempos[i])
            destino[segmento] = valores[i] + np.diff(valores)[i] * (1 - np.cos(np.pi * fase)) / 2
    return semitonos, db


def dirigir(x, ficha, marca):
    """Procesa el WAV una sola vez. Las marcas se refieren a la lectura base."""
    # Praat varía los pulsos de los segmentos sordos. Fijar la semilla por WAV
    # hace que una toma suelta coincida con la misma toma procesada en un lote.
    semilla = int(marca["sha256_base"][:7], 16) + 1
    pm.praat.run(f"random_initializeWithSeedUnsafelyButPredictably ({semilla})")
    voz = pm.Sound(x, HZ)
    m = call(voz, "To Manipulation", 0.010, 62.0, 255.0)
    tono = call(m, "Extract pitch tier")
    if call(tono, "Get number of points") < 2:
        raise ValueError("No hay suficiente voz para aplicar las marcas.")
    t, hz = call(call(tono, "Down to TableOfReal", "Hertz"), "To Matrix").values.T
    tiempo, factor, salida = reloj(marca["ritmo"], voz.duration)
    curva = call(m, "Extract duration tier")
    for a, v in zip(tiempo, factor):
        call(curva, "Add point", a, v)
    call([curva, m], "Replace duration tier")
    # Invertir el reloj para que la intensidad siga a la vocal al alargarla.
    muestras = np.interp(np.arange(len(x)) / HZ, salida, tiempo)
    cambio = np.zeros_like(t)
    ganancia = np.zeros_like(x)
    for palabra, centro, funcion in marca["acentos"]:
        estilo = ficha["acentos"][funcion]
        sigma = estilo["sigma_s"]
        if not 0 < centro < voz.duration or not 0.03 <= sigma <= 0.20:
            raise ValueError(f"Revisa el centro o el ancho del acento en «{palabra}».")
        if funcion != "enlace" and np.min(np.abs(t - centro)) > 0.045:
            raise ValueError(f"Busca la vocal tónica de «{palabra}» en un tramo sonoro.")
        cambio += estilo["semitonos"] * np.exp(-0.5 * ((t - centro) / sigma) ** 2)
        ganancia += estilo["db"] * np.exp(-0.5 * ((muestras - centro) / sigma) ** 2)
    # Moderar el desplazamiento en los extremos de registro.
    cambio = np.clip(cambio, -1.0, 3.1) * np.clip((hz - 62) / 9, 0.05, 1)
    cambio *= np.clip((196 - hz) / 30, 0, 1)
    if marca.get("inflexiones"):
        notas, niveles = inflexiones(marca["inflexiones"], voz.duration, t, muestras)
        # Conservar el registro del locutor sin tocar las zonas sin dirección.
        bajo = np.minimum(0, 12 * np.log2(66 / hz) - cambio)
        alto = np.maximum(0, 12 * np.log2(205 / hz) - cambio)
        cambio += np.clip(notas, bajo, alto)
        ganancia += niveles
    call(tono, "Remove points between", 0, voz.duration)
    for a, f in zip(t, hz * 2 ** (cambio / 12)):
        call(tono, "Add point", a, f)
    call([tono, m], "Replace pitch tier")
    y = call(m, "Get resynthesis (overlap-add)").values[0].copy()
    if abs(len(y) - len(x)) > 1 or not np.isfinite(y).all():
        raise ValueError("La resíntesis no conserva la duración o contiene valores inválidos.")
    y = np.pad(y, (0, max(0, len(x) - len(y))))[: len(x)]
    y *= 10 ** (np.clip(ganancia, -1.0, 3.8) / 20)
    return nivelar(y, x)


def comprobar(episodio, base):
    ficha = leer(episodio / "voz.json")
    if (ficha["tipo"], ficha["voz"], ficha["prosodia"]) != ("ejercicio", "sintetica", "C"):
        raise ValueError(
            "La ficha debe corresponder a un ejercicio de voz sintética con prosodia C."
        )
    if ficha["numero"] < 2:
        raise ValueError("El episodio 01 conserva su narración original.")
    lote = leer(base / "candidatos.json")
    if (
        not lote["tomas"]
        or "prosodia" in lote
        or lote.get("perfil", ficha["perfil"]) != ficha["perfil"]
    ):
        raise ValueError("Se requiere el lote base sin procesar del perfil de la ficha.")
    textos = seleccionar(episodio / "guion.json", list(lote["tomas"]))
    for k, texto in textos.items():
        if verificar(base / f"{k}.wav", texto) != lote["tomas"][k]:
            raise ValueError(f"La toma {k} o el guion han cambiado.")
    return ficha, lote


def plantilla(lote):
    return {
        k: {"sha256_base": meta["sha256"], "acentos": [], "ritmo": []}
        for k, meta in lote["tomas"].items()
    }


def destino_nuevo(base, destino):
    if destino.is_symlink() or destino.exists():
        raise ValueError("Usa un lote nuevo.")
    destino = destino.resolve()
    if destino.is_relative_to(base.resolve()) or any(
        p.name.casefold() in {"audio", "aprobado", "01-valor-absoluto"}
        for p in [destino, *destino.parents]
    ):
        raise ValueError(
            "El destino debe quedar fuera del lote de origen y de las tomas protegidas."
        )
    return destino


def producir(episodio, base, marcas, destino):
    ficha, lote = comprobar(episodio, base)
    if set(marcas) != set(lote["tomas"]):
        raise ValueError("Las claves de las marcas y las del lote deben coincidir.")
    destino = destino_nuevo(base, destino)
    registro = {
        "origen": lote["origen"],
        "perfil": lote.get("perfil"),
        "prosodia": "C",
        "ficha": ficha,
        "marcas": marcas,
        "tomas": {},
        "medidas": {},
    }
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destino.parent) as temporal:
        salida = Path(temporal) / "lote"
        salida.mkdir()
        for k, meta in lote["tomas"].items():
            marca = marcas[k]
            if marca["sha256_base"] != meta["sha256"]:
                raise ValueError(f"Las marcas de {k} corresponden a otra lectura.")
            original = base / f"{k}.wav"
            nuevo = salida / original.name
            if not marca["acentos"] and not marca["ritmo"] and not marca.get("inflexiones"):
                shutil.copyfile(original, nuevo)
            else:
                x, _ = sf.read(original)
                y = dirigir(x, ficha, marca)
                if not np.isfinite(y).all() or np.max(np.abs(y)) >= 1:
                    raise ValueError(f"Señal inválida en {k}.")
                sf.write(nuevo, y, HZ, subtype="PCM_16")
                antes, _ = nivel(x)
                despues, pico = nivel(sf.read(nuevo)[0])
                if abs(antes - despues) > 0.21 or pico > -1.0:
                    raise ValueError(f"Revisa la sonoridad o los picos de {k}.")
                registro["medidas"][k] = {"base_lufs": antes, "salida_lufs": despues, "dbtp": pico}
            dato = verificar(nuevo, meta["texto"])
            if dato["muestras"] != meta["muestras"]:
                raise ValueError(f"Cambió la duración de {k}.")
            registro["tomas"][k] = dato
        (salida / "candidatos.json").write_text(
            json.dumps(registro, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        salida.rename(destino)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--episodio", type=Path, required=True)
    p.add_argument("--base", type=Path, required=True)
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument("--plantilla", type=Path)
    modo.add_argument("--marcas", type=Path)
    p.add_argument("--destino", type=Path)
    args = p.parse_args()
    try:
        if args.plantilla:
            if args.destino:
                p.error("--destino solo se usa con --marcas.")
            _, lote = comprobar(args.episodio, args.base)
            ruta = destino_nuevo(args.base, args.plantilla)
            with ruta.open("x", encoding="utf-8") as f:
                f.write(json.dumps(plantilla(lote), indent=2, ensure_ascii=False) + "\n")
        elif args.destino:
            producir(args.episodio, args.base, leer(args.marcas), args.destino)
        else:
            p.error("Indica --destino para el nuevo lote.")
    except (
        OSError,
        ValueError,
        TypeError,
        KeyError,
        RuntimeError,
        subprocess.CalledProcessError,
    ) as e:
        p.error(str(e))
