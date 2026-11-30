"""Recetas de los pictogramas: qué foto del cuerpo se usa y qué se dibuja encima.

Cada receta recibe un Picto (componer.py). Los puntos del cuerpo (p.P("boca"),
p.P("rodilla-d")…) salen de tomas.py, así que lo dibujado cae en el lugar
correcto de la foto. Las ilustraciones médicas vienen de bioicons:
Servier Medical Art (CC BY 3.0), DBCLS TogoTV (CC BY 4.0) y algunas CC0.
En las fotos de frente, la derecha del paciente queda a la izquierda.
"""

RECETAS = {}


def dibujo(*ids):
    def reg(f):
        for i in ids:
            RECETAS[i] = f
        return f
    return reg


# rutas de ilustraciones (dentro de bioicons/static/icons)
SV = "cc-by-3.0/Human_physiology/Servier/"
GI = "cc-by-3.0/General_items/Servier/"
AN = "cc-by-3.0/Animals/Servier/"
PA = "cc-by-3.0/Parasites/Servier/"
ON = "cc-by-3.0/Oncology/Servier/"
VI = "cc-by-3.0/Viruses/Servier/"
BL = "cc-by-3.0/Blood_Immunology/Servier/"
PS = "cc-by-3.0/People-Other/Servier/"
DB = "cc-by-4.0/Animals/DBCLS/"
DH = "cc-by-4.0/Human_physiology/DBCLS/"
PE = "cc-by-4.0/People-Other/DBCLS/"
C0 = "cc-0/"

MARRON = "#8d6e3f"
VOMITO = "#b9b23a"
SANGRE = "#d32f2f"
AGUA = "#4fc3f7"
ORINA = "#f2c94c"
MOCO = "#9ccc65"
PUS = "#e6d24a"


# ---------------- plantillas ----------------

def cara(p, sexo="h", tam=360, **kw):
    kw.setdefault("centro", (256, 236))
    kw.setdefault("desvanecer", ("abajo",))
    return p.foto(f"{sexo}-cara", tam=tam, **kw)


def cara_cerca(p, sexo="h", tam=420, **kw):
    kw.setdefault("desvanecer", ("abajo",))
    return p.foto(f"{sexo}-cara-cerca", tam=tam, **kw)


def perfil(p, sexo="h", tam=400, **kw):
    kw.setdefault("centro", (300, 250))
    kw.setdefault("en", (176, 128))
    kw.setdefault("desvanecer", ("abajo",))
    return p.foto(f"{sexo}-perfil", tam=tam, **kw)


def zona(p, toma, punto, tam=420, r=36, centro=None, fuerte=False, **kw):
    p.foto(toma, tam=tam, centro=centro, **kw)
    if punto:
        p.c.dolor(*p.P(punto), r, fuerte)


def ilus(p, ruta, s=190, x=128, y=128, **kw):
    p.ilus(ruta, x, y, s, s, **kw)


def ojo_ilustrado(p, s=210, x=128, y=132):
    p.ilus(SV + "eye.svg", x, y, s, s * 0.62)


# ---------------- todo el cuerpo ----------------

@dibujo("fiebre", "s-fiebre")
def _(p):
    cara(p, tintes=[("cachete-d", 42, "#ff5a3c", 0.55), ("cachete-i", 42, "#ff5a3c", 0.55), ("frente", 50, "#ff7043", 0.3)])
    x, y = p.P("boca")
    p.c.termometro(x + 4, y + 2, 96, ang=-62, alto=0.86)
    fx, fy = p.P("frente")
    p.c.calor(fx, fy - 46, 90, 40)


@dibujo("s-escalofrios")
def _(p):
    p.foto("h-torso", tam=400, centro=(256, 200), desvanecer=("abajo",), tintes=[("pecho", 120, "#64b5f6", 0.35)])
    x, y = p.P("pecho")
    p.c.temblor(x, y - 10, 150, 70)
    p.c.copo(38, 42, 17)
    p.c.copo(220, 52, 13)


@dibujo("s-sudor-noche")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.gotas([(fx - 34, fy + 4), (fx + 30, fy + 10), (fx - 4, fy - 10)], 8, AGUA)
    p.c.luna(206, 42, 24)


@dibujo("s-sudor-frio")
def _(p):
    cara(p, tam=380, palido=0.35)
    fx, fy = p.P("frente")
    p.c.gotas([(fx - 34, fy + 4), (fx + 30, fy + 10), (fx - 4, fy - 10)], 8, AGUA)
    p.c.copo(214, 48, 18)


@dibujo("s-cansancio")
def _(p):
    p.ilus(SV + "couch-potato.svg", 120, 140, 200, 200)
    p.c.zzz(170, 70, 26)


@dibujo("s-debilidad", "debilidad")
def _(p):
    p.foto("h-torso", tam=470, centro=(256, 230), desvanecer=("abajo",))
    x, y = p.P("hombro-d")
    p.c.flecha(x - 10, y + 20, x - 10, y + 100, "#5c6bc0", 9)
    x, y = p.P("hombro-i")
    p.c.flecha(x + 10, y + 20, x + 10, y + 100, "#5c6bc0", 9)


@dibujo("s-dolor-cuerpo")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256))
    for k, r in (("frente", 13), ("pecho", 15), ("vientre", 15), ("rodilla-d", 12), ("rodilla-i", 12), ("hombro-i", 12), ("codo-d", 11)):
        p.c.dolor(*p.P(k), r)


@dibujo("desmayo", "s-desmayo")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256), girar=90, en=(128, 150))
    x, y = p.P("cabeza")
    p.c.espiral(x, y - 34, 18)
    p.c.add('<rect x="10" y="196" width="236" height="6" rx="3" fill="#8d6e63" opacity="0.55"/>')


@dibujo("mareo", "s-mareo")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.espiral(fx, fy - 40, 34)


@dibujo("s-peso")
def _(p):
    p.foto("h-abdomen", tam=460, centro=(256, 260))
    x, y = p.P("ombligo")
    p.c.add(f'<rect x="{x - 95:.1f}" y="{y + 8:.1f}" width="190" height="16" rx="5" fill="#ffd54f" stroke="#c49000" stroke-width="2"/>'
            + "".join(f'<line x1="{x - 90 + i * 12:.1f}" y1="{y + 8:.1f}" x2="{x - 90 + i * 12:.1f}" y2="{y + 15 + (i % 2) * 4:.1f}" stroke="#7a5a00" stroke-width="1.6"/>' for i in range(16)))
    p.c.flecha(214, 60, 214, 150, "#e53935", 10)


@dibujo("s-sin-hambre")
def _(p):
    perfil(p, en=(196, 120), voltear=True)
    p.ilus(GI + "plate.svg", 82, 176, 150, 116)
    p.ilus(GI + "salad.svg", 82, 166, 96, 70, sombra=False)
    p.c.no(46, 64, 30)


@dibujo("s-mucha-sed")
def _(p):
    cara(p, tam=420, centro=(256, 250))
    p.c.vaso(70, 160, 110, AGUA, 0.7)
    p.c.gotas([(176, 64)], 9, AGUA)


@dibujo("s-mucha-hambre")
def _(p):
    p.ilus(GI + "plate.svg", 128, 160, 190, 150)
    p.ilus(GI + "burger.svg", 128, 138, 120, 100)
    p.c.numero(210, 50, "+", 22, "#e65100")


@dibujo("s-palido")
def _(p):
    cara(p, tam=380, palido=0.55)
    p.c.elipse_tinte(128, 120, 70, 90, "#ffffff", 0.18)


@dibujo("sangre", "s-sangrado")
def _(p):
    p.foto("h-brazo", tam=300, centro="antebrazo-d")
    x, y = p.P("antebrazo-d")
    p.c.herida(x, y, 56, -40)
    p.c.gotas([(x - 6, y + 48), (x + 18, y + 64), (x - 20, y + 78)], 9, SANGRE)


@dibujo("hinchazon", "s-hinchazon", "s-pies-hinchados")
def _(p):
    p.foto("h-piernas", tam=280, centro=(256, 400))
    for k in ("tobillo-d", "tobillo-i"):
        x, y = p.P(k)
        p.c.hinchazon(x, y + 6, 70, 92)

@dibujo("dolor-cabeza", "s-dolor-cabeza")
def _(p):
    cara(p, tam=360)
    p.c.dolor(*p.P("sien-d"), 30)
    p.c.dolor(*p.P("sien-i"), 30)
    p.c.dolor(*p.P("frente", dy=-6), 26)


@dibujo("s-cabeza-fuerte")
def _(p):
    cara(p, tam=360)
    p.c.dolor(*p.P("frente", dy=-6), 44, fuerte=True)
    p.c.rayo(210, 44, 26, 15)


@dibujo("s-emb-cabeza")
def _(p):
    p.foto("e-cuerpo-lado", tam=460, centro=(256, 220))
    x, y = p.P("frente")
    p.c.dolor(x, y, 30, fuerte=True)
    p.c.rayo(x + 70, y - 20, 22, 15)

@dibujo("convulsion", "s-convulsion")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256), girar=90, en=(128, 140))
    p.c.add('<rect x="10" y="190" width="236" height="6" rx="3" fill="#8d6e63" opacity="0.55"/>')
    for x in (60, 128, 196):
        p.c.add(f'<path d="M{x - 18} 70l8-12l8 12l8-12l8 12" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="M{x - 18} 70l8-12l8 12l8-12l8 12" fill="none" stroke="#e53935" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>')


@dibujo("s-boca-chueca")
def _(p):
    cara_cerca(p, tam=440)
    x, y = p.P("boca")
    p.c.add(f'<path d="M{x - 40:.1f} {y - 4:.1f} Q{x:.1f} {y + 8:.1f} {x + 40:.1f} {y + 22:.1f}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{x - 40:.1f} {y - 4:.1f} Q{x:.1f} {y + 8:.1f} {x + 40:.1f} {y + 22:.1f}" fill="none" stroke="#c62828" stroke-width="4.5" stroke-linecap="round"/>')
    p.c.flecha(x + 70, y - 10, x + 52, y + 26, "#c62828", 6)
    p.c.rayo(214, 40, 22, 10)


@dibujo("debilidad-lado", "s-sin-fuerza")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256))
    p.c.elipse_tinte(70, 150, 60, 120, "#5c6bc0", 0.35)
    x, y = p.P("mano-d")
    p.c.flecha(x - 30, y - 40, x - 30, y + 20, "#3949ab", 8)
    p.c.rayo(216, 40, 22, 10)


@dibujo("s-habla")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.add(f'<path d="M{x - 92:.1f} {y - 70:.1f}h62a14 14 0 0 1 14 14v26a14 14 0 0 1 -14 14h-30l-16 14v-14h-16a14 14 0 0 1 -14 -14v-26a14 14 0 0 1 14 -14z" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>')
    p.c.add(f'<path d="M{x - 82:.1f} {y - 44:.1f}l8-10l8 10l8-10l8 10l8-10l8 10" fill="none" stroke="#e53935" stroke-width="3.5" stroke-linejoin="round"/>')


@dibujo("s-confusion")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.pregunta(fx - 50, fy - 44, 22)
    p.c.pregunta(fx + 52, fy - 50, 18)
    p.c.espiral(fx, fy - 30, 20)


@dibujo("s-hormigueo", "q-hormigueo")
def _(p):
    p.foto("h-mano-lado", tam=300, centro=(250, 300))
    p.c.hormigueo(128, 140, 120, 110, 18)


@dibujo("s-entumecido", "q-dormido")
def _(p):
    p.foto("h-mano-lado", tam=300, centro=(250, 300), tintes=[((250, 320), 90, "#90caf9", 0.55)])
    p.c.copo(70, 70, 18, "#42a5f5")
    p.c.zzz(170, 70, 22)


