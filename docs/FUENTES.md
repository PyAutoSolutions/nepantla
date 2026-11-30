# Fuentes de las frases clínicas y del catálogo de síntomas

## Estado: sin revisión clínica

Las 102 frases de `frontend/data/phrases.es.json`, los 168 síntomas, las
formas de describir el dolor y la lista de enfermedades son un **borrador**.
Los redactó el equipo de Nepantla, no personal de salud. El archivo lo dice en su
campo `clinical_review: "pendiente"` y la app lo repite en «Acerca de» y en
cada resumen.

**No deben usarse con pacientes** hasta que personal de salud las revise,
las corrija y firme esa revisión.

## Cómo se redactaron

- Preguntas cerradas (sí o no, tocar un dibujo, tocar el cuerpo) o
  indicaciones simples.
- Una sola idea por frase, sin tecnicismos, de 80 caracteres o menos.
- Ninguna frase sugiere un diagnóstico ni un tratamiento. Las indicaciones
  de medicina («dos veces al día») las elige el personal de salud; la app
  solo las reproduce.
- Para embarazo, niñez y señales de alarma se partió de listas oficiales
  mexicanas. Las frases son redacción propia a partir de esas listas.

## Listas oficiales consultadas

Consultadas el 13 de noviembre de 2026 (las de síntomas y dolor, el 29 de noviembre).

### Embarazo

