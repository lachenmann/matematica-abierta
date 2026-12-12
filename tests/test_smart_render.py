import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location("smart_render", Path(__file__).resolve().parents[1] / "tools/smart_render.py")
smart = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(smart)


class PlannerTests(unittest.TestCase):
    def test_offline_integrity_includes_shared_assets(self):
        import hashlib
        package = self.root / '_site/app/offline/MA-BOK-0005'
        entries = []
        for name, content in [('content/chapter.html', b'<html>chapter</html>'),
                              ('assets/shared.css', b'body{color:red}')]:
            path = package / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            entries.append({'localPath': name, 'sha256': hashlib.sha256(content).hexdigest(), 'size': len(content)})
        manifest = {'schemaVersion': 1, 'bookId': 'MA-BOK-0005', 'contents': entries[:1],
                    'assets': entries[1:], 'totalSize': sum(e['size'] for e in entries)}
        (package / 'manifest-v1.json').write_text(json.dumps(manifest))
        self.assertEqual(smart.verify_package(self.root, 'MA-BOK-0005'), manifest)
        (package / 'assets/shared.css').write_bytes(b'corrupt')
        with self.assertRaisesRegex(ValueError, 'integrity'):
            smart.verify_package(self.root, 'MA-BOK-0005')

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.call("init", "-q")
        self.call("config", "user.email", "probe@example.invalid")
        self.call("config", "user.name", "Probe")
        self.write("index.qmd", '---\ntitle: Inicio\n---\n\n# Inicio\n\nTexto inicial.\n')
        self.write("page.qmd", '---\ntitle: Página\n---\n\n# Página\n\n{{< include _fragment.md >}}\n')
        self.write("_fragment.md", '## Sección {#sec-prueba}\n\nUna explicación.\n\n$$x^2=2$$\n')
        self.write("list.qmd", '---\ntitle: Lista\nlisting: default\n---\n\nLista.\n')
        self.commit()
        self.base = {"commit": self.call("rev-parse", "HEAD"), "site": {"index.html": "a", "page.html": "b", "list.html": "c"}}

    def call(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def commit(self):
        self.call("add", ".")
        self.call("commit", "-qm", "fixture")

    def edit(self, name, old, new):
        path = self.root / name
        path.write_text(path.read_text().replace(old, new))
        self.commit()

    def test_realistic_archive_does_not_exhaust_budget(self):
        for n in range(31):
            self.write(f"archive/{n}.md", "---\ntitle: Archivo\nlisting: false\n---\n\nTexto")
            self.base["site"][f"archive/{n}.html"] = "hash"
        self.commit()
        self.base["commit"] = self.call("rev-parse", "HEAD")
        self.edit("index.qmd", "Texto inicial", "Nueva frase")
        self.assertEqual(smart.plan(self.root, self.base)["targets"], ["index.qmd", "list.qmd"])

    def test_add_article_chapter_image_and_links(self):
        self.write("blog/articulo.qmd", "---\ntitle: Artículo\ndraft: false\n---\n\n![Figura](a.svg)")
        self.write("blog/a.svg", "<svg/>")
        self.write("libros/capitulo.md", "---\ntitle: Capítulo\n---\n\nTexto")
        self.edit("index.qmd", "Texto inicial", "[Artículo](blog/articulo.qmd)")
        plan = smart.plan(self.root, self.base)
        self.assertEqual(plan["targets"], ["blog/articulo.qmd", "index.qmd", "libros/capitulo.md", "list.qmd"])
        self.assertEqual(plan["images"], ["blog/a.svg"])

    def test_hidden_and_excluded_sources_are_not_direct_targets(self):
        for name in ["editorial/n.qmd", "_draft.qmd", "lean/test.md", "audiovisual/index.qmd",
                     "a/.private/n.md", "a/_include.md"]:
            with self.subTest(name=name):
                self.assertFalse(smart.public_addition(self.root, name, "---\ntitle: Test\n---\n\nText"))
        for key in ["draft: true", "output-file: index.html", "aliases: [old.html]", "execute: true"]:
            with self.subTest(key=key):
                text = "---\ntitle: Test\n" + key + "\n---\n\nText"
                self.assertFalse(smart.public_addition(self.root, "a.qmd", text))

    def test_article_index_with_editorial_identifier(self):
        self.edit("index.qmd", "Texto inicial", "[Artículo](page.qmd) — (`MA-ART-0032`)")
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "incremental")

    def test_new_chapter_invalidates_offline_manifest(self):
        self.write("_site/app/catalog-v1.json", json.dumps({"items": [
            {"parentId": "book", "type": "book-chapter", "path": p}
            for p in ["/a.html", "/b.html"]]}))
        manifest = {"contents": [{"canonicalPath": "/a.html"}]}
        with patch.object(smart, "verify_package", return_value=manifest), patch.object(smart.subprocess, "run") as run:
            result = smart.offline(self.root, ["book"], {"mode": "incremental", "targets": ["b.qmd"]})
        self.assertEqual(result["book"], "regenerated")
        run.assert_called_once()

    def test_collision_forces_full(self):
        self.write("page.md", "---\ntitle: Colisión\n---\n\nTexto.")
        self.commit()
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "full")

    def test_direct_link_is_the_only_configuration_exception(self):
        config = "website:\n  navbar:\n    left:\n      - href: index.qmd\n        text: Inicio\n"
        extra = "      - href: nueva/index.qmd\n        text: Nueva\n"
        self.assertEqual(smart.navbar_addition(config, config + extra), "nueva/index.qmd")
        self.assertIsNone(smart.navbar_addition(config, config + extra + "format: html\n"))
        sidebar = config.replace("navbar", "sidebar")
        self.assertIsNone(smart.navbar_addition(sidebar, sidebar + extra))
        self.assertIsNone(smart.navbar_addition(config, config.replace("Inicio", "Inicio nuevo")))

    def theme_fixture(self, fresh):
        import hashlib
        previous = ("base.d-print-none{display:none !important}}"
                    ".a{x:1}@media print{.b{y:2}}"
                    ".html-fill-container{display:flex;flex-direction:column}"
                    ":root{--quarto-scss-export-x: 1;--quarto-scss-export-y: 2}")
        original = "site_libs/bootstrap/bootstrap-" + "a"*32 + ".min.css"
        self.write("_site/" + original, previous)
        site = self.root / "_site"
        base = {"site": smart.inventory(site)}
        css = fresh(previous)
        digest = hashlib.md5(css.encode(), usedforsecurity=False).hexdigest()
        generated = f"site_libs/bootstrap/bootstrap-{digest}.min.css"
        self.write("_site/" + generated, css)
        self.write("_site/blog/n.html", f'<link href="../{generated}" rel="stylesheet" id="quarto-bootstrap">')
        return site, base, original, generated

    def test_retain_exact_published_cascade_after_bslib_reordering(self):
        site, base, original, generated = self.theme_fixture(
            lambda s: s.replace(".a{x:1}@media print{.b{y:2}}", "@media print{.b{y:2}}.a{x:1}")
                       .replace("x: 1;--quarto-scss-export-y: 2", "y: 2;--quarto-scss-export-x: 1"))
        smart.retain_published_themes(site, base, ["blog/n.qmd"])
        self.assertFalse((site / generated).exists())
        self.assertEqual(smart.sha(site / original), base["site"][original])
        self.assertIn("../" + original, (site / "blog/n.html").read_text())

    def test_real_theme_changes_require_clean_build(self):
        for old, new in [("x:1", "x:2"), ("@media print", "@media screen"), ("base", "other"), ("x: 1", "x: 3")]:
            with self.subTest(old=old):
                site, base, original, generated = self.theme_fixture(lambda s: s.replace(old, new))
                with self.assertRaisesRegex(ValueError, "theme content"):
                    smart.retain_published_themes(site, base, ["blog/n.qmd"])
                (site / generated).unlink()

    def test_reject_unspecified_theme_reference(self):
        site, base, original, generated = self.theme_fixture(
            lambda s: s.replace(".a{x:1}@media print{.b{y:2}}", "@media print{.b{y:2}}.a{x:1}"))
        self.write("_site/blog/n.html", f'<p>{generated}</p>')
        with self.assertRaisesRegex(ValueError, "unexpected theme reference"):
            smart.retain_published_themes(site, base, ["blog/n.qmd"])

    def test_new_images_must_match_their_source(self):
        self.write("a.svg", "<svg/>")
        self.write("_site/a.svg", "corrupt")
        with self.assertRaisesRegex(ValueError, "image content"):
            smart.check_preservation(self.root, {"site": {}}, [], images=["a.svg"])

    def test_incomplete_search_or_sitemap_is_rejected(self):
        previous = ({"index.html": [{"href": "index.html"}]}, ["https://example.org/index.html"])
        decision = {"added": ["a.md"], "targets": ["a.md"]}
        self.write("sitemap.xml", "<urlset><url><loc>https://example.org/index.html</loc></url></urlset>")
        self.write("search.json", '[{"href":"a.html"}]')
        with self.assertRaisesRegex(ValueError, "search"):
            smart.check_indexes(self.root, previous, decision)
        self.write("search.json", '[{"href":"index.html"},{"href":"a.html"}]')
        with self.assertRaisesRegex(ValueError, "sitemap"):
            smart.check_indexes(self.root, previous, decision)

    def test_navigation_exception_preserves_code_and_ids(self):
        for old, new in [('id="a"', 'id="b"'), ('<script>x</script>', '<script>y</script>'),
                         ('`{python} 1`', '`{python} 2`')]:
            doc = '---\ntitle: Inicio\n---\n\n<div id="a"><script>x</script>`{python} 1`</div>'
            self.assertFalse(smart.local_navigation_edit("index.qmd", doc, doc.replace(old, new)))

    def test_body_edit_and_listings(self):
        self.edit("index.qmd", "Texto inicial", "Texto corregido")
        result = smart.plan(self.root, self.base)
        self.assertEqual(result["mode"], "incremental")
        self.assertEqual(result["targets"], ["index.qmd", "list.qmd"])

    def test_nested_shared_include(self):
        self.edit("_fragment.md", "Una explicación", "Una explicación ampliada")
        result = smart.plan(self.root, self.base)
        self.assertEqual(result["targets"], ["list.qmd", "page.qmd"])

    def test_recursive_include_consumers(self):
        self.write("_deep.md", "Texto profundo")
        self.write("_fragment.md", "{{< include _deep.md >}}\n")
        self.commit()
        self.base["commit"] = self.call("rev-parse", "HEAD")
        self.edit("_deep.md", "Texto profundo", "Texto corregido")
        self.assertEqual(smart.plan(self.root, self.base)["targets"], ["list.qmd", "page.qmd"])

    def test_cumulative_changes_since_cached_commit(self):
        self.edit("_fragment.md", "Una explicación", "Otra explicación")
        self.edit("index.qmd", "Texto inicial", "Texto corregido")
        self.assertEqual(smart.plan(self.root, self.base)["targets"], ["index.qmd", "list.qmd", "page.qmd"])

    def test_formula_correction(self):
        self.edit("_fragment.md", "x^2=2", "x^2=3")
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "incremental")

    def test_metadata_changes_force_full(self):
        self.edit("index.qmd", "title: Inicio", "title: Nuevo")
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "full")

    def test_heading_changes_force_full(self):
        self.edit("_fragment.md", "## Sección", "## Nueva sección")
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "full")

    def test_resource_changes_force_full(self):
        self.write("theme.scss", "body {}")
        self.commit()
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "full")

    def test_deletion_forces_full(self):
        (self.root / "index.qmd").unlink()
        self.commit()
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "full")

    def test_unmapped_fragment_forces_full(self):
        self.write("_orphan.md", "Original")
        self.commit()
        self.base["commit"] = self.call("rev-parse", "HEAD")
        self.edit("_orphan.md", "Original", "Corregido")
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "full")

    def test_reuse_prepares_source_files_without_rendering(self):
        self.write("_quarto.yml", "project:\n  pre-render:\n    - python3 tools/materialize_fispm_downloads.py\n"
                   "    - python3 tools/generate_sanmartin_web.py --check\n  resources:\n    - figures/**\n")
        with patch.object(smart.subprocess, "run") as run:
            smart.render(self.root, [])
        self.assertEqual([c.args[0] for c in run.call_args_list],
                         [["python3", "tools/materialize_fispm_downloads.py"],
                          ["python3", "tools/generate_sanmartin_web.py", "--check"]])

    def test_unsupported_hook_delegates_to_clean_build(self):
        self.write("_quarto.yml", "project:\n  pre-render:\n    - prepare.sh\n")
        with self.assertRaisesRegex(ValueError, "unsupported pre-render"):
            smart.render(self.root, [])

    def test_source_unchanged_reuses(self):
        self.assertEqual(smart.plan(self.root, self.base)["mode"], "reuse")

    def test_corrupt_cached_output_rejected(self):
        self.write("_site/index.html", "valid")
        self.write(".quarto/idx/page", "valid")
        data = {"schema": smart.SCHEMA, "quarto": "test", "offline_books": [], "commit": self.base["commit"],
                "site": smart.inventory(self.root / "_site"), "quarto_state": smart.inventory(self.root / ".quarto")}
        self.write(".ma-build/base.json", json.dumps(data))
        self.assertEqual(smart.verify_base(self.root, "test", [])["commit"], self.base["commit"])
        self.write("_site/index.html", "corrupt")
        with self.assertRaisesRegex(ValueError, "integrity"):
            smart.verify_base(self.root, "test", [])

    def test_partial_output_loss_detected(self):
        self.write("_site/index.html", "a")
        self.write("_site/page.html", "b")
        base = {"site": smart.inventory(self.root / "_site")}
        (self.root / "_site/page.html").unlink()
        with self.assertRaisesRegex(ValueError, "inventory"):
            smart.check_preservation(self.root, base, ["index.qmd"])

    def test_unexpected_asset_mutation_detected(self):
        self.write("_site/index.html", "a")
        self.write("_site/style.css", "b")
        base = {"site": smart.inventory(self.root / "_site")}
        self.write("_site/style.css", "changed")
        with self.assertRaisesRegex(ValueError, "outside affected"):
            smart.check_preservation(self.root, base, ["index.qmd"])

    def test_incremental_failure_retries_clean_full(self):
        self.write("_site/search.json", "[]")
        self.write("_site/sitemap.xml", "<urlset/>")
        self.write("_site/stale.html", "old")
        self.write(".quarto/stale", "old")
        base = {"commit": self.base["commit"]}
        decision = {"mode": "incremental", "reason": "test", "changed": ["index.qmd"], "targets": ["index.qmd"]}
        calls = []
        def fake_render(root, targets=None):
            calls.append(targets)
            if targets is not None:
                raise subprocess.CalledProcessError(1, "quarto")
            self.assertFalse((root / "_site/stale.html").exists())
            self.assertFalse((root / ".quarto/stale").exists())
            self.write("_site/index.html", "new")
        with patch.object(smart, "version", return_value="test"), patch.object(smart, "verify_base", return_value=base), patch.object(smart, "plan", return_value=decision), patch.object(smart, "render", side_effect=fake_render), patch.object(smart, "validate_site"), patch.object(smart, "offline", return_value={}):
            report = smart.build(self.root)
        self.assertEqual(calls, [["index.qmd"], None])
        self.assertEqual(report["mode"], "full")


