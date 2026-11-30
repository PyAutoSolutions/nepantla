"""Arma en Blender la escena del cuerpo realista (MakeHuman CC0) para fotos de
cerca: pictogramas y vistas de detalle del pie y la mano.

Es la misma persona del mapa del cuerpo (render.py): mismas formas, misma piel,
mismo cabello y la misma ropa interior lisa. Aquí además se puede pedir un bebé
o un embarazo, y se calculan puntos del cuerpo (ojos, rodillas, ombligo…) para
saber dónde dibujar encima de cada foto.

Uso desde otro script (con el Python de Blender):
    from escena import armar
    e = armar("male")            # o "female", edad="baby", embarazo=True
"""
import math, sys, json
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector
from mhload import load_obj, morph, MH
from zones import dominant_bones, landmarks, face_landmarks, category

ALTO_ADULTO = 17.67  # altura del hombre adulto del mapa, en decímetros de MakeHuman

SKIN = "#A36D4E"


def pesos(sex, edad):
    return {f"macrodetails/{eth}-{sex}-{edad}.target": 1 / 3 for eth in ("african", "asian", "caucasian")}


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in c)


def smooth01(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def armar(sex="male", edad="young", embarazo=False):
    V, VT, F, FT, G = load_obj()
    M = morph(V, pesos(sex, edad))
    bones = dominant_bones(len(M))
    L = landmarks(M, F, G, sex)
    alto = M[:, 1].max() - M[:, 1].min()
    s = alto / ALTO_ADULTO
    if edad != "young":
        # landmarks() trae medidas de adulto: en un bebé se recalculan a escala
        L["pubis"] = L["l-upper-leg"][1] - 0.1 * s
        L["crotch"] = L["pubis"] - 0.75 * s
        L["navel"] = L["pubis"] + 1.3 * s
        L["breast"] = L["navel"] + 1.9 * s
        L["xiph"] = L["navel"] + 0.62 * (L["breast"] - L["navel"])
    cats = face_landmarks(M, F, G, bones, L)
    body = [i for i, g in enumerate(G) if g == "body"]

    if embarazo:
        # vientre de unos 7 meses: un bulto suave al frente, entre el pubis y el pecho
        yc = L["navel"] - 0.15
        P = M.copy()
        dy = (P[:, 1] - yc) / 1.55
        dx = P[:, 0] / 1.35
        front = smooth01((P[:, 2] - 0.2) / 0.9)
        torso = np.isin(cats, ["spine", "pelvis", "breast"])
        bump = np.exp(-(dx ** 2 + dy ** 2)) * front * torso
        M = M.copy()
        M[:, 2] += 1.35 * bump
        M[:, 1] -= 0.18 * bump * np.clip(dy, -1, 0)

    used = np.unique(np.concatenate([np.array(F[i]) for i in body]))
    remap = -np.ones(len(M), int)
    remap[used] = np.arange(len(used))
    P = M[used]
    verts = np.stack([P[:, 0], -P[:, 2], P[:, 1]], axis=1)
    faces = [[int(remap[v]) for v in F[i]] for i in body]
    vcat = np.array([cats[v] for v in used])
    vbone = [bones[v] for v in used]

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    me = bpy.data.meshes.new("cuerpo")
    me.from_pydata(verts.tolist(), [], faces)
    me.update()
    me.polygons.foreach_set("use_smooth", np.ones(len(faces), dtype=bool))

    cloth, hair, brow, lip = _mascaras(P, vcat, L, sex, edad, s)
    for name, arr in (("ropa", cloth), ("cabello", hair), ("ceja", brow), ("labio", lip)):
        a = me.attributes.new(name, "FLOAT", "POINT")
        a.data.foreach_set("value", arr.astype(np.float32))
    obj = bpy.data.objects.new("cuerpo", me)
    scene.collection.objects.link(obj)
    sub = obj.modifiers.new("sub", "SUBSURF")
    sub.levels = 2
    sub.render_levels = 2

    # volumen del cabello: se empujan hacia afuera los vértices con cabello
    me.update()
    nrm = np.zeros(len(me.vertices) * 3, dtype=np.float32)
    me.vertex_normals.foreach_get("vector", nrm)
    nrm = nrm.reshape(-1, 3)
    grueso = {"young": 0.07 if sex == "male" else 0.12}.get(edad, 0.025)
    w = smooth01(np.clip(hair / 0.25, 0, 1))
    co = verts + nrm * (grueso * w)[:, None]
    me.vertices.foreach_set("co", co.astype(np.float32).ravel())
    me.update()

    extra = []
    if sex == "female" and edad == "young":
        ye = L["l-eye"][1]
        back_z = P[vcat == "head"][:, 2].min()
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=1, location=(0, -(back_z - 0.22), ye + 0.05))
        bun = bpy.context.active_object
        bun.scale = (0.42, 0.34, 0.38)
        for p in bun.data.polygons:
            p.use_smooth = True
        extra.append(bun)

    obj.data.materials.append(_material_cuerpo(edad))
    hair_mat = bpy.data.materials.new("cabello_vol")
    hair_mat.use_nodes = True
    hb = hair_mat.node_tree.nodes["Principled BSDF"]
    hb.inputs["Base Color"].default_value = (*srgb("#1C1511"), 1)
    hb.inputs["Roughness"].default_value = 0.5
    hb.inputs["Specular IOR Level"].default_value = 0.35
    for o in extra:
        o.data.materials.append(hair_mat)
    _ojos(F, G, M)

    world = bpy.data.worlds.new("mundo")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.57, 0.6, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.55
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.view_transform = "AgX"

    # puntos del cuerpo en coordenadas de Blender
    def b(p):
        return np.array([p[0], -p[2], p[1]], dtype=float)

    pts = {k: b(v) for k, v in L.items() if isinstance(v, np.ndarray) and v.shape == (3,)}
    torso = np.isin(vcat, ["spine", "pelvis", "breast"]) & (np.abs(P[:, 0]) < 0.3 * s)
    for k in ("navel", "pubis", "breast", "xiph", "crotch"):
        cerca = torso & (np.abs(P[:, 1] - L[k]) < 0.2 * s)
        zf = float(P[cerca][:, 2].max()) if cerca.any() else 0.0
        pts[k] = np.array([0.0, -zf, float(L[k])])
    return {
        "scene": scene, "obj": obj, "verts": verts, "faces": faces, "vcat": vcat, "vbone": vbone,
        "L": L, "pts": pts, "s": s, "sex": sex, "edad": edad,
    }