@dibujo("s-temblor")
def _(p):
    p.foto("h-mano-lado", tam=320, centro=(250, 300))
    for dx in (-60, 60):
        for i in range(3):
            p.c.add(f'<path d="M{128 + dx + (i * 10 if dx > 0 else -i * 10)} {100 - i * 4} q{10 if dx > 0 else -10} 28 0 56" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                    f'<path d="M{128 + dx + (i * 10 if dx > 0 else -i * 10)} {100 - i * 4} q{10 if dx > 0 else -10} 28 0 56" fill="none" stroke="#7e57c2" stroke-width="3.6" stroke-linecap="round"/>')


@dibujo("s-equilibrio")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256), girar=-16)
    x, y = p.P("cabeza")
    p.c.espiral(x + 6, y - 30, 22)
    p.c.flecha(200, 200, 236, 230, "#e53935", 7)


@dibujo("s-cuello-tieso")
def _(p):
    p.foto("h-nuca", tam=420, centro=(256, 220), desvanecer=("abajo",))
    x, y = p.P("nuca")
    p.c.dolor(x, y + 10, 34)
    p.c.no(214, 46, 24)
    p.c.flecha(70, 60, 70, 110, "#e53935", 6, curva=0.3)


@dibujo("s-olvidos")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.nube(fx, fy - 52, 30)
    p.c.pregunta(fx, fy - 56, 16)


@dibujo("golpe-cabeza", "s-golpe-cabeza")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.dolor(fx + 30, fy - 10, 30)
    for dx, dy in ((-40, -50), (40, -60), (70, -20)):
        p.c.estrella(fx + dx, fy + dy, 10, "#ffca28")


# ---------------- ojos ----------------

@dibujo("s-ojo-rojo")
def _(p):
    p.ilus(SV + "conjunctivitis.svg", 128, 128, 236, 160)


@dibujo("s-ojo-dolor")
def _(p):
    ojo_ilustrado(p)
    p.c.dolor(190, 70, 28)


@dibujo("vision", "s-borroso", "s-emb-luces")
def _(p):
    ojo_ilustrado(p, 200, 86, 150)
    p.c.defs.append('<filter id="desenfoque"><feGaussianBlur stdDeviation="2.6"/></filter>')
    p.c.add('<g filter="url(#desenfoque)"><rect x="140" y="30" width="96" height="78" rx="8" fill="#fff" stroke="#90a4ae" stroke-width="3"/>'
            '<text x="188" y="62" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="26" fill="#1f2a6b" text-anchor="middle">E F</text>'
            '<text x="188" y="92" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="18" fill="#1f2a6b" text-anchor="middle">T O Z</text></g>')
    if p.id == "s-emb-luces":
        for x, y in ((168, 128), (214, 140), (196, 108)):
            p.c.estrella(x, y, 9, "#fff176")


@dibujo("s-doble")
def _(p):
    ojo_ilustrado(p, 190, 80, 160)
    for dx, op in ((0, 1), (16, 0.45)):
        p.c.add(f'<g opacity="{op}"><circle cx="{180 + dx}" cy="62" r="26" fill="#ffca28" stroke="#e65100" stroke-width="3"/></g>')


@dibujo("s-no-ve")
def _(p):
    ojo_ilustrado(p)
    p.c.add('<rect x="10" y="10" width="236" height="236" rx="20" fill="#000" opacity="0"/>')
    p.c.no(190, 70, 40)
    p.c.rayo(48, 52, 24, -10)


@dibujo("s-lagana")
def _(p):
    p.ilus(SV + "conjunctivitis.svg", 128, 128, 236, 160)
    p.c.pus(92, 158, 13)
    p.c.pus(196, 150, 10)


@dibujo("s-ojo-comezon")
def _(p):
    ojo_ilustrado(p)
    p.c.rasguno(196, 62, 46, 3, -30)


@dibujo("s-luz")
def _(p):
    ojo_ilustrado(p, 200, 110, 160)
    p.c.sol(200, 54, 24)
    for k in range(3):
        p.c.flecha(170 - k * 6, 80 + k * 10, 140 - k * 6, 110 + k * 10, "#ffa000", 5)


@dibujo("s-ojos-amarillos")
def _(p):
    p.ilus(SV + "eye.svg", 128, 132, 210, 130)
    p.c.elipse_tinte(128, 132, 86, 40, "#ffd600", 0.6)


@dibujo("s-ojo-basura")
def _(p):
    ojo_ilustrado(p)
    p.c.basura(150, 126, 9)
    p.c.basura(166, 140, 6)
    p.c.flecha(212, 40, 168, 110, "#e53935", 6)


@dibujo("s-parpado")
def _(p):
    ojo_ilustrado(p)
    p.c.elipse_tinte(128, 96, 96, 30, "#ef5350", 0.5)
    p.c.hinchazon(128, 100, 170, 54)


# ---------------- oídos, nariz, boca y garganta ----------------

@dibujo("s-dolor-oido")
def _(p):
    p.foto("h-oreja", tam=420)
    p.c.dolor(118, 140, 36)


@dibujo("s-oye-menos")
def _(p):
    p.foto("h-oreja", tam=420)
    for i in range(3):
        p.c.add(f'<path d="M{176 + i * 16} {108 - i * 6} q14 32 0 64" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M{176 + i * 16} {108 - i * 6} q14 32 0 64" fill="none" stroke="#90a4ae" stroke-width="3.6" stroke-linecap="round"/>')
    p.c.no(200, 140, 40)


@dibujo("oido", "s-zumbido")
def _(p):
    p.foto("h-oreja", tam=420)
    for i, c in enumerate(("#ffb300", "#ff7043", "#e53935")):
        p.c.add(f'<path d="M{170 + i * 16} {104 - i * 6} q14 34 0 68" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
                f'<path d="M{170 + i * 16} {104 - i * 6} q14 34 0 68" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>')
    p.c.add('<path d="M196 40l8 10l-10 6l12 10" fill="none" stroke="#e53935" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')


@dibujo("s-oido-pus")
def _(p):
    p.foto("h-oreja", tam=420)
    p.c.gotas([(118, 176), (108, 204)], 9, PUS)


@dibujo("s-nariz-tapada")
def _(p):
    cara_cerca(p, tam=400)
    x, y = p.P("nariz")
    p.c.elipse_tinte(x, y, 30, 26, "#ef5350", 0.45)
    p.c.no(x + 56, y - 40, 22)
    p.c.aire(x - 58, y + 6, 50, "#90a4ae", 2)


@dibujo("s-mocos")
def _(p):
    cara_cerca(p, tam=400)
    x, y = p.P("nariz")
    p.c.gota(x - 9, y + 26, 8, MOCO)
    p.c.gota(x + 9, y + 34, 7, MOCO)


@dibujo("s-estornudos")
def _(p):
    perfil(p)
    x, y = p.P("nariz")
    p.c.rocio(x - 8, y + 6, 185, 70, 14, "#81d4fa", 4)
    p.c.add(f'<path d="M{x - 30:.1f} {y - 40:.1f}l-14 -14M{x - 40:.1f} {y - 26:.1f}l-20 -6" stroke="#90a4ae" stroke-width="4" stroke-linecap="round"/>')


@dibujo("s-sangre-nariz")
def _(p):
    cara_cerca(p, tam=400)
    x, y = p.P("nariz")
    p.c.gota(x - 10, y + 28, 8, SANGRE)
    p.c.gota(x + 8, y + 40, 9, SANGRE)


@dibujo("s-garganta")
def _(p):
    p.foto("h-cuello", tam=420, centro=(256, 220), desvanecer=("abajo",))
    p.c.dolor(*p.P("garganta", dy=-6), 32)


@dibujo("s-tragar")
def _(p):
    p.foto("h-cuello", tam=420, centro=(256, 220), desvanecer=("abajo",))
    x, y = p.P("garganta", dy=-6)
    p.c.dolor(x, y, 26)
    p.c.flecha(x + 62, y - 70, x + 62, y - 14, "#5c6bc0", 6)
    p.c.no(x + 62, y + 24, 18)


@dibujo("s-ronquera")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.add(f'<path d="M{x - 26:.1f} {y - 12:.1f}q-10 12 0 24M{x - 40:.1f} {y - 20:.1f}q-16 20 0 40" fill="none" stroke="#bdbdbd" stroke-width="4" stroke-linecap="round" stroke-dasharray="4 5"/>')
    p.c.dolor(*p.P("garganta"), 22)


@dibujo("s-muela")
def _(p):
    cara_cerca(p, tam=420)
    p.c.dolor(*p.P("quijada-d"), 30)
    p.c.add('<path d="M196 30c10-6 22-6 30 0c8 6 8 18 4 28l-6 22c-2 6-8 6-9 0l-4-16l-4 16c-1 6-7 6-9 0l-6-22c-4-10-4-22 4-28z" fill="#fffaf0" stroke="#8d8d8d" stroke-width="2.5"/>')
    p.c.dolor(212, 52, 14)


@dibujo("s-encias")
def _(p):
    p.ilus(SV + "teeth-gum-adult.svg", 128, 128, 210, 210)
    p.c.gotas([(98, 120), (150, 116), (124, 140)], 7, SANGRE)


@dibujo("s-llagas-boca")
def _(p):
    cara_cerca(p, tam=360, centro=None)
    x, y = p.P("boca")
    for dx in (-18, 14):
        p.c.add(f'<circle cx="{x + dx:.1f}" cy="{y + 10:.1f}" r="7" fill="#fff8e1" stroke="#e53935" stroke-width="3"/>')


@dibujo("s-saliva")
def _(p):
    cara_cerca(p, tam=400)
    x, y = p.P("boca")
    p.c.gota(x - 12, y + 22, 7, "#b3e5fc")
    p.c.gota(x + 10, y + 30, 8, "#b3e5fc")
    p.c.gota(x - 2, y + 44, 6, "#b3e5fc")


@dibujo("s-garganta-atorado")
def _(p):
    p.foto("h-cuello", tam=420, centro=(256, 220), desvanecer=("abajo",))
    x, y = p.P("garganta", dy=-6)
    p.c.bulto(x, y, 16, "#c0846a")
    p.c.flecha(x + 74, y - 50, x + 24, y - 8, "#e53935", 6)


@dibujo("s-cara-hinchada")
def _(p):
    cara_cerca(p, tam=420, tintes=[("boca", 40, "#ef5350", 0.5)])
    x, y = p.P("boca")
    p.c.hinchazon(x, y, 100, 60)


# ---------------- respiración y pecho ----------------

@dibujo("tos", "s-tos")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.nube(x - 62, y - 8, 40)
    p.c.rocio(x - 10, y + 4, ang=185, largo=70, n=10, color="#90caf9")


@dibujo("s-tos-flema")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.nube(x - 62, y - 8, 40)
    p.c.gotas([(x - 34, y + 34), (x - 60, y + 50)], 9, MOCO)


@dibujo("s-tos-sangre")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.nube(x - 62, y - 8, 40)
    p.c.gotas([(x - 34, y + 34), (x - 60, y + 50)], 9, SANGRE)


@dibujo("s-tos-larga")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.nube(x - 62, y - 8, 40)
    p.c.calendario(64, 200, 74, marcas=14)


@dibujo("respirar", "s-falta-aire")
def _(p):
    p.foto("h-torso", tam=420, centro=(256, 210), desvanecer=("abajo",))
    x, y = p.P("pecho")
    p.ilus(SV + "lung.svg", x, y + 18, 130, 110)
    p.c.no(214, 44, 26)
    p.c.aire(52, 52, 60, "#4fc3f7", 2)


