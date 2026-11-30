# Cómo se hacen los dibujos a color

Cada respuesta, síntoma, parte del cuerpo y escenario de la app es una imagen
WebP de 256 × 256 en `frontend/img/pictos/`. No hay emojis ni dibujos de
línea en blanco y negro. Licencias y autores: `docs/ATTRIBUTIONS.md`.

## Las piezas

1. **Fotos del cuerpo realista** (`tomas.py`, con Blender): la misma persona
   del mapa del cuerpo (MakeHuman, CC0) vista de cerca: cara, perfil, ojo,
   oreja, cuello, pecho, abdomen, espalda, brazo, mano, rodilla, pie… de
   hombre y de mujer, y también niña, bebé y mujer embarazada. Cada toma
   guarda dónde quedan puntos del cuerpo (ojos, ombligo, rodillas…) para
   dibujar encima en el lugar exacto.
2. **Dibujos encima** (`capas.py`): dolor, calor, frío, hinchazón, gotas,
   ronchas, flechas, relojes, calendarios, las caritas de dolor… Son vectores
   propios con degradados y sombra suave.
3. **Ilustraciones médicas** de la colección bioicons: Servier Medical Art
   (CC BY 3.0), DBCLS TogoTV (CC BY 4.0) y algunas CC0. `componer.py` les
   quita el fondo, las recorta y las combina.

`dibujos.py` tiene una receta por dibujo (más de 270). `componer.py` las
corre y guarda cada imagen. `lista.py` dice cuáles usa la app y escribe
`frontend/js/pictos-datos.js`, que la app usa para saber qué nombres son
imagen (los demás son iconos de la interfaz, `scripts/iconos/sprite.py`).

## Pasos

```bash
# 1. Fotos del cuerpo (Blender; ver scripts/cuerpo/LEEME.md para instalarlo)
MAKEHUMAN_DATA=../cuerpo/trabajo/mh/makehuman/data ../cuerpo/trabajo/bpy/bin/python tomas.py trabajo/bases

# 2. Ilustraciones: solo las carpetas que se usan de bioicons
git clone --depth 1 --filter=blob:none --sparse https://github.com/duerrsimon/bioicons.git trabajo/bioicons
cd trabajo/bioicons && git sparse-checkout set --no-cone \
  '/static/icons/cc-by-3.0/Human_physiology/Servier' '/static/icons/cc-by-3.0/General_items/Servier' \
  '/static/icons/cc-by-3.0/Animals/Servier' '/static/icons/cc-by-3.0/Parasites/Servier' \
  '/static/icons/cc-by-3.0/Oncology/Servier' '/static/icons/cc-by-3.0/Viruses/Servier' \
  '/static/icons/cc-by-3.0/Blood_Immunology/Servier' '/static/icons/cc-by-3.0/People-Other/Servier' \
  '/static/icons/cc-by-4.0/Animals/DBCLS' '/static/icons/cc-by-4.0/Human_physiology/DBCLS' \
  '/static/icons/cc-by-4.0/People-Other/DBCLS' '/static/icons/cc-0/Human_physiology' && cd ../..

# 3. Componer los que usa la app (unos 5 minutos) y la lista para la app
python3 componer.py trabajo/bases trabajo/bioicons/static/icons ../../frontend/img/pictos $(python3 lista.py usados)
python3 lista.py datos
python3 ../update_shell.py
```

Para rehacer solo algunos: `python3 componer.py … ../../frontend/img/pictos si no fiebre`.

Reglas: la cruz nunca es roja (es un emblema protegido) y las caritas de
dolor son dibujos propios, no la escala Wong-Baker. Antes de usar un dibujo
de terceros, anotarlo en `docs/ATTRIBUTIONS.md`.

`build_pictos.py` es el programa de la versión anterior (dibujos de Fluent
Emoji dentro de `pictos.svg`); ya no se usa.
