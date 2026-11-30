"""Dibujos vectoriales que van encima de las fotos del cuerpo: dolor, calor,
frío, gotas, mareo, rayos, ardor, piquetes, ronchas, flechas…

Todo se dibuja aquí a mano en SVG (sin IA y sin emojis), con degradados y
contorno, en el mismo estilo para todos los pictogramas. Las coordenadas son
píxeles de un lienzo de 256 × 256.
"""
import math
import random

TINTA = "#2b2230"


class Lienzo:
    def __init__(self, w=256, h=256):
        self.w, self.h = w, h
        self.defs = []
        self.capas = []
        self.n = 0

    # --- utilidades ---
    def uid(self, p="g"):
        self.n += 1
        return f"{p}{self.n}"

    def add(self, s):
        self.capas.append(s)

    def lineal(self, colores, x1=0, y1=0, x2=0, y2=1):
        i = self.uid("l")
        stops = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in _stops(colores))
        self.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{stops}</linearGradient>')
        return f"url(#{i})"

    def radial(self, colores, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None):
        i = self.uid("r")
        stops = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in _stops(colores))
        f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
        self.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{f}>{stops}</radialGradient>')
        return f"url(#{i})"

    def sombra(self, d=2.5, blur=2.2, op=0.35):
        i = self.uid("f")
        self.defs.append(
            f'<filter id="{i}" x="-30%" y="-30%" width="160%" height="160%">'
            f'<feGaussianBlur in="SourceAlpha" stdDeviation="{blur}"/><feOffset dx="{d * 0.4}" dy="{d}" result="b"/>'
            f'<feComponentTransfer><feFuncA type="linear" slope="{op}"/></feComponentTransfer>'
            f'<feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
        return f"url(#{i})"

    def svg(self, fondo=""):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
                f'<defs>{"".join(self.defs)}</defs>{fondo}{"".join(self.capas)}</svg>')

    # --- imagen ---
    def imagen(self, href, x, y, w, h, extra=""):
        self.add(f'<image xlink:href="{href}" href="{href}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                 f'preserveAspectRatio="xMidYMid meet" {extra}/>')

    # --- dolor ---
    def dolor(self, x, y, r=34, fuerte=False):
        """Brillo rojo y una estrella de dolor con picos."""
        g = self.radial([(0, "#ff3b2f", 0.62 if fuerte else 0.5), (0.55, "#ff5a3c", 0.28), (1, "#ff5a3c", 0)])
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.35:.1f}" fill="{g}"/>')
        n = 11
        pts = []
        rnd = random.Random(int(x * 7 + y * 13))
        for i in range(2 * n):
            a = math.pi * i / n - math.pi / 2
            rr = (r * (0.78 + 0.12 * rnd.random())) if i % 2 == 0 else r * 0.42
            pts.append(f"{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}")
        fill = self.lineal([(0, "#ffd54f", 1), (0.45, "#ff7a2f", 1), (1, "#d81b1b", 1)], 0.2, 0, 0.8, 1)
        self.add(f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#fff" stroke-width="3.2" '
                 f'stroke-linejoin="round" opacity="0.96" filter="{self.sombra(1.5, 1.6, 0.3)}"/>')
        self.add(f'<polygon points="{" ".join(pts)}" fill="none" stroke="#8e0f0f" stroke-width="1.1" stroke-linejoin="round" opacity="0.7"/>')

    def brillo(self, x, y, r, color="#ff3b2f", op=0.55):
        g = self.radial([(0, color, op), (0.6, color, op * 0.45), (1, color, 0)])
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r:.1f}" fill="{g}"/>')

    def elipse_tinte(self, x, y, rx, ry, color, op=0.45, ang=0):
        g = self.radial([(0, color, op), (0.7, color, op * 0.6), (1, color, 0)])
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{g}" transform="rotate({ang} {x:.1f} {y:.1f})"/>')

    # --- calor, frío, sudor ---
    def calor(self, x, y, w=60, h=46, n=3):
        stroke = self.lineal([(0, "#ffca28", 1), (1, "#e53935", 1)], 0, 1, 0, 0)
        for i in range(n):
            cx = x - w / 2 + w * (i + 0.5) / n
            d = f"M{cx:.1f} {y + h / 2:.1f} c{-10:.1f} {-h * 0.2:.1f} {10:.1f} {-h * 0.3:.1f} 0 {-h * 0.5:.1f} s{10:.1f} {-h * 0.3:.1f} 0 {-h * 0.5:.1f}"
            self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="0.85"/>')
            self.add(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="5" stroke-linecap="round"/>')

    def copo(self, x, y, r=16, color="#29b6f6"):
        s = []
        for k in range(6):
            a = math.pi / 3 * k
            ex, ey = x + r * math.cos(a), y + r * math.sin(a)
            s.append(f"M{x:.1f} {y:.1f}L{ex:.1f} {ey:.1f}")
            for t in (0.55,):
                bx, by = x + r * t * math.cos(a), y + r * t * math.sin(a)
                for da in (0.6, -0.6):
                    s.append(f"M{bx:.1f} {by:.1f}l{r * 0.32 * math.cos(a + da):.1f} {r * 0.32 * math.sin(a + da):.1f}")
        d = "".join(s)
        self.add(f'<path d="{d}" stroke="#fff" stroke-width="{r * 0.36:.1f}" stroke-linecap="round" fill="none"/>')
        self.add(f'<path d="{d}" stroke="{color}" stroke-width="{r * 0.17:.1f}" stroke-linecap="round" fill="none"/>')

    def temblor(self, x, y, w=120, h=60, color="#1e88e5"):
        for lado in (-1, 1):
            for i in range(3):
                ox = x + lado * (w / 2 + i * 9)
                rr = h / 2 - i * 4
                d = f"M{ox:.1f} {y - rr:.1f} q{lado * 10:.1f} {rr:.1f} 0 {2 * rr:.1f}"
                self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
                self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3.6" stroke-linecap="round"/>')

    def gota(self, x, y, r=10, color="#4fc3f7", ang=0, borde=None):
        """Gota con brillo. (x, y) es el centro de la parte redonda."""
        claro = _mezcla(color, "#ffffff", 0.55)
        oscuro = borde or _mezcla(color, "#000000", 0.45)
        fill = self.radial([(0, claro, 1), (1, color, 1)], 0.35, 0.6, 0.75)
        d = (f"M{x:.1f} {y - 2.1 * r:.1f} C{x + 0.35 * r:.1f} {y - 1.3 * r:.1f} {x + r:.1f} {y - 0.6 * r:.1f} {x + r:.1f} {y:.1f} "
             f"A{r:.1f} {r:.1f} 0 1 1 {x - r:.1f} {y:.1f} C{x - r:.1f} {y - 0.6 * r:.1f} {x - 0.35 * r:.1f} {y - 1.3 * r:.1f} {x:.1f} {y - 2.1 * r:.1f}Z")
        self.add(f'<g transform="rotate({ang} {x:.1f} {y:.1f})"><path d="{d}" fill="{fill}" stroke="{oscuro}" stroke-width="{max(1.2, r * 0.14):.1f}"/>'
                 f'<ellipse cx="{x - 0.35 * r:.1f}" cy="{y - 0.25 * r:.1f}" rx="{0.22 * r:.1f}" ry="{0.34 * r:.1f}" fill="#fff" opacity="0.8"/></g>')

    def gotas(self, puntos, r=9, color="#4fc3f7", ang=0):
        for p in puntos:
            self.gota(p[0], p[1], r, color, ang)

    # --- mareo, sueño ---
    def espiral(self, x, y, r=30, color="#7e57c2"):
        pts = []
        for i in range(70):
            t = i / 69 * 3.2 * math.pi
            rr = r * (0.12 + 0.88 * i / 69)
            pts.append(f"{x + rr * math.cos(t):.1f},{y + rr * 0.62 * math.sin(t):.1f}")
        d = "M" + " L".join(pts)
        self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity="0.85"/>')
        st = self.lineal([(0, "#b39ddb", 1), (1, color, 1)], 0, 0, 1, 0)
        self.add(f'<path d="{d}" fill="none" stroke="{st}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
        for dx, dy, s in ((r * 1.25, -r * 0.4, 7), (-r * 1.2, -r * 0.55, 6), (r * 0.6, -r * 0.95, 5)):
            self.estrella(x + dx, y + dy, s, "#ffca28")

    def estrella(self, x, y, s=7, color="#ffca28"):
        d = (f"M{x:.1f} {y - s:.1f} Q{x + 0.18 * s:.1f} {y - 0.18 * s:.1f} {x + s:.1f} {y:.1f} Q{x + 0.18 * s:.1f} {y + 0.18 * s:.1f} {x:.1f} {y + s:.1f} "
             f"Q{x - 0.18 * s:.1f} {y + 0.18 * s:.1f} {x - s:.1f} {y:.1f} Q{x - 0.18 * s:.1f} {y - 0.18 * s:.1f} {x:.1f} {y - s:.1f}Z")
        self.add(f'<path d="{d}" fill="{color}" stroke="#fff" stroke-width="1.6"/>')

    def zzz(self, x, y, s=22, color="#3949ab"):
        for i, k in enumerate((1.0, 0.75, 0.55)):
            xx, yy, t = x + i * s * 0.7, y - i * s * 0.75, s * k
            d = f"M{xx:.1f} {yy:.1f}h{t:.1f}l{-t:.1f} {t:.1f}h{t:.1f}"
            self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{t * 0.42:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
            self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{t * 0.2:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')

    # --- sensaciones del dolor ---
    def rayo(self, x, y, s=26, ang=0):
        p = [(-0.15, -1), (0.45, -1), (0.12, -0.15), (0.5, -0.15), (-0.25, 1), (-0.02, 0.1), (-0.42, 0.1)]
        pts = " ".join(f"{x + s * a:.1f},{y + s * b:.1f}" for a, b in p)
        fill = self.lineal([(0, "#fff59d", 1), (1, "#ffb300", 1)])
        self.add(f'<g transform="rotate({ang} {x:.1f} {y:.1f})"><polygon points="{pts}" fill="{fill}" stroke="#e65100" stroke-width="2.2" '
                 f'stroke-linejoin="round" filter="{self.sombra(1.5, 1.4, 0.3)}"/></g>')

    def llama(self, x, y, s=26):
        """Llama con base en (x, y)."""
        out = self.lineal([(0, "#ffeb3b", 1), (0.45, "#ff9800", 1), (1, "#e53935", 1)], 0, 1, 0, 0)
        inn = self.lineal([(0, "#fffde7", 1), (1, "#ffd54f", 1)], 0, 1, 0, 0)
        d = (f"M{x:.1f} {y:.1f} C{x - s * 0.75:.1f} {y:.1f} {x - s * 0.85:.1f} {y - s * 0.75:.1f} {x - s * 0.35:.1f} {y - s * 1.2:.1f} "
             f"C{x - s * 0.3:.1f} {y - s * 0.85:.1f} {x - s * 0.1:.1f} {y - s * 0.8:.1f} {x:.1f} {y - s * 0.95:.1f} "
             f"C{x + s * 0.05:.1f} {y - s * 1.35:.1f} {x + s * 0.2:.1f} {y - s * 1.6:.1f} {x + s * 0.12:.1f} {y - s * 1.9:.1f} "
             f"C{x + s * 0.75:.1f} {y - s * 1.45:.1f} {x + s * 0.85:.1f} {y - s * 0.4:.1f} {x:.1f} {y:.1f}Z")
        di = (f"M{x:.1f} {y - s * 0.08:.1f} C{x - s * 0.35:.1f} {y - s * 0.1:.1f} {x - s * 0.38:.1f} {y - s * 0.55:.1f} {x - s * 0.05:.1f} {y - s * 0.85:.1f} "
              f"C{x:.1f} {y - s * 0.62:.1f} {x + s * 0.15:.1f} {y - s * 0.6:.1f} {x + s * 0.12:.1f} {y - s * 0.95:.1f} "
              f"C{x + s * 0.42:.1f} {y - s * 0.6:.1f} {x + s * 0.4:.1f} {y - s * 0.12:.1f} {x:.1f} {y - s * 0.08:.1f}Z")
        self.add(f'<path d="{d}" fill="{out}" stroke="#bf360c" stroke-width="1.8" filter="{self.sombra(1.5, 1.6, 0.3)}"/>')
        self.add(f'<path d="{di}" fill="{inn}"/>')

    def alfiler(self, x, y, largo=40, ang=-40):
        """Alfiler que se clava en (x, y)."""
        a = math.radians(ang)
        hx, hy = x - largo * math.cos(a), y - largo * math.sin(a)
        metal = self.lineal([(0, "#eceff1", 1), (1, "#78909c", 1)], 0, 0, 1, 1)
        self.add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#455a64" stroke-width="4.2" stroke-linecap="round"/>')
        self.add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{metal}" stroke-width="2.4" stroke-linecap="round"/>')
        bola = self.radial([(0, "#ff8a80", 1), (1, "#c62828", 1)], 0.35, 0.35, 0.7)
        self.add(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="7.5" fill="{bola}" stroke="#7f0000" stroke-width="1.4"/>'
                 f'<circle cx="{hx - 2.3:.1f}" cy="{hy - 2.3:.1f}" r="2.2" fill="#fff" opacity="0.8"/>')
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#d32f2f" opacity="0.8"/>')

    def pulso(self, x, y, r=22, color="#e53935"):
        for i, k in enumerate((1.0, 1.55, 2.1)):
            op = 0.95 - i * 0.28
            self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * k:.1f}" fill="none" stroke="#fff" stroke-width="7" opacity="{op * 0.8:.2f}"/>')
            self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * k:.1f}" fill="none" stroke="{color}" stroke-width="3.6" opacity="{op:.2f}"/>')

    def flecha(self, x1, y1, x2, y2, color="#e53935", ancho=7, curva=0.0, punta=1.0):
        """Flecha gruesa con punta, opcionalmente curva."""
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        cx, cy = mx + nx * curva * L, my + ny * curva * L
        # dirección final para la punta
        tx, ty = x2 - cx, y2 - cy
        tl = math.hypot(tx, ty) or 1
        tx, ty = tx / tl, ty / tl
        hl = ancho * 2.4 * punta
        bx, by = x2 - tx * hl, y2 - ty * hl
        d = f"M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {bx:.1f} {by:.1f}"
        pa = f"{x2:.1f},{y2:.1f} {bx - ty * hl * 0.6:.1f},{by + tx * hl * 0.6:.1f} {bx + ty * hl * 0.6:.1f},{by - tx * hl * 0.6:.1f}"
        osc = _mezcla(color, "#000000", 0.35)
        self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{ancho + 5}" stroke-linecap="round"/>'
                 f'<polygon points="{pa}" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>')
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round"/>'
                 f'<polygon points="{pa}" fill="{color}" stroke="{osc}" stroke-width="1.2" stroke-linejoin="round"/>')

    def apretar(self, x, y, w=90, color="#c62828"):
        for lado in (-1, 1):
            self.flecha(x + lado * (w / 2 + 26), y, x + lado * (w / 2 - 4), y, color, 8)
        self.flecha(x, y - w / 2 - 26, x, y - w / 2 + 2, color, 8)

    def retortijon(self, x, y, r=26, color="#e65100"):
        # dos flechas curvas que giran: «se retuerce»
        for k in (0, 1):
            a0 = math.pi * k + 0.3
            a1 = a0 + 2.3
            p0 = (x + r * math.cos(a0), y + r * math.sin(a0) * 0.75)
            p1 = (x + r * math.cos(a1), y + r * math.sin(a1) * 0.75)
            self.flecha(p0[0], p0[1], p1[0], p1[1], color, 6, curva=-0.55, punta=0.8)

    def hormigueo(self, x, y, w=80, h=60, n=16, semilla=3):
        rnd = random.Random(semilla)
        for _ in range(n):
            px, py = x + (rnd.random() - 0.5) * w, y + (rnd.random() - 0.5) * h
            s = 3 + rnd.random() * 3.5
            self.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{s + 1.6:.1f}" fill="#fff" opacity="0.85"/>')
            self.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{s:.1f}" fill="{"#ffb300" if rnd.random() < 0.6 else "#ff7043"}"/>')
            if rnd.random() < 0.45:
                self.add(f'<path d="M{px - s * 2:.1f} {py:.1f}h{s * 4:.1f}M{px:.1f} {py - s * 2:.1f}v{s * 4:.1f}" stroke="#ffd54f" stroke-width="1.6" stroke-linecap="round"/>')

    def rasguno(self, x, y, l=50, n=3, ang=-30, color="#d84343"):
        a = math.radians(ang)
        for i in range(n):
            off = (i - (n - 1) / 2) * 11
            ox, oy = x - math.sin(a) * off, y + math.cos(a) * off
            x1, y1 = ox - math.cos(a) * l / 2, oy - math.sin(a) * l / 2
            x2, y2 = ox + math.cos(a) * l / 2, oy + math.sin(a) * l / 2
            self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="0.7"/>')
            self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="3.6" stroke-linecap="round"/>')

    # --- piel ---
    def ronchas(self, x, y, w=80, h=60, n=9, color="#ef5350", r=(7, 12), semilla=5):
        rnd = random.Random(semilla)
        for _ in range(n):
            px, py = x + (rnd.random() - 0.5) * w, y + (rnd.random() - 0.5) * h
            rr = r[0] + rnd.random() * (r[1] - r[0])
            g = self.radial([(0, _mezcla(color, "#ffffff", 0.45), 1), (0.6, color, 0.95), (1, color, 0.25)], 0.45, 0.4, 0.6)
            self.add(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{rr:.1f}" ry="{rr * 0.85:.1f}" fill="{g}"/>')

    def puntitos(self, x, y, w=80, h=60, n=40, color="#b71c1c", semilla=7):
        rnd = random.Random(semilla)
        for _ in range(n):
            px, py = x + (rnd.random() - 0.5) * w, y + (rnd.random() - 0.5) * h
            self.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{1.6 + rnd.random() * 1.6:.1f}" fill="{color}" opacity="0.9"/>')

    def moreton(self, x, y, r=28):
        g = self.radial([(0, "#4a148c", 0.85), (0.45, "#7b1fa2", 0.6), (0.75, "#9e9d24", 0.35), (1, "#c0ca33", 0)])
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.8:.1f}" fill="{g}"/>')

    def herida(self, x, y, l=60, ang=-25):
        a = math.radians(ang)
        x1, y1 = x - math.cos(a) * l / 2, y - math.sin(a) * l / 2
        x2, y2 = x + math.cos(a) * l / 2, y + math.sin(a) * l / 2
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ff8a80" stroke-width="11" stroke-linecap="round" opacity="0.65"/>')
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#b71c1c" stroke-width="5" stroke-linecap="round"/>')
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4a0000" stroke-width="1.6" stroke-linecap="round"/>')
        self.gota(x + 6, y + 20, 6.5, "#d32f2f")
        self.gota(x - 12, y + 12, 5, "#d32f2f")

    def quemadura(self, x, y, r=34):
        g = self.radial([(0, "#c62828", 0.85), (0.6, "#ef5350", 0.55), (1, "#ff8a65", 0)])
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.78:.1f}" fill="{g}"/>')
        self.ampolla(x - r * 0.3, y - r * 0.1, r * 0.28)
        self.ampolla(x + r * 0.32, y + r * 0.2, r * 0.22)

    def ampolla(self, x, y, r=14):
        g = self.radial([(0, "#ffffff", 0.95), (0.6, "#fff3cd", 0.85), (1, "#f6c27a", 0.9)], 0.38, 0.35, 0.7)
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.82:.1f}" fill="{g}" stroke="#c98a3a" stroke-width="1.4"/>'
                 f'<ellipse cx="{x - r * 0.35:.1f}" cy="{y - r * 0.3:.1f}" rx="{r * 0.25:.1f}" ry="{r * 0.16:.1f}" fill="#fff"/>')

    def bulto(self, x, y, r=18, color="#b9785a"):
        g = self.radial([(0, _mezcla(color, "#ffffff", 0.35), 1), (0.7, color, 1), (1, _mezcla(color, "#000000", 0.35), 1)], 0.38, 0.35, 0.7)
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.85:.1f}" fill="{g}" filter="{self.sombra(2, 2, 0.35)}"/>')

    def pus(self, x, y, r=14):
        g = self.radial([(0, "#fffde7", 1), (0.5, "#f0e04a", 1), (1, "#c0a020", 1)], 0.4, 0.35, 0.7)
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.85:.1f}" fill="#e57373" opacity="0.7"/>'
                 f'<ellipse cx="{x:.1f}" cy="{y - 1:.1f}" rx="{r * 0.62:.1f}" ry="{r * 0.55:.1f}" fill="{g}" stroke="#a08a10" stroke-width="1.2"/>')

    def hinchazon(self, x, y, w=90, h=70, color="#ef6c00"):
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w / 2:.1f}" ry="{h / 2:.1f}" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="10 7" opacity="0.9"/>')
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w / 2:.1f}" ry="{h / 2:.1f}" fill="none" stroke="{color}" stroke-width="3.6" stroke-dasharray="10 7"/>')
        for a in (0, 90, 180, 270):
            ra = math.radians(a)
            sx, sy = x + (w / 2 + 4) * math.cos(ra), y + (h / 2 + 4) * math.sin(ra)
            ex, ey = x + (w / 2 + 24) * math.cos(ra), y + (h / 2 + 24) * math.sin(ra)
            self.flecha(sx, sy, ex, ey, color, 5)

    # --- marcas ---
    def no(self, x, y, r=30):
        """Señal de «no»: círculo rojo con diagonal."""
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="#fff" stroke-width="{r * 0.42:.1f}"/>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="#d32f2f" stroke-width="{r * 0.26:.1f}"/>'
                 f'<line x1="{x - r * 0.7:.1f}" y1="{y + r * 0.7:.1f}" x2="{x + r * 0.7:.1f}" y2="{y - r * 0.7:.1f}" stroke="#d32f2f" stroke-width="{r * 0.26:.1f}" stroke-linecap="round"/>')

    def palomita(self, x, y, r=30, color="#2e7d32"):
        g = self.radial([(0, _mezcla(color, "#ffffff", 0.35), 1), (1, color, 1)], 0.35, 0.3, 0.8)
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{g}" stroke="#fff" stroke-width="3.5" filter="{self.sombra(2, 2, 0.35)}"/>'
                 f'<path d="M{x - r * 0.48:.1f} {y + r * 0.02:.1f}l{r * 0.32:.1f} {r * 0.34:.1f}l{r * 0.62:.1f} {-r * 0.66:.1f}" fill="none" stroke="#fff" stroke-width="{r * 0.2:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

    def tache(self, x, y, r=30, color="#c62828"):
        g = self.radial([(0, _mezcla(color, "#ffffff", 0.35), 1), (1, color, 1)], 0.35, 0.3, 0.8)
        k = r * 0.38
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{g}" stroke="#fff" stroke-width="3.5" filter="{self.sombra(2, 2, 0.35)}"/>'
                 f'<path d="M{x - k:.1f} {y - k:.1f}L{x + k:.1f} {y + k:.1f}M{x + k:.1f} {y - k:.1f}L{x - k:.1f} {y + k:.1f}" stroke="#fff" stroke-width="{r * 0.2:.1f}" stroke-linecap="round"/>')

    def pregunta(self, x, y, r=30, color="#5e35b1"):
        g = self.radial([(0, _mezcla(color, "#ffffff", 0.35), 1), (1, color, 1)], 0.35, 0.3, 0.8)
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{g}" stroke="#fff" stroke-width="3.5" filter="{self.sombra(2, 2, 0.35)}"/>'
                 f'<text x="{x:.1f}" y="{y + r * 0.42:.1f}" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="{r * 1.3:.1f}" fill="#fff" text-anchor="middle">?</text>')

    def numero(self, x, y, texto, r=20, color="#1f2a6b"):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" stroke="#fff" stroke-width="3"/>'
                 f'<text x="{x:.1f}" y="{y + r * 0.42:.1f}" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="{r * 1.15:.1f}" fill="#fff" text-anchor="middle">{texto}</text>')

    # --- tiempo ---
    def reloj(self, x, y, r=34, fraccion=0.25, color="#1e88e5"):
        cara = self.radial([(0, "#ffffff", 1), (1, "#e3f2fd", 1)])
        aro = self.lineal([(0, _mezcla(color, "#ffffff", 0.3), 1), (1, _mezcla(color, "#000000", 0.25), 1)])
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{cara}" stroke="{aro}" stroke-width="{r * 0.16:.1f}" filter="{self.sombra(2, 2, 0.3)}"/>')
        if fraccion > 0:
            a = 2 * math.pi * min(fraccion, 0.999)
            ex, ey = x + r * 0.78 * math.sin(a), y - r * 0.78 * math.cos(a)
            big = 1 if fraccion > 0.5 else 0
            self.add(f'<path d="M{x:.1f} {y:.1f}V{y - r * 0.78:.1f}A{r * 0.78:.1f} {r * 0.78:.1f} 0 {big} 1 {ex:.1f} {ey:.1f}Z" fill="#ffca28" opacity="0.75"/>')
        for k in range(12):
            a = math.pi / 6 * k
            self.add(f'<line x1="{x + r * 0.68 * math.sin(a):.1f}" y1="{y - r * 0.68 * math.cos(a):.1f}" x2="{x + r * 0.8 * math.sin(a):.1f}" y2="{y - r * 0.8 * math.cos(a):.1f}" stroke="#37474f" stroke-width="2" stroke-linecap="round"/>')
        self.add(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y - r * 0.6:.1f}" stroke="#263238" stroke-width="3.4" stroke-linecap="round"/>'
                 f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + r * 0.42:.1f}" y2="{y + r * 0.12:.1f}" stroke="#263238" stroke-width="3.4" stroke-linecap="round"/>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#e53935"/>')

    def calendario(self, x, y, s=70, marcas=0, texto=None):
        w, h = s, s * 0.9
        x0, y0 = x - w / 2, y - h / 2
        hoja = self.lineal([(0, "#ffffff", 1), (1, "#eceff1", 1)])
        self.add(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{s * 0.1:.1f}" fill="{hoja}" stroke="#90a4ae" stroke-width="2" filter="{self.sombra(2, 2, 0.3)}"/>')
        rojo = self.lineal([(0, "#ef5350", 1), (1, "#c62828", 1)])
        self.add(f'<path d="M{x0:.1f} {y0 + s * 0.1:.1f}a{s * 0.1:.1f} {s * 0.1:.1f} 0 0 1 {s * 0.1:.1f} {-s * 0.1:.1f}h{w - s * 0.2:.1f}a{s * 0.1:.1f} {s * 0.1:.1f} 0 0 1 {s * 0.1:.1f} {s * 0.1:.1f}v{h * 0.16:.1f}h{-w:.1f}z" fill="{rojo}"/>')
        for i in (0.28, 0.72):
            self.add(f'<rect x="{x0 + w * i - 3:.1f}" y="{y0 - 6:.1f}" width="6" height="14" rx="3" fill="#546e7a"/>')
        cols, filas = 5, 3
        for f in range(filas):
            for c in range(cols):
                k = f * cols + c
                cx = x0 + w * (0.14 + 0.18 * c)
                cy = y0 + h * (0.42 + 0.2 * f)
                color = "#ffca28" if k < marcas else "#cfd8dc"
                self.add(f'<rect x="{cx - 4.5:.1f}" y="{cy - 4.5:.1f}" width="9" height="9" rx="2" fill="{color}"/>')
        if texto:
            self.add(f'<text x="{x:.1f}" y="{y0 + h * 0.86:.1f}" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="{s * 0.26:.1f}" fill="#1f2a6b" text-anchor="middle">{texto}</text>')

    def luna(self, x, y, r=26):
        g = self.lineal([(0, "#fff59d", 1), (1, "#fbc02d", 1)])
        self.add(f'<path d="M{x + r * 0.3:.1f} {y - r:.1f}A{r:.1f} {r:.1f} 0 1 0 {x + r:.1f} {y + r * 0.35:.1f}A{r * 0.8:.1f} {r * 0.8:.1f} 0 0 1 {x + r * 0.3:.1f} {y - r:.1f}Z" fill="{g}" stroke="#f9a825" stroke-width="2" filter="{self.sombra(2, 2, 0.3)}"/>')
        self.estrella(x + r * 1.2, y - r * 0.9, 6, "#fff176")
        self.estrella(x + r * 1.5, y + r * 0.1, 4.5, "#fff176")

    def sol(self, x, y, r=22):
        g = self.radial([(0, "#fff59d", 1), (1, "#ffb300", 1)])
        for k in range(12):
            a = math.pi / 6 * k
            self.add(f'<line x1="{x + r * 1.2 * math.cos(a):.1f}" y1="{y + r * 1.2 * math.sin(a):.1f}" x2="{x + r * 1.65 * math.cos(a):.1f}" y2="{y + r * 1.65 * math.sin(a):.1f}" stroke="#ffa000" stroke-width="4" stroke-linecap="round"/>')
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{g}" stroke="#ff8f00" stroke-width="2"/>')

    # --- corazón y aire ---
    def corazon(self, x, y, s=30, color="#e53935"):
        g = self.radial([(0, _mezcla(color, "#ffffff", 0.45), 1), (1, color, 1)], 0.35, 0.3, 0.8)
        d = (f"M{x:.1f} {y + s * 0.85:.1f} C{x - s * 1.25:.1f} {y + s * 0.05:.1f} {x - s * 0.95:.1f} {y - s * 0.95:.1f} {x:.1f} {y - s * 0.38:.1f} "
             f"C{x + s * 0.95:.1f} {y - s * 0.95:.1f} {x + s * 1.25:.1f} {y + s * 0.05:.1f} {x:.1f} {y + s * 0.85:.1f}Z")
        self.add(f'<path d="{d}" fill="{g}" stroke="#8e0000" stroke-width="2" filter="{self.sombra(2, 2, 0.35)}"/>'
                 f'<ellipse cx="{x - s * 0.45:.1f}" cy="{y - s * 0.3:.1f}" rx="{s * 0.16:.1f}" ry="{s * 0.1:.1f}" fill="#fff" opacity="0.75" transform="rotate(-35 {x - s * 0.45:.1f} {y - s * 0.3:.1f})"/>')

    def ecg(self, x, y, w=110, color="#d81b60"):
        p = [(-0.5, 0), (-0.2, 0), (-0.13, -0.1), (-0.06, 0), (0, 0), (0.04, 0.12), (0.09, -0.55), (0.14, 0.3), (0.19, 0), (0.3, 0), (0.37, -0.12), (0.44, 0), (0.5, 0)]
        d = "M" + " L".join(f"{x + w * a:.1f},{y + w * b * 0.6:.1f}" for a, b in p)
        self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="{color}" stroke-width="4.4" stroke-linejoin="round" stroke-linecap="round"/>')

    def aire(self, x, y, w=70, color="#29b6f6", n=3):
        for i in range(n):
            yy = y + (i - (n - 1) / 2) * 15
            d = f"M{x - w / 2:.1f} {yy:.1f} h{w * 0.6:.1f} c{w * 0.25:.1f} 0 {w * 0.25:.1f} -16 {w * 0.08:.1f} -16"
            self.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
                     f'<path d="{d}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round"/>')

    # --- tos, estornudo, vómito ---
    def nube(self, x, y, s=40, color="#e3f2fd", borde="#90a4ae"):
        g = self.radial([(0, "#ffffff", 1), (1, color, 1)], 0.4, 0.35, 0.8)
        circ = [(-0.55, 0.1, 0.42), (-0.15, -0.25, 0.5), (0.35, -0.15, 0.45), (0.65, 0.15, 0.35), (0.1, 0.2, 0.45)]
        sombra = self.sombra(2, 2, 0.25)
        partes = "".join(f'<circle cx="{x + a * s:.1f}" cy="{y + b * s:.1f}" r="{r * s:.1f}"/>' for a, b, r in circ)
        self.add(f'<g fill="{borde}" filter="{sombra}">{"".join(f"<circle cx=\"{x + a * s:.1f}\" cy=\"{y + b * s:.1f}\" r=\"{r * s + 2:.1f}\"/>" for a, b, r in circ)}</g>')
        self.add(f'<g fill="{g}">{partes}</g>')

    def rocio(self, x, y, ang=180, largo=60, n=9, color="#4fc3f7", semilla=2):
        rnd = random.Random(semilla)
        for i in range(n):
            a = math.radians(ang + (rnd.random() - 0.5) * 50)
            d = 14 + rnd.random() * largo
            self.gota(x + d * math.cos(a), y + d * math.sin(a), 3.2 + rnd.random() * 2.5, color, ang=math.degrees(a) - 90 + 180)

    def chorro(self, x1, y1, x2, y2, color="#c0b020", ancho=16, curva=-0.25):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        cx, cy = mx - dy / L * curva * L, my + dx / L * curva * L
        d = f"M{x1:.1f} {y1:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}"
        g = self.lineal([(0, _mezcla(color, "#ffffff", 0.3), 1), (1, color, 1)], 0, 0, 1, 1)
        self.add(f'<path d="{d}" fill="none" stroke="{_mezcla(color, "#000000", 0.35)}" stroke-width="{ancho + 3}" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="{g}" stroke-width="{ancho}" stroke-linecap="round"/>')
        for k in range(4):
            self.gota(x2 + (k - 1.5) * ancho * 0.9, y2 + ancho * 1.2 + (k % 2) * 6, ancho * 0.38, color)

    # --- objetos dibujados a mano ---
    def termometro(self, x, y, s=70, ang=35, alto=0.8):
        """Termómetro con el bulbo en (x, y) e inclinado `ang` grados."""
        w = s * 0.17
        vid = self.lineal([(0, "#ffffff", 0.95), (0.5, "#e3f2fd", 0.9), (1, "#b0bec5", 0.95)], 0, 0, 1, 0)
        rojo = self.lineal([(0, "#ff8a80", 1), (1, "#c62828", 1)], 0, 0, 1, 0)
        g = f'<g transform="rotate({ang} {x:.1f} {y:.1f})" filter="{self.sombra(2, 2, 0.3)}">'
        g += f'<rect x="{x - w / 2:.1f}" y="{y - s:.1f}" width="{w:.1f}" height="{s:.1f}" rx="{w / 2:.1f}" fill="{vid}" stroke="#78909c" stroke-width="1.8"/>'
        g += f'<rect x="{x - w * 0.2:.1f}" y="{y - s * alto:.1f}" width="{w * 0.4:.1f}" height="{s * alto:.1f}" rx="{w * 0.2:.1f}" fill="{rojo}"/>'
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w * 0.95:.1f}" fill="{rojo}" stroke="#8e0000" stroke-width="1.6"/>'
        for k in range(5):
            yy = y - s * (0.3 + 0.13 * k)
            g += f'<line x1="{x + w * 0.05:.1f}" y1="{yy:.1f}" x2="{x + w * 0.42:.1f}" y2="{yy:.1f}" stroke="#546e7a" stroke-width="1.3"/>'
        g += f'<rect x="{x - w * 0.36:.1f}" y="{y - s * 0.95:.1f}" width="{w * 0.18:.1f}" height="{s * 0.6:.1f}" rx="{w * 0.09:.1f}" fill="#fff" opacity="0.7"/></g>'
        self.add(g)

    def vaso(self, x, y, s=60, liquido="#ffe082", nivel=0.65):
        """Vaso de vidrio con líquido; (x, y) es el centro."""
        w, h = s * 0.62, s
        x0, y0 = x - w / 2, y - h / 2
        liq = self.lineal([(0, _mezcla(liquido, "#ffffff", 0.25), 1), (1, liquido, 1)], 0, 0, 1, 0)
        top = y0 + h * (1 - nivel)
        self.add(f'<path d="M{x0 + w * 0.04 + (top - y0) / h * w * 0.08:.1f} {top:.1f}H{x0 + w * 0.96 - (top - y0) / h * w * 0.08:.1f}L{x0 + w * 0.88:.1f} {y0 + h:.1f}H{x0 + w * 0.12:.1f}Z" fill="{liq}"/>')
        self.add(f'<path d="M{x0:.1f} {y0:.1f}H{x0 + w:.1f}L{x0 + w * 0.88:.1f} {y0 + h:.1f}H{x0 + w * 0.12:.1f}Z" fill="#e3f2fd" fill-opacity="0.25" stroke="#78909c" stroke-width="2.4" stroke-linejoin="round" filter="{self.sombra(2, 2, 0.25)}"/>'
                 f'<path d="M{x0 + w * 0.16:.1f} {y0 + h * 0.08:.1f}L{x0 + w * 0.24:.1f} {y0 + h * 0.9:.1f}" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.75"/>')

    def inodoro(self, x, y, s=90):
        """Taza de baño vista de lado; (x, y) es el centro."""
        b = self.lineal([(0, "#ffffff", 1), (1, "#cfd8dc", 1)], 0, 0, 1, 1)
        x0, y0 = x - s * 0.5, y - s * 0.5
        g = f'<g filter="{self.sombra(2, 2.5, 0.3)}" stroke="#78909c" stroke-width="2.2" stroke-linejoin="round">'
        g += f'<rect x="{x0 + s * 0.55:.1f}" y="{y0:.1f}" width="{s * 0.36:.1f}" height="{s * 0.42:.1f}" rx="{s * 0.05:.1f}" fill="{b}"/>'
        g += f'<path d="M{x0 + s * 0.06:.1f} {y0 + s * 0.44:.1f}H{x0 + s * 0.92:.1f}C{x0 + s * 0.92:.1f} {y0 + s * 0.68:.1f} {x0 + s * 0.74:.1f} {y0 + s * 0.78:.1f} {x0 + s * 0.6:.1f} {y0 + s * 0.8:.1f}L{x0 + s * 0.66:.1f} {y0 + s:.1f}H{x0 + s * 0.26:.1f}L{x0 + s * 0.32:.1f} {y0 + s * 0.8:.1f}C{x0 + s * 0.16:.1f} {y0 + s * 0.74:.1f} {x0 + s * 0.06:.1f} {y0 + s * 0.6:.1f} {x0 + s * 0.06:.1f} {y0 + s * 0.44:.1f}Z" fill="{b}"/>'
        g += f'<rect x="{x0 + s * 0.02:.1f}" y="{y0 + s * 0.38:.1f}" width="{s * 0.92:.1f}" height="{s * 0.08:.1f}" rx="{s * 0.04:.1f}" fill="#eceff1"/>'
        g += f'<rect x="{x0 + s * 0.78:.1f}" y="{y0 + s * 0.06:.1f}" width="{s * 0.1:.1f}" height="{s * 0.05:.1f}" rx="2" fill="#b0bec5"/></g>'
        self.add(g)

    def cama(self, x, y, s=120):
        x0, y0 = x - s / 2, y - s * 0.25
        madera = self.lineal([(0, "#a1887f", 1), (1, "#6d4c41", 1)])
        sab = self.lineal([(0, "#e3f2fd", 1), (1, "#90caf9", 1)])
        self.add(f'<g filter="{self.sombra(2, 2, 0.3)}"><rect x="{x0:.1f}" y="{y0 - s * 0.12:.1f}" width="{s * 0.08:.1f}" height="{s * 0.5:.1f}" rx="3" fill="{madera}"/>'
                 f'<rect x="{x0 + s * 0.92:.1f}" y="{y0 + s * 0.05:.1f}" width="{s * 0.08:.1f}" height="{s * 0.33:.1f}" rx="3" fill="{madera}"/>'
                 f'<rect x="{x0 + s * 0.06:.1f}" y="{y0 + s * 0.1:.1f}" width="{s * 0.88:.1f}" height="{s * 0.16:.1f}" rx="6" fill="{sab}" stroke="#64b5f6" stroke-width="1.6"/>'
                 f'<ellipse cx="{x0 + s * 0.2:.1f}" cy="{y0 + s * 0.08:.1f}" rx="{s * 0.11:.1f}" ry="{s * 0.06:.1f}" fill="#fff" stroke="#90a4ae" stroke-width="1.4"/></g>')

    def pastilla(self, x, y, s=40, ang=-30, c1="#ef5350", c2="#ffffff"):
        w, h = s, s * 0.42
        a = self.lineal([(0, _mezcla(c1, "#ffffff", 0.35), 1), (1, c1, 1)])
        b = self.lineal([(0, "#ffffff", 1), (1, _mezcla(c2, "#90a4ae", 0.3), 1)])
        self.add(f'<g transform="rotate({ang} {x:.1f} {y:.1f})" filter="{self.sombra(2, 2, 0.3)}">'
                 f'<path d="M{x:.1f} {y - h / 2:.1f}H{x - w / 2 + h / 2:.1f}A{h / 2:.1f} {h / 2:.1f} 0 0 0 {x - w / 2 + h / 2:.1f} {y + h / 2:.1f}H{x:.1f}Z" fill="{a}" stroke="#8e2020" stroke-width="1.5"/>'
                 f'<path d="M{x:.1f} {y - h / 2:.1f}H{x + w / 2 - h / 2:.1f}A{h / 2:.1f} {h / 2:.1f} 0 0 1 {x + w / 2 - h / 2:.1f} {y + h / 2:.1f}H{x:.1f}Z" fill="{b}" stroke="#78909c" stroke-width="1.5"/>'
                 f'<rect x="{x - w * 0.36:.1f}" y="{y - h * 0.32:.1f}" width="{w * 0.5:.1f}" height="{h * 0.16:.1f}" rx="{h * 0.08:.1f}" fill="#fff" opacity="0.7"/></g>')

    def alacran(self, x, y, s=60, ang=-20):
        """Alacrán dibujado a mano (vista de arriba), centro en (x, y)."""
        cuerpo = self.lineal([(0, "#c8a06a", 1), (1, "#8d6436", 1)])
        osc = "#5b3b1c"
        g = f'<g transform="rotate({ang} {x:.1f} {y:.1f})" stroke="{osc}" stroke-width="1.6" stroke-linejoin="round" filter="{self.sombra(2, 2, 0.35)}">'
        for lado in (-1, 1):  # patas
            for i in range(4):
                yy = y - s * 0.12 + i * s * 0.1
                g += (f'<path d="M{x + lado * s * 0.08:.1f} {yy:.1f} q{lado * s * 0.2:.1f} {-s * 0.06:.1f} {lado * s * 0.3:.1f} {s * 0.08 + i * s * 0.02:.1f}" '
                      f'fill="none" stroke="{osc}" stroke-width="{s * 0.035:.1f}" stroke-linecap="round"/>')
            # pinzas
            g += (f'<path d="M{x + lado * s * 0.06:.1f} {y - s * 0.22:.1f} q{lado * s * 0.15:.1f} {-s * 0.12:.1f} {lado * s * 0.22:.1f} {-s * 0.26:.1f}" '
                  f'fill="none" stroke="{osc}" stroke-width="{s * 0.05:.1f}" stroke-linecap="round"/>')
            g += f'<ellipse cx="{x + lado * s * 0.26:.1f}" cy="{y - s * 0.55:.1f}" rx="{s * 0.075:.1f}" ry="{s * 0.11:.1f}" fill="{cuerpo}" transform="rotate({lado * 20} {x + lado * s * 0.26:.1f} {y - s * 0.55:.1f})"/>'
        g += f'<ellipse cx="{x:.1f}" cy="{y - s * 0.02:.1f}" rx="{s * 0.11:.1f}" ry="{s * 0.24:.1f}" fill="{cuerpo}"/>'
        g += f'<ellipse cx="{x:.1f}" cy="{y - s * 0.26:.1f}" rx="{s * 0.085:.1f}" ry="{s * 0.07:.1f}" fill="{cuerpo}"/>'
        cola = [(0, 0.24), (0.03, 0.36), (0.07, 0.47), (0.08, 0.58), (0.04, 0.68)]
        for i, (a, b) in enumerate(cola):
            g += f'<ellipse cx="{x + s * a:.1f}" cy="{y + s * b:.1f}" rx="{s * 0.055:.1f}" ry="{s * 0.065:.1f}" fill="{cuerpo}"/>'
        g += (f'<path d="M{x + s * 0.02:.1f} {y + s * 0.72:.1f} q{-s * 0.1:.1f} {s * 0.06:.1f} {-s * 0.12:.1f} {-s * 0.04:.1f}" '
              f'fill="none" stroke="#3e2410" stroke-width="{s * 0.035:.1f}" stroke-linecap="round"/></g>')
        self.add(g)

    def lena(self, x, y, s=80):
        """Fogón de leña con humo."""
        tronco = self.lineal([(0, "#a1887f", 1), (1, "#5d4037", 1)])
        g = f'<g filter="{self.sombra(2, 2, 0.3)}">'
        for ang in (-18, 18):
            g += f'<rect x="{x - s * 0.45:.1f}" y="{y - s * 0.06:.1f}" width="{s * 0.9:.1f}" height="{s * 0.13:.1f}" rx="{s * 0.06:.1f}" fill="{tronco}" stroke="#3e2723" stroke-width="1.6" transform="rotate({ang} {x:.1f} {y:.1f})"/>'
        g += "</g>"
        self.add(g)
        self.llama(x, y - s * 0.02, s * 0.32)
        for i, (dx, r) in enumerate(((-0.05, 0.13), (0.08, 0.17), (-0.02, 0.21))):
            self.add(f'<circle cx="{x + dx * s:.1f}" cy="{y - s * (0.75 + i * 0.18):.1f}" r="{r * s:.1f}" fill="#90a4ae" opacity="{0.55 - i * 0.12:.2f}"/>')

    def panal(self, x, y, s=80, mojado=False):
        tela = self.lineal([(0, "#ffffff", 1), (1, "#e0e0e0", 1)])
        g = (f'<g filter="{self.sombra(2, 2, 0.3)}"><path d="M{x - s * 0.5:.1f} {y - s * 0.3:.1f}H{x + s * 0.5:.1f}C{x + s * 0.48:.1f} {y + s * 0.05:.1f} {x + s * 0.25:.1f} {y + s * 0.35:.1f} {x:.1f} {y + s * 0.38:.1f}'
             f'C{x - s * 0.25:.1f} {y + s * 0.35:.1f} {x - s * 0.48:.1f} {y + s * 0.05:.1f} {x - s * 0.5:.1f} {y - s * 0.3:.1f}Z" fill="{tela}" stroke="#90a4ae" stroke-width="2"/>'
             f'<rect x="{x - s * 0.5:.1f}" y="{y - s * 0.32:.1f}" width="{s * 0.16:.1f}" height="{s * 0.1:.1f}" rx="3" fill="#64b5f6"/>'
             f'<rect x="{x + s * 0.34:.1f}" y="{y - s * 0.32:.1f}" width="{s * 0.16:.1f}" height="{s * 0.1:.1f}" rx="3" fill="#64b5f6"/></g>')
        self.add(g)
        if mojado:
            self.elipse_tinte(x, y + s * 0.1, s * 0.25, s * 0.15, "#ffd54f", 0.7)

    def basura(self, x, y, r=6):
        """Basurita en el ojo."""
        self.add(f'<polygon points="{x:.1f},{y - r:.1f} {x + r:.1f},{y + r * 0.3:.1f} {x - r * 0.2:.1f},{y + r:.1f} {x - r:.1f},{y:.1f}" fill="#5d4037" stroke="#fff" stroke-width="1.5"/>')

    def boca_abierta(self, x, y, w=26, h=16):
        g = self.radial([(0, "#3e0d0d", 1), (1, "#7a2a2a", 1)])
        self.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w / 2:.1f}" ry="{h / 2:.1f}" fill="{g}" stroke="#5a2a20" stroke-width="1.5"/>'
                 f'<rect x="{x - w * 0.32:.1f}" y="{y - h / 2 + 1:.1f}" width="{w * 0.64:.1f}" height="{h * 0.22:.1f}" rx="2" fill="#f5f5f5"/>')

    def lagrimas(self, x, y, r=6):
        self.gota(x, y, r, "#81d4fa")
        self.gota(x + 3, y + r * 3.2, r * 0.8, "#81d4fa")


def _stops(colores):
    out = []
    for c in colores:
        if len(c) == 2:
            out.append((c[0], c[1], 1))
        else:
            out.append(c)
    return out


def _mezcla(a, b, t):
    """Mezcla dos colores #rrggbb (t=0: a, t=1: b)."""
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ca, cb))
