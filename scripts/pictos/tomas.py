"""Fotos de cerca del cuerpo realista para los pictogramas (Blender, Cycles).

Usa la misma persona del mapa del cuerpo (scripts/cuerpo/escena.py). Por cada
toma guarda la foto con fondo transparente y la posición en píxeles de puntos
del cuerpo (ojos, rodillas, ombligo…) para dibujar encima en el lugar exacto.

Uso (con el Python de Blender, ver scripts/cuerpo/LEEME.md):
    MAKEHUMAN_DATA=… bpy/bin/python tomas.py CARPETA_DE_SALIDA [toma …]
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cuerpo"))
from escena import armar, camara, foto, proyectar  # noqa: E402

OUT = Path(sys.argv[1])
SOLO = set(sys.argv[2:])
OUT.mkdir(parents=True, exist_ok=True)
RES = 512


def puntos(e):
    """Puntos del cuerpo en coordenadas de Blender (x: izquierda del paciente,
    -y: frente, z: arriba)."""
    p, L, s = e["pts"], e["L"], e["s"]
    E = (p["l-eye"] + p["r-eye"]) / 2
    hh = float(L["head_half"])
    k = hh / 0.96          # medidas de la cara: 1 en el adulto, la cabeza del bebé es más chica
    zc = lambda key: float(L[key])  # noqa: E731
    V = lambda x, y, z: np.array([x, y, z], float)  # noqa: E731
    out = {
        "ojo-d": p["r-eye"], "ojo-i": p["l-eye"], "nariz": p["nose"], "boca": p["mouth"],
        "frente": E + V(0, 0.05 * k, 0.5 * k),
        "sien-d": E + V(-0.64 * k, 0.35 * k, 0.1 * k), "sien-i": E + V(0.64 * k, 0.35 * k, 0.1 * k),
        "cachete-d": p["r-eye"] + V(-0.1 * k, 0.0, -0.5 * k), "cachete-i": p["l-eye"] + V(0.1 * k, 0.0, -0.5 * k),
        "quijada-d": p["mouth"] + V(-0.5 * k, 0.3 * k, 0.0), "quijada-i": p["mouth"] + V(0.5 * k, 0.3 * k, 0.0),
        "oreja-d": V(-hh, E[1] + 1.05 * k, E[2] - 0.18 * k), "oreja-i": V(hh, E[1] + 1.05 * k, E[2] - 0.18 * k),
        "garganta": V(0, p["mouth"][1] + 0.45 * k, p["mouth"][2] * 0.4 + zc("clav") * 0.6),
        "pecho": V(0, p["breast"][1], (zc("breast") + zc("clav")) / 2),
        "corazon": V(0.5 * s, p["breast"][1], zc("breast") + 0.2 * s),
        "pecho-d": V(-0.95 * s, p["breast"][1], zc("breast") + 0.3 * s),
        "pecho-i": V(0.95 * s, p["breast"][1], zc("breast") + 0.3 * s),
        "estomago": p["xiph"], "ombligo": p["navel"],
        "vientre": (p["navel"] + p["pubis"]) / 2, "pubis": p["pubis"],
        "espalda-alta": V(0, 1.0 * s, zc("clav") - 0.9 * s),
        "espalda-baja": V(0, 1.0 * s, zc("navel")),
        "rinon-d": V(-0.85 * s, 1.0 * s, zc("navel") + 0.75 * s), "rinon-i": V(0.85 * s, 1.0 * s, zc("navel") + 0.75 * s),
        "nuca": p["neck"],
        "hombro-d": p["r-shoulder"], "hombro-i": p["l-shoulder"],
        "codo-d": p["r-elbow"], "codo-i": p["l-elbow"],
        "mano-d": p["r-hand"], "mano-i": p["l-hand"],
        "rodilla-d": p["r-knee"], "rodilla-i": p["l-knee"],
        "tobillo-d": p["r-ankle"], "tobillo-i": p["l-ankle"],
        "pie-d": (p["r-foot-1"] + p["r-foot-2"]) / 2, "pie-i": (p["l-foot-1"] + p["l-foot-2"]) / 2,
        "dedos-pie-d": p["r-toe-3-1"], "dedos-pie-i": p["l-toe-3-1"],
        "muslo-d": (p["r-upper-leg"] + p["r-knee"]) / 2, "muslo-i": (p["l-upper-leg"] + p["l-knee"]) / 2,
        "pantorrilla-d": (p["r-knee"] + p["r-ankle"]) / 2, "pantorrilla-i": (p["l-knee"] + p["l-ankle"]) / 2,
        "antebrazo-d": (p["r-elbow"] + p["r-hand"]) / 2, "antebrazo-i": (p["l-elbow"] + p["l-hand"]) / 2,
        "cabeza": p["head"],
    }
    return {key: np.asarray(val, float) for key, val in out.items()}


def tomas_de(e, cual):
    """Lista de (nombre, centro, vista, escala)."""
    P = puntos(e)
    L = e["L"]
    s = e["s"]
    z = lambda k: float(L[k])  # noqa: E731
    E = (P["ojo-d"] + P["ojo-i"]) / 2
    cara_c = np.array([0, 0, (E[2] + P["boca"][2]) / 2 + 0.25 * (float(L["head_half"]) / 0.96)])
    v = e["verts"]
    alto = v[:, 2].max() - v[:, 2].min()
    T = []
    if cual == "h" or cual == "m":
        T += [
            ("cara", cara_c, "front", 4.6),
            ("cara-cerca", np.array([0, 0, (E[2] + P["boca"][2]) / 2]), "front", 2.8),
            ("ojo", P["ojo-d"], "front", 1.3),
            ("cuello", np.array([0, 0, (P["boca"][2] + z("clav")) / 2]), "front", 3.6),
            ("torso", np.array([0, 0, (z("clav") + z("pubis")) / 2]), "front", 9.6),
            ("pecho", np.array([0, 0, (z("clav") + z("xiph")) / 2 + 0.2]), "front", 5.6),
            ("abdomen", np.array([0, 0, (z("xiph") + z("pubis")) / 2]), "front", 5.8),
            ("pelvis", np.array([0, 0, z("pubis") + 0.2]), "front", 4.8),
            ("espalda", np.array([0, 0, (z("clav") + z("pubis")) / 2]), "back", 9.6),
            ("espalda-baja", np.array([0, 0, z("navel") + 0.3]), "back", 5.4),
            ("nuca", np.array([0, 0, (P["boca"][2] + z("clav")) / 2]), "back", 4.6),
            ("perfil", np.array([0, (P["nariz"][1] + P["oreja-i"][1]) / 2 + 0.2, (E[2] + P["boca"][2]) / 2 + 0.1]), "left", 4.6),
            ("cuerpo", np.array([0, 0, (v[:, 2].max() + v[:, 2].min()) / 2]), "front", alto * 1.06),
        ]
    if cual == "h":
        T += [
            ("oreja", P["oreja-i"], "left", 1.9),
            ("brazo", P["antebrazo-d"], "front", 3.6),
            ("mano", P["mano-d"] + np.array([-0.35, 0, -0.5]), "front", 3.2),
            ("mano-lado", P["mano-d"] + np.array([0, 0, -0.5]), "right", 3.2),
            ("piernas", np.array([0, 0, (z("pubis") + v[:, 2].min()) / 2]), "front", 10.2),
            ("rodilla", P["rodilla-d"], "front", 3.4),
            ("pierna", (P["rodilla-d"] + P["tobillo-d"]) / 2, "front", 6.0),
            ("pie", P["pie-d"] + np.array([0, -0.2, 0.3]), (np.array([0, 1, -1.1]), np.array([0, 1, 1])), 3.6),
            ("pies", (P["pie-d"] + P["pie-i"]) / 2 + np.array([0, -0.2, 0.3]), (np.array([0, 1, -1.1]), np.array([0, 1, 1])), 7.2),
        ]
    if cual == "b":
        T += [
            ("cara", cara_c, "front", 4.6 * s * 1.9),
            ("cuerpo", np.array([0, 0, (v[:, 2].max() + v[:, 2].min()) / 2]), "front", alto * 1.08),
            ("cabeza", P["cabeza"] + np.array([0, -0.2 * s, 0.6 * s]), (np.array([0, 0.75, -1]), np.array([0, 1, 0.75])), 4.0 * s * 1.9),
            ("torso", np.array([0, 0, (z("clav") + z("pubis")) / 2]), "front", 9.6 * s * 1.15),
        ]
    if cual == "n":
        k = float(L["head_half"]) / 0.96
        T += [
            ("cara", cara_c, "front", 4.6 * k * 1.05),
            ("cuerpo", np.array([0, 0, (v[:, 2].max() + v[:, 2].min()) / 2]), "front", alto * 1.06),
        ]
    if cual == "e":
        T += [
            ("lado", np.array([0, -1.0, (z("breast") + z("pubis")) / 2]), "right", 9.0),
            ("cuerpo-lado", np.array([0, 0, (v[:, 2].max() + v[:, 2].min()) / 2]), "right", alto * 1.06),
        ]
    return T, P


MODELOS = {"h": ("male", "young", False), "m": ("female", "young", False), "b": ("male", "baby", False), "e": ("female", "young", True),
           "n": ("female", "child", False)}
indice_path = OUT / "tomas.json"
indice = json.loads(indice_path.read_text()) if indice_path.exists() else {}
for cual, (sex, edad, emb) in MODELOS.items():
    if SOLO and not any(n.startswith(cual + "-") for n in SOLO):
        continue
    e = armar(sex, edad=edad, embarazo=emb)
    T, P = tomas_de(e, cual)
    for nombre, centro, vista, escala in T:
        nombre = f"{cual}-{nombre}"
        if SOLO and nombre not in SOLO:
            continue
        cam = camara(e, centro, vista, escala, RES, RES)
        foto(e, OUT / f"{nombre}.png", 40)
        indice[nombre] = {k: [round(c, 1) for c in proyectar(cam, p)] for k, p in P.items()}
        indice_path.write_text(json.dumps(indice, indent=1, ensure_ascii=False))
        print("toma", nombre, flush=True)
print("LISTO", len(indice))