@dibujo("s-silbido")
def _(p):
    p.foto("h-torso", tam=420, centro=(256, 210), desvanecer=("abajo",))
    x, y = p.P("pecho")
    p.ilus(SV + "lung.svg", x, y + 18, 130, 110)
    for i in range(3):
        p.c.add(f'<path d="M{186 + i * 14} {40 + i * 4}q10 14 0 28" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                f'<path d="M{186 + i * 14} {40 + i * 4}q10 14 0 28" fill="none" stroke="#7e57c2" stroke-width="3.5" stroke-linecap="round"/>')
    p.c.add('<path d="M140 60c10-14 26-14 34 0" fill="none" stroke="#7e57c2" stroke-width="3" stroke-dasharray="3 5"/>')


@dibujo("s-respira-rapido")
def _(p):
    p.foto("h-torso", tam=420, centro=(256, 210), desvanecer=("abajo",))
    x, y = p.P("pecho")
    p.ilus(SV + "lung.svg", x, y + 18, 120, 100)
    p.c.reloj(212, 46, 26, 0.1)
    p.c.aire(40, 50, 50, "#4fc3f7", 3)


@dibujo("s-dolor-respirar")
def _(p):
    p.foto("h-torso", tam=420, centro=(256, 210), desvanecer=("abajo",))
    p.c.dolor(*p.P("pecho-d"), 26)
    p.c.aire(56, 40, 56, "#4fc3f7", 2)


@dibujo("s-labios-morados")
def _(p):
    cara_cerca(p, tam=380, tintes=[("boca", 34, "#5e35b1", 0.85)])
    x, y = p.P("boca")
    p.c.flecha(x + 74, y + 40, x + 30, y + 8, "#5e35b1", 6)


@dibujo("s-ahoga-acostado")
def _(p):
    p.c.cama(128, 150, 210)
    p.foto("h-cuerpo", tam=500, centro=(256, 256), girar=90, en=(128, 110))
    p.c.no(212, 48, 24)
    p.c.aire(40, 40, 50, "#4fc3f7", 2)


# ---------------- corazón y circulación ----------------

@dibujo("pecho", "s-dolor-pecho")
def _(p):
    p.foto("h-pecho", tam=440, desvanecer=("abajo",))
    p.c.dolor(*p.P("pecho"), 40, fuerte=True)


@dibujo("s-pecho-apretado")
def _(p):
    p.foto("h-pecho", tam=440, desvanecer=("abajo",))
    x, y = p.P("pecho")
    p.c.brillo(x, y, 70, "#ff3b2f", 0.45)
    p.c.apretar(x, y, 70)


@dibujo("s-dolor-brazo")
def _(p):
    p.foto("h-torso", tam=470, centro=(256, 220), desvanecer=("abajo",))
    x, y = p.P("corazon")
    p.c.dolor(x, y, 26)
    cx, cy = p.P("codo-i")
    p.c.flecha(x + 16, y - 6, cx - 4, cy - 10, "#e53935", 6, curva=-0.2)
    qx, qy = p.P("garganta")
    p.c.flecha(x - 4, y - 24, qx + 8, qy + 6, "#e53935", 6, curva=0.2)


@dibujo("s-palpitaciones")
def _(p):
    p.foto("h-pecho", tam=440, desvanecer=("abajo",))
    x, y = p.P("corazon")
    p.c.corazon(x, y, 30)
    p.c.ecg(x - 40, y + 70, 120)
    p.c.pulso(x, y, 30)




@dibujo("s-pierna-roja")
def _(p):
    p.foto("h-pierna", tam=440, tintes=[("pantorrilla-d", 80, "#e53935", 0.6)])
    x, y = p.P("pantorrilla-d")
    p.c.calor(x + 52, y - 44, 44, 32, 2)
    p.c.hinchazon(x, y, 90, 150)


@dibujo("s-varices")
def _(p):
    p.ilus(SV + "venous-disease-varicose-veins.svg", 128, 128, 220, 230)


@dibujo("s-manos-frias")
def _(p):
    p.foto("h-mano", tam=280, centro=(236, 300), morado=0.6)
    p.c.copo(70, 64, 20)
    p.c.copo(196, 200, 14)


# ---------------- estómago y digestión ----------------

@dibujo("dolor-estomago", "s-dolor-estomago")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 230))
    p.c.dolor(*p.P("estomago", dy=24), 40, fuerte=True)


@dibujo("s-nausea")
def _(p):
    cara(p, tam=380, tintes=[("boca", 70, "#7cb342", 0.6), ("cachete-d", 40, "#7cb342", 0.4), ("cachete-i", 40, "#7cb342", 0.4)])
    x, y = p.P("boca")
    p.c.add(f'<path d="M{x - 26:.1f} {y + 4:.1f}q6.5-8 13 0t13 0t13 0t13 0" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{x - 26:.1f} {y + 4:.1f}q6.5-8 13 0t13 0t13 0t13 0" fill="none" stroke="#33691e" stroke-width="3.5" stroke-linecap="round"/>')
    p.c.espiral(206, 50, 18, "#7cb342")


@dibujo("vomito", "s-vomito")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.chorro(x - 6, y + 6, x - 64, y + 96, VOMITO, 16)


@dibujo("s-vomita-todo")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.chorro(x - 6, y + 6, x - 64, y + 96, VOMITO, 16)
    p.c.vaso(214, 60, 60, AGUA)
    p.c.flecha(200, 100, 160, 130, "#e53935", 5)


@dibujo("s-vomito-sangre")
def _(p):
    perfil(p)
    x, y = p.P("boca")
    p.c.chorro(x - 6, y + 6, x - 64, y + 96, "#8e1b1b", 16)


@dibujo("diarrea", "s-diarrea")
def _(p):
    p.c.inodoro(128, 154, 150)
    for dx, dy, r in ((-36, -64, 9), (-6, -86, 10), (26, -66, 9), (54, -90, 7)):
        p.c.gota(128 + dx, 150 + dy, r, MARRON)
    p.c.add('<path d="M40 60q10-10 0-20M56 66q10-10 0-20" fill="none" stroke="#8d6e3f" stroke-width="4" stroke-linecap="round"/>')


@dibujo("sangre-excremento", "s-diarrea-sangre")
def _(p):
    p.c.inodoro(128, 154, 150)
    for dx, dy, r, c in ((-36, -64, 9, MARRON), (-6, -86, 10, SANGRE), (26, -66, 9, MARRON), (54, -90, 8, SANGRE)):
        p.c.gota(128 + dx, 150 + dy, r, c)


@dibujo("s-estrenimiento")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 250))
    x, y = p.P("vientre")
    p.ilus(SV + "intestine.svg", x, y - 6, 120, 110)
    p.c.no(214, 46, 26)
    p.c.reloj(46, 48, 24, 0.6)


@dibujo("s-excremento-negro")
def _(p):
    p.c.inodoro(128, 154, 150)
    for dx, dy, r in ((-30, -70, 10), (6, -88, 11), (40, -68, 9)):
        p.c.gota(128 + dx, 150 + dy, r, "#212121")


@dibujo("s-agruras")
def _(p):
    p.foto("h-torso", tam=420, centro=(256, 230), desvanecer=("abajo",))
    x, y = p.P("estomago")
    p.c.llama(x, y + 10, 34)
    p.c.flecha(x, y - 20, x, y - 90, "#ff7043", 6)


@dibujo("s-inflamado")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 250))
    x, y = p.P("ombligo")
    p.c.hinchazon(x, y - 6, 140, 120)
    for dx in (-24, 0, 26):
        p.c.add(f'<circle cx="{x + dx:.1f}" cy="{y - 70 - abs(dx) * 0.4:.1f}" r="{8 - abs(dx) * 0.08:.1f}" fill="#e1f5fe" stroke="#4fc3f7" stroke-width="2"/>')


@dibujo("s-lleno")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 250))
    x, y = p.P("estomago")
    p.ilus(SV + "stomach.svg", x + 6, y + 22, 110, 100)
    p.ilus(GI + "plate.svg", 206, 48, 80, 60)
    p.c.numero(206, 48, "1", 16, "#e65100")


@dibujo("s-ano")
def _(p):
    p.c.inodoro(128, 154, 150)
    p.c.dolor(128, 64, 30)
    p.c.gota(96, 108, 8, SANGRE)


@dibujo("s-lombrices")
def _(p):
    p.ilus(PA + "ascaris-lumbricoides-female-adult.svg", 128, 128, 210, 210)


@dibujo("s-comezon-ano")
def _(p):
    p.foto("h-espalda-baja", tam=420, centro=(256, 330), desvanecer=("arriba",))
    p.c.rasguno(128, 170, 54, 3, -20)


# ---------------- orina y riñones ----------------

@dibujo("orinar", "s-ardor-orinar", "e-orinar")
def _(p):
    p.c.inodoro(118, 160, 140)
    p.c.gotas([(88, 92), (104, 108)], 9, ORINA)
    p.c.llama(196, 96, 32)


@dibujo("s-orina-sangre")
def _(p):
    p.c.vaso(128, 140, 150, "#d84343", 0.65)


@dibujo("s-orina-mucho")
def _(p):
    p.c.inodoro(110, 160, 140)
    p.c.reloj(200, 54, 28, 0.3)
    for i in range(3):
        p.c.gota(190 + i * 18, 116 + (i % 2) * 10, 8, ORINA)


@dibujo("s-no-orina")
def _(p):
    p.c.inodoro(118, 160, 140)
    p.c.gota(118, 74, 12, ORINA)
    p.c.no(190, 70, 30)


@dibujo("s-orina-poco")
def _(p):
    p.c.vaso(128, 140, 150, ORINA, 0.12)
    p.c.flecha(206, 60, 206, 150, "#e53935", 8)


@dibujo("s-orina-oscura")
def _(p):
    p.c.vaso(128, 140, 150, "#8a5a1c", 0.65)


@dibujo("s-se-orina")
def _(p):
    p.foto("h-pelvis", tam=440, centro=(256, 270))
    x, y = p.P("pubis")
    p.c.gotas([(x - 6, y + 40), (x + 10, y + 60), (x - 14, y + 80)], 8, ORINA)


@dibujo("s-chorro")
def _(p):
    p.c.inodoro(118, 160, 140)
    for i, k in enumerate((0, 1)):
        p.c.gota(96 + i * 10, 76 + i * 22, 6, ORINA)
    p.c.reloj(200, 54, 26, 0.5)


@dibujo("s-dolor-rinon")
def _(p):
    p.foto("h-espalda", tam=420, centro=(256, 250), desvanecer=("abajo",))
    x, y = p.P("rinon-d")
    p.ilus(SV + "kidney-1.svg", x, y, 56, 70)
    p.c.dolor(x, y, 26)


# ---------------- piel, pelo y uñas ----------------

def piel(p, tintes=(), tam=280):
    p.foto("h-brazo", tam=tam, centro="antebrazo-d", tintes=list(tintes))
    return p.P("antebrazo-d")


@dibujo("s-comezon", "q-comezon")
def _(p):
    x, y = piel(p)
    p.c.ronchas(x, y, 70, 50, 5, "#ef9a9a", (5, 8))
    p.c.rasguno(x, y, 66, 3, -35)


@dibujo("alergia", "s-ronchas")
def _(p):
    x, y = piel(p)
    p.c.ronchas(x, y, 90, 80, 10, "#ef5350", (8, 13))


@dibujo("s-granos")
def _(p):
    x, y = piel(p)
    p.c.ronchas(x, y, 100, 90, 18, "#e57373", (4, 7))


@dibujo("s-puntos-rojos")
def _(p):
    x, y = piel(p)
    p.c.puntitos(x, y, 100, 90, 46, "#8e1b4a")


@dibujo("s-moretones")
def _(p):
    x, y = piel(p)
    p.c.moreton(x - 12, y + 6, 34)
    p.c.moreton(x + 30, y - 30, 22)


@dibujo("herida", "s-herida")
def _(p):
    x, y = piel(p)
    p.c.herida(x, y, 70, -40)


@dibujo("s-herida-no-sana")
def _(p):
    p.ilus(SV + "venous-leg-ulcer.svg", 110, 128, 200, 236)
    p.c.calendario(206, 196, 64, marcas=12)


@dibujo("s-quemadura")
def _(p):
    x, y = piel(p)
    p.c.quemadura(x, y, 40)
    p.c.llama(x + 60, y - 30, 22)


@dibujo("s-ampollas")
def _(p):
    x, y = piel(p)
    p.c.ampolla(x - 16, y + 4, 18)
    p.c.ampolla(x + 22, y - 18, 14)
    p.c.ampolla(x + 14, y + 26, 11)


@dibujo("s-piel-roja")
def _(p):
    x, y = piel(p, tintes=[("antebrazo-d", 60, "#e53935", 0.7)])
    p.c.calor(x + 50, y - 50, 44, 30, 2)
    p.c.hinchazon(x, y, 110, 90)