def _mascaras(P, vcat, L, sex, edad, s):
    """Valores por vértice: >0 dentro de la ropa, el cabello, las cejas o los labios."""
    x, y, z = P[:, 0], P[:, 1], P[:, 2]
    ax = np.abs(x)
    n = len(P)
    lower = np.isin(vcat, ["pelvis", "spine", "thigh"])
    top = L["pubis"] + (0.85 if sex == "male" else 0.8) * s
    hip = (1.45 if sex == "male" else 1.4) * s
    wf = smooth01((z - (-0.35 * s)) / (0.7 * s))
    y_med = wf * (L["crotch"] - 0.02 * s) + (1 - wf) * (L["crotch"] - 0.3 * s)
    y_lat = wf * (L["pubis"] + 0.3 * s) + (1 - wf) * (L["pubis"] + 0.05 * s)
    t = np.clip((ax - 0.22 * s) / (hip - 0.22 * s), 0, 1) ** 0.85
    y_open = y_med + t * (y_lat - y_med)
    cloth = np.where(lower, np.minimum(top - y, y - y_open), -1.0)
    if sex == "female" and edad == "young":
        up = np.isin(vcat, ["breast", "spine", "shoulder"])
        yb = L["breast"]
        band = np.minimum(np.minimum(y - (yb - 0.62), (yb + 0.42) - y), 1.5 - ax)
        cloth = np.where(up, np.maximum(cloth, band), cloth)
    head = vcat == "head"
    ye, ym, hh = L["l-eye"][1], L["mouth"][1], L["head_half"]
    zl = np.clip(z, -0.4 * s, 1.2 * s)
    k = s if edad != "young" else 1.0
    level = np.interp(zl, np.array([-0.4, -0.1, 0.35, 0.75, 1.2]) * k,
                      [ym + 0.05 * k, ym + 0.15 * k, ye + 0.3 * k, ye + 0.52 * k, ye + 0.6 * k])
    level = level - 0.12 * k * np.clip(ax / hh, 0, 1) ** 2 * (z > 0.5 * k)
    if edad == "baby":
        level = level + 0.35 * k  # poco cabello
    ear = (ax > hh - 0.34 * k) & (y > ye - 0.8 * k) & (y < ye + 0.2 * k)
    hair = np.where(head & ~ear, y - level, -1.0)
    neck = vcat == "neck"
    hair = np.where(neck & (z < -0.2 * k), np.minimum(y - (ym + 0.05 * k), -0.2 * k - z), hair)
    xb = np.clip((ax - 0.1 * k) / (0.5 * k), 0, 1)
    yb_line = ye + 0.17 * k + 0.07 * k * np.sin(np.pi * np.clip(xb * 0.9 + 0.1, 0, 1))
    thick = (0.04 if sex == "male" else 0.032) * k * np.sqrt(np.clip(1 - ((ax - 0.34 * k) / (0.25 * k)) ** 2, 0, 1))
    brow = np.where(head & (z > L["l-eye"][2] - 0.45 * k) & (ax > 0.1 * k) & (ax < 0.58 * k) & (thick > 0.012 * k),
                    thick - np.abs(y - yb_line), -1.0)
    lip = np.where(head & (z > L["l-eye"][2] - 0.1 * k), 1 - np.sqrt((ax / (0.23 * k)) ** 2 + ((y - ym) / (0.09 * k)) ** 2), -1.0)
    return cloth, hair, brow, lip