| Fuente | Qué aporta |
|--------|------------|
| [NOM-007-SSA2-2016](https://www.gob.mx/cms/uploads/attachment/file/512098/NOM-007-SSA2-2016.pdf), numeral 5.3.1.3 | Signos y síntomas de urgencia obstétrica: presión alta, pérdida de la conciencia, convulsiones, dolor en la boca del estómago, dolor de cabeza intenso, sangrado, palidez, dolor abdominal, fiebre y salida de líquido |
| [IMSS, Maternidad: signos de alarma](https://www.imss.gob.mx/_maternidad2/estas-embarazada/signos-alarma) | Lista para la embarazada sobre cuándo acudir de urgencia |
| [Servicios de Salud de Veracruz, folleto 2024](https://www.ssaver.gob.mx/proteccioncontrariesgossanitarios/wp-content/uploads/sites/10/2024/07/2024-SIGNOS-DE-ALARMA-EMBARAZO.pdf) | Signos de alarma en lenguaje para la población |

La misma NOM-007, en su numeral 5.11.1.3.15, pide promover en los hospitales
de regiones indígenas la presencia de facilitadoras interculturales
(traductoras indígenas) que apoyen a las gestantes. Nepantla no sustituye a
esas personas: ayuda mientras llegan.

### Niño enfermo

| Fuente | Qué aporta |
|--------|------------|
| [NOM-031-SSA2-1999](https://platiica.economia.gob.mx/normalizacion/wp-content/uploads/sites/2/PDF_Normas_Publicas/031ssa2.pdf), numerales 7.2.6.1.3 y 8.2.5.1.3.1 | Signos de alarma por diarrea (sed intensa, come o bebe poco, muchas evacuaciones, fiebre, vómito, sangre) y por infección respiratoria (respiración rápida, hundimiento de costillas, dificultad para respirar, beber o amamantarse, empeoramiento) |
| [OPS/OMS, AIEPI: ayudas de trabajo](https://paho.org/sites/default/files/IM-JobAids-2005-06spa.pdf) | Signos generales de peligro: no puede beber o tomar pecho, vomita todo, convulsiones, muy dormido o inconsciente |
| [Servicios de Salud de Puebla, Día del Niño y la Niña](https://ss.puebla.gob.mx/images/areas/informate/Dia%20del%20Ni%C3%B1o%20y%20la%20Ni%C3%B1a%202025.pdf) | Las mismas señales en lenguaje para madres, padres y cuidadores |

### Síntomas y dolor (escenario nuevo, 29 de noviembre de 2026)

La pregunta «¿Qué siente?» ofrece 168 síntomas en 15 grupos. Cada síntoma
tiene un dibujo a color y un nombre en palabras de todos los días; el
catálogo completo está en `scripts/sintomas/catalogo.py`.

| Fuente | Qué aporta |
|--------|------------|
| [NOM-004-SSA3-2012, Del expediente clínico](https://www.gob.mx/cms/uploads/attachment/file/512094/NOM-004-SSA3-2012.pdf), numeral 6.1.1 | El «interrogatorio por aparatos y sistemas», los antecedentes y el padecimiento actual que pide el expediente clínico: de ahí el orden de los grupos y de las preguntas |
| [OMS y WONCA, CIAP-2 (ICPC-2)](https://www.who.int/standards/classifications/other-classifications/international-classification-of-primary-care) | La clasificación de los motivos de consulta en medicina general, en 17 capítulos por aparatos y sistemas. Cada grupo de Nepantla dice a qué capítulo corresponde (tabla abajo) y el resumen lo muestra |
| [Manual MSD, Evaluación del dolor](https://www.msdmanuals.com/es/professional/trastornos-neurol%C3%B3gicos/dolor/evaluaci%C3%B3n-del-dolor) | Cómo se evalúa el dolor: dónde, si es profundo o superficial, si se va a otra parte, qué lo empeora y qué lo alivia |
| [Álvarez Echeverri, Semiología del dolor](https://revistas.udea.edu.co/index.php/iatreia/article/download/3960/3675/11589) (Iatreia, U. de Antioquia) | Las preguntas clásicas del dolor: cómo empezó, desde cuándo, cuándo se presenta, intensidad y carácter (punzante, opresivo, cólico, pulsátil, sordo) |
| [Pérez y cols., versión española del DN4](https://hqlo.biomedcentral.com/articles/10.1186/1477-7525-5-66) (2007) | Las palabras para el dolor de los nervios: quemazón, frío doloroso, descargas eléctricas, hormigueo, pinchazos, entumecimiento, comezón |
| [IMSS, Protocolo de Atención Integral Código Infarto](https://imss.gob.mx/sites/all/statics/profesionalesSalud/investigacionSalud/historico/programas/06-pai-codigo-infarto.pdf) | Señales de alarma del corazón: dolor de pecho opresivo que se va al brazo, falta de aire, sudor frío, desmayo |
| [IMSS, boletín sobre Código Cerebro](https://imss.gob.mx/sites/all/statics/i2f_news/IMSS.%20Boletin.%20128.pdf) | Señales de alarma del cerebro: fuerza de un lado, boca chueca, habla, visión |
| [NOM-033-SSA2-2011, intoxicación por picadura de alacrán](https://platiica.economia.gob.mx/normalizacion/wp-content/uploads/sites/2/PDF_Normas_Publicas/033ssa2011.pdf) y [Servicios de Salud de Veracruz, alacranismo](https://ssaver.gob.mx/citver/wp-content/uploads/sites/37/2022/12/DO-Alacranismo.pdf) | El piquete de alacrán es urgencia médica; qué síntomas da |
| [Secretaría de Salud, tarjeta de tuberculosis](https://www.gob.mx/cms/uploads/attachment/file/662787/tarjeta_tb.pdf) | Tos de más de dos semanas, con flemas o con sangre, y demás síntomas que piden buscar tuberculosis |
| [INSP, ¿cómo se manifiesta la diabetes?](https://www.insp.mx/resources/images/stories/Centros/nucleo/docs/icce_01.pdf) | Mucha sed, orinar mucho, mucha hambre, bajar de peso, ver borroso, hormigueo |
| [CDC, guía de bolsillo del dengue en español](https://cdc.gov/dengue/media/pdfs/2024/09/Dengue-Clinical-Management-Pocket-Guide-Spanish.pdf) | Síntomas del dengue y sus signos de alarma |

**Los grupos y los capítulos de la CIAP-2.** Los nombres de los grupos son
sencillos a propósito; la letra es el capítulo de la CIAP-2 que les
corresponde. «Bebés y niños» no es un capítulo: junta, por edad, síntomas de
varios capítulos.

| Grupo en Nepantla | CIAP-2 |
|-------------------|--------|
| Todo el cuerpo | A, B, T |
| Cabeza y nervios | N |
| Ojos | F |
| Oídos, nariz, boca y garganta | H, R, D |
| Respiración y pecho | R |
| Corazón y circulación | K |
| Estómago y digestión | D |
| Orina y riñones | U |
| Piel, pelo y uñas | S |
| Huesos, músculos y coyunturas | L |
| Regla y embarazo | X, W |
| Partes íntimas | X, Y |
| Bebés y niños | varios (por edad) |
| Ánimo y sueño | P |
| Golpes, piquetes y mordidas | A, S, L |

**Cómo se describe el dolor en cada parte.** Al tocar una parte del cuerpo
(también los pies y las manos de cerca: dedo gordo, demás dedos, empeine,
tobillo por dentro y por fuera, planta, arco, talón, orilla, cada dedo de la
mano, palma, dorso y muñeca), la app pregunta, con audio y dibujos, cómo se
siente (12 formas: punzante, ardor, apretado, cólico, pulsátil, toques,
hormigueo, entumecido, sordo, frío que duele, comezón y calambre) y si
es por dentro, por fuera o las dos. Lo que se toca queda en el resumen, parte
por parte.

**Lo que el resumen pone arriba.** Solo ordena lo que la persona tocó; no es
diagnóstico:

- *Señales de alarma*: los síntomas que una fuente oficial de urgencia (Código
  Infarto, Código Cerebro, NOM-007, NOM-031, AIEPI, NOM-033) pone como señal de
  alarma, y las respuestas de sí o no que esas listas marcan (por ejemplo, «sí
  le falta el aire» o «el niño no puede tomar líquidos»). Junto a cada una va
  su fuente.
- *Datos importantes*: alergias a medicinas, medicinas que le han caído mal,
  embarazo, diabetes y presión alta.
- *Confirmar con intérprete*: las respuestas que conviene repasar («no entendí
  cómo tomar la medicina», «no estoy de acuerdo», «tengo preguntas») y toda
  frase donde se tocó «No entendí».
- *Síntomas que mencionan guías de detección*: los que solo aparecen en guías
  para **buscar** una enfermedad (tuberculosis, diabetes, dengue) o que son
  alarma solo en cierto caso (el zumbido de oídos, en el embarazo; la saliva
  abundante, tras un piquete de alacrán). Se mencionan con su guía, **sin
  llamarlos alarma**.

### Enfermedades que ya tiene y antecedentes (escenario nuevo)

Las seis preguntas siguen los apartados de la historia clínica de la
{link("nom-004")}: antecedentes personales patológicos (15 enfermedades
frecuentes, con dibujo), heredofamiliares, cirugías, transfusiones, hábitos
(incluido el humo de leña) y vacunas.

### Señales de alarma (para regresar)

Combina las fuentes anteriores. Son indicaciones de cuándo volver, no
valoraciones clínicas.

### Urgencias, medicinas y consentimiento

No parten de una lista oficial: son preguntas e indicaciones generales de
redacción propia. Son las que más necesitan la mirada de personal de salud.

El escenario de **consentimiento** tiene además un límite que la app
recuerda en pantalla: sirve para explicar pasos sencillos (sacar sangre,
poner suero). **No sustituye el consentimiento informado** de una cirugía o
de un procedimiento de riesgo, que necesita intérprete.

## Qué debe hacer la revisión clínica

1. Leer las 102 frases, los 168 síntomas, las formas del dolor y la lista de
   enfermedades, y marcar lo que sobra, falta o está mal dicho.
2. Confirmar que las cinco preguntas del modo emergencia son las correctas
   y están en el orden correcto.
3. Revisar que cada pregunta tenga el tipo de respuesta adecuado.
4. Revisar qué síntomas y respuestas van como «señal de alarma» y cuáles solo
   como «mencionados por una guía de detección»
   (`scripts/sintomas/catalogo.py`: `ALARMA_RESPUESTA`, `DETECCION`, `CONTEXTO`).
5. Revisar con una persona intérprete que cada frase se pueda decir de
   forma natural en la lengua (hay conceptos que no se traducen palabra por
   palabra).
6. Firmar la revisión: nombre, cédula o cargo y fecha. Con eso se cambia
   `clinical_review` en `phrases.es.json`.

Si cambia el texto de una frase que ya tiene grabaciones, esas grabaciones
deben volver a grabarse y revisarse.