@dibujo("s-bolita")
def _(p):
    x, y = piel(p)
    p.c.bulto(x, y, 22)
    p.c.flecha(x + 74, y - 64, x + 26, y - 20, "#e53935", 6)


@dibujo("s-pus")
def _(p):
    x, y = piel(p)
    p.c.pus(x, y, 22)


@dibujo("s-piel-amarilla", "s-bebe-amarillo")
def _(p):
    if p.id == "s-bebe-amarillo":
        p.foto("b-cara", tam=380, desvanecer=("abajo",), amarillo=0.75)
    else:
        cara(p, tam=380, amarillo=0.75)


@dibujo("s-pelo")
def _(p):
    p.foto("h-nuca", tam=420, centro=(256, 200), desvanecer=("abajo",))
    for i in range(6):
        x, y = 150 + i * 14, 150 + (i % 3) * 18
        p.c.add(f'<path d="M{x} {y}q8 10 2 22" fill="none" stroke="#2b1d14" stroke-width="2.2" stroke-linecap="round"/>')
    p.c.flecha(206, 150, 206, 220, "#e53935", 6)


@dibujo("s-unas")
def _(p):
    piel_c = p.c.lineal([(0, "#c98d6c", 1), (1, "#8a5a40", 1)], 0, 0, 1, 0)
    una = p.c.lineal([(0, "#f3e3a0", 1), (1, "#b59a3c", 1)])
    p.c.add(f'<path d="M70 250V110c0-44 26-72 58-72s58 28 58 72v140z" fill="{piel_c}" stroke="#6d4c41" stroke-width="3"/>')
    p.c.add(f'<path d="M92 120c0-36 16-58 36-58s36 22 36 58v28c-12 8-60 8-72 0z" fill="{una}" stroke="#8a6d1c" stroke-width="3"/>')
    for x in (108, 124, 140):
        p.c.add(f'<path d="M{x} 74l4 66" stroke="#8a6d1c" stroke-width="2.5" stroke-linecap="round" opacity="0.8"/>')
    p.c.add('<path d="M150 70l-10 26" stroke="#5d4037" stroke-width="3" stroke-linecap="round"/>')

@dibujo("s-piojos")
def _(p):
    p.foto("h-nuca", tam=420, centro=(256, 200), desvanecer=("abajo",))
    p.ilus(PA + "louse-adult.svg", 128, 110, 110, 110)
    p.c.rasguno(196, 160, 40, 3, -30)


# ---------------- huesos, músculos y coyunturas ----------------

@dibujo("s-espalda")
def _(p):
    p.foto("h-espalda", tam=420, centro=(256, 250), desvanecer=("abajo",))
    p.c.dolor(*p.P("espalda-baja"), 38, fuerte=True)


@dibujo("s-cuello")
def _(p):
    p.foto("h-nuca", tam=420, centro=(256, 220), desvanecer=("abajo",))
    p.c.dolor(*p.P("nuca", dy=12), 36)


@dibujo("s-coyunturas")
def _(p):
    p.foto("h-pierna", tam=460, centro=(256, 210))
    x, y = p.P("rodilla-d")
    p.ilus(DH + "Anterior_view_of_knee_joint.svg", x, y, 110, 130)
    p.c.dolor(x + 6, y, 26)


@dibujo("s-coyuntura-hinchada")
def _(p):
    p.foto("h-rodilla", tam=400, tintes=[("rodilla-d", 60, "#e53935", 0.5)])
    x, y = p.P("rodilla-d")
    p.c.hinchazon(x, y, 120, 120)

@dibujo("s-musculos")
def _(p):
    p.ilus(SV + "musculature-front.svg", 100, 128, 170, 236)
    p.c.dolor(78, 150, 18)
    p.c.dolor(124, 90, 16)
    p.c.dolor(118, 200, 16)


@dibujo("s-calambres", "q-calambre")
def _(p):
    p.foto("h-pierna", tam=460, centro=(256, 300))
    x, y = p.P("pantorrilla-d")
    p.c.retortijon(x, y, 34)
    p.c.rayo(x + 70, y - 60, 22, 15)


@dibujo("s-tieso")
def _(p):
    p.foto("h-espalda", tam=460, centro=(256, 230), desvanecer=("abajo",))
    x, y = p.P("espalda-alta")
    p.c.add(f'<line x1="{x:.1f}" y1="{y - 50:.1f}" x2="{x:.1f}" y2="{y + 120:.1f}" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
            f'<line x1="{x:.1f}" y1="{y - 50:.1f}" x2="{x:.1f}" y2="{y + 120:.1f}" stroke="#5c6bc0" stroke-width="6" stroke-linecap="round"/>')
    p.c.sol(214, 44, 18)


@dibujo("s-no-mueve")
def _(p):
    p.foto("h-brazo", tam=420, centro=(256, 256))
    x, y = p.P("antebrazo-d")
    p.c.no(x + 20, y - 10, 46)


@dibujo("s-hueso-roto")
def _(p):
    p.foto("h-pierna", tam=460, centro=(256, 330))
    x, y = p.P("pantorrilla-d")
    p.c.add(f'<path d="M{x - 10:.1f} {y - 80:.1f}h20v60l-14 8l18 6l-8 10v60h-20v-58l12-8l-16-6l8-12z" fill="#fffaf0" stroke="#8d8d8d" stroke-width="2.5"/>')
    p.c.add(f'<path d="M{x - 26:.1f} {y - 2:.1f}l16 -6l10 10l14 -8l14 6" fill="none" stroke="#e53935" stroke-width="4.5" stroke-linejoin="round"/>')
    p.c.dolor(x + 44, y - 40, 18)

@dibujo("s-torcedura")
def _(p):
    p.foto("h-pierna", tam=300, centro="tobillo-d")
    x, y = p.P("tobillo-d")
    p.c.dolor(x, y, 30)
    p.c.flecha(x - 80, y + 40, x - 34, y - 6, "#e53935", 6, curva=0.45)

@dibujo("caida", "s-caida")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256), girar=60, en=(128, 136))
    p.c.add('<rect x="10" y="214" width="236" height="6" rx="3" fill="#8d6e63" opacity="0.55"/>')
    p.c.dolor(170, 196, 20)
    p.c.flecha(220, 40, 220, 120, "#e53935", 7)


@dibujo("s-cojea")
def _(p):
    p.foto("h-piernas", tam=480, centro=(256, 260))
    x, y = p.P("rodilla-d")
    p.c.dolor(x, y, 24)
    p.c.no(200, 50, 26)


# ---------------- regla y embarazo ----------------

def embarazada(p, tam=460, **kw):
    kw.setdefault("centro", (256, 256))
    return p.foto("e-lado", tam=tam, **kw)


@dibujo("embarazo")
def _(p):
    p.foto("e-cuerpo-lado", tam=500)

@dibujo("s-sangrado-vaginal")
def _(p):
    p.foto("m-pelvis", tam=440, centro=(256, 270))
    x, y = p.P("pubis")
    p.c.gotas([(x - 8, y + 44), (x + 10, y + 64)], 9, SANGRE)


@dibujo("s-regla-dolor")
def _(p):
    p.foto("m-abdomen", tam=460, centro=(256, 260))
    p.c.dolor(*p.P("vientre"), 36, fuerte=True)
    p.c.gota(206, 60, 11, SANGRE)


@dibujo("s-regla-atrasada")
def _(p):
    p.c.calendario(118, 140, 150, marcas=0)
    p.c.gota(118, 156, 14, SANGRE)
    p.c.no(200, 64, 30)


@dibujo("s-regla-mucha")
def _(p):
    p.c.calendario(110, 150, 120, marcas=0)
    for i, (x, y) in enumerate(((190, 60), (212, 100), (180, 120), (220, 150))):
        p.c.gota(x, y, 10, SANGRE)


@dibujo("s-flujo")
def _(p):
    p.foto("m-pelvis", tam=440, centro=(256, 270))
    x, y = p.P("pubis")
    p.c.gotas([(x - 6, y + 46), (x + 12, y + 64)], 9, "#d4c85a")
    p.c.add('<path d="M196 40q8-10 0-20M210 46q8-10 0-20M224 40q8-10 0-20" fill="none" stroke="#8bc34a" stroke-width="4" stroke-linecap="round"/>')


@dibujo("s-vientre-bajo")
def _(p):
    p.foto("m-abdomen", tam=460, centro=(256, 260))
    p.c.dolor(*p.P("vientre", dy=10), 38, fuerte=True)


@dibujo("liquido", "s-fuente")
def _(p):
    embarazada(p)
    x, y = p.P("pubis")
    p.c.gotas([(x - 4, y + 40), (x + 14, y + 62), (x - 10, y + 84)], 10, AGUA)


@dibujo("parto", "s-contracciones")
def _(p):
    embarazada(p)
    x, y = p.P("vientre")
    p.c.apretar(x + 10, y - 20, 110, "#d81b60")


@dibujo("bebe-movimiento", "s-bebe-mueve")
def _(p):
    embarazada(p)
    x, y = p.P("vientre")
    p.c.add(f'<g opacity="0.92"><circle cx="{x - 34:.1f}" cy="{y - 30:.1f}" r="30" fill="#fde0dc" stroke="#d81b60" stroke-width="2.5"/>'
            f'<circle cx="{x - 40:.1f}" cy="{y - 38:.1f}" r="11" fill="#f8bbd0"/><ellipse cx="{x - 28:.1f}" cy="{y - 22:.1f}" rx="13" ry="9" fill="#f8bbd0"/></g>')
    p.c.flecha(x + 50, y - 90, x + 50, y - 40, "#3949ab", 7)


@dibujo("s-emb-hinchazon")
def _(p):
    p.foto("m-cara", tam=360, centro=(256, 236), desvanecer=("abajo",), tintes=[("cachete-d", 40, "#ef9a9a", 0.4), ("cachete-i", 40, "#ef9a9a", 0.4)])
    x, y = p.P("boca")
    p.c.hinchazon(x, y - 30, 150, 160)


@dibujo("s-seno")
def _(p):
    p.foto("m-pecho", tam=440, desvanecer=("abajo",))
    x, y = p.P("pecho-i")
    p.c.bulto(x, y + 10, 13, "#c0846a")
    p.c.flecha(x + 64, y - 50, x + 18, y + 2, "#d81b60", 6)


# ---------------- partes íntimas ----------------

@dibujo("s-intimas-comezon")
def _(p):
    p.foto("h-pelvis", tam=440, centro=(256, 260))
    x, y = p.P("pubis")
    p.c.rasguno(x, y, 50, 3, -25)
    p.c.llama(x + 70, y - 40, 20)


@dibujo("s-intimas-llaga")
def _(p):
    p.foto("h-pelvis", tam=440, centro=(256, 260))
    x, y = p.P("pubis")
    p.c.ronchas(x, y, 46, 30, 5, "#e53935", (5, 8))
    p.c.flecha(x + 74, y - 60, x + 24, y - 10, "#e53935", 6)


@dibujo("s-intimas-desecho")
def _(p):
    p.foto("h-pelvis", tam=440, centro=(256, 260))
    x, y = p.P("pubis")
    p.c.gotas([(x - 6, y + 46), (x + 12, y + 64)], 9, "#d4c85a")


@dibujo("s-testiculo")
def _(p):
    p.foto("h-pelvis", tam=440, centro=(256, 260))
    x, y = p.P("pubis")
    p.c.dolor(x, y + 26, 30)


# ---------------- bebés y niños ----------------

def bebe(p, tam=380, **kw):
    kw.setdefault("desvanecer", ("abajo",))
    return p.foto("b-cara", tam=tam, **kw)


@dibujo("nino")
def _(p):
    p.foto("n-cuerpo", tam=520, en=(170, 128))
    p.pegar("b-cuerpo", (256, 256), 500, 70, 160, 150)


@dibujo("edad-nino-chico")
def _(p):
    p.foto("b-cuerpo", tam=500)

