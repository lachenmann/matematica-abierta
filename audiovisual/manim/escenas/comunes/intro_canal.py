from manim import ImageMobject, Scene, config
import subprocess
from apertura_ma import MASTER, cadencia, exigir_master
from pathlib import Path
import numpy as np

from marca import BG

config.background_color = BG

MANIM_ROOT = Path(__file__).resolve().parents[2]
INTRO_DURATION_SECONDS = 7.0
INTRO_MUSIC_FILE = (
    MANIM_ROOT
    / "assets"
    / "audio"
    / "intro"
    / "CPM-intro-music.wav"
)
INTRO_MUSIC_GAIN_DB = -18.0


def add_intro_music(scene: Scene) -> None:
    """Añade la cortina oficial sólo al tramo de 7 s de IntroCanal."""
    if not INTRO_MUSIC_FILE.exists():
        raise FileNotFoundError(
            "No existe la cortina musical canónica. Ejecuta "
            "prepare-intro-music.ps1. Ruta esperada: "
            + str(INTRO_MUSIC_FILE)
        )
    scene.add_sound(
        str(INTRO_MUSIC_FILE),
        gain=INTRO_MUSIC_GAIN_DB,
    )


class IntroCanal(Scene):
    """Reproduce el máster de Sucesiones por recurrencia en escenas integradas."""

    def construct(self):
        exigir_master()
        fps = int(config.frame_rate)
        if fps != config.frame_rate:
            raise ValueError("La apertura requiere una cadencia entera.")
        w, h = int(config.pixel_width), int(config.pixel_height)
        filtro = cadencia(fps) + f",scale={w}:{h}:flags=lanczos,format=rgba"
        cmd = ["ffmpeg", "-v", "error", "-xerror", "-threads", "3", "-i", str(MASTER),
               "-vf", filtro, "-an", "-frames:v", str(7*fps), "-f", "rawvideo", "-"]
        inicio = self.time
        imagen = ImageMobject(np.zeros((h, w, 4), dtype=np.uint8)).set_width(config.frame_width)
        indice = -1
        with subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=4*w*h) as video:
            def actualizar(obj, dt):
                nonlocal indice
                objetivo = min(7*fps - 1, round((self.time-inicio)*fps))
                while indice < objetivo:
                    datos = video.stdout.read(w*h*4)
                    if len(datos) != w*h*4:
                        raise RuntimeError("La apertura quedó incompleta.")
                    obj.pixel_array[:] = np.frombuffer(datos, np.uint8).reshape(h, w, 4)
                    indice += 1

            try:
                self.add(imagen)
                imagen.add_updater(actualizar, call_updater=True)
                self.wait(INTRO_DURATION_SECONDS, frozen_frame=False)
            finally:
                imagen.clear_updaters()
                self.remove(imagen)
                if video.poll() is None and indice < 7*fps-1:
                    video.terminate()
            if video.wait() or indice != 7*fps-1:
                raise RuntimeError("La apertura no alcanzó los siete segundos.")


class IntroCanalConMusica(IntroCanal):
    """Versión aislada con la cortina del canal."""

    def construct(self):
        add_intro_music(self)
        super().construct()
