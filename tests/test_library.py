"""Contracts shared by the static Quarto library and the mobile catalog."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def source(name):
    return (ROOT / name).read_text(encoding="utf-8")


class LibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = json.loads(source("app/catalog-v1.json"))["items"]

    def test_one_link_per_published_book_in_the_six_collections(self):
        html = source("libros/index.qmd")
        groups = dict(re.findall(r'data-group="([^"]+)"[^>]*>([^<]+)</a>', html))
        self.assertEqual(set(groups), {
            "para-matematicos", "preuniversitaria", "tratados",
            "manuales", "ediciones", "monografias",
        })
        books = {i["id"]: i["path"] for i in self.items if i["type"] == "book"}
        cards = re.findall(r'<article (.*?)</article>', html, re.S)
        self.assertEqual(len(cards), len(books))
        seen = set()
        for card in cards:
            fields = dict(re.findall(r'data-([\w-]+)="([^"]*)"', card))
            group = fields["collection"]
            seen.add(group)
            self.assertIn(f'id="{group}"', html)
            self.assertIn(f'class="lib-meta">{groups[group]}<', card)
            path = books.pop(fields["id"]).removeprefix("/libros/")
            self.assertIn(f'<h3><a href="{path}">', card)
        self.assertEqual(seen, set(groups))
        self.assertFalse(books)

    def test_every_topic_opens_a_reading(self):
        index = ROOT / "explorar/temas/index.qmd"
        rows = [line for line in index.read_text(encoding="utf-8").splitlines()
                if line.startswith("- ")]
        self.assertGreaterEqual(len(rows), 127)
        for row in rows:
            match = re.fullmatch(r"- \[.+?\]\((.+?\.html)(?:#.+)?\)", row)
            self.assertIsNotNone(match, row)
            path = index.parent / match[1]
            self.assertTrue(any(path.with_suffix(ext).exists() for ext in (".qmd", ".md")), row)

    def test_problem_difficulties_match_catalog(self):
        page = source("problemas/por-dificultad/index.qmd")
        indexed = {}
        for group in page.split("## Dificultad ")[1:]:
            links = re.findall(r"\]\(\.\./([^/]+)\.q?md\)", group)
            self.assertIn(f"· {len(links)} problema", group.splitlines()[0])
            for link in links:
                indexed[f"/problemas/{link}.html"] = int(group[0])
        expected = {i["path"]: i["difficulty"] for i in self.items if i["type"] == "problem"}
        self.assertEqual(indexed, expected)