@dibujo("beber", "s-no-mama")
def _(p):
    bebe(p)
    x, y = p.P("boca")
    p.c.add(f'<g transform="rotate(-35 {x + 64:.1f} {y + 4:.1f})"><rect x="{x + 44:.1f}" y="{y - 28:.1f}" width="40" height="66" rx="12" fill="#e3f2fd" stroke="#64b5f6" stroke-width="3"/>'
            f'<rect x="{x + 46:.1f}" y="{y + 4:.1f}" width="36" height="32" rx="10" fill="#fff8e1"/>'
            f'<path d="M{x + 54:.1f} {y - 28:.1f}h20l-4 -18h-12z" fill="#ffcc80" stroke="#f57c00" stroke-width="2"/></g>')
    p.c.no(206, 196, 30)


@dibujo("dormido", "s-muy-dormido")
def _(p):
    bebe(p)
    p.c.zzz(170, 70, 26)
    p.c.estrella(60, 60, 8)


@dibujo("s-mollera")
def _(p):
    p.foto("b-cabeza", tam=420, desvanecer=("abajo",))
    x, y = 128, 92
    p.c.add(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="16" fill="#5d4037" opacity="0.28"/>')
    p.c.flecha(x, y - 72, x, y - 18, "#e53935", 7)


@dibujo("s-ojos-hundidos")
def _(p):
    bebe(p, tam=300, tintes=[("ojo-d", 26, "#5d4037", 0.55), ("ojo-i", 26, "#5d4037", 0.55)])
    for k in ("ojo-d", "ojo-i"):
        x, y = p.P(k)
        p.c.add(f'<path d="M{x - 22:.1f} {y + 14:.1f}q22 14 44 0" fill="none" stroke="#4e342e" stroke-width="3.5" stroke-linecap="round" opacity="0.8"/>')


@dibujo("s-llora-mucho")
def _(p):
    bebe(p)
    for k in ("ojo-d", "ojo-i"):
        x, y = p.P(k)
        p.c.lagrimas(x, y + 24, 7)
    p.c.add('<path d="M190 40l12 6l-12 6l12 6" fill="none" stroke="#e53935" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    p.c.add('<path d="M50 44l-12 6l12 6l-12 6" fill="none" stroke="#e53935" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')


@dibujo("s-panal-seco")
def _(p):
    p.c.panal(118, 140, 160)
    p.c.no(200, 64, 30)


@dibujo("s-tiraje")
def _(p):
    p.foto("b-torso", tam=440, desvanecer=("abajo",))
    x, y = p.P("estomago")
    p.c.add(f'<path d="M{x - 50:.1f} {y - 6:.1f}q50 34 100 0" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{x - 50:.1f} {y - 6:.1f}q50 34 100 0" fill="none" stroke="#e53935" stroke-width="4.5" stroke-linecap="round"/>')
    p.c.flecha(x, y - 70, x, y - 4, "#e53935", 7)


@dibujo("s-no-sube-peso")
def _(p):
    p.foto("b-cuerpo", tam=500, en=(100, 128))
    p.c.add('<rect x="160" y="150" width="80" height="34" rx="8" fill="#eceff1" stroke="#90a4ae" stroke-width="2.5"/>'
            '<rect x="172" y="158" width="56" height="16" rx="3" fill="#c8e6c9"/>'
            '<line x1="176" y1="166" x2="222" y2="166" stroke="#2e7d32" stroke-width="2.5"/>')
    p.c.flecha(200, 60, 200, 130, "#e53935", 7)


@dibujo("s-ombligo")
def _(p):
    p.foto("b-torso", tam=380, desvanecer=("abajo",))
    x, y = p.P("ombligo")
    p.c.elipse_tinte(x, y, 26, 26, "#e53935", 0.7)
    p.c.pus(x, y, 8)


@dibujo("s-rozadura")
def _(p):
    p.c.panal(128, 150, 170)
    p.c.ronchas(128, 166, 90, 40, 9, "#ef5350", (5, 9))


@dibujo("edad-recien-nacido")
def _(p):
    p.foto("b-cuerpo", tam=560, girar=90, en=(128, 140))
    p.c.add('<rect x="20" y="188" width="216" height="10" rx="5" fill="#bbdefb" opacity="0.8"/>')


@dibujo("edad-bebe")
def _(p):
    bebe(p, tam=400)


@dibujo("edad-nino-grande")
def _(p):
    p.foto("n-cuerpo", tam=500)

# ---------------- ánimo y sueño ----------------

@dibujo("s-tristeza")
def _(p):
    cara(p, tam=380)
    x, y = p.P("ojo-d")
    p.c.lagrimas(x, y + 22, 7)
    fx, fy = p.P("frente")
    p.c.nube(fx, fy - 62, 30, "#cfd8dc", "#78909c")
    for dx in (-18, 0, 18):
        p.c.add(f'<line x1="{fx + dx:.1f}" y1="{fy - 40:.1f}" x2="{fx + dx - 5:.1f}" y2="{fy - 26:.1f}" stroke="#4fc3f7" stroke-width="3.5" stroke-linecap="round"/>')


@dibujo("s-nervios")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.add(f'<path d="M{fx - 70:.1f} {fy - 40:.1f}c20-30 40 10 60-20s40 10 60-20s30 20 40 0" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{fx - 70:.1f} {fy - 40:.1f}c20-30 40 10 60-20s40 10 60-20s30 20 40 0" fill="none" stroke="#7e57c2" stroke-width="4" stroke-linecap="round"/>')
    p.c.gotas([(fx + 46, fy + 10)], 7, AGUA)


@dibujo("s-miedo")
def _(p):
    cara(p, tam=380, palido=0.25)
    fx, fy = p.P("frente")
    p.c.add(f'<path d="M{fx - 60:.1f} {fy - 30:.1f}l-14 -14M{fx + 60:.1f} {fy - 30:.1f}l14 -14M{fx:.1f} {fy - 52:.1f}v-18" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{fx - 60:.1f} {fy - 30:.1f}l-14 -14M{fx + 60:.1f} {fy - 30:.1f}l14 -14M{fx:.1f} {fy - 52:.1f}v-18" stroke="#5e35b1" stroke-width="4" stroke-linecap="round"/>')


@dibujo("s-no-duerme")
def _(p):
    cara(p, tam=380)
    p.c.luna(200, 46, 24)
    p.c.no(54, 52, 24)
    p.c.zzz(36, 60, 14, "#9fa8da")


@dibujo("s-duerme-mucho")
def _(p):
    p.c.cama(128, 160, 220)
    p.c.zzz(150, 70, 30)
    p.c.reloj(54, 60, 28, 0.85)


# ---------------- golpes, piquetes y mordidas ----------------

@dibujo("s-golpe")
def _(p):
    x, y = piel(p)
    p.c.moreton(x, y, 34)
    p.c.dolor(x, y, 22)
    for dx, dy in ((-50, -40), (50, -50)):
        p.c.estrella(x + dx, y + dy, 9)


@dibujo("s-alacran")
def _(p):
    x, y = piel(p, tintes=[("antebrazo-d", 30, "#ff1744", 0.5)])
    p.c.alacran(x + 44, y - 40, 104, ang=-35)
    p.c.add(f'<circle cx="{x - 8:.1f}" cy="{y + 14:.1f}" r="5" fill="#b71c1c" stroke="#fff" stroke-width="2"/>')


@dibujo("s-piquete")
def _(p):
    x, y = piel(p)
    p.c.ronchas(x - 10, y + 10, 10, 10, 1, "#ef5350", (13, 14))
    p.ilus(DB + "house_mosquito.svg", x + 36, y - 40, 120, 90)
    p.ilus(DB + "Common_house_spider.svg", 206, 206, 70, 70)


@dibujo("animal", "s-mordida-perro")
def _(p):
    x, y = piel(p, tam=300)
    for dx in (-20, -6, 8, 22):
        p.c.add(f'<circle cx="{x + dx:.1f}" cy="{y - 8 + abs(dx) * 0.2:.1f}" r="4.2" fill="#b71c1c"/><circle cx="{x + dx:.1f}" cy="{y + 22 - abs(dx) * 0.2:.1f}" r="4.2" fill="#b71c1c"/>')
    p.ilus(DB + "Dog.svg", 176, 66, 140, 100)


@dibujo("s-mordida-vibora")
def _(p):
    x, y = piel(p, tam=300)
    for dx in (-10, 10):
        p.c.add(f'<circle cx="{x + dx:.1f}" cy="{y:.1f}" r="5" fill="#b71c1c" stroke="#fff" stroke-width="2"/>')
    p.ilus(DB + "Japanese_striped_snake.svg", 170, 70, 150, 110)


@dibujo("s-veneno")
def _(p):
    p.c.add('<path d="M100 60h56v26l20 30v110a12 12 0 0 1 -12 12h-72a12 12 0 0 1 -12 -12v-110l20-30z" fill="#7cb342" stroke="#33691e" stroke-width="3"/>'
            '<rect x="96" y="44" width="64" height="20" rx="5" fill="#e53935" stroke="#8e0000" stroke-width="2"/>'
            '<rect x="94" y="140" width="68" height="66" rx="6" fill="#fff" stroke="#33691e" stroke-width="2"/>'
            '<circle cx="128" cy="164" r="14" fill="#212121"/><circle cx="123" cy="162" r="4" fill="#fff"/><circle cx="133" cy="162" r="4" fill="#fff"/>'
            '<path d="M110 186l36 14M146 186l-36 14" stroke="#212121" stroke-width="5" stroke-linecap="round"/>')


@dibujo("s-accidente")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256), girar=50, en=(110, 140))
    p.c.dolor(120, 130, 22)
    p.c.add('<path d="M170 50l30 0l14 22h20v26h-74z" fill="#ef5350" stroke="#8e0000" stroke-width="2.5"/>'
            '<circle cx="182" cy="100" r="10" fill="#37474f"/><circle cx="222" cy="100" r="10" fill="#37474f"/>')
    for dx, dy in ((-20, -10), (-30, 10)):
        p.c.estrella(160 + dx, 70 + dy, 8)


# ---------------- cómo se siente el dolor ----------------

@dibujo("q-punzante")
def _(p):
    x, y = piel(p)
    p.c.brillo(x, y, 40, "#ff3b2f", 0.4)
    for ang, dx, dy in ((-60, -16, 4), (-110, 14, -8), (-30, 6, 18)):
        p.c.alfiler(x + dx, y + dy, 52, ang)


@dibujo("q-ardor")
def _(p):
    x, y = piel(p, tintes=[("antebrazo-d", 50, "#ff3d00", 0.5)])
    p.c.llama(x - 18, y + 26, 32)
    p.c.llama(x + 22, y + 10, 26)


@dibujo("q-apretado")
def _(p):
    x, y = piel(p)
    p.c.brillo(x, y, 46, "#ff3b2f", 0.45)
    p.c.apretar(x, y + 10, 60)


@dibujo("q-colico")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 250))
    x, y = p.P("ombligo")
    p.c.brillo(x, y, 60, "#ff3b2f", 0.35)
    p.c.retortijon(x, y, 40)


@dibujo("q-late")
def _(p):
    x, y = piel(p)
    p.c.pulso(x, y, 16)
    p.c.corazon(206, 52, 18)


@dibujo("q-toques")
def _(p):
    x, y = piel(p)
    p.c.rayo(x - 30, y - 18, 30, ang=-15)
    p.c.rayo(x + 28, y + 22, 26, ang=20)


@dibujo("q-sordo")
def _(p):
    x, y = piel(p)
    p.c.brillo(x, y, 70, "#8e3b2f", 0.5)
    p.c.add(f'<rect x="{x - 26:.1f}" y="{y - 92:.1f}" width="52" height="34" rx="6" fill="#78909c" stroke="#37474f" stroke-width="2.5"/>'
            f'<text x="{x:.1f}" y="{y - 69:.1f}" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="18" fill="#fff" text-anchor="middle">kg</text>')
    p.c.flecha(x, y - 54, x, y - 16, "#546e7a", 7)


@dibujo("q-frio")
def _(p):
    x, y = piel(p, tintes=[("antebrazo-d", 60, "#64b5f6", 0.6)])
    p.c.copo(x - 20, y - 10, 22)
    p.c.copo(x + 32, y + 28, 15)
    p.c.dolor(x + 40, y - 40, 14)


# --- por dentro o por fuera (corte de la piel de Servier) ---