class StructureTests(unittest.TestCase):
    def test_links_labels_citations_and_code_force_full(self):
        for old, new in [("[a](old.html)", "[a](new.html)"), ("{#thm-a}", "{#thm-b}"), ("@prp-a", "@prp-b"), ("```python\nprint(1)\n```", "```python\nprint(2)\n```"), ('<img src="a.png">', '<img src="b.png">')]:
            with self.subTest(old=old):
                self.assertFalse(smart.safe_edit(old, new))

    def test_unclosed_and_inline_code_changes_force_full(self):
        self.assertFalse(smart.safe_edit("```python\n1", "```python\n2"))
        self.assertFalse(smart.safe_edit("Resultado `{python} 1`", "Resultado `{python} 2`"))
        self.assertFalse(smart.safe_edit("<script>run(1)</script>", "<script>run(2)</script>"))

    def test_offline_package_reused_for_unrelated_page(self):
        manifest = {"contents": [{"canonicalPath": "/physics.html"}]}
        with patch.object(smart, "verify_package", return_value=manifest), patch.object(smart.subprocess, "run") as run:
            result = smart.offline(Path("/tmp"), ["MA-BOK-0005"], {"mode": "incremental", "targets": ["licencia.qmd"]})
        self.assertEqual(result, {"MA-BOK-0005": "reused"})
        run.assert_not_called()

    def test_offline_package_rebuilt_when_chapter_changed(self):
        manifest = {"contents": [{"canonicalPath": "/physics.html"}]}
        with patch.object(smart, "verify_package", return_value=manifest), patch.object(smart.subprocess, "run") as run:
            result = smart.offline(Path("/tmp"), ["MA-BOK-0005"], {"mode": "incremental", "targets": ["physics.md"]})
        self.assertEqual(result, {"MA-BOK-0005": "regenerated"})
        run.assert_called_once()

    def test_corrupt_offline_package_is_regenerated(self):
        with patch.object(smart, "verify_package", side_effect=[ValueError("corrupt"), {}]), patch.object(smart.subprocess, "run") as run:
            result = smart.offline(Path("/tmp"), ["MA-BOK-0005"], {"mode": "reuse", "targets": []})
        self.assertEqual(result, {"MA-BOK-0005": "regenerated"})
        run.assert_called_once()


if __name__ == "__main__":
    unittest.main()
