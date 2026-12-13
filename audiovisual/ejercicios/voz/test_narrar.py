"""Pruebas de la interfaz sin modelos ni dependencias externas."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import wave

PROGRAMA = Path(__file__).with_name("narrar.py").resolve()


class PruebasVoz(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.raiz = Path(tmp.name)
        self.guion = self.raiz / "guion.json"
        self.guion.write_text('{"01i":"Inicio","06b":"Cuadrado"}', encoding="utf-8")
        self.origen = self.raiz / "externos"
        self.origen.mkdir()
        self.lote = self.raiz / "lote"
        self.wav = self.origen / "06b.wav"
        self.grabar()

    def grabar(self, hz=24000, canales=1, muestra=b"\x08\x00"):
        with wave.open(str(self.wav), "wb") as w:
            w.setparams((canales, 2, hz, 0, "NONE", ""))
            w.writeframes(muestra * canales * 2400)

    def cli(self, *opciones, error=False, destino=None):
        cmd = [sys.executable, "-B", "-S", PROGRAMA, "--guion", self.guion,
               "--destino", destino or self.lote, *opciones]
        r = subprocess.run(cmd, capture_output=True)
        self.assertEqual(r.returncode, 2 if error else 0, r.stderr)

    def test_parcial_y_revision(self):
        self.cli("--origen", self.origen, "06b")
        self.assertEqual(self.wav.read_bytes(), (self.lote / "06b.wav").read_bytes())
        registro = json.loads((self.lote / "candidatos.json").read_text(encoding="utf-8"))
        self.assertEqual(list(registro["tomas"]), ["06b"])
        self.assertEqual(registro["tomas"]["06b"]["segundos"], 0.1)
        self.cli("--revisar")
        self.cli("--revisar", "01i", error=True)
        self.guion.write_text('{"06b":"Cambio"}', encoding="utf-8")
        self.cli("--revisar", error=True)

    def test_lote_protegido(self):
        self.cli("--origen", self.origen, "06b")
        inicial = self.wav.read_bytes()
        self.grabar(muestra=b"\x01\x00")
        self.cli("--origen", self.origen, "06b", error=True)
        self.assertEqual((self.lote / "06b.wav").read_bytes(), inicial)
        self.assertNotEqual(self.wav.read_bytes(), inicial)
        (self.lote / "06b.wav").write_bytes(self.wav.read_bytes())
        self.cli("--revisar", error=True)

    def test_claves_invalidas_y_lote_incompleto(self):
        for claves in (["../06b"], ["06b", "06b"], ["zz"], ["06b", "01i"]):
            self.cli("--origen", self.origen, *claves, error=True)
            self.assertFalse(self.lote.exists())
        self.guion.write_text('{"06b":"A","06b":"B"}', encoding="utf-8")
        self.cli("--origen", self.origen, "06b", error=True)

    def test_audio_invalido(self):
        for opciones in ({"hz": 44100}, {"canales": 2}, {"muestra": b"\0\0"}):
            self.grabar(**opciones)
            self.cli("--origen", self.origen, "06b", error=True)
            self.assertFalse(self.lote.exists())
        self.grabar()
        self.wav.write_bytes(self.wav.read_bytes()[:-2])
        self.cli("--origen", self.origen, "06b", error=True)

    def test_protege_audio_de_trabajo(self):
        for ruta in ("audio", "audio/prueba"):
            self.cli("--origen", self.origen, "06b", error=True, destino=self.raiz / ruta)
        self.assertFalse((self.raiz / "audio").exists())


if __name__ == "__main__":
    unittest.main()