def corte_piel(p):
    p.ilus(SV + "skin-normal.svg", 128, 140, 230, 200, sombra=True)


@dibujo("d-dentro")
def _(p):
    corte_piel(p)
    p.c.dolor(128, 190, 30, fuerte=True)


@dibujo("d-fuera")
def _(p):
    corte_piel(p)
    p.c.dolor(128, 62, 30, fuerte=True)


@dibujo("d-ambos")
def _(p):
    corte_piel(p)
    p.c.dolor(96, 62, 24)
    p.c.dolor(160, 190, 24)


# --- cómo empezó, cuándo pasa ---

@dibujo("i-repente")
def _(p):
    p.c.rayo(128, 120, 70, 8)
    p.c.reloj(206, 200, 30, 0.05)


@dibujo("i-poco")
def _(p):
    for i in range(5):
        h = 30 + i * 30
        p.c.add(f'<rect x="{28 + i * 42}" y="{220 - h}" width="34" height="{h}" rx="6" fill="#ff7043" opacity="{0.35 + i * 0.15:.2f}" stroke="#e64a19" stroke-width="2"/>')
    p.c.flecha(40, 196, 226, 50, "#e53935", 7, curva=-0.15)


@dibujo("t-siempre")
def _(p):
    p.c.reloj(128, 128, 90, 0.999)


@dibujo("t-va-viene")
def _(p):
    d = "M18 150 q22 -100 44 0 t44 0 t44 0 t44 0 t44 0"
    p.c.add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#e53935" stroke-width="7" stroke-linecap="round"/>')
    p.c.reloj(206, 212, 26, 0.5)


@dibujo("t-noche")
def _(p):
    p.c.add('<rect x="20" y="20" width="216" height="216" rx="28" fill="#1a237e"/>')
    p.c.luna(118, 118, 66)
    for x, y in ((60, 60), (196, 70), (190, 190), (60, 196)):
        p.c.estrella(x, y, 9, "#fff59d")


@dibujo("t-manana")
def _(p):
    p.c.add('<rect x="20" y="20" width="216" height="216" rx="28" fill="#bbdefb"/>'
            '<path d="M20 170h216v38a28 28 0 0 1 -28 28h-160a28 28 0 0 1 -28 -28z" fill="#81c784"/>')
    p.c.sol(128, 150, 40)


# --- qué lo empeora ---

@dibujo("e-moverse")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256))
    for dx in (-1, 1):
        p.c.flecha(128 + dx * 40, 128, 128 + dx * 96, 128, "#5c6bc0", 7, curva=0.2 * dx)


@dibujo("e-caminar")
def _(p):
    p.ilus(SV + "runner.svg", 128, 128, 210, 230)


@dibujo("e-comer", "con-comida")
def _(p):
    p.ilus(GI + "plate.svg", 128, 150, 200, 150)
    p.ilus(GI + "salad.svg", 128, 138, 120, 100)
    p.ilus(GI + "fork.svg", 30, 140, 40, 170)
    p.ilus(GI + "spoon.svg", 226, 140, 40, 170)
    if p.id == "con-comida":
        p.c.pastilla(206, 52, 48, -30)


@dibujo("e-respirar")
def _(p):
    p.foto("h-torso", tam=420, centro=(256, 210), desvanecer=("abajo",))
    x, y = p.P("pecho")
    p.ilus(SV + "lung.svg", x, y + 18, 140, 120)
    p.c.flecha(40, 40, 92, 90, "#4fc3f7", 7)


@dibujo("e-toser")
def _(p):
    p.ilus(SV + "cough-2.svg", 128, 128, 230, 230)


@dibujo("e-acostarse")
def _(p):
    p.c.cama(128, 160, 220)
    p.foto("h-cuerpo", tam=520, centro=(256, 256), girar=90, en=(128, 118))


@dibujo("e-tocar")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 250))
    x, y = p.P("ombligo")
    p.c.dolor(x, y + 8, 30)
    for dx, dy in ((-70, -60), (0, -86), (70, -60)):
        p.c.flecha(x + dx, y + dy, x + dx * 0.45, y + dy * 0.45, "#5c6bc0", 7)

@dibujo("e-esfuerzo")
def _(p):
    p.ilus(PS + "carrying.svg", 128, 128, 200, 236)


@dibujo("e-frio")
def _(p):
    p.ilus(GI + "winter.svg", 128, 128, 170, 230)
    p.c.copo(200, 50, 22)


@dibujo("e-nada")
def _(p):
    # «nada»: una caja abierta y vacía (se ve el fondo)
    caja = p.c.lineal([(0, "#e9a75a", 1), (1, "#b8691f", 1)])
    lado = p.c.lineal([(0, "#f6c27a", 1), (1, "#d9903a", 1)])
    p.c.add('<path d="M40 120l88-38-6-44-92 40z" fill="#e2a050" stroke="#c98a3a" stroke-width="2"/>'
            '<path d="M128 82l88 38 10-42-92-40z" fill="#f0b25e" stroke="#c98a3a" stroke-width="2"/>'
            '<path d="M40 120l88-38 88 38-88 38z" fill="#6b4316"/>'
            '<path d="M40 120l88-38v24l-70 30z" fill="#4e300e"/>'
            f'<path d="M40 120l88 38v80l-88-38z" fill="{caja}" filter="{p.c.sombra(3, 3, 0.3)}"/>'
            f'<path d="M216 120l-88 38v80l88-38z" fill="{lado}"/>'
            '<path d="M40 120l88 38-18 30-90-40z" fill="#f3b964" stroke="#c98a3a" stroke-width="2"/>'
            '<path d="M216 120l-88 38 18 30 90-40z" fill="#f8cd86" stroke="#c98a3a" stroke-width="2"/>')
    p.c.add('<circle cx="212" cy="44" r="30" fill="#fff" stroke="#78909c" stroke-width="7"/>'
            '<path d="M191 65l42-42" stroke="#78909c" stroke-width="7" stroke-linecap="round"/>')


@dibujo("ant-ninguna")
def _(p):
    # «ninguna»: la persona sana, con una palomita
    p.foto("h-cuerpo", tam=520, centro=(256, 256))
    p.c.palomita(206, 56, 36)


# --- qué lo alivia ---

@dibujo("a-descanso")
def _(p):
    p.ilus(SV + "couch-potato.svg", 120, 140, 200, 200)


@dibujo("a-calor")
def _(p):
    x, y = piel(p)
    p.c.add(f'<rect x="{x - 50:.1f}" y="{y - 30:.1f}" width="100" height="60" rx="14" fill="#ff8a65" stroke="#d84315" stroke-width="3"/>')
    p.c.calor(x, y - 70, 70, 36)


@dibujo("a-frio")
def _(p):
    x, y = piel(p)
    p.c.add(f'<rect x="{x - 40:.1f}" y="{y - 30:.1f}" width="80" height="60" rx="10" fill="#e1f5fe" stroke="#4fc3f7" stroke-width="3" opacity="0.95"/>')
    p.c.copo(x, y, 20)


@dibujo("a-postura")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256), en=(90, 128))
    p.c.flecha(150, 70, 220, 160, "#43a047", 8, curva=-0.35)


# --- tratamientos ya usados ---

@dibujo("pastilla", "r-pastilla", "a-medicina")
def _(p):
    p.ilus(C0 + "Human_physiology/Marcel_Tisch/drugs.svg", 128, 128, 230, 160)


@dibujo("inyeccion", "r-inyeccion")
def _(p):
    p.ilus(SV + "syringe.svg", 128, 128, 236, 120, girar=-30)


@dibujo("r-pomada")
def _(p):
    p.ilus(SV + "ointment.svg", 128, 128, 236, 100, girar=-20)


@dibujo("planta", "r-te")
def _(p):
    p.c.add('<path d="M70 120h116v20c0 44-26 70-58 70s-58-26-58-70z" fill="#fff8e1" stroke="#8d6e63" stroke-width="3"/>'
            '<path d="M76 132h104c-2 34-24 62-52 62s-50-28-52-62z" fill="#c5a14a"/>'
            '<path d="M186 140c26 0 26 34 0 34" fill="none" stroke="#8d6e63" stroke-width="6"/>')
    for x, ang in ((104, -30), (150, 25)):
        p.c.add(f'<path d="M{x} 110c-20-30 0-60 30-70c6 30-8 60-30 70z" fill="#66bb6a" stroke="#2e7d32" stroke-width="2.5" transform="rotate({ang} {x} 110)"/>')
    p.c.calor(128, 70, 60, 30, 3)


@dibujo("r-remedio")
def _(p):
    p.c.add('<rect x="40" y="40" width="176" height="176" rx="30" fill="#fff3e0"/>')
    for i, (x, y, ang) in enumerate(((90, 120, -20), (128, 100, 0), (166, 120, 20))):
        p.c.add(f'<path d="M{x} {y + 60}c-24-44 0-90 0-90s24 46 0 90z" fill="#7cb342" stroke="#33691e" stroke-width="2.5" transform="rotate({ang} {x} {y + 60})"/>')
    p.c.add('<path d="M60 196h136" stroke="#8d6e63" stroke-width="8" stroke-linecap="round"/>')
    p.ilus(GI + "herb-jar-3.svg", 206, 72, 64, 80)


# ---------------- enfermedades y antecedentes ----------------

def organo_en_torso(p, ruta, punto, w, h, dx=0, dy=0, sexo="h"):
    p.foto(f"{sexo}-torso", tam=420, centro=(256, 220), desvanecer=("abajo",))
    x, y = p.P(punto)
    p.ilus(ruta, x + dx, y + dy, w, h)


@dibujo("diabetes", "ant-diabetes")
def _(p):
    p.ilus(GI + "sugar.svg", 96, 160, 150, 130)
    p.c.gota(186, 120, 20, SANGRE)
    p.c.add('<rect x="160" y="40" width="58" height="34" rx="8" fill="#37474f"/><rect x="166" y="46" width="46" height="20" rx="3" fill="#c8e6c9"/>'
            '<text x="189" y="62" font-family="Atkinson Hyperlegible, sans-serif" font-weight="700" font-size="15" fill="#1b5e20" text-anchor="middle">260</text>')


@dibujo("presion", "ant-presion")
def _(p):
    x, y = 128, 118
    p.c.add(f'<circle cx="{x}" cy="{y}" r="66" fill="#fff" stroke="#546e7a" stroke-width="8"/>')
    for k in range(9):
        import math
        a = math.radians(140 + k * 32.5)
        p.c.add(f'<line x1="{x + 48 * math.cos(a):.1f}" y1="{y + 48 * math.sin(a):.1f}" x2="{x + 58 * math.cos(a):.1f}" y2="{y + 58 * math.sin(a):.1f}" stroke="#37474f" stroke-width="3"/>')
    p.c.add(f'<path d="M{x} {y}L{x + 40} {y - 34}" stroke="#e53935" stroke-width="6" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="7" fill="#37474f"/>')
    p.c.add('<path d="M128 184q0 40 -40 50" fill="none" stroke="#546e7a" stroke-width="6"/><ellipse cx="80" cy="236" rx="22" ry="14" fill="#5c6bc0"/>')
    p.c.flecha(214, 140, 214, 60, "#e53935", 8)


@dibujo("ant-corazon")
def _(p):
    organo_en_torso(p, SV + "heart.svg", "corazon", 110, 120, -10, 6)


@dibujo("ant-rinon")
def _(p):
    p.foto("h-espalda", tam=420, centro=(256, 250), desvanecer=("abajo",))
    for k in ("rinon-d", "rinon-i"):
        x, y = p.P(k)
        p.ilus(SV + "kidney-1.svg", x, y, 62, 80, voltear=(k == "rinon-i"))


@dibujo("ant-pulmon")
def _(p):
    organo_en_torso(p, SV + "lung.svg", "pecho", 150, 130, 0, 14)
    p.ilus(SV + "inhaler.svg", 214, 200, 60, 90)


@dibujo("ant-tuberculosis")
def _(p):
    organo_en_torso(p, SV + "lung.svg", "pecho", 150, 130, 0, 14)
    p.c.puntitos(110, 150, 40, 40, 14, "#8d6e63")
    p.c.gota(206, 60, 12, SANGRE)


