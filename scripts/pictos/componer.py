"""Arma los pictogramas a color: foto del cuerpo realista + dibujos encima +
ilustraciones médicas (Servier Medical Art y DBCLS, CC BY; algunas CC0).

Uso:
    python3 componer.py BASES ILUSTRACIONES SALIDA [id …]
      BASES          carpeta de tomas.py (fotos + tomas.json)
      ILUSTRACIONES  carpeta static/icons de bioicons (ver LEEME.md)
      SALIDA         carpeta donde quedan los .webp (frontend/img/pictos)
"""
import base64
import io
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capas import Lienzo  # noqa: E402

LADO = 256          # tamaño del lienzo
SALIDA_PX = 256     # tamaño del .webp


class Contexto:
    def __init__(self, bases, ilus):
        self.bases = Path(bases)
        self.ilus = Path(ilus)
        self.tomas = json.loads((self.bases / "tomas.json").read_text())
        self._cache = {}

    def foto(self, nombre):
        if nombre not in self._cache:
            self._cache[nombre] = Image.open(self.bases / f"{nombre}.png").convert("RGBA")
        return self._cache[nombre]

    def ilustracion(self, ruta, ancho, alto):
        """Ilustración SVG rasterizada (se usa ancho×2 para que quede nítida)."""
        clave = (ruta, ancho, alto)
        if clave not in self._cache:
            png = subprocess.run(["rsvg-convert", "-w", str(int(ancho * 2)), "-h", str(int(alto * 2)), "--keep-aspect-ratio",
                                  str(self.ilus / ruta)], capture_output=True, check=True).stdout
            self._cache[clave] = _sin_fondo(Image.open(io.BytesIO(png)).convert("RGBA"))
        return self._cache[clave]


def uri(img):
    b = io.BytesIO()
    img.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


class Picto:
    def __init__(self, ctx, pid):
        self.ctx = ctx
        self.id = pid
        self.c = Lienzo(LADO, LADO)
        self._t = None  # transformación base → lienzo
        self._puntos = {}

    # --- foto del cuerpo ---
    def foto(self, toma, centro=None, tam=512, en=(128, 128), voltear=False, girar=0,
             tintes=(), desvanecer=(), palido=0.0, amarillo=0.0, morado=0.0):
        img = self.ctx.foto(toma).copy()
        W, H = img.size
        puntos = dict(self.ctx.tomas[toma])
        if isinstance(centro, str):
            cx, cy = puntos[centro]
        elif centro is None:
            cx, cy = W / 2, H / 2
        else:
            cx, cy = centro
        # tintes sobre la piel (antes de recortar)
        if palido or amarillo or morado or tintes:
            img = _tintes(img, puntos, tintes, palido, amarillo, morado)
        esc = LADO / tam
        caja = (cx - tam / 2, cy - tam / 2, cx + tam / 2, cy + tam / 2)
        rec = img.crop(tuple(int(round(v)) for v in caja)).resize((LADO, LADO), Image.LANCZOS)
        if desvanecer:
            rec = _desvanecer(rec, desvanecer)
        if voltear:
            rec = rec.transpose(Image.FLIP_LEFT_RIGHT)
        if girar:
            rec = rec.rotate(girar, resample=Image.BICUBIC, expand=False)
        ox, oy = en[0] - LADO / 2, en[1] - LADO / 2

        def t(p):
            x = (p[0] - caja[0]) * esc
            y = (p[1] - caja[1]) * esc
            if voltear:
                x = LADO - x
            if girar:
                a = np.radians(-girar)
                dx, dy = x - LADO / 2, y - LADO / 2
                x, y = LADO / 2 + dx * np.cos(a) - dy * np.sin(a), LADO / 2 + dx * np.sin(a) + dy * np.cos(a)
            return (x + ox, y + oy)

        self._t = t
        self._puntos = puntos
        self.c.imagen(uri(rec), ox, oy, LADO, LADO, f'filter="{self.c.sombra(2.5, 3, 0.28)}"')
        return self

    def pegar(self, toma, centro, tam, x, y, s, girar=0, voltear=False):
        """Pone encima un recorte de otra foto del cuerpo (por ejemplo, una mano)."""
        img = self.ctx.foto(toma)
        cx, cy = self.ctx.tomas[toma][centro] if isinstance(centro, str) else centro
        rec = img.crop((int(cx - tam / 2), int(cy - tam / 2), int(cx + tam / 2), int(cy + tam / 2)))
        rec = rec.resize((int(s * 2), int(s * 2)), Image.LANCZOS)
        if voltear:
            rec = rec.transpose(Image.FLIP_LEFT_RIGHT)
        if girar:
            rec = rec.rotate(girar, resample=Image.BICUBIC, expand=False)
        self.c.imagen(uri(rec), x - s / 2, y - s / 2, s, s, f'filter="{self.c.sombra(2, 2.5, 0.3)}"')

    def P(self, nombre, dx=0, dy=0):
        x, y = self._t(self._puntos[nombre])
        return (x + dx, y + dy)

    # --- ilustraciones de bioicons ---
    def ilus(self, ruta, x, y, w, h=None, girar=0, voltear=False, sombra=True, viveza=1.0):
        h = h or w
        img = self.ctx.ilustracion(ruta, w, h)
        if viveza != 1.0:  # colores más vivos (las escenas de personas de DBCLS son muy pálidas)
            from PIL import ImageEnhance
            alfa = img.getchannel("A")
            img = ImageEnhance.Color(img.convert("RGB")).enhance(viveza).convert("RGBA")
            img.putalpha(alfa)
        if voltear:
            img = img.transpose(Image.FLIP_LEFT_RIGHT)
        extra = f'filter="{self.c.sombra(2, 2.2, 0.3)}"' if sombra else ""
        if girar:
            extra += f' transform="rotate({girar} {x:.1f} {y:.1f})"'
        self.c.imagen(uri(img), x - w / 2, y - h / 2, w, h, extra)

    def render(self):
        svg = self.c.svg()
        png = subprocess.run(["rsvg-convert", "-w", str(SALIDA_PX), "-h", str(SALIDA_PX)], input=svg.encode(),
                             capture_output=True, check=True).stdout
        return Image.open(io.BytesIO(png)).convert("RGBA")


