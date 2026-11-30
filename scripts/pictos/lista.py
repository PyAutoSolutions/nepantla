"""Qué pictogramas usa la app y cuáles están hechos.

  python3 scripts/pictos/lista.py usados
      Imprime, separados por espacios, los identificadores que la app usa
      (frases, opciones, escenarios, síntomas, y los que pide el código) y
      que tienen receta en dibujos.py. Sirve para: componer.py … $(lista.py usados)
      Si alguno de los datos no tiene receta, lo dice y sale con error.

  python3 scripts/pictos/lista.py datos
      Escribe frontend/js/pictos-datos.js con la lista de imágenes que hay en
      frontend/img/pictos/. dom.js la usa para saber cuáles son imágenes.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
FRONT = RAIZ / "frontend"


def de_los_datos():
    datos = json.loads((FRONT / "data" / "phrases.es.json").read_text(encoding="utf-8"))
    vistos = set()

    def recorrer(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "pictogram" and isinstance(v, str):
                    vistos.add(v)
                else:
                    recorrer(v)
        elif isinstance(o, list):
            for x in o:
                recorrer(x)

    recorrer(datos)
    return vistos


def del_codigo():
    """Nombres escritos en el código: icon("x"), iconName: "x", icon: "x" y
    las caritas de la escala de dolor (cara-0 a cara-5)."""
    vistos = {f"cara-{n}" for n in range(6)}
    for f in [*FRONT.glob("js/*.js"), FRONT / "app.js"]:
        texto = f.read_text(encoding="utf-8")
        for m in re.finditer(r"\bicon\(([^)]*)\)", texto):
            vistos |= set(re.findall(r'"([a-z0-9-]+)"', m.group(1)))
        vistos |= set(re.findall(r'\b(?:iconName|icon):\s*"([a-z0-9-]+)"', texto))
    return vistos


def recetas():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import dibujos  # noqa: PLC0415
    return set(dibujos.RECETAS)


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else "usados"
    if modo == "usados":
        hay = recetas()
        datos = de_los_datos()
        faltan = sorted(datos - hay)
        if faltan:
            print("Sin receta en dibujos.py:", " ".join(faltan), file=sys.stderr)
            sys.exit(1)
        print(" ".join(sorted(datos | (del_codigo() & hay))))
    elif modo == "datos":
        ids = sorted(p.stem for p in (FRONT / "img" / "pictos").glob("*.webp"))
        lineas = [
            "/* Pictogramas que son imágenes (frontend/img/pictos/ID.webp). Archivo",
            "   GENERADO por scripts/pictos/lista.py; no se edita a mano. Los demás",
            "   nombres son iconos de la interfaz, en icons/pictos.svg. */",
            "",
            "export const FOTOS = new Set([",
        ]
        fila = "  "
        for i in ids:
            pedazo = json.dumps(i) + ", "
            if len(fila) + len(pedazo) > 100:
                lineas.append(fila.rstrip())
                fila = "  "
            fila += pedazo
        if fila.strip():
            lineas.append(fila.rstrip())
        lineas.append("]);")
        (FRONT / "js" / "pictos-datos.js").write_text("\n".join(lineas) + "\n", encoding="utf-8")
        print(len(ids), "imágenes -> frontend/js/pictos-datos.js")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
