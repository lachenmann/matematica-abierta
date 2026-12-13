"""Prepara o revisa candidatos de voz para ejercicios. Nunca instala tomas en un episodio."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import wave


def seleccionar(guion, claves):
    def unicas(pares):
        if len(pares) != len(dict(pares)):
            raise ValueError("El guion repite una clave.")
        return dict(pares)

    textos = json.loads(guion.read_text(encoding="utf-8-sig"), object_pairs_hook=unicas)
    if not isinstance(textos, dict) or not textos:
        raise ValueError("Se espera un objeto JSON con una frase por clave.")
    claves = claves or list(textos)
    if len({k.casefold() for k in claves}) != len(claves):
        raise ValueError("Hay nombres de toma repetidos.")
    for k in claves:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", k) or k not in textos:
            raise ValueError(f"Toma desconocida o clave no válida: {k!r}")
        if not isinstance(textos[k], str) or not textos[k].strip():
            raise ValueError(f"Falta el texto de {k}.")
    return {k: textos[k] for k in claves}


def verificar(ruta, texto):
    with wave.open(str(ruta), "rb") as wav:
        if wav.getparams()[:3] != (1, 2, 24000) or wav.getcomptype() != "NONE":
            raise ValueError(f"{ruta.name} debe ser WAV PCM de 16 bits mono a 24 kHz.")
        n = wav.getnframes()
        pcm = wav.readframes(n)
        if len(pcm) != 2*n or not any(pcm):
            raise ValueError(f"{ruta.name} está vacío, en silencio o truncado.")
    return {"texto": texto, "muestras": n, "segundos": n / 24000,
            "sha256": hashlib.sha256(ruta.read_bytes()).hexdigest()}


def revisar(carpeta, tomas):
    datos = {k: verificar(carpeta / f"{k}.wav", texto) for k, texto in tomas.items()}
    for k, dato in datos.items():
        print(f"{k}  {dato['segundos']:.3f} s  {dato['texto']}")
    return datos


def ejecutar(args):
    destino = args.destino.resolve()
    if args.revisar:
        manifiesto = destino / "candidatos.json"
        registro = None
        if manifiesto.exists():
            registro = json.loads(manifiesto.read_text(encoding="utf-8"))["tomas"]
            if not isinstance(registro, dict) or not registro:
                raise ValueError("Registro de tomas vacío o incorrecto.")
        tomas = seleccionar(args.guion, args.tomas or list(registro or {}))
        datos = revisar(destino, tomas)
        if registro and any(dato != registro.get(k) for k, dato in datos.items()):
            raise ValueError("El guion o el audio difieren del lote registrado.")
        return

    tomas = seleccionar(args.guion, args.tomas)
    cerrada = args.guion.resolve().parent / "audio"
    if destino.is_relative_to(cerrada.resolve()) or destino.name.casefold() == "audio":
        raise ValueError("Elige un destino separado de la carpeta audio.")
    if destino.exists() or args.destino.is_symlink():
        raise ValueError("El lote ya existe. Usa --revisar o elige una carpeta nueva.")
    destino.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=destino.parent) as tmp:
        carpeta = Path(tmp)
        if args.origen:
            for k in tomas:
                shutil.copyfile(args.origen / f"{k}.wav", carpeta / f"{k}.wav")
            info = {"origen": "WAV externo"}
        else:
            from proveedor_qwen import PERFIL, sintetizar
            ajustes = json.loads(args.ajustes.read_text(encoding="utf-8-sig")) if args.ajustes else {}
            sintetizar(tomas, carpeta, args.perfil, args.modelos, ajustes)
            info = {"origen": "Qwen3-TTS", "perfil": PERFIL, "ajustes": ajustes}
        info["tomas"] = revisar(carpeta, tomas)
        (carpeta / "candidatos.json").write_text(
            json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        destino.mkdir()
        for archivo in carpeta.iterdir():
            archivo.rename(destino / archivo.name)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--guion", type=Path, required=True)
    p.add_argument("--destino", type=Path, required=True, help="Carpeta del lote de candidatos")
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument("--origen", type=Path, help="Importar de una carpeta de WAV externos")
    modo.add_argument("--qwen", action="store_true", help="Sintetizar con MA-VOICE v1.0")
    modo.add_argument("--revisar", action="store_true", help="Comprobar el destino sin escribir")
    for nombre in ("perfil", "modelos", "ajustes"):
        p.add_argument("--" + nombre, type=Path, help="Solo para --qwen")
    p.add_argument("tomas", nargs="*", help="Claves de guion.json. Por defecto se usan todas.")
    args = p.parse_args()
    if args.qwen and not (args.perfil and args.modelos):
        p.error("--qwen requiere --perfil y --modelos.")
    if not args.qwen and (args.perfil or args.modelos or args.ajustes):
        p.error("--perfil, --modelos y --ajustes requieren --qwen.")
    try:
        ejecutar(args)
    except (OSError, EOFError, wave.Error, ValueError, ImportError, KeyError) as error:
        p.error(str(error))


if __name__ == "__main__":
    main()
