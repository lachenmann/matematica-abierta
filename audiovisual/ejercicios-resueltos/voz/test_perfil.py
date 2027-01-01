"""Pruebas sin red, modelos ni dependencias de síntesis."""
import json
import shutil
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

import proveedor_qwen as voz


class PruebasPerfil(unittest.TestCase):
    def test_identidad_y_version(self):
        p = voz.cargar_perfil()
        self.assertEqual((p["id"], p["voice_id"]), ("MA-VOICE-EJERCICIOS-17", "17"))
        self.assertEqual(p["version"], "2.0.0")
        self.assertEqual(p["git_tag"], "ma-voice-ejercicios-v" + p["version"])
        self.assertEqual(p["reference_sha256"], "9e8ce235d575288bd720c4b54a47aff943787331c8f100f871509d2f592ad28c")
        self.assertEqual(p["prompt_cache_sha256"], "7fabf500b26a8ece97fe8638567b7de1955442095e543687267a458a01ace339")
        self.assertTrue(p["icl_mode"])
        self.assertFalse(p["x_vector_only_mode"])
        self.assertEqual((p["batch_size"], p["seed"], p["sampling"]["temperature"]), (1, 20261023, .9))
        voz.comprobar(voz.CARPETA / p["approved_narration"], p["approved_narration_sha256"])
        with wave.open(str(voz.CARPETA / p["reference_audio"]), "rb") as audio:
            self.assertEqual(audio.getnframes() / audio.getframerate(), p["reference_seconds"])

    def test_rechaza_version_distinta(self):
        with patch.dict(voz.CONFIG, version="1.0.0"), self.assertRaises(ValueError):
            voz.cargar_perfil()

    def test_rechaza_sustituciones(self):
        p = voz.cargar_perfil()
        for archivo in ("perfil.json", p["reference_audio"], p["prompt_cache"]):
            with self.subTest(archivo=archivo), tempfile.TemporaryDirectory() as temp:
                carpeta = Path(temp)
                for nombre in ("perfil.json", p["reference_audio"], p["prompt_cache"]):
                    shutil.copyfile(voz.CARPETA / nombre, carpeta / nombre)
                with (carpeta / archivo).open("ab") as f:
                    f.write(b" ")
                with self.assertRaisesRegex(ValueError, archivo):
                    voz.cargar_perfil(carpeta)

    def test_rechaza_modelo_distinto(self):
        p = voz.cargar_perfil()
        with tempfile.TemporaryDirectory() as temp:
            carpeta = Path(temp)
            (carpeta / "config.json").write_text(json.dumps({"tts_model_type": "custom_voice"}))
            with self.assertRaisesRegex(ValueError, "config.json"):
                voz.comprobar_modelo(carpeta, p)


if __name__ == "__main__":
    unittest.main()
