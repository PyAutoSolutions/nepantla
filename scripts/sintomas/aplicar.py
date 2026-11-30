"""Agrega el catálogo de catalogo.py a frontend/data/phrases.es.json.

Conserva el formato del archivo (un objeto por renglón) y falla si algún id ya
existe. El catálogo se agrega una sola vez; los datos del resumen (nombres
cortos de las fuentes, respuestas de alarma, etiquetas…) se ponen o se
actualizan cada vez que se corre.
Uso: python3 scripts/sintomas/aplicar.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import catalogo as C  # noqa: E402

RUTA = HERE.parents[1] / "frontend" / "data" / "phrases.es.json"


def j(v):
    return json.dumps(v, ensure_ascii=False)


def obj_inline(d):
    return "{ " + ", ".join(f"{j(k)}: {j(v)}" for k, v in d.items()) + " }"


def cerrar(texto, inicio):
    """Índice del corchete o llave que cierra el bloque que abre en `inicio`."""
    abre = texto[inicio]
    cierra = {"[": "]", "{": "}"}[abre]
    nivel = 0
    en_cadena = False
    i = inicio
    while i < len(texto):
        c = texto[i]
        if en_cadena:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                en_cadena = False
        elif c == '"':
            en_cadena = True
        elif c in "[{":
            nivel += 1
        elif c in "]}":
            nivel -= 1
            if nivel == 0:
                assert c == cierra
                return i
        i += 1
    raise ValueError("bloque sin cerrar")


def insertar_al_final(texto, clave, lineas):
    m = re.search(rf'\n  "{clave}": ([\[{{])', texto)
    ini = m.end() - 1
    fin = cerrar(texto, ini)
    antes = texto[:fin].rstrip()
    sep = "," if not antes.endswith(("[", "{")) else ""
    return antes + sep + "\n" + ",\n".join(lineas) + "\n  " + texto[fin:]


def con_campos(linea, campos):
    """Pone (o cambia) campos en un objeto escrito en un solo renglón, sea
    `{ … }` (una frase) o `"clave": { … }` (una opción)."""
    final = "," if linea.rstrip().endswith(",") else ""
    cuerpo = linea.rstrip().rstrip(",")
    llave = cuerpo.index("{")
    obj = json.loads(cuerpo[llave:])
    for k, v in campos.items():
        if v is None:
            obj.pop(k, None)
        else:
            obj[k] = v
    return cuerpo[:llave] + obj_inline(obj) + final


def datos_del_resumen(texto):
    """Agrega lo que el resumen necesita. Se puede correr las veces que sea."""
    datos = json.loads(texto)
    # fuentes nuevas del catálogo (las que ya estaban no se tocan)
    nuevas = [f'    {j(k)}: {{\n      "title": {j(v["title"])},\n      "url": {j(v["url"])}\n    }}'
              for k, v in C.FUENTES.items() if k not in datos["sources"]]
    if nuevas:
        texto = insertar_al_final(texto, "sources", nuevas)
        datos = json.loads(texto)
    lineas = texto.split("\n")
    # escenarios del catálogo: aviso y fuentes al día
    for s in C.ESCENARIOS:
        for n, l in enumerate(lineas):
            if l.strip() == f'"id": {j(s["id"])},':
                for m in range(n, n + 12):
                    if lineas[m].strip().startswith('"notice":'):
                        lineas[m] = f'      "notice": {j(s["notice"])},'
                    elif lineas[m].strip().startswith('"sources":'):
                        lineas[m] = f'      "sources": {j(s["sources"])}'
                    elif lineas[m].strip().startswith("}"):
                        break
    # grupos de síntomas: el capítulo de la CIAP-2
    for n, l in enumerate(lineas):
        m = re.match(r'    \{ "id": "([a-z]+)", "es": ', l)
        if m and m.group(1) in C.CAPITULO_CIAP:
            lineas[n] = con_campos(l, {"ciap": C.CAPITULO_CIAP[m.group(1)]})
    # nombres cortos de las fuentes (bloques de varios renglones)
    for clave, corto in C.CORTO.items():
        if clave not in datos["sources"]:
            continue
        i = next(n for n, l in enumerate(lineas) if l.startswith(f"    {j(clave)}: {{"))
        f = next(n for n in range(i, len(lineas)) if lineas[n].startswith("    }"))
        bloque = [l for l in lineas[i + 1:f] if not l.strip().startswith('"short"')]
        bloque[-1] = bloque[-1].rstrip(",") + ","
        bloque.append(f"      \"short\": {j(corto)}")
        lineas[i + 1:f] = bloque
    # opciones: «alarm» solo con fuentes de urgencia; lo demás, «mention»
    for n, l in enumerate(lineas):
        m = re.match(r'    "([a-z0-9-]+)": \{ "es"', l)
        if not m:
            continue
        oid = m.group(1)
        op = datos["options"][oid]
        todas = list(dict.fromkeys(op.get("alarm", []) + op.get("mention", [])))
        if not todas:
            continue
        if oid in C.CONTEXTO:
            alarma, mencion = [], todas
        else:
            alarma = [f for f in todas if f not in C.DETECCION]
            mencion = [f for f in todas if f in C.DETECCION]
        lineas[n] = con_campos(l, {"alarm": alarma or None, "mention": mencion or None})
    # frases del catálogo: si el catálogo cambió, el archivo lo sigue
    del_catalogo = {f["id"]: f for f in C.FRASES}
    for n, l in enumerate(lineas):
        m = re.match(r'    \{ "id": "([a-z]{3}-\d{3})"', l)
        if m and m.group(1) in del_catalogo:
            viejo = json.loads(l.strip().rstrip(","))
            campos = {k: v for k, v in del_catalogo[m.group(1)].items() if k != "id"}
            for k in ("answer_type", "multiple", "grouped", "options", "detail", "embedded"):
                if k not in campos and k in viejo:
                    campos[k] = None
            lineas[n] = con_campos(l, campos)
    # frases: alarma, datos importantes, cosas por confirmar y etiquetas
    for n, l in enumerate(lineas):
        m = re.match(r'    \{ "id": "([a-z]{3}-\d{3})"', l)
        if not m:
            continue
        pid = m.group(1)
        campos = {}
        if pid in C.ALARMA_RESPUESTA:
            valor, fuentes = C.ALARMA_RESPUESTA[pid]
            campos["alarm_if"] = valor
            campos["alarm_sources"] = fuentes if fuentes is not None else None
        if pid in C.IMPORTANTE_RESPUESTA:
            campos["important_if"] = C.IMPORTANTE_RESPUESTA[pid]
        if pid in C.CONFIRMAR_RESPUESTA:
            campos["confirm_if"] = C.CONFIRMAR_RESPUESTA[pid]
        if pid in C.ETIQUETA_RESUMEN:
            campos["summary_label"] = C.ETIQUETA_RESUMEN[pid]
        if campos:
            lineas[n] = con_campos(l, campos)
    texto = "\n".join(lineas)
    json.loads(texto)  # que siga siendo JSON válido
    return texto


def main():
    texto = RUTA.read_text(encoding="utf-8")
    datos = json.loads(texto)
    if "symptom_groups" in datos:
        nuevo = datos_del_resumen(texto)
        if nuevo != texto:
            RUTA.write_text(nuevo, encoding="utf-8")
            print("Catálogo ya aplicado; se actualizaron los datos del resumen.")
        else:
            print("Catálogo ya aplicado y datos del resumen al día; no se cambió nada.")
        return

    # 1) fuentes
    nuevas = []
    for k, v in C.FUENTES.items():
        assert k not in datos["sources"], k
        nuevas.append(f'    {j(k)}: {{\n      "title": {j(v["title"])},\n      "url": {j(v["url"])}\n    }}')
    texto = insertar_al_final(texto, "sources", nuevas)

    # 2) escenarios
    esc = []
    for s in C.ESCENARIOS:
        cuerpo = ",\n".join(f"      {j(k)}: {j(v)}" for k, v in s.items())
        esc.append("    {\n" + cuerpo + "\n    }")
    texto = insertar_al_final(texto, "scenarios", esc)

    # 3) frases de sistema
    if C.FRASES_SISTEMA:
        texto = insertar_al_final(texto, "system_phrases", [f"    {obj_inline(p)}" for p in C.FRASES_SISTEMA])

    # 4) opciones
    opciones = {}

    def agrega(oid, es, picto, alarma=None):
        assert oid not in datos["options"] and oid not in opciones, oid
        d = {"es": es, "pictogram": picto}
        if alarma:
            d["alarm"] = alarma
        opciones[oid] = d

    for _gid, _ges, _gpic, items in C.GRUPOS:
        for oid, es, picto, alarma in items:
            agrega(oid, es, picto, alarma)
    for lista in (C.SENSACIONES, C.PROFUNDIDAD, C.INICIO, C.PATRON, C.EMPEORA, C.ALIVIA,
                  C.TRATAMIENTOS, C.ENFERMEDADES, C.HABITOS):
        for oid, es, picto in lista:
            agrega(oid, es, picto)
    texto = insertar_al_final(texto, "options", [f"    {j(k)}: {obj_inline(v)}" for k, v in opciones.items()])

    # 5) grupos de síntomas y detalle del dolor, justo después de las opciones
    m = re.search(r'\n  "options": \{', texto)
    fin = cerrar(texto, m.end() - 1)
    fin_linea = texto.index("\n", fin)
    grupos = []
    for gid, ges, gpic, items in C.GRUPOS:
        grupos.append("    " + obj_inline({"id": gid, "es": ges, "pictogram": gpic, "options": [i[0] for i in items]}))
    bloque = (
        '\n  "symptom_groups": [\n' + ",\n".join(grupos) + "\n  ],"
        + '\n  "pain_detail": {\n'
        + f'    "qualities": {j([q[0] for q in C.SENSACIONES])},\n'
        + f'    "depth": {j([d[0] for d in C.PROFUNDIDAD])},\n'
        + '    "phrases": { "quality": "sin-012", "depth": "sin-013" }\n  },'
    )
    texto = texto[:fin_linea] + bloque + texto[fin_linea:]

    # 6) frases
    por_prefijo = {s["prefix"]: s["id"] for s in C.ESCENARIOS}
    frases = []
    for p in C.FRASES:
        d = {"id": p["id"], "scenario": por_prefijo[p["id"][:3]]}
        d.update({k: v for k, v in p.items() if k != "id"})
        frases.append(f"    {obj_inline(d)}")
    texto = insertar_al_final(texto, "phrases", frases)

    texto = datos_del_resumen(texto)
    nuevo = json.loads(texto)  # que siga siendo JSON válido
    RUTA.write_text(texto, encoding="utf-8")
    n_sint = sum(len(g[3]) for g in C.GRUPOS)
    print(f"Listo: {len(C.FRASES)} frases nuevas, {len(opciones)} opciones ({n_sint} síntomas en {len(C.GRUPOS)} grupos).")
    print("Frases en total:", len(nuevo["phrases"]))


if __name__ == "__main__":
    main()
