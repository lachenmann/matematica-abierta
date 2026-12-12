#!/usr/bin/env python3
"""Conservative Quarto incremental builds from verified, published state."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import time
import xml.etree.ElementTree as ET

SCHEMA = 1
STATE = ".ma-build"
MAX_TARGETS = 30
FRONT = re.compile(r"\A---\s*\n.*?\n---(?:\s*\n|\Z)", re.S)
INCLUDE = re.compile(r'\{\{<\s*include\s+(?:"([^"]+)"|\x27([^\x27]+)\x27|([^\s>]+))\s*>\}\}')
# Preserve structure, cross-reference labels/citations, resource/link destinations
# and executable code. Prose and math expressions may change.
TOKENS = re.compile(r"(?m)^\s*#{1,6}\s+.*$|^\s*:::.*$|\{#[^}]+\}|(?<![\w])@[\w:.-]+|!?\[[^\]\n]*\]\([^\n)]*\)|^\s*\[[^\]]+\]:.*$|<[^>]+>|\{\{.*?\}\}")
INLINE_CODE = re.compile(r"(`+)[^`\n]*?\1")
HTML_CODE = re.compile(r"(?is)<(?:script|style)\b[^>]*>.*?</(?:script|style)>")


def fenced_code(text):
    chunks = []
    active = None
    current = []
    for line in text.splitlines(keepends=True):
        fence = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line.rstrip("\n"))
        if active is None:
            if fence:
                active = fence.group(1)
                current = [line]
        else:
            current.append(line)
            if fence and fence.group(1)[0] == active[0] and len(fence.group(1)) >= len(active) and not fence.group(2).strip():
                chunks.append("".join(current))
                active = None
    return None if active is not None else chunks


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(root):
    return {p.relative_to(root).as_posix(): sha(p)
            for p in sorted(root.rglob("*")) if p.is_file()}


def version(root):
    return subprocess.check_output(["quarto", "--version"], cwd=root, text=True).strip()


def json_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def safe_edit(before, after):
    """Only body edits with unchanged structural tokens qualify."""
    old_front = FRONT.match(before)
    new_front = FRONT.match(after)
    if (old_front.group() if old_front else "") != (new_front.group() if new_front else ""):
        return False
    old_body = before[old_front.end():] if old_front else before
    new_body = after[new_front.end():] if new_front else after
    old_code, new_code = fenced_code(old_body), fenced_code(new_body)
    return (old_code is not None and new_code is not None
            and TOKENS.findall(old_body) == TOKENS.findall(new_body)
            and old_code == new_code
            and [m.group() for m in INLINE_CODE.finditer(old_body)] == [m.group() for m in INLINE_CODE.finditer(new_body)]
            and HTML_CODE.findall(old_body) == HTML_CODE.findall(new_body))


def documents(root):
    names = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).split(b"\0")
    return [n.decode() for n in names if n and Path(n.decode()).suffix in {".md", ".qmd"}]


def dependencies(root):
    consumers = {}
    listings = set()
    for name in documents(root):
        text = (root / name).read_text(encoding="utf-8-sig")
        front = FRONT.match(text)
        if front and re.search(r"(?im)^[ \t]*listing[ \t]*:(?![ \t]*false[ \t]*(?:#.*)?$)", front.group()):
            listings.add(name)
        matches = list(INCLUDE.finditer(text))
        if len(re.findall(r"\{\{<\s*include\b", text)) != len(matches):
            raise ValueError("unrecognized include directive")
        for match in matches:
            value = next(v for v in match.groups() if v is not None)
            if value.startswith("/"):
                target = posixpath.normpath(value.lstrip("/"))
            else:
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), value))
            if target.startswith("../") or target == "..":
                raise ValueError("include outside repository")
            consumers.setdefault(target, set()).add(name)
    return consumers, listings


def verify_base(root, quarto, books):
    base = json.loads((root / STATE / "base.json").read_text())
    if base.get("schema") != SCHEMA or base.get("quarto") != quarto:
        raise ValueError("base format or Quarto version changed")
    if base.get("offline_books") != books:
        raise ValueError("offline policy changed")
    if not re.fullmatch(r"[a-f0-9]{40}", base.get("commit", "")):
        raise ValueError("invalid base commit")
    if subprocess.run(["git", "merge-base", "--is-ancestor", base["commit"], "HEAD"], cwd=root).returncode:
        raise ValueError("base is not an ancestor")
    if not base.get("site") or not base.get("quarto_state"):
        raise ValueError("incomplete base")
    if inventory(root / "_site") != base["site"]:
        raise ValueError("site base integrity failed")
    if inventory(root / ".quarto") != base["quarto_state"]:
        raise ValueError("Quarto state integrity failed")
    return base


# Changes to these files do not affect the published content of the web profile.
BUILD_ONLY = {"tools/smart_render.py", "tests/test_smart_render.py",
              "tests/smart_render_integration.py", "_project/INCREMENTAL_BUILD_PROTOCOL.md"}
SOURCE = {".qmd", ".md"}
IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif"}
WEB_PROFILE = ['"*.qmd"', '"*.md"', '"!audiovisual/"', '"!lean/"', '"!editorial/"']


def output(name):
    return Path(name).with_suffix(".html").as_posix()


def public_addition(root, name, text):
    """Only direct website documents. Explicit rendering must never bypass exclusions."""
    path = Path(name)
    profile = root / "_quarto-web.yml"
    if profile.exists():
        expected = ["project:", "render:", *["- " + v for v in WEB_PROFILE]]
        if [s.strip() for s in profile.read_text().splitlines() if s.strip()] != expected:
            return False
    if (path.parts[0] in {"audiovisual", "lean", "editorial", "assets", "tools", "tests", "data", "app"}
            or any(not re.fullmatch(r"[\w][\w.-]*", part) or part.startswith("_") for part in path.parts)
            or (root / path).is_symlink()):
        return False
    front = FRONT.match(text)
    if not front or not re.search(r"(?m)^title:\s*\S", front.group()):
        return False
    if re.search(r"(?im)^\s*(?:draft:(?![ \t]*false[ \t]*$)|(?:output-file|output-dir|aliases|redirect|execute|project|website|filters|engine|listing|search|sitemap):)", front.group()):
        return False
    return not re.search(r"(?m)^\s*(?:`{3,}|~{3,})\s*\{[a-zA-Z]|\x60\{(?:r|python|julia)\}", text)


def local_navigation_edit(name, before, after):
    """Allow local page links and MA index cards without relaxing code/ID checks."""
    def strip_navigation(text):
        front = FRONT.match(text)
        if not front:
            return text
        meta, body = front.group(), text[front.end():]
        if Path(name).stem == "index":
            meta = re.sub(r"(?m)^description: [^\n]*$", "description: unchanged", meta)
            body = re.sub(r'</?(?:div|article|h3|span|p|a)(?: (?:class|style|href)="[^"<>]*")* *>', '', body)
        body = re.sub(r'(?<!!)\[[^\]\n]*\]\((?:[\w./-]+\.(?:qmd|md|html))(?:#[\w-]+)?\)', '', body)
        return meta + 'body\n' + body

    if fenced_code(before) != fenced_code(after) or HTML_CODE.findall(before) != HTML_CODE.findall(after):
        return False
    if Path(name).stem == "index":
        # Editorial identifiers in article lists are literal labels, not executable spans.
        before, after = [re.sub(r"`MA-[A-Z]{3}-[0-9]{4,}`", "MA", t) for t in (before, after)]
    if [m[0] for m in INLINE_CODE.finditer(before)] != [m[0] for m in INLINE_CODE.finditer(after)]:
        return False
    return safe_edit(strip_navigation(before), strip_navigation(after))


def navbar_addition(before, after):
    # The only accepted config delta is one literal direct link in website.navbar.left.
    old, new = before.splitlines(), after.splitlines()
    if len(new) != len(old) + 2:
        return None
    for i, line in enumerate(new[:-1]):
        m = re.fullmatch(r"      - href: ([\w./-]+\.(?:qmd|md))", line)
        if not m or not re.fullmatch(r"        text: [\w .·–—áéíóúñ-]+", new[i + 1]):
            continue
        if new[:i] + new[i + 2:] != old:
            continue
        ancestors = [next((s for s in reversed(new[:i]) if re.match(r"^ {0,%d}\S" % n, s)), "")
                     for n in (0, 2, 4)]
        if ancestors == ["website:", "  navbar:", "    left:"]:
            return m[1]
    return None


def plan(root, base):
    raw = subprocess.check_output(["git", "diff", "--name-status", "--no-renames", "-z",
                                   base["commit"], "HEAD"], cwd=root).split(b"\0")
    changes = {raw[i+1].decode(): raw[i].decode() for i in range(0, len(raw)-1, 2)}

    def full(reason):
        return {"mode": "full", "reason": reason, "changed": sorted(changes), "targets": []}

    sources, additions, images = set(), set(), set()
    menu = None
    for name, status in changes.items():
        path = Path(name)
        if name in BUILD_ONLY and status == "M":
            continue
        if status not in {"A", "M"} or (root / name).is_symlink():
            return full("deleted, renamed or unsafe path: " + name)
        if status == "A" and path.suffix.lower() in IMAGE:
            if name in base["site"] or any(p.startswith(("_", ".")) for p in path.parts):
                return full("unexpected asset: " + name)
            images.add(name)
            continue
        if name == "_quarto.yml" and status == "M":
            menu = navbar_addition(git(root, "show", base["commit"] + ":" + name),
                                   (root / name).read_text())
            if not menu:
                return full("global configuration changed")
            continue
        if path.suffix not in SOURCE:
            return full("resource or unknown change: " + name)
        after = (root / name).read_text(encoding="utf-8-sig").strip()
        if status == "A":
            if (not public_addition(root, name, after) or output(name) in base["site"]
                    or any((root / path.with_suffix(ext)).exists() for ext in SOURCE - {path.suffix})):
                return full("unverified or colliding page: " + name)
            additions.add(name)
        else:
            before = git(root, "show", f"{base['commit']}:{name}")
            if not safe_edit(before, after) and not (
                    output(name) in base["site"] and local_navigation_edit(name, before, after)):
                return full("metadata, structure, reference or code changed: " + name)
        sources.add(name)
    if menu:
        if menu not in additions and (menu not in documents(root) or output(menu) not in base["site"]):
            return full("unknown menu destination")
        sources.update({"index.qmd", menu})
    if not sources:
        if images:
            return full("unmapped new resources")
        return {"mode": "reuse", "reason": "no web inputs changed", "changed": sorted(changes), "targets": []}

    consumers, listings = dependencies(root)
    targets = set()
    for name in sources:
        reachable, queue = {name}, [name]
        while queue:
            for parent in consumers.get(queue.pop(), set()):
                if parent not in reachable:
                    reachable.add(parent)
                    queue.append(parent)
        public = {p for p in reachable if p in additions or output(p) in base["site"]}
        if not public:
            return full("unmapped source: " + name)
        targets.update(public)
    targets.update(p for p in listings if output(p) in base["site"])
    if len(targets) > MAX_TARGETS:
        return full("too many affected pages")
    return {"mode": "incremental", "reason": "verified pages and dependencies",
            "changed": sorted(changes), "targets": sorted(targets), "added": sorted(additions),
            "images": sorted(images), "navbar": menu}


def prepare_reused_checkout(root):
    """QA also checks source-side downloads, which are outside the published cache."""
    config = root / "_quarto.yml"
    if not config.is_file():
        return
    lines = config.read_text(encoding="utf-8").splitlines()
    if "  pre-render:" not in lines:
        return
    for line in lines[lines.index("  pre-render:") + 1:]:
        if not line.strip():
            continue
        if not line.startswith("    "):
            break
        hook = re.fullmatch(r"    - (python3 tools/[a-zA-Z0-9_]+\.py(?: --check)?)", line)
        if not hook:
            raise ValueError("unsupported pre-render hook in reuse mode")
        subprocess.run(hook[1].split(), cwd=root, check=True)


def render(root, targets=None):
    if targets == []:
        # Quarto runs these hooks itself on incremental and full renders.
        prepare_reused_checkout(root)
        return
    commands = [["quarto", "render", target, "--no-clean"] for target in targets] if targets is not None else [["quarto", "render"]]
    for command in commands:
        print("Running:", " ".join(command), flush=True)
        subprocess.run(command, cwd=root, check=True)


def validate_site(root, targets):
    site = root / "_site"
    for name in ["index.html", "search.json", "sitemap.xml", *[str(Path(t).with_suffix(".html")) for t in targets]]:
        path = site / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"missing rendered output: {name}")
    search = json.loads((site / "search.json").read_text())
    if not isinstance(search, list) or not search:
        raise ValueError("invalid or empty search index")
    ET.parse(site / "sitemap.xml")
    catalog = site / "app/catalog-v1.json"
    if catalog.exists():
        data = json.loads(catalog.read_text())
        if data.get("schemaVersion") != 1 or not data.get("items"):
            raise ValueError("invalid app catalog")


def index_state(site):
    """Keep all old search records (including sections) outside the render set."""
    records = {}
    for row in json.loads((site / "search.json").read_text()):
        if not isinstance(row, dict) or not isinstance(row.get("href"), str):
            raise ValueError("invalid search record")
        key = row["href"].split("#", 1)[0]
        records.setdefault(key, []).append(row)
    locations = [loc.text for loc in ET.parse(site / "sitemap.xml").iterfind(".//{*}loc")]
    if not all(locations):
        raise ValueError("empty sitemap location")
    return records, locations


def check_indexes(site, previous, decision):
    before, urls = previous
    after, updated = index_state(site)
    targets = {output(p) for p in decision["targets"]}
    added = {output(p) for p in decision.get("added", [])}
    if set(after) != set(before) | added or any(before[p] != after[p] for p in before.keys() - targets):
        raise ValueError("search coverage or unrelated records changed")
    new_urls = set(updated) - set(urls)
    if (not set(urls).issubset(updated) or len(updated) != len(urls) + len(added)
            or len(new_urls) != len(added)
            or any(not any(url.endswith("/" + p) for url in new_urls) for p in added)):
        raise ValueError("sitemap coverage changed")


NAV = re.compile(rb'(<div class="collapse navbar-collapse" id="navbarCollapse">.*?</div> <!-- /navcollapse -->)', re.S)
ITEM = re.compile(rb'\n  <li class="nav-item">\s*<a class="nav-link" href="\./([^"]+)">\s*'
                  rb'<span class="menu-text">[^<]+</span></a>\s*</li> *')


def menu_block(html):
    blocks = NAV.findall(html)
    if len(blocks) != 1:
        raise ValueError("missing or ambiguous Quarto navigation")
    return blocks[0]


def normalized_menu(nav, prefix):
    return (nav.replace(b'href="' + prefix, b'href="./')
            .replace(b'class="nav-link active"', b'class="nav-link"')
            .replace(b' aria-current="page"', b''))


def propagate_menu(site, previous, decision, pages):
    """Use the exact new Quarto item. Never reserialize cached HTML or change active links."""
    destination = output(decision["navbar"])
    current = menu_block((site / "index.html").read_bytes())
    candidates = [m for m in ITEM.finditer(current) if m[1] == destination.encode()]
    if len(candidates) != 1:
        raise ValueError("cannot identify new direct menu link")
    item = candidates[0]
    if current[:item.start()] + current[item.end():] != previous:
        raise ValueError("additional changes to the navigation")
    # Count top-level items only. Relative paths and aria-current change byte offsets.
    boundary = b'\n  <li class="nav-item'
    position = current[:item.start()].count(boundary)
    old = normalized_menu(previous, b"./")
    new = normalized_menu(current, b"./")
    rendered = {output(p) for p in decision["targets"]}
    patched = 0
    for page in sorted(pages):
        path = site / page
        html = path.read_bytes()
        if b'id="navbarCollapse"' not in html and b'<nav class="navbar' not in html:
            if page in {"index.html", destination}:
                raise ValueError("missing navigation on menu destination")
            continue  # Standalone pages or navbar: false.
        block = menu_block(html)
        prefix = b"../" * page.count("/") or b"./"
        if page in rendered:
            if normalized_menu(block, prefix) != new:
                raise ValueError("inconsistent rendered menu: " + page)
            continue
        if normalized_menu(block, prefix) != old:
            raise ValueError("unrecognized cached menu: " + page)
        offsets = [m.start() for m in re.finditer(boundary, block)]
        offset = offsets[position] if position < len(offsets) else block.rfind(b"\n</ul>")
        addition = item[0].replace(b'href="./', b'href="' + prefix)
        updated = block[:offset] + addition + block[offset:]
        if offset < 0 or normalized_menu(updated, prefix) != new:
            raise ValueError("inconsistent propagated menu: " + page)
        path.write_bytes(html.replace(block, updated, 1))
        patched += 1
    return patched


BOOTSTRAP = re.compile(r"site_libs/bootstrap/bootstrap-(dark-)?([0-9a-f]{32})\.min\.css")


def theme_parts(css):
    """Fingerprint Quarto 1.10.18 output, isolating the unordered bslib inputs."""
    start = b".d-print-none{display:none !important}}"
    end = b".html-fill-container{display:flex;flex-direction:column"
    exports = b":root{--quarto-scss-export-"
    if any(css.count(marker) != 1 for marker in (start, end, exports)) or not css.endswith(b"}"):
        raise ValueError("unknown Quarto theme layout")
    prefix, rest = css.split(start)
    components, rest = rest.split(end)
    suffix, variables = rest.split(exports)
    # Keep every nested rule intact, including its media query and declarations.
    rules, level, offset = [], 0, 0
    for brace in re.finditer(rb"[{}]", components):
        level += 1 if brace[0] == b"{" else -1
        if level < 0:
            raise ValueError("invalid bslib rule")
        if level == 0:
            rules.append(components[offset:brace.end()])
            offset = brace.end()
    properties = (b"--quarto-scss-export-" + variables[:-1]).split(b";")
    if (not rules or offset != len(components)
            or not all(p.startswith(b"--quarto-scss-export-") for p in properties)
            or len({p.partition(b":")[0] for p in properties}) != len(properties)):
        raise ValueError("unexpected bslib or export structure")
    return prefix, sorted(rules), suffix, sorted(properties)


def retain_published_themes(site, base, targets):
    """Keep the published cascade when Quarto enumerates bslib files in another order."""
    folder = site / "site_libs/bootstrap"
    for path in folder.glob("bootstrap-*.min.css"):
        name = path.relative_to(site).as_posix()
        match = BOOTSTRAP.fullmatch(name)
        if not match or name in base["site"]:
            continue
        candidates = [n for n in base["site"] if (m := BOOTSTRAP.fullmatch(n)) and m[1] == match[1]]
        if len(candidates) != 1:
            raise ValueError("ambiguous published theme")
        old = candidates[0]
        css = path.read_bytes()
        if (sha(site / old) != base["site"][old]
                or hashlib.md5(css, usedforsecurity=False).hexdigest() != match[2]
                or theme_parts(css) != theme_parts((site / old).read_bytes())):
            raise ValueError("theme content changed")
        # CSS order matters. Reuse the exact old bytes and URLs on all new HTML.
        link = re.compile(rb'(<link href="(?:\.\./|\./)*)' + re.escape(name.encode())
                          + rb'(?="[^>]* id="quarto-bootstrap"[^>]*>)')
        count = 0
        for target in targets:
            page = site / output(target)
            html = page.read_bytes()
            fixed, hits = link.subn(lambda m: m[1] + old.encode(), html)
            if hits > 1 or path.name.encode() in fixed:
                raise ValueError("unexpected theme reference")
            if hits:
                page.write_bytes(fixed)
                count += hits
        if not count:
            raise ValueError("unreferenced theme output")
        path.unlink()
        print(f"Using published theme on {count} pages: {old}", flush=True)


def check_preservation(root, base, targets, added=(), images=()):
    after = inventory(root / "_site")
    allowed = {"search.json", "sitemap.xml", "app/catalog-v1.json"}
    allowed.update(Path(t).with_suffix(".html").as_posix() for t in targets)
    expected = set(base["site"]) | {output(name) for name in added} | set(images)
    if set(after) != expected:
        raise ValueError("incremental file inventory changed unexpectedly")
    for image in images:
        if after[image] != sha(root / image):
            raise ValueError("unexpected image content: " + image)
    allowed.update(images)
    unexpected = [name for name in after if name not in allowed and after[name] != base["site"][name]]
    if unexpected:
        raise ValueError("unexpected changes outside affected pages: " + ", ".join(unexpected[:5]))


def verify_package(root, book):
    package = root / "_site/app/offline" / book
    data = json.loads((package / "manifest-v1.json").read_text())
    if data.get("schemaVersion") != 1 or data.get("bookId") != book or not data.get("contents"):
        raise ValueError("invalid offline package")
    total = 0
    seen = set()
    for item in [*data["contents"], *data.get("assets", [])]:
        local = item["localPath"]
        if not isinstance(local, str) or local.startswith("/") or "\\" in local or any(part in {"", ".", ".."} for part in local.split("/")) or local in seen:
            raise ValueError("unsafe or duplicate offline resource path")
        seen.add(local)
        path = (package / item["localPath"]).resolve()
        if not path.is_relative_to(package.resolve()):
            raise ValueError("unsafe offline resource path")
        if sha(path) != item["sha256"] or path.stat().st_size != item["size"]:
            raise ValueError("offline package integrity failed")
        total += item["size"]
    if total != data["totalSize"]:
        raise ValueError("offline size mismatch")
    return data


def offline(root, books, decision):
    results = {}
    for book in books:
        regenerate = decision["mode"] == "full"
        if not regenerate:
            try:
                manifest = verify_package(root, book)
                sources = {str(Path(item["canonicalPath"].lstrip("/")).with_suffix(suffix)) for item in manifest["contents"] for suffix in [".md", ".qmd"]}
                regenerate = bool(sources.intersection(decision["targets"]))
                catalog = root / "_site/app/catalog-v1.json"
                if catalog.is_file():
                    items = json.loads(catalog.read_text())["items"]
                    chapters = {i["path"] for i in items if i.get("type") == "book-chapter" and i.get("parentId") == book}
                    regenerate |= chapters != {i["canonicalPath"] for i in manifest["contents"]}
            except (OSError, ValueError, KeyError):
                regenerate = True
        if regenerate:
            subprocess.run(["python3", "tools/generate_offline_manifests.py", "--site-dir", "_site", "--book-id", book], cwd=root, check=True)
            verify_package(root, book)
        results[book] = "regenerated" if regenerate else "reused"
    return results


def build(root, force_full=False, books=None):
    books = books or []
    start = time.monotonic()
    quarto = version(root)
    base = None
    decision = {"mode": "full", "reason": "forced complete render", "changed": [], "targets": []}
    if not force_full:
        try:
            base = verify_base(root, quarto, books)
            decision = plan(root, base)
        except (OSError, ValueError, KeyError, TypeError, ET.ParseError, subprocess.SubprocessError) as error:
            decision["reason"] = "unusable base or dependency map: " + str(error)
    print(json.dumps(decision, ensure_ascii=False), flush=True)
    packages = {}
    if decision["mode"] in {"incremental", "reuse"}:
        try:
            site = root / "_site"
            prior_indexes = index_state(site) if decision["mode"] == "incremental" else None
            if decision.get("navbar"):
                prior_menu = menu_block((site / "index.html").read_bytes())
            render(root, decision["targets"])
            catalog = root / "app/catalog-v1.json"
            if catalog.exists():
                (root / "_site/app").mkdir(exist_ok=True)
                shutil.copy2(catalog, root / "_site/app/catalog-v1.json")
            validate_site(root, decision["targets"])
            retain_published_themes(site, base, decision["targets"])
            check_preservation(root, base, decision["targets"], decision.get("added", []),
                               decision.get("images", []))
            if prior_indexes is not None:
                check_indexes(site, prior_indexes, decision)
            if decision.get("navbar"):
                pages = {output(p) for p in documents(root) if (site / output(p)).is_file()}
                decision["menus_updated"] = propagate_menu(site, prior_menu, decision, pages)
            packages = offline(root, books, decision)
        except (OSError, ValueError, KeyError, TypeError, ET.ParseError, subprocess.SubprocessError) as error:
            decision.update(mode="full", reason="incremental fallback: " + str(error), targets=[])
            print(decision["reason"], flush=True)
    if decision["mode"] == "full":
        # Remove restored output/state only, never sources. Partial failures cannot
        # leak stale/deleted resources into the complete fallback.
        shutil.rmtree(root / "_site", ignore_errors=True)
        shutil.rmtree(root / ".quarto", ignore_errors=True)
        render(root)
        validate_site(root, decision["targets"])
        packages = offline(root, books, decision)
    report = {**decision, "schema": SCHEMA, "commit": git(root, "rev-parse", "HEAD"), "base_commit": base["commit"] if base else None,
              "quarto": quarto, "seconds": round(time.monotonic() - start, 3), "offline_books": books, "offline": packages,
              "files": len(inventory(root / "_site"))}
    json_write(root / STATE / "report.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
            stream.write(f"### Render: {report['mode']}\n\n{report['reason']}\n\n{report['seconds']} s; {len(report['targets'])} selected pages.\n")
    return report


def seal(root):
    report = json.loads((root / STATE / "report.json").read_text())
    validate_site(root, report["targets"])
    for book in report["offline_books"]:
        verify_package(root, book)
    data = {"schema": SCHEMA, "commit": git(root, "rev-parse", "HEAD"), "quarto": version(root),
            "offline_books": report["offline_books"], "site": inventory(root / "_site"), "quarto_state": inventory(root / ".quarto")}
    if not data["quarto_state"]:
        raise ValueError("missing Quarto project state")
    json_write(root / STATE / "base.json", data)
    print(f"Sealed {len(data['site'])} files for {data['commit']}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["build", "seal"])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--force-full", action="store_true")
    parser.add_argument("--offline-book", action="append", default=[])
    args = parser.parse_args()
    root = args.root.resolve()
    if args.action == "seal":
        seal(root)
    else:
        build(root, args.force_full or os.environ.get("MA_FORCE_FULL", "false").lower() == "true", args.offline_book)


if __name__ == "__main__":
    main()