@dibujo("ant-higado")
def _(p):
    organo_en_torso(p, SV + "liver.svg", "estomago", 130, 100, -26, 6)


@dibujo("ant-vih")
def _(p):
    p.c.add('<path d="M128 40c-30 0-42 30-28 56l52 104l26-14l-46-90c-6-12 0-24 14-24s20 12 14 24l-46 90l26 14l52-104c14-26 2-56-28-56z" fill="#d32f2f" stroke="#8e0000" stroke-width="3" stroke-linejoin="round"/>')
    p.ilus(VI + "hiv-virus.svg", 206, 196, 70, 70)


@dibujo("ant-cancer")
def _(p):
    p.ilus(ON + "tumor.svg", 128, 128, 200, 200)


@dibujo("ant-anemia")
def _(p):
    cara(p, tam=380, palido=0.6, en=(96, 128))
    p.ilus(BL + "erythrocyte.svg", 206, 190, 80, 80)
    p.c.flecha(206, 120, 206, 150, "#e53935", 6)


@dibujo("ant-tiroides")
def _(p):
    p.ilus(ON + "thyroid-cancer-head.svg", 128, 128, 210, 210)


@dibujo("ant-embolia")
def _(p):
    p.ilus(SV + "brain-1.svg", 128, 128, 210, 170)
    p.c.brillo(150, 110, 34, "#b71c1c", 0.8)
    p.c.rayo(206, 52, 22, 10)


@dibujo("ant-operado")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 250))
    x, y = p.P("vientre")
    p.c.add(f'<line x1="{x - 50:.1f}" y1="{y - 20:.1f}" x2="{x + 50:.1f}" y2="{y + 10:.1f}" stroke="#a1453a" stroke-width="5" stroke-linecap="round"/>')
    for i in range(7):
        t = i / 6
        cx, cy = x - 50 + 100 * t, y - 20 + 30 * t
        p.c.add(f'<line x1="{cx - 3:.1f}" y1="{cy - 10:.1f}" x2="{cx + 3:.1f}" y2="{cy + 10:.1f}" stroke="#263238" stroke-width="2.5" stroke-linecap="round"/>')


@dibujo("ant-transfusion")
def _(p):
    p.c.add('<rect x="76" y="40" width="104" height="140" rx="22" fill="#c62828" stroke="#7f0000" stroke-width="3"/>'
            '<rect x="92" y="60" width="72" height="44" rx="6" fill="#fff"/>'
            '<path d="M128 66c-8 11-13 18-13 24a13 13 0 0 0 26 0c0-6-5-13-13-24z" fill="#c62828"/>'
            '<path d="M128 180v30q0 20 -30 26" fill="none" stroke="#c62828" stroke-width="6"/>'
            '<rect x="112" y="26" width="32" height="18" rx="5" fill="#90a4ae"/>')


@dibujo("h-fuma")
def _(p):
    p.c.add('<g transform="rotate(-20 128 150)"><rect x="40" y="136" width="170" height="26" rx="6" fill="#fafafa" stroke="#90a4ae" stroke-width="2.5"/>'
            '<rect x="40" y="136" width="46" height="26" rx="6" fill="#ffb74d"/><rect x="200" y="136" width="14" height="26" rx="4" fill="#ff7043"/></g>')
    for i, (dx, r) in enumerate(((0, 12), (12, 16), (2, 20))):
        p.c.add(f'<circle cx="{212 + dx}" cy="{96 - i * 28}" r="{r}" fill="#b0bec5" opacity="{0.6 - i * 0.12:.2f}"/>')


@dibujo("h-alcohol", "no-alcohol")
def _(p):
    p.ilus(GI + "wine.svg", 120, 132, 150, 210)
    if p.id == "no-alcohol":
        p.c.no(128, 128, 96)


@dibujo("h-lena")
def _(p):
    perfil(p, tam=520, en=(196, 120))
    p.c.lena(76, 214, 130)


@dibujo("h-drogas")
def _(p):
    p.ilus(C0 + "Human_physiology/va/syringe_with_blood.svg", 128, 96, 200, 90, girar=-20)
    p.ilus(C0 + "Human_physiology/Marcel_Tisch/pill_red.svg", 80, 196, 90, 50, girar=20)
    p.ilus(C0 + "Human_physiology/Marcel_Tisch/pill_yellow.svg", 176, 200, 90, 50, girar=-15)


# ---------------- grupos de síntomas ----------------

@dibujo("g-general")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256))
    p.c.elipse_tinte(128, 128, 80, 120, "#ff7043", 0.25)
    p.c.termometro(212, 200, 90, ang=20)


@dibujo("g-cabeza")
def _(p):
    cara(p, tam=400)
    fx, fy = p.P("frente")
    p.ilus(SV + "brain-1.svg", fx, fy - 30, 110, 86)


@dibujo("g-ojos")
def _(p):
    p.ilus(SV + "eye.svg", 128, 128, 236, 150)


@dibujo("g-oidos")
def _(p):
    perfil(p)
    for k in ("boca", "nariz"):
        x, y = p.P(k)
        p.c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="#fff" stroke-width="7"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="#1e88e5" stroke-width="3.5"/>')
    p.c.add('<circle cx="186" cy="138" r="22" fill="none" stroke="#fff" stroke-width="7"/><circle cx="186" cy="138" r="22" fill="none" stroke="#1e88e5" stroke-width="3.5"/>')


@dibujo("g-respiracion")
def _(p):
    organo_en_torso(p, SV + "lung.svg", "pecho", 150, 130, 0, 14)


@dibujo("g-corazon")
def _(p):
    organo_en_torso(p, SV + "heart.svg", "corazon", 110, 120, -10, 6)
    p.c.ecg(128, 210, 120)


@dibujo("g-estomago")
def _(p):
    p.foto("h-abdomen", tam=470, centro=(256, 240))
    x, y = p.P("estomago")
    p.ilus(SV + "stomach.svg", x + 6, y + 30, 120, 110)


@dibujo("g-orina")
def _(p):
    p.ilus(SV + "kidney-1.svg", 70, 90, 80, 100)
    p.ilus(SV + "kidney-1.svg", 186, 90, 80, 100, voltear=True)
    p.ilus(SV + "bladder.svg", 128, 196, 90, 90)
    p.c.gota(214, 200, 12, ORINA)


@dibujo("g-piel")
def _(p):
    p.ilus(SV + "skin.svg", 128, 128, 230, 200)


@dibujo("g-huesos")
def _(p):
    p.ilus(DH + "Anterior_view_of_knee_joint.svg", 128, 128, 170, 236)


@dibujo("g-mujer")
def _(p):
    p.foto("e-cuerpo-lado", tam=500)
    p.c.gota(206, 60, 12, SANGRE)

@dibujo("g-intimas")
def _(p):
    p.foto("h-pelvis", tam=440, centro=(256, 260))
    x, y = p.P("pubis")
    p.c.add(f'<path d="M{x:.1f} {y - 150:.1f}l40 16v36c0 30-18 50-40 60c-22-10-40-30-40-60v-36z" fill="#5c6bc0" stroke="#fff" stroke-width="4"/>'
            f'<path d="M{x - 14:.1f} {y - 104:.1f}l10 10l20-22" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')


@dibujo("g-nino")
def _(p):
    p.foto("b-cuerpo", tam=500)


@dibujo("g-animo")
def _(p):
    cara(p, tam=380)
    fx, fy = p.P("frente")
    p.c.nube(fx - 40, fy - 60, 26, "#cfd8dc", "#78909c")
    p.c.luna(fx + 60, fy - 60, 20)


@dibujo("g-accidentes")
def _(p):
    x, y = piel(p)
    p.c.herida(x - 10, y + 10, 56, -40)
    p.c.alacran(196, 60, 80, -30)


@dibujo("g-sintomas")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256))
    for k, r in (("frente", 12), ("pecho", 14), ("vientre", 14), ("rodilla-i", 11)):
        p.c.dolor(*p.P(k), r)
    p.c.termometro(214, 200, 80, ang=25)


@dibujo("g-antecedentes")
def _(p):
    p.ilus(PE + "Examination_Man.svg", 128, 128, 236, 220, viveza=1.6)


# ---------------- respuestas, tiempo y frases que ya existían ----------------

@dibujo("si")
def _(p):
    # «sí»: la cara asiente (arriba y abajo) y una palomita verde
    cara(p, tam=500, centro=(256, 236), en=(124, 132))
    p.c.flecha(222, 116, 222, 62, "#2e7d32", 9)
    p.c.flecha(222, 140, 222, 194, "#2e7d32", 9)
    p.c.palomita(48, 48, 36)


@dibujo("no")
def _(p):
    # «no»: la cara dice que no (a un lado y al otro) y una equis roja
    cara(p, tam=500, centro=(256, 236), en=(128, 136))
    p.c.flecha(70, 120, 18, 120, "#c62828", 9)
    p.c.flecha(186, 120, 238, 120, "#c62828", 9)
    p.c.tache(48, 48, 36)


@dibujo("duda", "ant-no-sabe")
def _(p):
    # «no sabe»: la cara pensando, con un signo de pregunta
    cara(p, tam=470, centro=(256, 250), en=(140, 140))
    p.c.add('<circle cx="56" cy="62" r="40" fill="#fff" stroke="#6a4fb3" stroke-width="5"/>'
            '<circle cx="78" cy="112" r="9" fill="#fff" stroke="#6a4fb3" stroke-width="4"/>'
            '<circle cx="90" cy="130" r="5" fill="#fff" stroke="#6a4fb3" stroke-width="3"/>')
    p.c.pregunta(56, 62, 30, "#6a4fb3")


@dibujo("pregunta")
def _(p):
    perfil(p, en=(170, 128))
    p.c.pregunta(56, 64, 40)


@dibujo("entendi")
def _(p):
    perfil(p, en=(150, 128))
    p.c.palomita(52, 70, 40)


@dibujo("no-entendi")
def _(p):
    perfil(p, en=(150, 128))
    p.c.pregunta(48, 64, 34, "#c62828")
    p.c.pregunta(80, 110, 22, "#c62828")


@dibujo("saludo")
def _(p):
    cara(p, tam=400, en=(150, 136))
    p.c.add('<path d="M18 26h92a16 16 0 0 1 16 16v34a16 16 0 0 1 -16 16h-56l-22 18v-18h-14a16 16 0 0 1 -16 -16v-34a16 16 0 0 1 16 -16z" fill="#fff" stroke="#16a589" stroke-width="4"/>')
    for i, c in enumerate(("#16a589", "#ffc93c", "#1f2a6b")):
        p.c.add(f'<circle cx="{44 + i * 22}" cy="59" r="8" fill="{c}"/>')

@dibujo("horas")
def _(p):
    p.c.reloj(128, 128, 90, 0.12)


@dibujo("hoy")
def _(p):
    p.c.calendario(118, 146, 150, marcas=1)
    p.c.sol(206, 50, 22)


@dibujo("dias")
def _(p):
    p.c.calendario(128, 136, 170, marcas=4)


@dibujo("semanas")
def _(p):
    p.c.calendario(128, 136, 170, marcas=13)


@dibujo("meses-tiempo")
def _(p):
    for i in range(3):
        p.c.calendario(96 + i * 30, 160 - i * 30, 130, marcas=15)


@dibujo("calendario")
def _(p):
    p.c.calendario(128, 140, 180, marcas=6)


@dibujo("meses")
def _(p):
    embarazada(p, en=(150, 128))
    p.c.calendario(56, 200, 80, marcas=9)


@dibujo("dolor")
def _(p):
    p.foto("h-cuerpo", tam=500, centro=(256, 256))
    p.c.dolor(*p.P("vientre"), 26)
    p.c.dolor(*p.P("rodilla-d"), 18)