def _material_cuerpo(edad):
    m = bpy.data.materials.new("cuerpo")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    out = t.nodes.new("ShaderNodeOutputMaterial")

    def bsdf(color, rough, sss=0.0, spec=0.4, sheen=0.0):
        b = t.nodes.new("ShaderNodeBsdfPrincipled")
        b.inputs["Base Color"].default_value = (*srgb(color), 1)
        b.inputs["Roughness"].default_value = rough
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (1, 0.4, 0.25)
        b.inputs["Subsurface Scale"].default_value = 0.08
        b.inputs["Specular IOR Level"].default_value = spec
        if sheen:
            b.inputs["Sheen Weight"].default_value = sheen
        return b

    def fac(name, soft):
        a = t.nodes.new("ShaderNodeAttribute")
        a.attribute_type = "GEOMETRY"
        a.attribute_name = name
        r = t.nodes.new("ShaderNodeMapRange")
        r.inputs["From Min"].default_value = -soft
        r.inputs["From Max"].default_value = soft
        r.interpolation_type = "SMOOTHSTEP"
        t.links.new(a.outputs["Fac"], r.inputs["Value"])
        return r.outputs["Result"]

    ropa = "#F2F4F7" if edad == "baby" else "#B4C3D3"  # pañal blanco en el bebé
    shader = bsdf(SKIN, 0.48, 0.25, 0.35).outputs[0]
    for name, color, rough, soft, extra in (("labio", "#91574A", 0.4, 0.3, {}), ("ceja", "#33251C", 0.7, 0.015, {}),
                                            ("cabello", "#1C1511", 0.55, 0.05, {}), ("ropa", ropa, 0.85, 0.012, {"sheen": 0.4, "spec": 0.2})):
        mix = t.nodes.new("ShaderNodeMixShader")
        t.links.new(fac(name, soft), mix.inputs[0])
        t.links.new(shader, mix.inputs[1])
        b = bsdf(color, rough, 0.2 if name == "labio" else 0.0, extra.get("spec", 0.35), extra.get("sheen", 0.0))
        t.links.new(b.outputs[0], mix.inputs[2])
        shader = mix.outputs[0]
    t.links.new(shader, out.inputs["Surface"])
    return m


