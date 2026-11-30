# Atribuciones y licencias

Nepantla no carga nada de otros servidores. Todo lo que usa viaja dentro del
repositorio y está en esta lista.

## Resumen

| Qué | Autoría | Licencia |
|-----|---------|----------|
| Código (backend, frontend, scripts, pruebas) | Autores de Nepantla | MIT (archivo `LICENSE`) |
| Iconos de la interfaz (`frontend/icons/pictos.svg`, 38) | 24 de **Fluent UI System Icons (Color)**, Microsoft Corporation; 13 dibujados para Nepantla y el logo | Fluent: MIT (`frontend/icons/LICENSE-fluent-color.txt`). Propios: CC BY 4.0 |
| Dibujos de contenido (`frontend/img/pictos/`, 297 imágenes a color) | Compuestos para Nepantla con renders propios del cuerpo (MakeHuman), dibujos propios e ilustraciones de **Servier Medical Art**, **DBCLS TogoTV** y autores CC0 (lista abajo) | Lo propio: CC BY 4.0. Cada ilustración de terceros conserva su licencia: CC BY 3.0 (Servier), CC BY 4.0 (DBCLS), CC0 |
| Imágenes del mapa del cuerpo (`frontend/img/cuerpo/`) | Render propio del modelo 3D de MakeHuman | Modelo: CC0 1.0. Imágenes: CC0 1.0 |
| Frases en español y catálogo de síntomas (`frontend/data/phrases.es.json`) | Originales de Nepantla | CC BY 4.0 |
| Letra Atkinson Hyperlegible | Braille Institute of America, Inc. (2020) | SIL Open Font License 1.1 (`frontend/fonts/OFL.txt`) |
| Generador de códigos QR (`frontend/vendor/qrcode.js`) | Kazuhiko Arase (2009) | MIT |
| Audios de prueba (`packs/`) | Generados por `scripts/make_test_packs.py` | CC0 1.0 |
| **Voces de cada lengua** | **Quien las grabó y su comunidad** | **La que elija cada comunidad** (ver la ficha y el `LICENSE.txt` de cada paquete) |

La licencia del código **no cubre las voces**. Ver `docs/GOVERNANCE.md`.

### Alcance del archivo `LICENSE`

El archivo `LICENSE` (MIT) cubre el **código** de Nepantla. No cubre las
voces: cada paquete de lengua pertenece a quien lo grabó y a su comunidad, y
lleva su propia licencia en su archivo `LICENSE.txt` y en su ficha. Las
frases en español y los dibujos de Nepantla se comparten con CC BY 4.0, y
cada material de terceros conserva la licencia de esta lista. (Esta nota
vivía al final de `LICENSE`; se movió aquí para que GitHub reconozca la
licencia MIT del código.)

Cómo atribuir en una sola línea: «Dibujos de Nepantla (CC BY 4.0), con
ilustraciones modificadas de Servier Medical Art (CC BY 3.0) y DBCLS TogoTV
(CC BY 4.0); iconos de Fluent UI System Icons de Microsoft (MIT)».

## Dibujos de contenido (`frontend/img/pictos/`)

Desde el 29 de noviembre de 2026 todo lo que la app muestra como respuesta,
síntoma, parte del cuerpo o escenario es una **imagen a color** de 256 × 256
píxeles (WebP). Ya no hay pictogramas de línea en blanco y negro ni emojis.
`frontend/js/pictos-datos.js` dice qué nombres son imagen; el resto son iconos
de la interfaz.

Cada imagen se arma con `scripts/pictos/componer.py` a partir de una receta de
`scripts/pictos/dibujos.py` (ver `scripts/pictos/LEEME.md`). Las piezas:

1. **El cuerpo, la cara, las manos y los pies**: renders propios del modelo
   humano de MakeHuman (CC0 1.0), hechos con Blender por
   `scripts/pictos/tomas.py`. Hay hombre, mujer, niña, bebé y mujer
   embarazada. No son fotos de personas reales ni imágenes de IA generativa.
