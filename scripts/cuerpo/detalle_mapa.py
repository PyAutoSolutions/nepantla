"""Junta las fotos de cerca de cada lado (detalle.py) en cuatro vistas del mapa
(pies, plantas, palmas y dorso de las manos) y saca sus zonas, igual que
zonemap.py. La derecha del paciente queda a la izquierda, como de frente.

Uso: python3 detalle_mapa.py CARPETA SEXO CARPETA_WEBP
Deja SEXO-VISTA-zonas.json en CARPETA y las imágenes .webp en CARPETA_WEBP.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import zonemap  # noqa: E402

zonemap.ZONES = json.load(open(Path(__file__).resolve().parent / "detalle_ids.json"))
NOMBRES = {"female": "mujer", "male": "hombre"}


MARGEN = 14  # píxeles del render alrededor de la parte del cuerpo
HUECO = 40   # entre el lado derecho y el izquierdo


PIERNA_ARRIBA = 70  # en la vista de los pies, cuánto de la espinilla se deja ver


def recorte(alfas, ids=None):
    """La caja que contiene la parte del cuerpo en las dos fotos (la misma
    para las dos, para que queden a la misma altura). Si se da `ids`, la
    espinilla no cuenta para la caja: solo se deja ver un pedacito."""
    alto, ancho = alfas[0].shape
    visible = np.maximum(*alfas) > 8
    if ids is not None:
        espinilla = [zonemap.ZONES.index(z) + 1 for z in zonemap.ZONES if z.startswith("f-espinilla")]
        pie = np.zeros_like(visible)
        for z in ids:  # cada foto por separado: los números de zona cambian con el lado
            pie |= (z > 0) & ~np.isin(z, espinilla)
        ys, _ = np.nonzero(pie)
        arriba = max(int(ys.min()) - PIERNA_ARRIBA, 0)
        visible[:arriba] = False
    ys, xs = np.nonzero(visible)
    return (max(int(ys.min()) - MARGEN, 0), min(int(ys.max()) + MARGEN + 1, alto),
            max(int(xs.min()) - MARGEN, 0), min(int(xs.max()) + MARGEN + 1, ancho))


def zonas_de(img_id):
    """El número de zona de cada píxel (como en zonemap.labels)."""
    ids = np.rint(img_id[..., 2].astype(np.float64) / 257.0).astype(np.int32)
    ids[img_id[..., 3] < 32768] = 0
    return ids


def juntar(carpeta, sexo, vista):
    """Pone lado a lado la foto del lado derecho y la del izquierdo, recortadas
    a la parte del cuerpo para que se vea lo más grande posible."""
    partes_b, partes_i = [], []
    for lado in ("der", "izq"):
        pre = carpeta / f"{sexo}-{vista}-{lado}"
        partes_b.append(np.array(Image.open(f"{pre}-beauty.png").convert("RGBA")))
        partes_i.append(cv2.imread(f"{pre}-id.png", cv2.IMREAD_UNCHANGED))
    ids = [zonas_de(i) for i in partes_i] if vista == "pies" else None
    y0, y1, x0, x1 = recorte([b[:, :, 3] for b in partes_b], ids)
    partes_b = [b[y0:y1, x0:x1] for b in partes_b]
    partes_i = [i[y0:y1, x0:x1] for i in partes_i]
    hueco_b = np.zeros((partes_b[0].shape[0], HUECO, 4), np.uint8)
    hueco_i = np.zeros((partes_i[0].shape[0], HUECO) + partes_i[0].shape[2:], partes_i[0].dtype)
    beauty = np.concatenate([partes_b[0], hueco_b, partes_b[1]], axis=1)
    ident = np.concatenate([partes_i[0], hueco_i, partes_i[1]], axis=1)
    pre = carpeta / f"{sexo}-{vista}"
    Image.fromarray(beauty).save(f"{pre}-beauty.png")
    cv2.imwrite(f"{pre}-id.png", ident)
    return pre


def main():
    carpeta, sexo, destino = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for vista in ("pies", "plantas", "manos", "dorso"):
        pre = juntar(carpeta, sexo, vista)
        out, beauty = zonemap.labels(str(pre))
        zs = zonemap.paths(out)
        h, w = out.shape
        Image.fromarray(beauty).save(destino / f"{NOMBRES[sexo]}-{vista}.webp", "WEBP", quality=80, method=6)
        json.dump({"w": int(round(w * zonemap.SCALE)), "h": int(round(h * zonemap.SCALE)), "zonas": zs},
                  open(f"{pre}-zonas.json", "w"))
        print(pre.name, w, h, "zonas", len(zs))


if __name__ == "__main__":
    main()
