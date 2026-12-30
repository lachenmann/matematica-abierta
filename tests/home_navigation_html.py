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
        self.ids = set()
        self.fragments = set()
        self.feed((site / filename).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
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
        if self.region == "main" and href.startswith("#") and len(href) > 1:
            self.fragments.add(href[1:])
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
        assert [t.text for t in logo.findall(".//{*}text")] == ["Matemátic", "biertA"], name
        assert len(logo.findall(".//{*}circle")) == 1, name
    sections = {
        "cursos/index.html": {"programa-inaugural", "otras-formas-de-estudiar", "de-estudio-a-clase-publica"},
        "cursos/calculo-i/index.html": {"clase-01", "clase-02", "fichas"},
        "problemas/index.html": {"explorar-el-banco", "publicados", "regla-editorial"},
        "teoria/index.html": {"subsecciones", "como-recorrer"},
        "conceptos/index.html": {"fundamentos", "funciones", "limites", "analisis-real", "ruta", "mapa-de-relaciones"},
        "explorar/index.html": {"recorrer-el-corpus", "referencias-transversales"},
        "proyecto/index.html": {"marco-editorial", "sobre-y-desarrollo"},
    }
    for filename in sorted(set(nav) | sections.keys() | {"cursos/rutas/index.html", "arithmonomicon/1296.html"}):
        page = Page(site, filename)
        if filename in sections:
            assert page.headings.count("h1") == 1, filename
            missing = (sections[filename] | page.fragments) - page.ids
            assert not missing, (filename, missing)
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
    assets = {"assets/inicio.css", "assets/secciones.css", "assets/filtrar.js"}
    for path in set(nav) | footer | set(home.links["main"]) | assets:
        assert (site / path).is_file(), path
    print("Inicio: 6 secciones, 7 enlaces de pie y 9 pasos de estudio verificados.")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