def _sin_fondo(img):
    """Quita el fondo liso (blanco, crema o de color) que traen algunas ilustraciones."""
    from scipy import ndimage
    a = np.asarray(img).astype(np.int32)
    opaco = a[..., 3] > 200
    if not opaco.any():
        return img
    ys, xs = np.where(opaco)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    esquinas = [a[y0 + 2, x0 + 2], a[y0 + 2, x1 - 2], a[y1 - 2, x0 + 2], a[y1 - 2, x1 - 2]]
    if any(e[3] < 200 for e in esquinas):
        return img
    fondo = np.median(np.array([e[:3] for e in esquinas]), axis=0)
    if np.abs(np.array([e[:3] for e in esquinas]) - fondo).sum(axis=1).max() > 40:
        return img  # las esquinas no son de un mismo color: no hay fondo liso
    parecido = (np.abs(a[..., :3] - fondo).sum(axis=2) < 46) & opaco
    etiquetas, _n = ndimage.label(parecido)
    borde = set(np.unique(np.concatenate([etiquetas[y0], etiquetas[y1], etiquetas[:, x0], etiquetas[:, x1]]))) - {0}
    quitar = np.isin(etiquetas, list(borde))
    # el borde fino que dejan algunos dibujos alrededor del fondo
    marco = ndimage.binary_dilation(quitar, iterations=2) & ~ndimage.binary_erosion(opaco & ~quitar, iterations=1)
    out = a.copy()
    out[..., 3] = np.where(quitar | (marco & (np.abs(a[..., :3] - fondo).sum(axis=2) < 140)), 0, out[..., 3])
    return Image.fromarray(out.astype(np.uint8), "RGBA")


def _mascara_circulo(size, x, y, r, suave):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).ellipse((x - r, y - r, x + r, y + r), fill=255)
    return m.filter(ImageFilter.GaussianBlur(suave))


def _tintes(img, puntos, tintes, palido, amarillo, morado):
    arr = np.asarray(img).astype(np.float32) / 255
    rgb, a = arr[..., :3], arr[..., 3:]
    if palido:
        gris = rgb.mean(axis=2, keepdims=True)
        rgb = rgb * (1 - palido) + (gris * 0.4 + 0.6) * palido
    if amarillo:
        rgb = rgb * (1 - amarillo) + rgb * np.array([1.08, 0.98, 0.45]) * amarillo
    if morado:
        rgb = rgb * (1 - morado) + rgb * np.array([0.72, 0.62, 1.12]) * morado
    for nombre, radio, color, fuerza in tintes:
        x, y = puntos[nombre] if isinstance(nombre, str) else nombre
        m = np.asarray(_mascara_circulo(img.size, x, y, radio, radio * 0.45)).astype(np.float32)[..., None] / 255 * fuerza
        col = np.array([int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)])
        rgb = rgb * (1 - m) + (rgb * 0.45 + col * 0.55) * m
    out = np.concatenate([np.clip(rgb, 0, 1), a], axis=2)
    return Image.fromarray((out * 255).astype(np.uint8), "RGBA")


def _desvanecer(img, lados, frac=0.2):
    a = np.asarray(img.getchannel("A")).astype(np.float32)
    h, w = a.shape
    for lado in lados:
        n = int(h * frac) if lado in ("abajo", "arriba") else int(w * frac)
        ramp = np.linspace(0, 1, n)
        if lado == "abajo":
            a[h - n:, :] *= ramp[::-1][:, None]
        elif lado == "arriba":
            a[:n, :] *= ramp[:, None]
        elif lado == "izq":
            a[:, :n] *= ramp[None, :]
        elif lado == "der":
            a[:, w - n:] *= ramp[::-1][None, :]
    img = img.copy()
    img.putalpha(Image.fromarray(a.astype(np.uint8)))
    return img


def main():
    bases, ilus, salida = sys.argv[1:4]
    solo = set(sys.argv[4:])
    import dibujos
    ctx = Contexto(bases, ilus)
    out = Path(salida)
    out.mkdir(parents=True, exist_ok=True)
    hechos, fallas = [], []
    for pid, receta in dibujos.RECETAS.items():
        if solo and pid not in solo:
            continue
        p = Picto(ctx, pid)
        try:
            receta(p)
            img = p.render()
        except Exception as e:  # que una receta rota no detenga las demás
            fallas.append((pid, repr(e)))
            continue
        img.save(out / f"{pid}.webp", "WEBP", quality=80, method=6)
        hechos.append(pid)
    print(f"{len(hechos)} pictogramas; fallas: {len(fallas)}")
    for f in fallas:
        print("  FALLA", *f)


if __name__ == "__main__":
    main()
