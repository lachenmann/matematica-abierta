"""Pruebas desde 01-valor-absoluto. Solo necesitan la biblioteca estándar."""

import hashlib
import re
import shutil
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE.parents[1] / "produccion"))
import configuracion as cfg
from restaurar import comprobar_pcm, restaurar
from subtitulos import generar, leer_cortes

SELLO = BASE / "aprobado"
PUB = BASE / "publicacion"


class Episodio(unittest.TestCase):
    def test_voces_por_formato(self):
        reglas = cfg.leer(cfg.POLITICA)
        self.assertEqual(reglas["clase"]["voz"], "autor")
        self.assertEqual(reglas["ejercicio"]["voz"], "sintetica")
        episodio = cfg.episodio()
        for error in [{"tipo": "clase"}, {"voz": "autor"}]:
            with self.assertRaises(ValueError):
                cfg.validar_episodio(episodio | error, reglas)

    def test_voz_independiente_del_proveedor(self):
        registro = cfg.leer(SELLO / "tomas.json")
        self.assertEqual(len(registro), 77)
        self.assertEqual(set(registro), set(cfg.leer(BASE / "guion.json")))
        for clave, info in registro.items():
            huella = hashlib.sha256((SELLO / "tomas" / (clave + ".flac")).read_bytes()).hexdigest()
            self.assertEqual(huella, info["flac_sha256"], clave)
        with self.assertRaises(ValueError):
            comprobar_pcm(b"voz incorrecta", registro["06b"])
        with TemporaryDirectory() as tmp:
            fuente = Path(tmp) / "06b.flac"
            fuente.write_bytes(b"archivo incorrecto")
            with self.assertRaises(ValueError):
                restaurar(fuente, Path(tmp) / "06b.wav", registro["06b"], 24000)
            self.assertFalse((Path(tmp) / "06b.wav").exists())

    def test_marcas(self):
        registro = cfg.leer(SELLO / "tomas.json")
        tiempos = cfg.leer(SELLO / "tiempos.json")
        self.assertEqual(tiempos["01i"]["inicio"], 7.5)
        self.assertEqual(tiempos["06b"]["duracion"], 6.48)
        self.assertEqual(len(cfg.episodio()["escenas"]), 14)
        vistas = []
        fin = 7
        for escena, dato in cfg.episodio()["escenas"].items():
            self.assertIn(
                f"class {escena}(Pizarra)", (BASE / (dato["modulo"] + ".py")).read_text("utf-8")
            )
            marcas = cfg.leer(SELLO / "marcas" / (escena + ".json"))
            for k, m in marcas.items():
                self.assertTrue(k.startswith(escena[1:]))
                self.assertEqual(registro[k]["muestras"], round(m["duracion"] * 24000))
                self.assertEqual(registro[k]["muestras"], round(tiempos[k]["duracion"] * 24000))
                self.assertGreaterEqual(tiempos[k]["inicio"], fin)
                fin = tiempos[k]["inicio"] + tiempos[k]["duracion"]
                vistas.append(k)
        self.assertEqual(vistas, list(cfg.leer(BASE / "guion.json")))

    def test_subtitulos(self):
        with TemporaryDirectory() as tmp:
            destino = Path(tmp)
            shutil.copyfile(SELLO / "tiempos.json", destino / "tiempos.json")
            generar(destino)
            archivo = cfg.episodio()["archivo"] + ".srt"
            srt = (destino / archivo).read_text("utf-8")
            self.assertEqual(srt, (PUB / archivo).read_text("utf-8"))
            self.assertEqual(srt.count(" --> "), 184)

    def test_cortes_invalidos(self):
        for texto in ["01i 1 Hola\n01i 1 Adiós", "01i 1 Hola @1.5 Adiós"]:
            with self.assertRaises(ValueError):
                leer_cortes(texto)

    def test_recursos_y_publicacion(self):
        for archivo, huella in cfg.leer(SELLO / "recursos.json").items():
            datos = (BASE / archivo).read_bytes()
            if not archivo.endswith((".png", ".wav")):
                datos = datos.replace(b"\r\n", b"\n")
            self.assertEqual(hashlib.sha256(datos).hexdigest(), huella, archivo)
        texto = next(PUB.glob("Descripcion*.txt")).read_text("utf-8")
        self.assertNotRegex(texto, r"[<>]")
        self.assertLessEqual(len(texto), 5000)
        self.assertEqual(len(re.findall(r"^\d\d:\d\d ", texto, re.M)), 13)
        self.assertIn("00:00 ", texto)
        self.assertIn("524847/", texto)
        self.assertIn("creativecommons.org/licenses/by/4.0/", texto)


if __name__ == "__main__":
    unittest.main()
