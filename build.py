"""Arma index.html: toma src/brand.html e incrusta el logo y las tipografías (las mismas de alezza.com.ar),
para que las imágenes salgan siempre con la letra correcta, sin depender de internet.
Uso: python build.py
"""
import base64
import json
import pathlib

root = pathlib.Path(__file__).parent


def b64(p):
    return base64.b64encode((root / p).read_bytes()).decode()


def face(familia, archivo, peso):
    return (
        f'@font-face{{font-family:"{familia}";font-style:normal;font-weight:{peso};font-display:block;'
        f'src:url(data:font/woff2;base64,{b64(archivo)}) format("woff2");}}'
    )


fonts_css = "".join(
    [
        face("Geist", "fonts/Geist.woff2", "400 600"),
        face("DM Sans", "fonts/DMSans.woff2", "400 700"),
        face("IBM Plex Mono", "fonts/IBMPlexMono-400.woff2", "400"),
        face("IBM Plex Mono", "fonts/IBMPlexMono-500.woff2", "500"),
    ]
)
logo = "data:image/png;base64," + b64("logo-alezza.png")

html = (root / "src" / "brand.html").read_text(encoding="utf-8")
html = html.replace("/*__FONTS__*/", fonts_css)
html = html.replace("__FONTCSS__", json.dumps(fonts_css))
html = html.replace("__LOGO__", logo)


def lib(nombre):
    # Se incrustan dentro de <script>: se evita que un "</script" cierre la etiqueta antes de tiempo.
    return (root / "libs" / nombre).read_text(encoding="utf-8").replace("</script", "<\\/script")


html = html.replace("/*__LIB_H2I__*/", lib("html-to-image.min.js"))
html = html.replace("/*__LIB_ZIP__*/", lib("jszip.min.js"))
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")
print("index.html listo,", round(len(html) / 1024), "KB")
