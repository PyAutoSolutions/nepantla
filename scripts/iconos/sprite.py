"""Arma frontend/icons/pictos.svg: los iconos de la INTERFAZ, a color.

Los pictogramas de contenido (síntomas, partes del cuerpo, respuestas…) ya no
viven aquí: son imágenes .webp en frontend/img/pictos/ (ver scripts/pictos/).

De dónde sale cada icono:
- La mayoría son de «Fluent UI System Icons», versión Color, de Microsoft
  Corporation, licencia MIT (frontend/icons/LICENSE-fluent-color.txt). Se
  toman del paquete @iconify-json/fluent-color (archivo icons.json).
- Los que Fluent no tiene se dibujan aquí mismo, con el mismo estilo
  (degradados suaves, formas redondeadas). Son originales de Nepantla,
  CC BY 4.0.
- El logo es el de Nepantla (scripts/iconos/logo.svg).

Ninguna cruz es roja: la cruz roja sobre blanco es un emblema protegido.

Uso: python3 scripts/iconos/sprite.py RUTA/fluent-color/icons.json
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# nombre en Nepantla -> nombre en Fluent Color (se usa el tamaño más grande que haya)
FLUENT = {
    "microfono": "mic",
    "interprete": "people-chat",
    "inicio": "home",
    "ajustes": "settings",
    "bandera": "flag",
    "escudo": "shield",
    "sin-red": "wifi-warning",
    "repetir": "arrow-sync",
    "ok": "checkmark-circle",
    "mas": "add-circle",
    "cerrar": "dismiss-circle",
    "aviso": "warning",
    "tarjeta": "contact-card",
    "enlace": "link",
    "telefono": "phone",
    "documento": "document-text",
    "resumen": "clipboard-task",
    "lista": "text-bullet-list-square",
    "gente": "people-community",
    "paciente": "person",
    "doble-revision": "circle-multiple-hint-checkmark",
    "pantalla": "phone-laptop",
    "descargar": "arrow-square-down",
}

AZUL = '<stop stop-color="#29c3ff"/><stop offset="1" stop-color="#2052cb"/>'
ROJO = '<stop stop-color="#f83f54"/><stop offset="1" stop-color="#ca2134"/>'
MORADO = '<stop stop-color="#bd96ff"/><stop offset="1" stop-color="#7a41dc"/>'
GRIS = '<stop stop-color="#cad2d9"/><stop offset="1" stop-color="#70777d"/>'


def lineal(id_, x1, y1, x2, y2, stops):
    return (f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'gradientUnits="userSpaceOnUse">{stops}</linearGradient>')


def circulo(id_, stops=AZUL):
    return (f'<defs>{lineal(id_, 8, 6, 38, 44, stops)}</defs>'
            f'<circle cx="24" cy="24" r="20" fill="url(#{id_})"/>')


BLANCO = 'fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round"'

# Dibujos propios en una cuadrícula de 48 x 48.
PROPIOS = {
    "altavoz": (
        f'<defs>{lineal("alt-a", 6, 10, 27, 38, AZUL)}{lineal("alt-b", 31, 12, 44, 37, MORADO)}</defs>'
        '<path fill="url(#alt-a)" d="M24.5 8.6c1.6-1.1 3.5.1 3.5 2v26.8c0 1.9-1.9 3.1-3.5 2L15.2 32H9a4 4 0 0 1-4-4v-8a4 4 0 0 1 4-4h6.2z"/>'
        '<path fill="none" stroke="url(#alt-b)" stroke-width="3.4" stroke-linecap="round" d="M33.2 18.3c1.5 1.6 2.3 3.6 2.3 5.7s-.8 4.1-2.3 5.7"/>'
        '<path fill="none" stroke="url(#alt-b)" stroke-width="3.4" stroke-linecap="round" d="M38 12.8c2.9 3.1 4.4 7 4.4 11.2s-1.5 8.1-4.4 11.2"/>'
    ),
    "detener": circulo("det-a", ROJO) + '<rect x="16.5" y="16.5" width="15" height="15" rx="3" fill="#fff"/>',
    "grabar": (
        f'<defs>{lineal("gra-a", 8, 6, 38, 44, "<stop stop-color=\"#ffe3e7\"/><stop offset=\"1\" stop-color=\"#ffb3bf\"/>")}'
        f'{lineal("gra-b", 15, 13, 32, 36, ROJO)}</defs>'
        '<circle cx="24" cy="24" r="20" fill="url(#gra-a)"/><circle cx="24" cy="24" r="11" fill="url(#gra-b)"/>'
    ),
    "atras": circulo("atr-a") + f'<path {BLANCO} stroke-width="4.2" d="M27.5 14.5L18 24l9.5 9.5"/>',
    "adelante": circulo("ade-a") + f'<path {BLANCO} stroke-width="4.2" d="M20.5 14.5L30 24l-9.5 9.5"/>',
    "info": circulo("inf-a") + '<circle cx="24" cy="15.2" r="2.7" fill="#fff"/>' + f'<path {BLANCO} stroke-width="4.2" d="M24 21.8v12.4"/>',
    "borrar": (
        f'<defs>{lineal("bor-a", 12, 14, 34, 45, ROJO)}'
        f'{lineal("bor-b", 9, 4, 36, 13, "<stop stop-color=\"#ff8a98\"/><stop offset=\"1\" stop-color=\"#e02a40\"/>")}</defs>'
        '<path fill="url(#bor-a)" d="M10.5 15h27l-2.3 25.3a4 4 0 0 1-4 3.7H16.8a4 4 0 0 1-4-3.7z"/>'
        '<path fill="url(#bor-b)" d="M19 6.5A2.5 2.5 0 0 1 21.5 4h5A2.5 2.5 0 0 1 29 6.5V8h9a2 2 0 1 1 0 4H10a2 2 0 1 1 0-4h9z"/>'
        f'<path {BLANCO} stroke-opacity=".85" stroke-width="2.4" d="M19 20.5v17M24 20.5v17M29 20.5v17"/>'
    ),
    "imprimir": (
        f'<defs>{lineal("imp-a", 6, 15, 40, 38, GRIS)}</defs>'
        '<rect x="14" y="4.5" width="20" height="15" rx="2" fill="#fff" stroke="#b6c0c9" stroke-width="1.5"/>'
        '<rect x="4" y="15" width="40" height="21" rx="5" fill="url(#imp-a)"/>'
        '<circle cx="37.5" cy="21" r="2" fill="#52d17c"/>'
        '<rect x="12.5" y="27" width="23" height="17" rx="2" fill="#fff" stroke="#b6c0c9" stroke-width="1.5"/>'
        '<path fill="none" stroke="#0fafff" stroke-width="2.2" stroke-linecap="round" d="M17 32.5h14M17 37.5h9"/>'
    ),
    "copiar": (
        f'<defs>{lineal("cop-a", 6, 4, 28, 34, "<stop stop-color=\"#a8ecff\"/><stop offset=\"1\" stop-color=\"#5cb6ff\"/>")}'
        f'{lineal("cop-b", 16, 13, 40, 45, AZUL)}</defs>'
        '<rect x="5" y="4" width="24" height="30" rx="4" fill="url(#cop-a)"/>'
        '<rect x="16" y="13.5" width="27" height="31" rx="4" fill="url(#cop-b)"/>'
        f'<path {BLANCO} stroke-width="2.6" d="M22 22.5h15M22 28.5h15M22 34.5h9"/>'
    ),
    "qr": (
        f'<defs>{lineal("qr-a", 4, 4, 44, 44, "<stop stop-color=\"#0fafff\"/><stop offset=\"1\" stop-color=\"#cc23d1\"/>")}</defs>'
        '<rect x="3.5" y="3.5" width="41" height="41" rx="7" fill="#fff" stroke="url(#qr-a)" stroke-width="2.5"/>'
        '<g fill="url(#qr-a)">'
        '<path fill-rule="evenodd" d="M9 9h11v11H9zm3 3v5h5v-5zM28 9h11v11H28zm3 3v5h5v-5zM9 28h11v11H9zm3 3v5h5v-5z"/>'
        '</g><g fill="#212121">'
        '<rect x="13.5" y="13.5" width="2" height="2"/><rect x="32.5" y="13.5" width="2" height="2"/><rect x="13.5" y="32.5" width="2" height="2"/>'
        '<rect x="23" y="9" width="3" height="3" rx=".5"/><rect x="23" y="15" width="3" height="3" rx=".5"/>'
        '<rect x="23" y="23" width="3" height="3" rx=".5"/><rect x="29" y="23" width="3" height="3" rx=".5"/>'
        '<rect x="35" y="23" width="4" height="3" rx=".5"/><rect x="9" y="23" width="3" height="3" rx=".5"/>'
        '<rect x="15" y="23" width="5" height="3" rx=".5"/><rect x="28" y="29" width="3" height="3" rx=".5"/>'
        '<rect x="34" y="29" width="5" height="3" rx=".5"/><rect x="23" y="31" width="3" height="3" rx=".5"/>'
        '<rect x="28" y="35" width="4" height="4" rx=".5"/><rect x="35" y="35" width="4" height="4" rx=".5"/>'
        '</g>'
    ),
    "paquete": (
        f'<defs>{lineal("paq-a", 6, 14, 24, 42, "<stop stop-color=\"#e9a75a\"/><stop offset=\"1\" stop-color=\"#b8691f\"/>")}'
        f'{lineal("paq-b", 24, 14, 42, 42, "<stop stop-color=\"#f6c27a\"/><stop offset=\"1\" stop-color=\"#d9903a\"/>")}'
        f'{lineal("paq-c", 6, 6, 42, 22, "<stop stop-color=\"#ffe2ad\"/><stop offset=\"1\" stop-color=\"#f3b964\"/>")}</defs>'
        '<path fill="url(#paq-a)" d="M5 14.5l19 8.3V44L5 35.6z"/>'
        '<path fill="url(#paq-b)" d="M43 14.5l-19 8.3V44l19-8.4z"/>'
        '<path fill="url(#paq-c)" d="M24 6l19 8.5-19 8.3L5 14.5z"/>'
        '<path fill="#fff" fill-opacity=".75" d="M13.6 10.3l4.7-2.1 18.8 8.4-4.7 2.1z"/>'
        '<path fill="#fff" fill-opacity=".6" d="M32.4 18.7l4.7-2.1v7l-4.7 2.1z"/>'
    ),
    "menos": (
        f'<defs>{lineal("men-a", 5, 12, 33, 40, "<stop stop-color=\"#52d17c\"/><stop offset=\"1\" stop-color=\"#22918b\"/>")}</defs>'
        '<circle cx="24" cy="24" r="20" fill="url(#men-a)"/>'
        f'<path {BLANCO} stroke-width="3.2" d="M15 24h18"/>'
    ),
    "emergencia": (
        f'<defs>{lineal("eme-a", 14, 13, 34, 32, "<stop stop-color=\"#ff6b6b\"/><stop offset=\"1\" stop-color=\"#cf1b2b\"/>")}'
        f'{lineal("eme-b", 10, 31, 38, 39, "<stop stop-color=\"#5b6770\"/><stop offset=\"1\" stop-color=\"#2f3a42\"/>")}</defs>'
        '<circle cx="24" cy="24" r="22" fill="#fff"/>'
        '<path fill="url(#eme-a)" d="M14 31.5V24a10 10 0 0 1 20 0v7.5z"/>'
        '<path fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="2.4" stroke-linecap="round" d="M18.6 24.5a5.4 5.4 0 0 1 5.4-5.4"/>'
        '<rect x="10.5" y="31" width="27" height="7.5" rx="2.2" fill="url(#eme-b)"/>'
        '<path fill="none" stroke="#ffb300" stroke-width="3" stroke-linecap="round" d="M24 5.5v4.2M11.2 10.8l2.9 2.9M36.8 10.8l-2.9 2.9M5.8 22.5h4M38.2 22.5h4"/>'
    ),
}

# «personal» (personal de salud): la persona de Fluent con un estetoscopio propio.
ESTETOSCOPIO = (
    f'<defs>{lineal("est-a", 32, 35, 39, 42, "<stop stop-color=\"#ffffff\"/><stop offset=\"1\" stop-color=\"#aab6c0\"/>")}</defs>'
    '<path fill="none" stroke="#eef6ff" stroke-width="3" stroke-linecap="round" d="M17 28.4V32a7 7 0 0 0 14 0v-3.6"/>'
    '<path fill="none" stroke="#eef6ff" stroke-width="3" stroke-linecap="round" d="M31 32.5c0 3 1.1 4.5 3.1 5"/>'
    '<circle cx="35.4" cy="38.6" r="4.4" fill="url(#est-a)" stroke="#3d4852" stroke-width="1.6"/>'
)


def fluent(iconos, nombre, prefijo):
    """El dibujo de Fluent más grande que haya, con ids propios."""
    for tam in (48, 32, 28, 24, 20, 16):
        ic = iconos.get(f"{nombre}-{tam}")
        if ic:
            cuerpo = ic["body"]
            for i, viejo in enumerate(re.findall(r'id="([^"]+)"', cuerpo)):
                nuevo = f"{prefijo}-{i}"
                cuerpo = cuerpo.replace(f'id="{viejo}"', f'id="{nuevo}"').replace(f"url(#{viejo})", f"url(#{nuevo})")
            return cuerpo, ic.get("width", tam), ic.get("height", tam)
    raise SystemExit(f"Fluent Color no tiene «{nombre}»")


def main():
    iconos = json.load(open(sys.argv[1]))["icons"]
    simbolos = [(RAIZ / "scripts" / "iconos" / "logo.svg").read_text().strip()]
    for nombre, fuente in sorted(FLUENT.items()):
        cuerpo, w, h = fluent(iconos, fuente, f"f-{nombre}")
        simbolos.append(f'<symbol id="{nombre}" viewBox="0 0 {w} {h}">{cuerpo}</symbol>')
    persona, w, h = fluent(iconos, "person", "f-personal")
    simbolos.append(f'<symbol id="personal" viewBox="0 0 {w} {h}">{persona}{ESTETOSCOPIO}</symbol>')
    for nombre, cuerpo in sorted(PROPIOS.items()):
        simbolos.append(f'<symbol id="{nombre}" viewBox="0 0 48 48">{cuerpo}</symbol>')
    cabeza = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" aria-hidden="true" focusable="false">\n'
        "<!-- Iconos de la interfaz de Nepantla, a color. Archivo GENERADO por\n"
        "     scripts/iconos/sprite.py. La mayoría: Fluent UI System Icons (Color),\n"
        "     Microsoft Corporation, licencia MIT (LICENSE-fluent-color.txt). Los demás\n"
        "     y el logo: originales de Nepantla, CC BY 4.0. Ver docs/ATTRIBUTIONS.md.\n"
        "     Los pictogramas de contenido son imágenes en img/pictos/. -->\n"
    )
    salida = RAIZ / "frontend" / "icons" / "pictos.svg"
    salida.write_text(cabeza + "\n".join(simbolos) + "\n</svg>\n", encoding="utf-8")
    print(len(simbolos), "iconos ->", salida.relative_to(RAIZ), salida.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
