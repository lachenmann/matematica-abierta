"""Apertura visual de Matemática Abierta aprobada en Sucesiones por recurrencia.

El máster contiene exactamente los cuadros 0 a 166, a 24 fps y sin audio.
La cortina musical se incorpora una sola vez en el montaje del episodio.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess as sp
import tempfile

import numpy as np

MASTER = Path(__file__).with_name("intro_recurrencia.mkv")
SHA256 = "6dfefadecdd00842ac0c5fbf54528b9af2d704bd6637977cdf8f1672994d7405"
REFERENCIA = "MA-Calculo-I-11-Sucesiones-por-recurrencia.mp4"
PIX = "f26ce965bb1848ff50f3c9db96112edbe583ead1642eb674fb7b14db6585fdf5"


def exigir_master():
    if not MASTER.is_file() or hashlib.sha256(MASTER.read_bytes()).hexdigest() != SHA256:
        raise RuntimeError(f"Falta el máster de {REFERENCIA} o cambió su huella. Revisar {MASTER}.")


def cadencia(fps):
    if fps not in (24, 30, 60):
        raise ValueError("Las cadencias admitidas son 24, 30 y 60 fps.")
    # Normalizar la base de tiempo del MKV. Completar 7 s manteniendo el último
    # cuadro 1/24 s más. No interpolar ni mostrar el primer cuadro de la clase 11.
    return (f"trim=end_frame=167,settb=1/24,setpts=N,tpad=stop_mode=clone:stop=1,"
            f"fps={fps}:round=near,trim=end_frame={7*fps},setpts=PTS-STARTPTS")


def muestras(archivo, fps, patron=False):
    filtros = (cadencia(fps) + "," if patron else "") + "scale=480:270:flags=area,format=gray"
    raw = sp.check_output(["ffmpeg", "-v", "error", "-xerror", "-threads", "3",
                           "-i", archivo, "-map", "0:v:0", "-frames:v", str(7*fps),
                           "-vf", filtros, "-fps_mode", "passthrough", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, np.uint8).reshape(7*fps, 270, 480)


def verificar(archivo, fps, *, clip=False):
    """Compara el comienzo del propio MP4 con el máster en cada fotograma."""
    exigir_master()
    datos = json.loads(sp.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,avg_frame_rate,nb_frames,start_time,duration",
        "-of", "json", archivo]))["streams"][0]
    if (datos["width"], datos["height"], datos["avg_frame_rate"]) != (1920, 1080, f"{fps}/1"):
        raise ValueError("Resolución o cadencia incorrecta para la apertura.")
    if abs(float(datos["start_time"])) > 0.001:
        raise ValueError("La primera imagen debe empezar en cero.")
    if clip and (int(datos["nb_frames"]) != 7*fps or abs(float(datos["duration"])-7) > .001):
        raise ValueError("El clip de la apertura debe durar exactamente siete segundos.")
    patron = muestras(MASTER, fps, True)
    actual = muestras(archivo, fps)
    # Medir también la periferia por separado para detectar un fondo congelado
    # incluso si el logotipo central sigue animado y la duración es correcta.
    maximos = {"completa": 0., "suma": 0., "radio": 0., "tangente": 0., "triangulo": 0.}
    sesgo = 0.
    for a, b in zip(patron, actual):
        # El paso YUV → RGBA → YUV de Manim puede desplazar el nivel de negro.
        # Medir sólo el margen vacío. El límite impide ocultar cambios de fondo.
        delta = a.astype(np.int16)-b
        nivel = int(np.median(delta[:12, :48]))
        sesgo = max(sesgo, abs(nivel))
        dif = np.abs(delta-nivel)
        for zona, valores in zip(maximos, (dif, dif[:94,:156], dif[:104,335:],
                                            dif[160:,:142], dif[182:,166:325])):
            maximos[zona] = max(maximos[zona], float(valores.mean()))
    if sesgo > 2 or maximos["completa"] > 0.35 or max(maximos.values()) > 0.4:
        raise ValueError(f"La entrada no coincide con {REFERENCIA}. Diferencias {maximos}")
    return dict(referencia=REFERENCIA, sha256_master=SHA256, sha256_yuv420p_167=PIX,
                fps=fps, cuadros=7*fps, maximo_sesgo_negro=sesgo,
                maximo_error_medio_por_cuadro=maximos)


def generar(salida, fps):
    exigir_master()
    salida = Path(salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=salida.parent) as temporal:
        clip = Path(temporal)/"IntroMA.mp4"
        sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", MASTER, "-map", "0:v:0",
                "-vf", cadencia(fps), "-an", "-map_metadata", "-1", "-map_chapters", "-1",
                "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-tune", "animation",
                "-threads", "4", "-pix_fmt", "yuv420p", "-video_track_timescale", str(512*fps if fps==24 else 256*fps),
                "-movflags", "+faststart", clip], check=True)
        informe = verificar(clip, fps, clip=True)
        clip.replace(salida)
    return informe


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archivo", type=Path)
    cli.add_argument("--fps", type=int, choices=(24, 30, 60), default=60)
    cli.add_argument("--verificar", action="store_true")
    args = cli.parse_args()
    print(json.dumps((verificar if args.verificar else generar)(args.archivo, args.fps), indent=2))
