"""Arma docs/vista-previa.jpg (1200 x 630), la imagen que se ve al compartir el
enlace del sitio en redes o WhatsApp.

Usa tres pantallas reales de docs/pantallas.jpg, el logo y la letra de la app.
Necesita Playwright con Chromium:  python scripts/vista_previa.py
"""
from __future__ import annotations

import re
import shutil
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]

HTML = r"""<!DOCTYPE html><html lang="es-MX"><meta charset="utf-8"><style>
@font-face{font-family:AH;font-weight:400;src:url(atkinson-hyperlegible-400.woff2)}
@font-face{font-family:AH;font-weight:700;src:url(atkinson-hyperlegible-700.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1200px;height:630px;background:#1f2a6b;font-family:AH;color:#fff;overflow:hidden;position:relative}
.franja{position:absolute;left:0;right:0;bottom:0;height:14px;background:#ffc93c}
.texto{position:absolute;left:64px;top:62px;width:560px}
.marca{display:flex;align-items:center;gap:18px}
.marca b{font-size:78px;letter-spacing:-1px}
h1{font-size:42px;line-height:1.12;margin-top:26px;font-weight:700}
p{font-size:25px;line-height:1.38;margin-top:20px;color:#dfe3f5}
.estado{display:inline-block;margin-top:26px;padding:10px 16px;border-left:6px solid #ffc93c;background:#141b45;font-size:18.5px;color:#fff;border-radius:6px;white-space:nowrap}
.tels{position:absolute;right:46px;top:40px;width:520px;height:560px}
.tel{position:absolute;width:212px;border-radius:22px;overflow:hidden;border:6px solid #141b45;box-shadow:0 18px 40px rgba(0,0,0,.45);background:#141b45}
.tel img{display:block;width:100%}
.t1{left:0;top:58px;transform:rotate(-5deg)}
.t2{left:154px;top:6px;z-index:2}
.t3{left:308px;top:58px;transform:rotate(5deg)}
</style><body>
<div class="texto"><div class="marca"><svg viewBox="0 0 48 48" width="92" height="92" style="color:#ffffff" aria-hidden="true"><g transform="translate(0 -0.5)"><circle cx="18" cy="22" r="13" fill="currentColor"/><path d="M13.13 34.05Q11.5 36.56 5.65 38.9Q5.26 34.35 7.22 29.27Z" fill="currentColor"/><circle cx="30" cy="22" r="13" fill="#16a589"/><path d="M34.87 34.05Q36.5 36.56 42.35 38.9Q42.74 34.35 40.78 29.27Z" fill="#16a589"/><path d="M24 10.47A13 13 0 0 1 24 33.53A13 13 0 0 1 24 10.47Z" fill="#ffc93c"/><rect x="19.75" y="18.75" width="2.3" height="6.5" rx="1.15" fill="#141b45"/><rect x="22.85" y="16.25" width="2.3" height="11.5" rx="1.15" fill="#141b45"/><rect x="25.95" y="18.75" width="2.3" height="6.5" rx="1.15" fill="#141b45"/></g></svg><b>Nepantla</b></div>
<h1>Para entendernos en la consulta.</h1>
<p>App web gratuita que funciona sin internet: frases grabadas por hablantes de lenguas indígenas, dibujos a color y un mapa del cuerpo.</p>
<div class="estado">Demo con audio de prueba · todavía no se usa con pacientes</div></div>
<div class="tels"><div class="tel t1"><img src="sintomas.png"></div><div class="tel t2"><img src="pies.png"></div><div class="tel t3"><img src="resumen.png"></div></div>
<div class="franja"></div></body></html>"""


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        grid = Image.open(ROOT / "docs" / "pantallas.jpg").convert("RGB")
        cw, ch = grid.width // 3, grid.height // 2
        for name, (col, row) in {"sintomas": (1, 0), "pies": (2, 0), "resumen": (1, 1)}.items():
            grid.crop((col * cw, row * ch, (col + 1) * cw, (row + 1) * ch)).save(tmp / f"{name}.png")
        for weight in ("400", "700"):
            shutil.copy(ROOT / "frontend" / "fonts" / f"atkinson-hyperlegible-{weight}.woff2", tmp)
        logo = (ROOT / "scripts" / "iconos" / "logo.svg").read_text(encoding="utf-8")
        inner = re.search(r"<symbol[^>]*>(.*)</symbol>", logo, re.S).group(1)
        page = re.sub(r"(<svg viewBox=\"0 0 48 48\"[^>]*>).*?(</svg>)", lambda m: m.group(1) + inner + m.group(2), HTML, count=1, flags=re.S)
        (tmp / "og.html").write_text(page, encoding="utf-8")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            tab = browser.new_page(viewport={"width": 1200, "height": 630})
            tab.goto((tmp / "og.html").as_uri())
            tab.wait_for_timeout(600)
            tab.screenshot(path=str(tmp / "og.png"))
            browser.close()
        out = ROOT / "docs" / "vista-previa.jpg"
        Image.open(tmp / "og.png").convert("RGB").save(out, quality=88, optimize=True, progressive=True)
        print(f"Listo: {out}")


if __name__ == "__main__":
    main()
