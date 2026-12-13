"""Adaptación temporal de IntroCanal para 168 fotogramas a 24 fps."""

import sys
from pathlib import Path

from manim import config

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "manim" / "escenas" / "comunes"))
from intro_canal import IntroCanal


class IntroMA(IntroCanal):
    """Redondea los puntos de corte acumulados para conservar los siete segundos."""

    def setup(self):
        super().setup()
        self.tiempo_teorico = 0.0
        self.fotogramas = 0

    def play(self, *animations, **kwargs):
        seconds = kwargs.get("run_time")
        if seconds is None:
            seconds = max(anim.run_time for anim in animations)
        self.tiempo_teorico += seconds
        fps = float(config.frame_rate)
        limite = round(self.tiempo_teorico * fps)
        # El epsilon evita añadir un fotograma por redondeo de numpy.arange.
        kwargs["run_time"] = (limite - self.fotogramas) / fps - 1e-9
        self.fotogramas = limite
        return super().play(*animations, **kwargs)
