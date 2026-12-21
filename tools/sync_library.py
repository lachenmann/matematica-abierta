"""Sync the published book links in the area indexes with the mobile catalog.

Run after editing book metadata or the curated cards in libros/index.qmd.
The Quarto sources stay readable and do not require client-side data fetching.
"""
from __future__ import annotations

import argparse
from html import escape
from pathlib import Path
import re

from generate_app_catalog import build_catalog, parse_front_matter

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- Biblioteca: inicio -->'
END = '<!-- Biblioteca: fin -->'


def updated_sources(root: Path):
    books = {i["id"]: i for i in build_catalog(root)["items"] if i["type"] == "book"}
    area_dir = root / "explorar/areas"
    names = {}
    for page in sorted(area_dir.glob("*.qmd")):
        if page.stem != "index":
            names[page.stem] = parse_front_matter(page.read_text(encoding="utf-8"))["title"]

    landing = root / "libros/index.qmd"
    original = landing.read_text(encoding="utf-8")
    ordered = []

    def card(match):
        book = books[match[1]]
        if book in ordered:
            raise ValueError(f"Duplicate book: {book['id']}")
        ordered.append(book)
        labels = "|".join(names[a] for a in book["areas"])
        text = re.sub(r'data-areas="[^"]*"', f'data-areas="{escape(labels)}"', match[0])
        href = escape(book["path"].removeprefix("/libros/"))
        return re.sub(r'<h3><a href="[^"]*"', f'<h3><a href="{href}"', text, count=1)

    landing_text = re.sub(r'<article data-id="([^"]+)".*?</article>', card, original, flags=re.S)
    missing = set(books) - {i["id"] for i in ordered}
    if missing:
        raise ValueError(f"Missing curated cards in libros/index.qmd: {sorted(missing)}")
    yield landing, landing_text

    for slug in names:
        path = area_dir / (slug + ".qmd")
        current = path.read_text(encoding="utf-8")
        sources = [book for book in ordered if slug in book["areas"]]
        if not sources and START not in current:
            continue
        links = [f'- [{b["title"]}](../..{b["path"]})' for b in sources]
        block = "\n".join([START, "", "## Biblioteca", "", *links, "", END]) if links else ""
        if START in current:
            before, after = current.split(START)
            _, after = after.split(END)
            yield path, before + block + after
        else:
            # Keep the introductory paragraph above the list and retain curated reading notes.
            header, intro, *rest = current.strip().split("\n\n")
            yield path, "\n\n".join([header, intro, block, *rest]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changed = []
    for path, text in updated_sources(ROOT):
        if text != path.read_text(encoding="utf-8"):
            changed.append(path.relative_to(ROOT).as_posix())
            if not args.check:
                path.write_text(text, encoding="utf-8")
    if args.check and changed:
        raise SystemExit(f"Run python tools/sync_library.py to update: {changed}")
    print(f"Biblioteca: {len(changed)} cambios")


if __name__ == "__main__":
    main()
