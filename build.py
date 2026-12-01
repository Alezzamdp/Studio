"""Arma index.html: toma src/brand.html y le incrusta el logo (para que funcione sin archivos externos).
Uso: python build.py
"""
import base64
import pathlib

root = pathlib.Path(__file__).parent
logo = "data:image/png;base64," + base64.b64encode((root / "logo-alezza.png").read_bytes()).decode()
html = (root / "src" / "brand.html").read_text(encoding="utf-8").replace("__LOGO__", logo)
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("index.html listo,", len(html), "caracteres")
