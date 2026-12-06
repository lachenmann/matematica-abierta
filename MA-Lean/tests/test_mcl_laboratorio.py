import re
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parents[2]
LESSON = ROOT / "cursos/laboratorio-lean/hipotesis-y-metas.md"
MODULE = ROOT / "lean/MatematicaAbierta/MCL/Laboratorio/HipotesisYMetas.lean"


class LaboratorioLeanTest(unittest.TestCase):
    def setUp(self):
        self.lesson = LESSON.read_text(encoding="utf-8")
        self.snippets = re.findall(r"^```lean\n(.*?)\n```$", self.lesson, re.M | re.S)

    def test_published_proofs_match_lean_source(self):
        source = MODULE.read_text(encoding="utf-8")
        examples = re.findall(r"^example .*?(?=\n\n)", source, re.M | re.S)
        self.assertEqual(3, len(examples))
        self.assertEqual(examples, self.snippets[1::2])

    def test_editor_links_load_the_visible_starting_code(self):
        links = re.findall(r"^\[(lean-[^\]]+)\]: (\S+)$", self.lesson, re.M)
        self.assertEqual(3, len(links))
        for (label, link), snippet in zip(links, self.snippets[::2], strict=True):
            with self.subTest(label=label):
                url = urlsplit(link)
                self.assertEqual(("https", "live.lean-lang.org", "/"),
                                 (url.scheme, url.netloc, url.path))
                self.assertEqual({"code": [snippet + "\n"]}, parse_qs(url.fragment))
                self.assertTrue(snippet.endswith("\n  skip"))
