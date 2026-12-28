#!/usr/bin/env python3
"""Prepara la rama de contenido que lee la app: indice.json y un archivo comprimido por huella.

Uso: python3 publicar.py CONTENIDO DESTINO [INDICE_ANTERIOR]
"""
import gzip, json, shutil, sys
from pathlib import Path
con, des = Path(sys.argv[1]), Path(sys.argv[2])
ind = json.loads((con/"indice.json").read_text(encoding="utf8")); (des/"o").mkdir(parents=True, exist_ok=True)
assert ind["n"] > 1_700_000_000, "falta la fecha de la edición"
assert len(ind["archivos"]) > 1000, "contenido incompleto: no se publica"
if len(sys.argv) > 3 and Path(sys.argv[3]).stat().st_size:
    textos = lambda i: sum(r.startswith("u/") for r in i["archivos"])
    antes = textos(json.loads(Path(sys.argv[3]).read_text(encoding="utf8")))
    assert textos(ind) >= .9*antes, f"desaparecieron demasiados textos ({antes} -> {textos(ind)}): no se publica"
for ruta, h in ind["archivos"].items():
    f = des/"o"/(h+".gz")
    if not f.exists(): f.write_bytes(gzip.compress((con/ruta).read_bytes(), 9, mtime=0))
shutil.copy(con/"indice.json", des/"indice.json")
(des/"README.md").write_text("Contenido de la app Android. Lo genera automáticamente el flujo «Contenido de la app»; no editar a mano.\n", encoding="utf8")
sys.stdout.reconfigure(encoding="utf8")
print(len(ind["archivos"]), "archivos,", sum(f.stat().st_size for f in (des/"o").iterdir())//1000000, "MB")