@dibujo("escala-dolor")
def _(p):
    g = p.c.lineal([(0, "#43a047", 1), (0.5, "#fdd835", 1), (1, "#c62828", 1)], 0, 0, 1, 0)
    p.c.add(f'<rect x="16" y="196" width="224" height="30" rx="15" fill="{g}" stroke="#fff" stroke-width="3"/>')
    for i, (n, x) in enumerate(((0, 50), (3, 128), (5, 206))):
        p.c.add(f'<g transform="translate({x - 46} 64) scale(0.36)">')
        cara_dolor(p, n)
        p.c.add("</g>")
        p.c.add(f'<text x="{x}" y="218" font-family="sans-serif" font-size="22" font-weight="700" text-anchor="middle" fill="#fff">{(0, 5, 10)[i]}</text>')


def cara_dolor(p, n):
    import math
    colores = ("#43a047", "#8bc34a", "#fdd835", "#fb8c00", "#f4511e", "#c62828")
    c = colores[n]
    from capas import _mezcla
    g = p.c.radial([(0, _mezcla(c, "#ffffff", 0.45), 1), (1, c, 1)], 0.38, 0.32, 0.8)
    p.c.add(f'<circle cx="128" cy="128" r="104" fill="{g}" stroke="{_mezcla(c, "#000000", 0.35)}" stroke-width="5" filter="{p.c.sombra(3, 3, 0.3)}"/>')
    ojo = "#2b2230"
    if n == 0:
        p.c.add(f'<path d="M78 104q14-18 28 0M150 104q14-18 28 0" fill="none" stroke="{ojo}" stroke-width="8" stroke-linecap="round"/>')
    elif n < 4:
        p.c.add(f'<circle cx="92" cy="104" r="11" fill="{ojo}"/><circle cx="164" cy="104" r="11" fill="{ojo}"/>')
    else:
        p.c.add(f'<path d="M76 92l30 14M180 92l-30 14" stroke="{ojo}" stroke-width="8" stroke-linecap="round"/>')
    # cejas: tranquilas al principio; preocupadas (el lado de adentro sube) con más dolor
    cejas = (
        "M72 78q20-16 40-4M144 74q20-12 40 4",
        "M72 80q20-12 40-3M144 77q20-9 40 3",
        "M72 82h40M144 82h40",
        "M72 84l40-9M184 84l-40-9",
        "M72 80l40-14M184 80l-40-14",
        "M72 78l40-18M184 78l-40-18",
    )[n]
    p.c.add(f'<path d="{cejas}" fill="none" stroke="{ojo}" stroke-width="7" stroke-linecap="round"/>')
    if n <= 1:  # cachetes chapeados
        p.c.add('<ellipse cx="70" cy="140" rx="17" ry="11" fill="#ff8a80" opacity="0.45"/>'
                '<ellipse cx="186" cy="140" rx="17" ry="11" fill="#ff8a80" opacity="0.45"/>')
    if n >= 4:  # arrugas de la frente
        p.c.add(f'<path d="M108 48q20-8 40 0M114 36q14-6 28 0" fill="none" stroke="{_mezcla(c, "#000000", 0.45)}" stroke-width="4" stroke-linecap="round"/>')
    if n == 3:  # una gota de sudor
        p.c.add('<path d="M200 60c-6 9-10 15-10 20a10 10 0 0 0 20 0c0-5-4-11-10-20z" fill="#4fc3f7" stroke="#0277bd" stroke-width="2"/>')
    curva = (40, 22, 0, -16, -30, -40)[n]
    if n == 5:  # boca abierta, con los dientes apretados
        p.c.add(f'<path d="M80 176q48-46 96 0q-48 22-96 0z" fill="#5d1a1a" stroke="{ojo}" stroke-width="6" stroke-linejoin="round"/>'
                '<path d="M92 170q36-24 72 0" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    else:
        p.c.add(f'<path d="M76 {168 + curva * 0.2:.1f}q52 {curva:.1f} 104 0" fill="none" stroke="{ojo}" stroke-width="9" stroke-linecap="round"/>')
    if n >= 4:
        p.c.lagrimas(76, 128, 9)
    if n == 5:
        p.c.lagrimas(180, 128, 9)


for _n in range(6):
    RECETAS[f"cara-{_n}"] = (lambda n: (lambda p: cara_dolor(p, n)))(_n)


@dibujo("urgencias")
def _(p):
    p.c.add('<path d="M64 120a64 64 0 0 1 128 0v40h-128z" fill="#e53935" stroke="#8e0000" stroke-width="4"/>'
            '<rect x="46" y="156" width="164" height="34" rx="8" fill="#455a64"/>'
            '<path d="M96 104a32 32 0 0 1 32 -32" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.7"/>')
    for a in (-60, -30, 0, 30, 60):
        import math
        r = math.radians(a - 90)
        p.c.add(f'<line x1="{128 + 84 * math.cos(r):.1f}" y1="{120 + 84 * math.sin(r):.1f}" x2="{128 + 112 * math.cos(r):.1f}" y2="{120 + 112 * math.sin(r):.1f}" stroke="#ffca28" stroke-width="9" stroke-linecap="round"/>')


@dibujo("alarma")
def _(p):
    # «señales de alarma»: regresar al hospital, con el triángulo de aviso
    p.c.add('<rect x="70" y="96" width="166" height="140" rx="8" fill="#eceff1" stroke="#78909c" stroke-width="4"/>'
            '<rect x="124" y="60" width="58" height="46" rx="6" fill="#fff" stroke="#78909c" stroke-width="4"/>'
            '<path d="M153 69v28M139 83h28" stroke="#16a589" stroke-width="9" stroke-linecap="round"/>'
            '<rect x="134" y="186" width="38" height="50" fill="#5c6bc0"/>')
    for x in (88, 196):
        for y in (118, 154):
            p.c.add(f'<rect x="{x}" y="{y}" width="22" height="22" rx="3" fill="#90caf9"/>')
    p.c.flecha(40, 228, 120, 212, "#c62828", 9, curva=-0.3)
    g = p.c.lineal([(0, "#ffe082", 1), (1, "#ffb300", 1)])
    p.c.add(f'<path d="M58 12l50 88h-100z" fill="{g}" stroke="#e65100" stroke-width="6" stroke-linejoin="round" filter="{p.c.sombra(2, 2, 0.3)}"/>'
            '<rect x="53" y="40" width="10" height="34" rx="5" fill="#3e2723"/><circle cx="58" cy="86" r="6" fill="#3e2723"/>')


@dibujo("consulta", "explicar")
def _(p):
    p.ilus(PE + "Examination_Woman.svg" if p.id == "consulta" else PE + "counseling01.svg", 128, 128, 236, 220, viveza=1.6)


@dibujo("revisar")
def _(p):
    p.ilus(PE + "Examination_Man.svg", 128, 128, 236, 220, viveza=1.6)


@dibujo("muestra-sangre")
def _(p):
    p.ilus(PE + "taking-blood-sample.svg", 128, 128, 236, 220, viveza=1.6)


@dibujo("suero")
def _(p):
    p.ilus(PE + "drip_iv_treatment.svg", 128, 128, 236, 220, viveza=1.6)


@dibujo("radiografia")
def _(p):
    p.c.add('<rect x="30" y="24" width="196" height="208" rx="16" fill="#263238" stroke="#90a4ae" stroke-width="4"/>')
    p.ilus(DH + "view_of_thoracic_skelton.svg", 128, 128, 170, 190, sombra=False)
    p.c.add('<rect x="30" y="24" width="196" height="208" rx="16" fill="#4fc3f7" opacity="0.18"/>')


@dibujo("acuerdo", "familia")
def _(p):
    p.ilus(PE + ("counseling03.svg" if p.id == "familia" else "precounseling01.svg"), 128, 128, 236, 220, viveza=1.6)
    if p.id == "acuerdo":
        p.c.palomita(212, 44, 28)


@dibujo("decir-no")
def _(p):
    p.ilus(PE + "precounseling01.svg", 128, 140, 220, 200, viveza=1.6)
    p.c.tache(206, 50, 34)


@dibujo("interprete")
def _(p):
    p.ilus(PE + "Genetic_Counseling01.svg", 128, 150, 220, 200, viveza=1.6)
    p.c.add('<path d="M30 30h80a14 14 0 0 1 14 14v28a14 14 0 0 1 -14 14h-46l-20 16v-16h-14a14 14 0 0 1 -14 -14v-28a14 14 0 0 1 14 -14z" fill="#fff" stroke="#16a589" stroke-width="4"/>'
            '<path d="M226 22h-80a14 14 0 0 0 -14 14v28a14 14 0 0 0 14 14h46l20 16v-16h14a14 14 0 0 0 14 -14v-28a14 14 0 0 0 -14 -14z" fill="#ffc93c" stroke="#1f2a6b" stroke-width="4"/>')
    for i in range(3):
        p.c.add(f'<rect x="{60 + i * 12}" y="{48 - (i % 2) * 6}" width="6" height="{18 + (i % 2) * 12}" rx="3" fill="#16a589"/>')
        p.c.add(f'<rect x="{170 + i * 12}" y="{40 - (i % 2) * 6}" width="6" height="{18 + (i % 2) * 12}" rx="3" fill="#1f2a6b"/>')


@dibujo("hospital")
def _(p):
    p.c.add('<rect x="40" y="70" width="176" height="150" rx="8" fill="#eceff1" stroke="#78909c" stroke-width="4"/>'
            '<rect x="96" y="30" width="64" height="50" rx="6" fill="#fff" stroke="#78909c" stroke-width="4"/>'
            '<path d="M128 40v30M113 55h30" stroke="#16a589" stroke-width="9" stroke-linecap="round"/>'
            '<rect x="108" y="170" width="40" height="50" fill="#5c6bc0"/>')
    for x in (60, 172):
        for y in (96, 136):
            p.c.add(f'<rect x="{x}" y="{y}" width="24" height="24" rx="3" fill="#90caf9"/>')


@dibujo("regresar", "cita")
def _(p):
    p.c.calendario(96, 150, 140, marcas=1)
    if p.id == "regresar":
        p.c.flecha(214, 200, 214, 60, "#16a589", 10, curva=0.4)
    else:
        p.c.reloj(196, 70, 40, 0.3)


@dibujo("cartilla")
def _(p):
    p.c.add('<rect x="46" y="30" width="164" height="200" rx="14" fill="#c8e6c9" stroke="#2e7d32" stroke-width="4"/>'
            '<rect x="66" y="56" width="124" height="18" rx="4" fill="#2e7d32"/>')
    for i in range(4):
        p.c.add(f'<rect x="66" y="{92 + i * 30}" width="18" height="18" rx="3" fill="#fff" stroke="#2e7d32" stroke-width="2"/><path d="M69 {101 + i * 30}l5 5l9-10" fill="none" stroke="#2e7d32" stroke-width="3"/><rect x="94" y="{96 + i * 30}" width="90" height="10" rx="4" fill="#a5d6a7"/>')
    p.ilus(SV + "syringe.svg", 196, 200, 120, 60, girar=-30)


@dibujo("frasco")
def _(p):
    p.ilus(SV + "cough-syrup.svg", 90, 128, 120, 200)
    p.ilus(C0 + "Human_physiology/Marcel_Tisch/drugs.svg", 180, 170, 130, 100)


@dibujo("medicina-hoy")
def _(p):
    p.c.calendario(96, 150, 140, marcas=1)
    p.c.pastilla(196, 80, 70, -30)


@dibujo("medicina-mal")
def _(p):
    cara(p, tam=380, en=(150, 128), tintes=[("boca", 60, "#7cb342", 0.5)])
    p.c.pastilla(56, 70, 70, -30)
    p.c.tache(76, 190, 26)


@dibujo("una-vez", "dos-veces", "tres-veces")
def _(p):
    n = {"una-vez": 1, "dos-veces": 2, "tres-veces": 3}[p.id]
    if n == 1:
        p.c.pastilla(118, 128, 130, -20)
        p.c.sol(214, 214, 18)
        return
    for i in range(n):
        y = 60 + i * (140 / (n - 1))
        p.c.pastilla(96, y, 92, -20)
    p.c.sol(204, 56, 18)
    if n == 3:
        p.c.sol(204, 128, 14)
    p.c.luna(196, 200, 20)

@dibujo("todos-los-dias")
def _(p):
    p.c.calendario(128, 146, 190, marcas=15)
    p.c.pastilla(206, 46, 56, -30)
