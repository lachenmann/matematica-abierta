"""Ejecutar con python -m unittest discover -s audiovisual/manim/escenas/comunes."""
from pathlib import Path
import subprocess as sp
import tempfile
import unittest
from unittest.mock import patch

import apertura_ma as ma


class Apertura(unittest.TestCase):
    def test_referencia_y_cadencias(self):
        ma.exigir_master()
        huella = sp.check_output([
            "ffmpeg", "-v", "error", "-i", ma.MASTER, "-map", "0:v:0", "-pix_fmt", "yuv420p",
            "-f", "hash", "-"
        ]).decode().strip()
        self.assertEqual(huella, "SHA256=" + ma.PIX)
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp)/"IntroMA.mp4"
            for fps in (24, 30, 60):
                with self.subTest(fps=fps):
                    self.assertEqual(ma.generar(ruta, fps)["cuadros"], 7*fps)

    def test_rechaza_fondo_estatico_aunque_el_logo_se_anime(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp)/"IntroMA.mp4"
            ma.generar(ruta, 24)
            patron = ma.muestras(ma.MASTER, 24, True)
            congelado = patron.copy()
            # El logo del centro y las entradas y salidas conservan su animación.
            congelado[24:132, :100, :] = patron[24, :100, :]
            congelado[24:132, 180:, :] = patron[24, 180:, :]
            with patch.object(ma, "muestras", side_effect=[patron, congelado]):
                with self.assertRaisesRegex(ValueError, "no coincide"):
                    ma.verificar(ruta, 24, clip=True)


if __name__ == "__main__":
    unittest.main()