def _ojos(F, G, M):
    eye_mat = bpy.data.materials.new("ojo")
    eye_mat.use_nodes = True
    nt = eye_mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.005, 0.004, 0.003, 1)
    ramp.color_ramp.elements[1].position = 0.06
    ramp.color_ramp.elements[1].color = (0.05, 0.025, 0.012, 1)
    e = ramp.color_ramp.elements.new(0.16)
    e.color = (0.07, 0.035, 0.015, 1)
    e = ramp.color_ramp.elements.new(0.19)
    e.color = (0.72, 0.68, 0.64, 1)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -1
    mr.inputs["From Max"].default_value = 1
    nt.links.new(sep.outputs["Y"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], ramp.inputs[0])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.08
    for side in ("l", "r"):
        idx = set()
        for f, g in zip(F, G):
            if g == f"helper-{side}-eye":
                idx.update(f)
        P = M[list(idx)]
        c = P.mean(axis=0)
        r = np.linalg.norm(P - c, axis=1).mean()
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1, location=(c[0], -c[2], c[1]))
        eo = bpy.context.active_object
        eo.scale = (r * 0.98,) * 3
        eo.data.materials.append(eye_mat)
        for p in eo.data.polygons:
            p.use_smooth = True


# ---------- cámara y luces ----------

DIRS = {
    "front": (Vector((0, 1, 0)), Vector((0, 0, 1))),     # mira hacia +Y (la cara ve a -Y)
    "back": (Vector((0, -1, 0)), Vector((0, 0, 1))),
    "right": (Vector((1, 0, 0)), Vector((0, 0, 1))),     # cámara a la derecha del paciente (x<0), mira a +X
    "left": (Vector((-1, 0, 0)), Vector((0, 0, 1))),
    "top": (Vector((0, 0, -1)), Vector((0, -1, 0))),     # desde arriba; arriba de la foto = frente del cuerpo
    "bottom": (Vector((0, 0, 1)), Vector((0, -1, 0))),   # desde abajo (planta del pie)
}


def camara(e, centro, mira, escala, ancho=512, alto=512):
    """Cámara ortográfica centrada en `centro` (coordenadas de Blender)."""
    scene = e["scene"]
    for o in list(scene.objects):
        if o.type in ("CAMERA", "LIGHT"):
            bpy.data.objects.remove(o, do_unlink=True)
    fwd, up = DIRS[mira] if isinstance(mira, str) else mira
    fwd = Vector(fwd).normalized()
    up = Vector(up).normalized()
    cam_d = bpy.data.cameras.new("cam")
    cam_d.type = "ORTHO"
    cam_d.ortho_scale = escala
    cam_d.clip_end = 400
    cam = bpy.data.objects.new("cam", cam_d)
    scene.collection.objects.link(cam)
    scene.camera = cam
    c = Vector(centro)
    cam.location = c - fwd * 80
    right = fwd.cross(up).normalized()
    upn = right.cross(fwd).normalized()
    from mathutils import Matrix
    cam.rotation_euler = Matrix((right, upn, -fwd)).transposed().to_euler()
    scene.render.resolution_x = ancho
    scene.render.resolution_y = alto
    scene.render.resolution_percentage = 100
    # luces suaves relativas a la cámara

    def sun(name, d_cam, strength, angle):
        d = bpy.data.lights.new(name, "SUN")
        d.energy = strength
        d.angle = math.radians(angle)
        o = bpy.data.objects.new(name, d)
        scene.collection.objects.link(o)
        v = (right * d_cam[0] + fwd * d_cam[1] + upn * d_cam[2]).normalized()
        o.rotation_euler = (-v).to_track_quat("Z", "Y").to_euler()

    sun("clave", (0.45, 1.0, -0.55), 3.2, 35)
    sun("relleno", (-0.6, 0.8, -0.2), 1.1, 60)
    sun("borde", (0.2, -1.0, -0.35), 1.6, 25)
    return {"c": np.array(c), "r": np.array(right), "u": np.array(upn), "esc": escala, "w": ancho, "h": alto}


def proyectar(cam, p):
    """Punto 3D (Blender) → píxel (x, y) de la foto."""
    d = np.asarray(p, float) - cam["c"]
    k = cam["esc"] / max(cam["w"], cam["h"])
    return (float(d @ cam["r"]) / k + cam["w"] / 2, cam["h"] / 2 - float(d @ cam["u"]) / k)


def foto(e, ruta, muestras=48):
    scene = e["scene"]
    scene.cycles.samples = muestras
    scene.cycles.use_denoising = True
    scene.render.image_settings.color_depth = "8"
    scene.render.filepath = str(ruta)
    bpy.ops.render.render(write_still=True)