2. **Lo que se dibuja encima** (dolor, calor, frío, hinchazón, gotas, flechas,
   relojes, calendarios, caritas de dolor…): dibujos vectoriales propios de
   `scripts/pictos/capas.py`, CC BY 4.0.
3. **Ilustraciones médicas de terceros**, tomadas de la colección
   **bioicons** (https://github.com/duerrsimon/bioicons, commit `30f1dd7`), que
   guarda cada dibujo en una carpeta con su licencia y su autor. Todas se
   **modificaron**: se recortaron, se les quitó el fondo, se cambió su tamaño
   y a veces su color o su saturación, y se combinaron con otras imágenes.

### Servier Medical Art (CC BY 3.0)

Ilustraciones de **Servier Medical Art**, de Servier (https://smart.servier.com),
con licencia Creative Commons Atribución 3.0 Unported
(https://creativecommons.org/licenses/by/3.0/). Modificadas. Archivos usados (39):

`ascaris-lumbricoides-female-adult`, `bladder`, `brain-1`, `burger`, `carrying`,
`conjunctivitis`, `couch-potato`, `cough-2`, `cough-syrup`, `erythrocyte`, `eye`,
`fork`, `heart`, `herb-jar-3`, `hiv-virus`, `inhaler`, `intestine`, `kidney-1`,
`liver`, `louse-adult`, `lung`, `musculature-front`, `ointment`, `plate`, `runner`,
`salad`, `skin-normal`, `skin`, `spoon`, `stomach`, `sugar`, `syringe`,
`teeth-gum-adult`, `thyroid-cancer-head`, `tumor`, `venous-disease-varicose-veins`,
`venous-leg-ulcer`, `wine`, `winter`.

### DBCLS TogoTV (CC BY 4.0)

Ilustraciones de **TogoTV**, © 2016 DBCLS TogoTV (https://togotv.dbcls.jp/),
con licencia Creative Commons Atribución 4.0 Internacional
(https://creativecommons.org/licenses/by/4.0/). Modificadas (además, a las
escenas con personas se les subió la saturación del color). Archivos usados (14):

`Anterior_view_of_knee_joint`, `Common_house_spider`, `Dog`, `Examination_Man`,
`Examination_Woman`, `Genetic_Counseling01`, `Japanese_striped_snake`,
`counseling01`, `counseling03`, `drip_iv_treatment`, `house_mosquito`,
`precounseling01`, `taking-blood-sample`, `view_of_thoracic_skelton`.

### Dominio público (CC0 1.0)

De la misma colección, sin obligación de atribuir: `drugs`, `pill_red` y
`pill_yellow` de Marcel Tisch, y `syringe_with_blood` de «va».

### Dos decisiones que conviene conocer antes de cambiar un dibujo

1. **Las cruces no son rojas.** La cruz roja sobre fondo blanco es un emblema
   protegido por los Convenios de Ginebra y por la legislación mexicana. En los
   dibujos de hospital la cruz es verde azulado, y la bolsa de sangre de
   «transfusión» lleva una gota, no una cruz.
2. **Las caritas de dolor (`cara-0` a `cara-5`) son propias.** No son la
   escala Wong-Baker FACES® ni la Faces Pain Scale Revised, que tienen sus
   propias condiciones de uso. Son seis dibujos originales que acompañan a los
   números del 0 al 10.

El significado nunca depende solo del color: cada dibujo se entiende por su
forma, y la app siempre dice el nombre (texto para el personal, audio para el
paciente y nombre accesible para los lectores de pantalla).

## Iconos de la interfaz (`frontend/icons/pictos.svg`)

Son los botones de la app (escuchar, atrás, inicio, ajustes, emergencia…), a
color. El archivo lo genera `scripts/iconos/sprite.py`.

- **Fluent UI System Icons, versión Color**, de Microsoft Corporation
  (https://github.com/microsoft/fluentui-system-icons), licencia MIT, tomados
  del paquete `@iconify-json/fluent-color` 1.1.316. El aviso completo está en
  `frontend/icons/LICENSE-fluent-color.txt`. Se usan: `ajustes`, `aviso`,
  `bandera`, `cerrar`, `descargar`, `documento`, `doble-revision`, `enlace`,
  `escudo`, `gente`, `inicio`, `interprete`, `lista`, `mas`, `microfono`, `ok`,
  `paciente`, `pantalla`, `repetir`, `resumen`, `sin-red`, `tarjeta`, `telefono`
  y la persona de `personal`.
- **Dibujados para Nepantla** con el mismo estilo (CC BY 4.0): `adelante`,
  `altavoz`, `atras`, `borrar`, `copiar`, `detener`, `emergencia`, `grabar`,
  `imprimir`, `info`, `menos`, `paquete`, `qr`, el estetoscopio de `personal` y
  el `logo`.

### Antes (hasta el 26 de noviembre de 2026)

Las versiones anteriores usaban pictogramas de línea propios y 56 dibujos de
**Fluent Emoji Flat** de Microsoft (MIT; el aviso sigue en
`frontend/icons/LICENSE-fluent-emoji.txt` y el programa que los armaba, en
`scripts/pictos/build_pictos.py`). Ya no se usan.

Si se agrega un dibujo o icono de terceros, hay que anotarlo aquí con su
autor, su licencia y su origen **antes** de usarlo.

## Imágenes del mapa del cuerpo

`frontend/img/cuerpo/*.webp` son renders hechos para Nepantla con Blender a
partir del modelo humano de **MakeHuman** (malla base, targets de forma y
esqueleto), que el proyecto MakeHuman publicó con licencia **CC0 1.0**
(https://github.com/makehumancommunity/makehuman, archivos `LICENSE.md` y
`LICENSE.ASSETS.md`). No son fotos de personas reales ni imágenes hechas con
IA generativa. Las zonas que se pueden tocar (`frontend/js/cuerpo-datos.js`)
salen del mismo modelo 3D. Cómo se generan: `scripts/cuerpo/LEEME.md`.
Las imágenes también se entregan con licencia CC0 1.0.

## Letra

**Atkinson Hyperlegible**, diseñada por el Braille Institute para que las
letras parecidas (I, l, 1; O, 0) se distingan mejor con baja visión.
Copyright 2020 Braille Institute of America, Inc. Licencia SIL Open Font
License 1.1; el texto completo está en `frontend/fonts/OFL.txt`. Se sirven
dos pesos (400 y 700) desde el propio servidor.

## Código QR

`frontend/vendor/qrcode.js` es «QR Code Generator for JavaScript», Copyright
(c) 2009 Kazuhiko Arase, licencia MIT. El archivo conserva su aviso original.
«QR Code» es marca registrada de DENSO WAVE INCORPORATED.

## Audios de prueba

Los archivos de `packs/pack-prueba-*` son tonos generados por computadora.
No contienen voz humana ni representan a ninguna lengua, comunidad o
persona. Se entregan al dominio público (CC0 1.0).

## Fuentes de las frases y del catálogo de síntomas

Las listas oficiales que se consultaron para redactar las frases de embarazo,
niñez y señales de alarma, y para ordenar los síntomas (NOM-004 y CIAP-2), están
en `docs/FUENTES.md`. Las frases y los nombres de los síntomas son redacción
propia a partir de esas listas; no copian su texto.

## Dependencias de Python

FastAPI, Uvicorn, Pydantic y python-multipart (para correr el servidor), y
pytest, httpx, Playwright, Pillow y zxing-cpp (solo para las pruebas). Cada
una conserva su propia licencia; se instalan con `pip` y no se redistribuyen
dentro de este repositorio. La conversión de audio usa ffmpeg con libopus,
que se instala aparte.
