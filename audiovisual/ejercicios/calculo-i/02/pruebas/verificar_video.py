"""Contrasta el MP4 con los capítulos y los subtítulos de la edición 02."""

import argparse
import hashlib
import json
import subprocess as sp
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
APROBADO = BASE / "aprobado"
PUBLICACION = BASE / "publicacion"
ARCHIVO = json.loads((BASE / "episodio.json").read_text("utf-8"))["archivo"]


def verificar(video):
    info = json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-show_chapters", "-of", "json", video]
        )
    )
    pistas = {p["codec_type"]: p for p in info["streams"]}
    imagen, audio = pistas["video"], pistas["audio"]
    if (imagen["codec_name"], imagen["width"], imagen["height"], int(imagen["nb_frames"])) != (
        "h264",
        1920,
        1080,
        16081,
    ):
        raise ValueError("La imagen difiere del montaje de referencia.")
    if imagen["r_frame_rate"] != "24/1":
        raise ValueError("La frecuencia de imagen debe ser de 24 fps.")
    if (audio["codec_name"], audio["sample_rate"], audio["channels"]) != ("aac", "48000", 2) or abs(
        float(audio["duration"]) - float(imagen["duration"])
    ) > 0.04:
        raise ValueError("Formato o duración de audio inesperados.")
    if len(info["chapters"]) != 15 or float(info["chapters"][1]["start_time"]) != 7:
        raise ValueError("Revisar la apertura o el número de capítulos.")
    subs = (
        sp.check_output(["ffmpeg", "-v", "error", "-i", video, "-map", "0:s:0", "-f", "srt", "-"])
        .decode("utf-8")
        .splitlines()
    )
    esperado = (PUBLICACION / (ARCHIVO + ".srt")).read_text("utf-8").splitlines()
    if subs != esperado or pistas["subtitle"]["disposition"]["default"]:
        raise ValueError("Los subtítulos o su activación difieren del original.")
    sp.run([sys.executable, PUBLICACION / "capitulos.py", video], check=True)
    sp.run(
        [
            "ffmpeg",
            "-nostats",
            "-v",
            "error",
            "-xerror",
            "-i",
            video,
            "-map",
            "0:v:0",
            "-map",
            "0:a:0",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    with video.open("rb") as entrada:
        print("SHA-256", hashlib.file_digest(entrada, "sha256").hexdigest())
    print("Video decodificado completo. Capítulos y SRT conformes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mp4", type=Path, nargs="?", default=BASE / "exports" / (ARCHIVO + ".mp4"))
    verificar(parser.parse_args().mp4)
