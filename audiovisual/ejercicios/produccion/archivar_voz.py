"""Crea una copia FLAC sin pérdida de las tomas de IA de un ejercicio."""

import argparse
import json
import re
import subprocess
import tempfile
import wave
from hashlib import sha256
from pathlib import Path

from configuracion import AUDIO, BASE, POLITICA, episodio, leer


def archivar(clave, carpeta):
    origen = AUDIO / f"{clave}.wav"
    destino = carpeta / f"{clave}.flac"
    with wave.open(str(origen), "rb") as w:
        if w.getparams()[:3] != (1, 2, 24000) or w.getcomptype() != "NONE":
            raise ValueError(f"{clave} debe ser WAV PCM mono de 16 bits a 24 kHz.")
        n = w.getnframes()
        pcm = w.readframes(n)
    if len(pcm) != 2 * n or not any(pcm):
        raise ValueError(f"{clave} está vacía, en silencio o truncada.")
    ffmpeg = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-n"]
    subprocess.run(
        ffmpeg + ["-i", origen, "-map_metadata", "-1", "-compression_level", "8",
                  "-metadata_header_padding", "0", destino],
        check=True,
    )
    recuperado = subprocess.check_output(ffmpeg + ["-i", destino, "-f", "s16le", "-"])
    if recuperado != pcm:
        raise ValueError(f"El PCM recuperado difiere de la toma {clave}.")
    return {
        "muestras": n,
        "pcm_sha256": sha256(pcm).hexdigest(),
        "flac_sha256": sha256(destino.read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destino", type=Path, help="Carpeta nueva, por ejemplo candidatos/respaldo-01")
    args = parser.parse_args()
    episodio()
    if leer(POLITICA)["ejercicio"]["formato"] != {"canales": 1, "bits": 16, "hz": 24000}:
        parser.error("Se requiere PCM mono de 16 bits a 24 kHz.")
    guion = leer(BASE / "guion.json")
    if not isinstance(guion, dict) or not guion or any(not re.fullmatch("[0-9]{2}[a-z]+", k) for k in guion):
        parser.error("El guion debe contener identificadores de toma válidos.")
    if {p.stem for p in AUDIO.glob("*.wav")} != set(guion):
        parser.error("Las tomas WAV y las claves del guion deben coincidir.")
    destino = args.destino.resolve()
    if destino.exists() or args.destino.is_symlink():
        parser.error("El destino ya existe. Elige una carpeta nueva.")
    if any(destino.is_relative_to(p.resolve()) for p in (AUDIO, BASE / "aprobado")):
        parser.error("Elige un destino separado de audio y aprobado.")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destino.parent) as tmp:
        carpeta = Path(tmp) / "tomas"
        carpeta.mkdir()
        registro = {k: archivar(k, carpeta) for k in sorted(guion)}
        destino.mkdir()
        carpeta.rename(destino / "tomas")
        with (destino / "tomas.json").open("x", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(registro, indent=2) + "\n")
    print(f"{len(registro)} tomas archivadas y verificadas en {destino}.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, EOFError, wave.Error, subprocess.CalledProcessError) as error:
        raise SystemExit(f"No se pudo archivar la voz. {error}") from error
