"""Pruebas de la dirección C sin sintetizador ni grabaciones de clase."""

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import parselmouth as pm
import soundfile as sf
from narrar import verificar
from prosodia_c import HZ, comprobar, inflexiones, leer, plantilla, producir, reloj

FICHA = Path(__file__).resolve().parents[1] / "calculo-i/02/voz.json"


class ProsodiaC(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.raiz = Path(tmp.name)
        self.base = self.raiz / "base"
        self.base.mkdir()
        self.destino = self.raiz / "c"
        self.ficha = self.raiz / "voz.json"
        self.ficha.write_bytes(FICHA.read_bytes())
        self.guion = self.raiz / "guion.json"
        self.guion.write_text('{"a":"Uno","b":"Dos"}', encoding="utf-8")
        t = np.arange(HZ) / HZ
        x = 0.12 * np.sin(2 * np.pi * 112 * t) * np.exp(-0.5 * ((t - 0.5) / 0.15) ** 2)
        tomas = {}
        for k, texto in leer(self.guion).items():
            archivo = self.base / f"{k}.wav"
            sf.write(archivo, x, HZ, subtype="PCM_16")
            tomas[k] = verificar(archivo, texto)
        lote = {"origen": "prueba", "perfil": "MA-VOICE-v1.0", "tomas": tomas}
        (self.base / "candidatos.json").write_text(json.dumps(lote), encoding="utf-8")
        self.marcas = plantilla(lote)
        self.marcas["b"].update(
            acentos=[["Dos", 0.5, "principal"]], ritmo=[[0.1, 0.3, -35], [0.4, 0.6, 35]]
        )

    def procesar(self):
        producir(self.raiz, self.base, self.marcas, self.destino)

    def test_conserva_duracion_nivel_y_tomas_sin_marcas(self):
        self.procesar()
        datos = leer(self.destino / "candidatos.json")
        self.assertEqual(datos["ficha"]["numero"], 2)
        self.assertEqual(datos["prosodia"], "C")
        self.assertEqual(datos["tomas"]["b"]["muestras"], HZ)
        self.assertNotEqual(datos["tomas"]["b"]["sha256"], self.marcas["b"]["sha256_base"])
        self.assertEqual((self.base / "a.wav").read_bytes(), (self.destino / "a.wav").read_bytes())
        m = datos["medidas"]["b"]
        self.assertLessEqual(abs(m["salida_lufs"] - m["base_lufs"]), 0.21)
        self.assertLessEqual(m["dbtp"], -1.0)
        with self.assertRaises(ValueError):
            self.procesar()
        with self.assertRaises(ValueError):
            comprobar(self.raiz, self.destino)

    def test_dos_ediciones_de_la_misma_lectura(self):
        self.procesar()
        segunda = self.raiz / "segunda"
        producir(self.raiz, self.base, self.marcas, segunda)
        self.assertEqual((segunda / "b.wav").read_bytes(), (self.destino / "b.wav").read_bytes())

    def test_inflexion_sin_acentos(self):
        self.marcas["a"]["inflexiones"] = [
            {"funcion": "cierre", "puntos": [[0.1, 0, 0], [0.36, 3, 1],
                                             [0.64, -2, 0], [0.88, 0, 0]]}
        ]
        self.procesar()
        x, sr = sf.read(self.destino / "a.wav")
        self.assertEqual(len(x), HZ)
        altura = pm.Sound(x, sr).to_pitch(pitch_floor=62, pitch_ceiling=255)
        self.assertGreater(altura.get_value_at_time(0.36), 127)
        self.assertLess(altura.get_value_at_time(0.64), 106)

    def test_inflexiones_invalidas(self):
        t = np.arange(100) / 100
        for punto in ([0.5, np.nan, 0], [0.5, 7, 1], [0.5, 2, 3], [0.1, 0, 0], [0.95, 1, 0]):
            tramo = {"funcion": "pregunta", "puntos": [[0.1, 0, 0], punto, [0.9, 0, 0]]}
            with self.assertRaises(ValueError):
                inflexiones([tramo], 1, t, t)

    def test_sin_reaplicar_marcas_ajenas(self):
        self.marcas["b"]["sha256_base"] = "0" * 64
        with self.assertRaises(ValueError):
            self.procesar()
        self.assertFalse(self.destino.exists())

    def test_rechaza_guion_modificado(self):
        self.guion.write_text('{"a":"Uno","b":"Tres"}', encoding="utf-8")
        with self.assertRaises(ValueError):
            self.procesar()

    def test_compensacion_y_orden(self):
        for cambios in (
            [[0.1, 0.4, 10]],
            [[0.2, 0.6, 10], [0.5, 0.8, -10]],
            [[0.1, 0.13, 30], [0.5, 0.7, -30]],
        ):
            with self.assertRaises(ValueError):
                reloj(cambios, 1.0)

    def test_excluye_primera_entrega(self):
        ficha = leer(self.ficha)
        ficha["numero"] = 1
        self.ficha.write_text(json.dumps(ficha), encoding="utf-8")
        with self.assertRaises(ValueError):
            self.procesar()
        self.assertFalse(self.destino.exists())

    def test_limites_de_episodio(self):
        for carpeta in ("audio", "aprobado", "01-valor-absoluto", "base"):
            with self.assertRaises(ValueError):
                producir(self.raiz, self.base, self.marcas, self.raiz / carpeta / "prueba")
        self.ficha.write_text('{"tipo":"clase","voz":"autor","prosodia":"C"}', encoding="utf-8")
        with self.assertRaises(ValueError):
            self.procesar()


if __name__ == "__main__":
    unittest.main()
