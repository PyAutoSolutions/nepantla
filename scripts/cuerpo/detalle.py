"""Vistas de cerca del mapa del cuerpo: pies (arriba), plantas, palmas y dorso
de las manos. Mismo modelo y mismo render que el mapa (escena.py).

Para cada vista deja la foto y una imagen de zonas (un número por zona), igual
que render.py, para que zonemap.py saque los trazos.
Uso: MAKEHUMAN_DATA=… bpy/bin/python detalle.py SEXO CARPETA [muestras] [vistas]
(vistas: lista separada por comas, por ejemplo «pies,plantas»; sin ella, todas)
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy  # noqa: E402
import bmesh  # noqa: E402
from escena import armar, camara  # noqa: E402

sex, OUT = sys.argv[1], Path(sys.argv[2])
MUESTRAS = int(sys.argv[3]) if len(sys.argv) > 3 else 64
VISTAS = set(sys.argv[4].split(",")) if len(sys.argv) > 4 else {"pies", "plantas", "manos", "dorso"}
OUT.mkdir(parents=True, exist_ok=True)
IDS = json.load(open(Path(__file__).resolve().parent / "detalle_ids.json"))
NUM = {z: i + 1 for i, z in enumerate(IDS)}

e = armar(sex)
obj, verts, faces, L = e["obj"], e["verts"], e["faces"], e["L"]
vbone = e["vbone"]
P = np.stack([verts[:, 0], verts[:, 2], -verts[:, 1]], axis=1)  # de vuelta a MakeHuman: x, y arriba, z al frente

# normales por vértice (MakeHuman)
N = np.zeros_like(P)
for f in faces:
    a, b, c = P[f[0]], P[f[1]], P[f[2]]
    n = np.cross(b - a, c - a)
    for v in f:
        N[v] += n
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9


def lado_de(x):
    return "der" if x < 0 else "izq"


def b0(name):
    return name.split(".")[0]


# ---------- pies ----------
zp = np.zeros(len(P), int)  # vista «pies» (arriba)
zl = np.zeros(len(P), int)  # vista «plantas» (abajo)
for i, (p, n, bone) in enumerate(zip(P, N, vbone)):
    base = b0(bone)
    es_pie = base.startswith(("foot", "toe"))
    es_pierna = base.startswith("lowerleg")
    if not (es_pie or es_pierna):
        continue
    lado = lado_de(p[0])
    tob = L[f"{'r' if lado == 'der' else 'l'}-ankle"]
    adentro = abs(p[0]) < abs(tob[0])          # hacia la línea media del cuerpo
    cerca_tobillo = p[1] < tob[1] + 0.75
    lateral = n[0] if lado == "izq" else -n[0]  # > 0: la piel mira hacia afuera del cuerpo
    if es_pierna:
        if cerca_tobillo:
            # los huesitos del tobillo están a los lados; el frente del tobillo
            # sigue al empeine y la parte de atrás (el tendón) al talón
            if lateral > 0.35:
                z = f"p-tobillo-fuera-{lado}"
            elif lateral < -0.35:
                z = f"p-tobillo-dentro-{lado}"
            elif n[2] > 0:
                z = f"p-empeine-{lado}"
            else:
                z = f"p-talon-{lado}"
            zp[i] = NUM[z]
            zl[i] = NUM[f"p-talon-{lado}"] if p[2] < tob[2] - 0.15 else NUM[z]
        else:
            zp[i] = NUM[f"f-espinilla-{lado}"]
        continue
    # es pie
    if base.startswith("toe"):
        gordo = base.startswith("toe1")
        zp[i] = NUM[f"p-dedo-gordo-{lado}" if gordo else f"p-dedos-{lado}"]
        zl[i] = NUM[f"p-dedos-abajo-{lado}"]
        continue
    talon = p[2] < tob[2] - 0.25
    abajo = n[1] < -0.45
    if talon:
        zp[i] = zl[i] = NUM[f"p-talon-{lado}"]
        continue
    if abajo:
        frente = L[f"{'r' if lado == 'der' else 'l'}-toe-3-1"][2]
        if p[2] > frente - 0.75:
            zl[i] = NUM[f"p-planta-{lado}"]
        elif not adentro and abs(p[0]) > abs(tob[0]) + 0.25:
            zl[i] = NUM[f"p-orilla-{lado}"]
        else:
            zl[i] = NUM[f"p-arco-{lado}"]
        zp[i] = NUM[f"p-empeine-{lado}"]
    else:
        if p[1] > tob[1] - 0.35 and abs(lateral) > 0.5:
            zp[i] = NUM[f"p-tobillo-{'fuera' if lateral > 0 else 'dentro'}-{lado}"]
        else:
            zp[i] = NUM[f"p-empeine-{lado}"]
        zl[i] = NUM[f"p-orilla-{lado}"] if not adentro and abs(p[0]) > abs(tob[0]) + 0.25 else NUM[f"p-arco-{lado}"]

# ---------- manos ----------
DEDOS = {"finger1": "pulgar", "finger2": "indice", "finger3": "medio", "finger4": "anular", "finger5": "menique"}
zm = np.zeros(len(P), int)  # palmas
zd = np.zeros(len(P), int)  # dorso
marcos = {}
for lado, k in (("der", "r"), ("izq", "l")):
    mu = L[f"{k}-hand"]
    eje = L[f"{k}-finger-3-1"] - mu
    eje /= np.linalg.norm(eje)
    ancho = L[f"{k}-finger-2-1"] - L[f"{k}-finger-5-1"]
    ancho -= eje * (ancho @ eje)
    ancho /= np.linalg.norm(ancho)
    normal = np.cross(eje, ancho)
    # los dedos están un poco doblados hacia la palma: así se sabe qué lado es la palma
    if (L[f"{k}-finger-3-4"] - L[f"{k}-finger-3-1"]) @ normal < 0:
        normal = -normal
    marcos[lado] = (mu, eje, ancho, normal)

for i, (p, n, bone) in enumerate(zip(P, N, vbone)):
    base = b0(bone)
    es_mano = base.startswith(("wrist", "metacarpal", "finger"))
    es_brazo = base.startswith("lowerarm")
    if not (es_mano or es_brazo):
        continue
    lado = lado_de(p[0])
    mu, eje, ancho, normal = marcos[lado]
    rel = p - mu
    lejos = rel @ eje
    if es_brazo:
        if lejos > -0.9:
            zm[i] = zd[i] = NUM[f"m-muneca-{lado}"]
        continue
    if base.startswith("finger"):
        zm[i] = zd[i] = NUM[f"m-{DEDOS[base.split('-')[0]]}-{lado}"]
        continue
    if lejos < 0.25:
        zm[i] = zd[i] = NUM[f"m-muneca-{lado}"]
        continue
    palma = (n @ normal) > 0
    zm[i] = NUM[f"m-palma-{lado}"] if palma else NUM[f"m-dorso-{lado}"]
    zd[i] = zm[i]

# por cara: la zona que más se repite entre sus vértices. En un empate gana
# la zona que va antes en detalle_ids.json SIN contar el lado, para que los
# dos lados del cuerpo queden iguales (como en un espejo).
ORDEN = {}
for z, k in NUM.items():
    base = z.rsplit("-", 1)[0]
    ORDEN[k] = [b.rsplit("-", 1)[0] for b in IDS].index(base)


def por_cara(zv):
    out = []
    for f in faces:
        vals = [zv[v] for v in f if zv[v]]
        out.append(min(set(vals), key=lambda z: (-vals.count(z), ORDEN[z])) if vals else 0)
    return np.array(out, dtype=np.float32)

me = obj.data
for nombre, zv in (("zp", zp), ("zl", zl), ("zm", zm), ("zd", zd)):
    a = me.attributes.new(nombre, "FLOAT", "FACE")
    a.data.foreach_set("value", por_cara(zv))
json.dump({lado: {"n": marcos[lado][3].tolist(), "eje": marcos[lado][1].tolist(), "mu": marcos[lado][0].tolist()} for lado in marcos},
          open(OUT / f"{sex}-marcos-manos.json", "w"))

scene = e["scene"]
for o in list(scene.objects):
    if o.name != "cuerpo" and o.type == "MESH":
        o.hide_render = True  # ojos y chongo no se ven de cerca


def solo(atributo):
    """Deja visibles solo las caras con zona en esta vista."""
    vals = np.zeros(len(me.polygons), dtype=np.float32)
    me.attributes[atributo].data.foreach_get("value", vals)
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    quitar = [f for f, v in zip(bm.faces, vals) if v == 0]
    bmesh.ops.delete(bm, geom=quitar, context="FACES")
    nuevo = bpy.data.meshes.new(f"solo-{atributo}")
    bm.to_mesh(nuevo)
    bm.free()
    o = bpy.data.objects.new(f"solo-{atributo}", nuevo)
    o.data.materials.append(obj.data.materials[0])
    s = o.modifiers.new("sub", "SUBSURF")
    s.levels = s.render_levels = 2
    scene.collection.objects.link(o)
    return o


def renderiza(o, atributo, nombre, centro, mira, escala, ancho, alto):
    for x in scene.objects:
        if x.type == "MESH":
            x.hide_render = x is not o
    camara(e, centro, mira, escala, ancho, alto)
    scene.view_layers[0].material_override = None
    for x in scene.objects:
        if x.type == "LIGHT":
            x.hide_render = False
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.55
    scene.cycles.samples = MUESTRAS
    scene.cycles.use_denoising = True
    scene.cycles.filter_width = 1.5
    scene.cycles.max_bounces = 12
    scene.view_settings.view_transform = "AgX"
    scene.render.image_settings.color_depth = "8"
    scene.render.filepath = str(OUT / f"{nombre}-beauty.png")
    bpy.ops.render.render(write_still=True)
    # pasada de zonas
    idm = bpy.data.materials.get("id-" + atributo) or bpy.data.materials.new("id-" + atributo)
    idm.use_nodes = True
    t = idm.node_tree
    t.nodes.clear()
    at = t.nodes.new("ShaderNodeAttribute")
    at.attribute_type = "GEOMETRY"
    at.attribute_name = atributo
    mth = t.nodes.new("ShaderNodeMath")
    mth.operation = "DIVIDE"
    mth.inputs[1].default_value = 255.0
    em = t.nodes.new("ShaderNodeEmission")
    outn = t.nodes.new("ShaderNodeOutputMaterial")
    t.links.new(at.outputs["Fac"], mth.inputs[0])
    t.links.new(mth.outputs[0], em.inputs["Color"])
    t.links.new(em.outputs[0], outn.inputs["Surface"])
    scene.view_layers[0].material_override = idm
    for x in scene.objects:
        if x.type == "LIGHT":
            x.hide_render = True
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0
    scene.cycles.samples = 1
    scene.cycles.use_denoising = False
    scene.cycles.filter_width = 0.01
    scene.cycles.max_bounces = 0
    scene.view_settings.view_transform = "Raw"
    scene.render.image_settings.color_depth = "16"
    scene.render.filepath = str(OUT / f"{nombre}-id.png")
    bpy.ops.render.render(write_still=True)
    print("vista", nombre, flush=True)


# pies: una foto por pie (arriba y planta); luego se juntan en detalle_mapa.py
for lado, k in (("der", "r"), ("izq", "l")):
    f = (np.array(L[f"{k}-foot-1"]) + np.array(L[f"{k}-foot-2"])) / 2
    fb = np.array([f[0], -f[2], f[1]])
    if "pies" in VISTAS:  # de arriba y un poco de frente, con todo el tobillo
        o = bpy.data.objects.get("solo-zp") or solo("zp")
        renderiza(o, "zp", f"{sex}-pies-{lado}", fb + np.array([0, 0.45, 1.25]), (np.array([0, 1, -1.25]), np.array([0, 1, 1])), 4.4, 520, 700)
    if "plantas" in VISTAS:
        o = bpy.data.objects.get("solo-zl") or solo("zl")
        renderiza(o, "zl", f"{sex}-plantas-{lado}", fb + np.array([0, 0.35, 0]), "bottom", 3.9, 520, 700)

# manos: una foto por mano, mirando la palma o el dorso; luego se juntan en zonemap
for lado in ("der", "izq"):
    mu, eje, ancho, normal = (np.array(x) for x in marcos[lado])
    centro = mu + eje * 0.95
    cb = np.array([centro[0], -centro[2], centro[1]])
    nb = np.array([normal[0], -normal[2], normal[1]])
    ub = np.array([eje[0], -eje[2], eje[1]])
    for vista, atributo, signo in (("manos", "zm", -1), ("dorso", "zd", 1)):
        if vista not in VISTAS:
            continue
        o = bpy.data.objects.get(f"solo-{atributo}") or solo(atributo)
        renderiza(o, atributo, f"{sex}-{vista}-{lado}", cb, (signo * nb, ub), 3.4, 520, 700)
print("LISTO")
