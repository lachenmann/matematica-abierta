"""Check the built home page, navigation and shared reading itineraries."""
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree


class Page(HTMLParser):
    def __init__(self, site, filename):
        super().__init__()
        self.filename = filename
        self.region = None
        self.links = {"nav": [], "main": [], "footer": []}
        self.brand_links = []
        self.logos = {}
        self.headings = []
        self.feed((site / filename).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "nav" and "navbar" in attrs.get("class", "").split():
            self.region = "nav"
        if tag in ("main", "footer"):
            self.region = tag
        if not self.region:
            return
        if tag in ("h1", "h2", "h3") and self.region == "main":
            self.headings.append(tag)
        classes = attrs.get("class", "").split()
        if self.region == "nav" and tag == "img" and "navbar-logo" in classes:
            self.logos[Path(attrs["src"]).name] = attrs.get("alt")
        if tag != "a" or "href" not in attrs:
            return
        href = attrs["href"]
        if href.startswith("#") or urlsplit(href).scheme:
            return
        path = urlsplit(urljoin("/" + self.filename, href)).path.lstrip("/")
        if not path or path.endswith("/"):
            path += "index.html"
        if self.region == "nav" and "nav-link" not in classes:
            if "navbar-brand" in classes:
                self.brand_links.append(path)
            return
        self.links[self.region].append(path)

    def handle_endtag(self, tag):
        if tag == self.region:
            self.region = None


def check(site):
    home = Page(site, "index.html")
    nav = ["index.html", "libros/index.html", "cursos/index.html",
           "problemas/index.html", "teoria/index.html", "explorar/index.html"]
    footer = {"arithmonomicon/index.html", "blog/index.html", "proyecto/index.html",
              "acerca-de.html", "proyecto/como-citar.html",
              "proyecto/procedencia-y-derechos.html", "licencia.html"}
    logos = {f"ma-navbar-{mode}.svg": "Matemática Abierta" for mode in ("light", "dark")}
    for name in logos:
        logo = ElementTree.parse(site / "assets" / "brand" / name)
        assert [t.text for t in logo.findall(".//{*}text")] == ["Matemátic", "bierta"], name
        assert len(logo.findall(".//{*}circle")) == 1, name
    for filename in nav + ["cursos/rutas/index.html", "arithmonomicon/1296.html"]:
        page = Page(site, filename)
        assert page.brand_links == ["index.html"], (filename, page.brand_links)
        assert page.logos == logos, (filename, page.logos)
        assert page.links["nav"] == nav, (filename, page.links["nav"])
        assert footer <= set(page.links["footer"]), (filename, page.links["footer"])

    route_links = Page(site, "cursos/rutas/index.html").links["main"]
    assert route_links[:2] == ["libros/index.html", "proyecto/politica-editorial.html"]
    routes = route_links[2:]
    assert len(set(routes)) == len(routes) == 9, routes
    assert home.headings == ["h1", "h2", "h2", "h3", "h3", "h3"], home.headings
    assert home.links["main"] == ["libros/index.html", "arithmonomicon/1296.html", *routes]
    for path in set(nav) | footer | set(home.links["main"]) | {"assets/inicio.css"}:
        assert (site / path).is_file(), path
    print("Inicio: 6 secciones, 7 enlaces de pie y 9 pasos de estudio verificados.")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
