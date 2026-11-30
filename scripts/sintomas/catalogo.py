"""Catálogo de síntomas, cómo se siente el dolor y antecedentes de Nepantla.

De aquí salen las opciones de frontend/data/phrases.es.json (ver aplicar.py).
Cada síntoma tiene: id de la opción, texto en español para el personal de
salud y el id de su dibujo. Los marcados con alarma=[fuentes] son señales de
alarma según esas fuentes oficiales: el resumen las pone primero. Eso NO es un
diagnóstico, solo ordena lo que la persona tocó.

Cómo se armó (ver docs/FUENTES.md):
- Los grupos siguen el «interrogatorio por aparatos y sistemas» que pide la
  NOM-004-SSA3-2012 del expediente clínico, con nombres sencillos, y los
  capítulos de la CIAP-2 (Clasificación Internacional de Atención Primaria de
  la OMS y la WONCA, la que se usa para los motivos de consulta en medicina
  general): cada grupo dice a qué capítulo corresponde (CAPITULO_CIAP).
- Las preguntas del dolor siguen la semiología clásica (cuándo empezó, dónde,
  si se va a otro lado, cómo es, qué tan fuerte, qué lo empeora o lo alivia) y
  el Manual MSD (dolor localizado o difuso, profundo o superficial).
- Las sensaciones del dolor usan las palabras de la versión española del
  cuestionario DN4 (quemazón, frío doloroso, descargas eléctricas, hormigueo,
  pinchazos, entumecimiento, escozor) más las de la semiología (punzante,
  opresivo, cólico, pulsátil, sordo).
- Las señales de alarma vienen de normas oficiales mexicanas y protocolos del
  IMSS: Código Infarto, Código Cerebro, NOM-007 (embarazo), NOM-031 y AIEPI
  (niños), NOM-033 (alacrán), NOM-006 (tuberculosis) y la guía de dengue de los
  CDC en español.

TODO ESTO ESTÁ SIN REVISIÓN CLÍNICA, igual que las frases.
"""

FUENTES = {
    "ciap-2": {
        "title": "OMS y WONCA, Clasificación Internacional de Atención Primaria, 2.ª edición (CIAP-2; en inglés ICPC-2): motivos de consulta en medicina general, en 17 capítulos por aparatos y sistemas",
        "url": "https://www.who.int/standards/classifications/other-classifications/international-classification-of-primary-care",
    },
    "nom-004": {
        "title": "NOM-004-SSA3-2012, Del expediente clínico (numeral 6.1.1: interrogatorio por aparatos y sistemas, antecedentes y padecimiento actual)",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/512094/NOM-004-SSA3-2012.pdf",
    },
    "imss-codigo-infarto": {
        "title": "IMSS, Protocolo de Atención Integral Código Infarto (dolor torácico opresivo irradiado, disnea, diaforesis, síncope)",
        "url": "https://imss.gob.mx/sites/all/statics/profesionalesSalud/investigacionSalud/historico/programas/06-pai-codigo-infarto.pdf",
    },
    "imss-codigo-cerebro": {
        "title": "IMSS, boletín sobre Código Cerebro: síntomas de evento vascular cerebral (fuerza, boca desviada, habla, visión)",
        "url": "https://imss.gob.mx/sites/all/statics/i2f_news/IMSS.%20Boletin.%20128.pdf",
    },
    "nom-033": {
        "title": "NOM-033-SSA2-2011, intoxicación por picadura de alacrán (urgencia médica)",
        "url": "https://platiica.economia.gob.mx/normalizacion/wp-content/uploads/sites/2/PDF_Normas_Publicas/033ssa2011.pdf",
    },
    "ssaver-alacran": {
        "title": "Servicios de Salud de Veracruz, definición operacional de alacranismo (dolor, parestesias, sialorrea, náusea, dolor abdominal)",
        "url": "https://ssaver.gob.mx/citver/wp-content/uploads/sites/37/2022/12/DO-Alacranismo.pdf",
    },
    "tb-tarjeta": {
        "title": "Secretaría de Salud, tarjeta de tuberculosis (tos con flemas o sangre, dolor de pecho o espalda, dificultad para respirar)",
        "url": "https://www.gob.mx/cms/uploads/attachment/file/662787/tarjeta_tb.pdf",
    },
    "insp-diabetes": {
        "title": "INSP, ¿cómo se manifiesta la diabetes? (orina mucho, mucha sed, mucha hambre, pérdida de peso, visión borrosa, hormigueo)",
        "url": "https://www.insp.mx/resources/images/stories/Centros/nucleo/docs/icce_01.pdf",
    },
    "cdc-dengue": {
        "title": "CDC, guía de bolsillo de manejo clínico del dengue en español (signos de alarma: dolor abdominal intenso, vómitos persistentes)",
        "url": "https://cdc.gov/dengue/media/pdfs/2024/09/Dengue-Clinical-Management-Pocket-Guide-Spanish.pdf",
    },
    "dn4-es": {
        "title": "Pérez C. y cols., versión española del cuestionario DN4 (Health Qual Life Outcomes 2007; 5:66)",
        "url": "https://hqlo.biomedcentral.com/articles/10.1186/1477-7525-5-66",
    },
    "msd-dolor": {
        "title": "Manual MSD, Evaluación del dolor (localización profunda o superficial, irradiación, qué lo empeora y qué lo alivia)",
        "url": "https://www.msdmanuals.com/es/professional/trastornos-neurol%C3%B3gicos/dolor/evaluaci%C3%B3n-del-dolor",
    },
    "udea-dolor": {
        "title": "Álvarez Echeverri T., Semiología del dolor (Iatreia, Universidad de Antioquia)",
        "url": "https://revistas.udea.edu.co/index.php/iatreia/article/download/3960/3675/11589",
    },
}

# Infarto, cerebro, embarazo, niños…: listas de fuentes para no repetir
INF = ["imss-codigo-infarto"]
CER = ["imss-codigo-cerebro"]
EMB = ["nom-007", "imss-maternidad"]
NIN = ["ops-aiepi", "nom-031"]

# (id de la opción, texto para el personal, id del dibujo, fuentes si es señal de alarma)
GRUPOS = [
    ("general", "Todo el cuerpo", "g-general", [
        ("s-fiebre", "Fiebre (calentura)", "fiebre", None),
        ("s-escalofrios", "Escalofríos", "s-escalofrios", None),
        ("s-sudor-noche", "Sudor en las noches", "s-sudor-noche", None),
        ("s-sudor-frio", "Sudor frío", "s-sudor-frio", INF),
        ("s-cansancio", "Cansancio, sin ganas de nada", "s-cansancio", None),
        ("s-debilidad", "Debilidad, sin fuerzas", "s-debilidad", None),
        ("s-dolor-cuerpo", "Le duele todo el cuerpo", "s-dolor-cuerpo", None),
        ("s-desmayo", "Se desmayó", "desmayo", INF),
        ("s-mareo", "Mareo", "mareo", None),
        ("s-peso", "Bajó de peso sin querer", "s-peso", ["insp-diabetes"]),
        ("s-sin-hambre", "No tiene hambre", "s-sin-hambre", None),
        ("s-mucha-sed", "Mucha sed", "s-mucha-sed", ["insp-diabetes"]),
        ("s-mucha-hambre", "Mucha hambre", "s-mucha-hambre", None),
        ("s-palido", "Está pálido", "s-palido", None),
        ("s-sangrado", "Sangrado que no para", "sangre", None),
        ("s-hinchazon", "Hinchazón", "hinchazon", None),
    ]),
    ("cabeza", "Cabeza y nervios", "g-cabeza", [
        ("s-dolor-cabeza", "Dolor de cabeza", "dolor-cabeza", None),
        ("s-cabeza-fuerte", "Dolor de cabeza muy fuerte, de repente", "s-cabeza-fuerte", None),
        ("s-convulsion", "Convulsiones (ataques)", "convulsion", NIN),
        ("s-boca-chueca", "Boca o cara chueca de repente", "s-boca-chueca", CER),
        ("s-sin-fuerza", "Un brazo o una pierna sin fuerza", "debilidad", CER),
        ("s-habla", "No puede hablar bien o no entiende", "s-habla", CER),
        ("s-confusion", "Confundido, no sabe dónde está", "s-confusion", None),
        ("s-hormigueo", "Hormigueo", "s-hormigueo", ["insp-diabetes"]),
        ("s-entumecido", "Parte del cuerpo dormida, no siente", "s-entumecido", None),
        ("s-temblor", "Temblor", "s-temblor", None),
        ("s-equilibrio", "Pierde el equilibrio", "s-equilibrio", None),
        ("s-cuello-tieso", "Cuello tieso, no lo puede doblar", "s-cuello-tieso", None),
        ("s-olvidos", "Se le olvidan las cosas", "s-olvidos", None),
        ("s-golpe-cabeza", "Se golpeó la cabeza", "golpe-cabeza", None),
    ]),
    ("ojos", "Ojos", "g-ojos", [
        ("s-ojo-rojo", "Ojo rojo", "s-ojo-rojo", None),
        ("s-ojo-dolor", "Dolor de ojo", "s-ojo-dolor", None),
        ("s-borroso", "Ve borroso", "vision", ["insp-diabetes"]),
        ("s-doble", "Ve doble", "s-doble", CER),
        ("s-no-ve", "Dejó de ver de repente", "s-no-ve", CER),
        ("s-lagana", "Lagañas o pus en el ojo", "s-lagana", None),
        ("s-ojo-comezon", "Comezón en los ojos", "s-ojo-comezon", None),
        ("s-luz", "La luz le molesta", "s-luz", None),
        ("s-ojos-amarillos", "Ojos amarillos", "s-ojos-amarillos", None),
        ("s-ojo-basura", "Le entró algo al ojo", "s-ojo-basura", None),
        ("s-parpado", "Párpado hinchado", "s-parpado", None),
    ]),
    ("oidos", "Oídos, nariz, boca y garganta", "g-oidos", [
        ("s-dolor-oido", "Dolor de oído", "s-dolor-oido", None),
        ("s-oye-menos", "No oye bien", "s-oye-menos", None),
        ("s-zumbido", "Zumbido en los oídos", "oido", EMB),
        ("s-oido-pus", "Le sale pus o agua del oído", "s-oido-pus", None),
        ("s-nariz-tapada", "Nariz tapada", "s-nariz-tapada", None),
        ("s-mocos", "Mocos, le escurre la nariz", "s-mocos", None),
        ("s-estornudos", "Estornudos", "s-estornudos", None),
        ("s-sangre-nariz", "Le sale sangre de la nariz", "s-sangre-nariz", None),
        ("s-garganta", "Dolor de garganta", "s-garganta", None),
        ("s-tragar", "Le duele o no puede tragar", "s-tragar", None),
        ("s-ronquera", "Ronquera, se le fue la voz", "s-ronquera", None),
        ("s-muela", "Dolor de muela", "s-muela", None),
        ("s-encias", "Le sangran las encías", "s-encias", None),
        ("s-llagas-boca", "Llagas en la boca", "s-llagas-boca", None),
        ("s-saliva", "Mucha saliva, babea", "s-saliva", ["ssaver-alacran"]),
        ("s-garganta-atorado", "Siente algo atorado en la garganta", "s-garganta-atorado", ["ssaver-alacran"]),
        ("s-cara-hinchada", "Labios, lengua o cara hinchados", "s-cara-hinchada", None),
    ]),
    ("respiracion", "Respiración y pecho", "g-respiracion", [
        ("s-tos", "Tos", "tos", None),
        ("s-tos-flema", "Tos con flema", "s-tos-flema", ["tb-tarjeta"]),
        ("s-tos-sangre", "Tos con sangre", "s-tos-sangre", ["tb-tarjeta"]),
        ("s-tos-larga", "Tos de más de 2 semanas", "s-tos-larga", ["tb-tarjeta"]),
        ("s-falta-aire", "Le falta el aire", "respirar", INF + NIN),
        ("s-silbido", "Silbido en el pecho al respirar", "s-silbido", None),
        ("s-respira-rapido", "Respira muy rápido", "s-respira-rapido", NIN),
        ("s-dolor-respirar", "Le duele el pecho al respirar", "s-dolor-respirar", None),
        ("s-labios-morados", "Labios o uñas moradas", "s-labios-morados", None),
        ("s-ahoga-acostado", "Se ahoga al acostarse", "s-ahoga-acostado", None),
    ]),
    ("corazon", "Corazón y circulación", "g-corazon", [
        ("s-dolor-pecho", "Dolor de pecho", "pecho", INF),
        ("s-pecho-apretado", "Pecho apretado, como un peso encima", "s-pecho-apretado", INF),
        ("s-dolor-brazo", "Dolor que se va al brazo, cuello o quijada", "s-dolor-brazo", INF),
        ("s-palpitaciones", "Siente el corazón muy rápido o brincado", "s-palpitaciones", None),
        ("s-pies-hinchados", "Pies o piernas hinchados", "s-pies-hinchados", None),
        ("s-pierna-roja", "Una pierna hinchada, roja y caliente", "s-pierna-roja", None),
        ("s-varices", "Venas saltadas (várices)", "s-varices", None),
        ("s-manos-frias", "Manos o pies fríos o morados", "s-manos-frias", None),
    ]),
    ("estomago", "Estómago y digestión", "g-estomago", [
        ("s-dolor-estomago", "Dolor de estómago (panza)", "dolor-estomago", ["cdc-dengue"]),
        ("s-nausea", "Ganas de vomitar (náusea)", "s-nausea", None),
        ("s-vomito", "Vómito", "vomito", None),
        ("s-vomita-todo", "Vomita todo lo que come o toma", "s-vomita-todo", NIN + ["cdc-dengue"]),
        ("s-vomito-sangre", "Vómito con sangre o como café", "s-vomito-sangre", None),
        ("s-diarrea", "Diarrea", "diarrea", None),
        ("s-diarrea-sangre", "Diarrea con sangre", "sangre-excremento", ["nom-031"]),
        ("s-estrenimiento", "No puede hacer del baño (estreñimiento)", "s-estrenimiento", None),
        ("s-excremento-negro", "Excremento negro", "s-excremento-negro", None),
        ("s-agruras", "Agruras, ardor en la boca del estómago", "s-agruras", None),
        ("s-inflamado", "Panza inflamada o con muchos gases", "s-inflamado", None),
        ("s-lleno", "Se llena muy rápido al comer", "s-lleno", None),
        ("s-ano", "Dolor o sangre al hacer del baño", "s-ano", None),
        ("s-lombrices", "Le salen lombrices", "s-lombrices", None),
        ("s-comezon-ano", "Comezón en el ano", "s-comezon-ano", None),
    ]),
    ("orina", "Orina y riñones", "g-orina", [
        ("s-ardor-orinar", "Ardor o dolor al orinar", "orinar", None),
        ("s-orina-sangre", "Orina con sangre", "s-orina-sangre", None),
        ("s-orina-mucho", "Orina muchas veces", "s-orina-mucho", ["insp-diabetes"]),
        ("s-no-orina", "No puede orinar", "s-no-orina", None),
        ("s-orina-poco", "Orina muy poco", "s-orina-poco", None),
        ("s-orina-oscura", "Orina muy oscura", "s-orina-oscura", None),
        ("s-se-orina", "Se le sale la orina", "s-se-orina", None),
        ("s-chorro", "Le cuesta orinar, sale poquito", "s-chorro", None),
        ("s-dolor-rinon", "Dolor en la espalda baja, de un lado", "s-dolor-rinon", None),
    ]),
    ("piel", "Piel, pelo y uñas", "g-piel", [
        ("s-comezon", "Comezón", "s-comezon", None),
        ("s-ronchas", "Ronchas", "alergia", None),
        ("s-granos", "Granitos o sarpullido", "s-granos", ["cdc-dengue"]),
        ("s-puntos-rojos", "Puntitos rojos o morados en la piel", "s-puntos-rojos", None),
        ("s-moretones", "Moretones sin haberse golpeado", "s-moretones", None),
        ("s-herida", "Herida", "herida", None),
        ("s-herida-no-sana", "Herida que no sana", "s-herida-no-sana", ["insp-diabetes"]),
        ("s-quemadura", "Quemadura", "s-quemadura", None),
        ("s-ampollas", "Ampollas", "s-ampollas", None),
        ("s-piel-roja", "Piel roja, caliente e hinchada", "s-piel-roja", None),
        ("s-bolita", "Bolita o bulto", "s-bolita", None),
        ("s-pus", "Le sale pus", "s-pus", None),
        ("s-piel-amarilla", "Piel amarilla", "s-piel-amarilla", None),
        ("s-pelo", "Se le cae el pelo", "s-pelo", None),
        ("s-unas", "Uñas dañadas", "s-unas", None),
        ("s-piojos", "Piojos o liendres", "s-piojos", None),
    ]),
    ("huesos", "Huesos, músculos y coyunturas", "g-huesos", [
        ("s-espalda", "Dolor de espalda", "s-espalda", None),
        ("s-cuello", "Dolor de cuello", "s-cuello", None),
        ("s-coyunturas", "Dolor de coyunturas (articulaciones)", "s-coyunturas", ["cdc-dengue"]),
        ("s-coyuntura-hinchada", "Coyuntura hinchada", "s-coyuntura-hinchada", None),
        ("s-musculos", "Dolor de músculos", "s-musculos", ["cdc-dengue"]),
        ("s-calambres", "Calambres", "s-calambres", None),
        ("s-tieso", "Amanece tieso, le cuesta moverse", "s-tieso", None),
        ("s-no-mueve", "No puede mover una parte del cuerpo", "s-no-mueve", None),
        ("s-hueso-roto", "Cree que se rompió un hueso", "s-hueso-roto", None),
        ("s-torcedura", "Se torció (esguince)", "s-torcedura", None),
        ("s-caida", "Se cayó", "caida", None),
        ("s-cojea", "No puede caminar bien", "s-cojea", None),
    ]),
    ("mujer", "Regla y embarazo", "g-mujer", [
        ("s-sangrado-vaginal", "Sangrado por la vagina", "s-sangrado-vaginal", EMB),
        ("s-regla-dolor", "Dolor fuerte con la regla", "s-regla-dolor", None),
        ("s-regla-atrasada", "No le baja la regla", "s-regla-atrasada", None),
        ("s-regla-mucha", "Regla muy abundante", "s-regla-mucha", None),
        ("s-flujo", "Flujo (desecho) con mal olor o comezón", "s-flujo", None),
        ("s-vientre-bajo", "Dolor en el bajo vientre", "s-vientre-bajo", None),
        ("s-fuente", "Se le rompió la fuente, salió agua", "liquido", EMB),
        ("s-contracciones", "Dolores de parto (contracciones)", "parto", EMB),
        ("s-bebe-mueve", "El bebé se mueve menos", "bebe-movimiento", EMB),
        ("s-emb-cabeza", "En el embarazo: dolor de cabeza fuerte", "s-emb-cabeza", EMB),
        ("s-emb-luces", "En el embarazo: ve lucecitas", "s-emb-luces", EMB),
        ("s-emb-hinchazon", "En el embarazo: cara, manos o pies hinchados", "s-emb-hinchazon", EMB),
        ("s-seno", "Bolita o dolor en el seno", "s-seno", None),
    ]),
    ("intimas", "Partes íntimas", "g-intimas", [
        ("s-intimas-comezon", "Comezón o ardor en las partes íntimas", "s-intimas-comezon", None),
        ("s-intimas-llaga", "Llaga o granitos en las partes íntimas", "s-intimas-llaga", None),
        ("s-intimas-desecho", "Le sale desecho de las partes íntimas", "s-intimas-desecho", None),
        ("s-testiculo", "Dolor o hinchazón en los testículos", "s-testiculo", None),
    ]),
    ("nino", "Bebés y niños", "g-nino", [
        ("s-no-mama", "No puede mamar ni tomar nada", "beber", NIN),
        ("s-muy-dormido", "Muy dormido, no despierta bien", "dormido", NIN),
        ("s-mollera", "Mollera hundida", "s-mollera", None),
        ("s-ojos-hundidos", "Ojos hundidos", "s-ojos-hundidos", ["nom-031"]),
        ("s-llora-mucho", "Llora mucho y no se calma", "s-llora-mucho", None),
        ("s-panal-seco", "No moja el pañal", "s-panal-seco", None),
        ("s-tiraje", "Se le hunde el pecho al respirar", "s-tiraje", NIN),
        ("s-no-sube-peso", "No sube de peso", "s-no-sube-peso", ["tb-tarjeta"]),
        ("s-ombligo", "Ombligo rojo o con pus", "s-ombligo", None),
        ("s-bebe-amarillo", "Bebé amarillo", "s-bebe-amarillo", None),
        ("s-rozadura", "Rozadura del pañal", "s-rozadura", None),
    ]),
    ("animo", "Ánimo y sueño", "g-animo", [
        ("s-tristeza", "Tristeza", "s-tristeza", None),
        ("s-nervios", "Nervios o angustia", "s-nervios", None),
        ("s-miedo", "Miedo", "s-miedo", None),
        ("s-no-duerme", "No puede dormir", "s-no-duerme", None),
        ("s-duerme-mucho", "Duerme mucho", "s-duerme-mucho", None),
    ]),
    ("accidentes", "Golpes, piquetes y mordidas", "g-accidentes", [
        ("s-golpe", "Golpe", "s-golpe", None),
        ("s-alacran", "Piquete de alacrán", "s-alacran", ["nom-033"]),
        ("s-piquete", "Piquete de insecto o araña", "s-piquete", None),
        ("s-mordida-perro", "Mordida de perro u otro animal", "animal", None),
        ("s-mordida-vibora", "Mordida de víbora", "s-mordida-vibora", None),
        ("s-veneno", "Tomó o tocó algo tóxico", "s-veneno", None),
        ("s-accidente", "Accidente (choque o caída de alto)", "s-accidente", None),
    ]),
]

# Cómo se siente el dolor en una zona (DN4 en español + semiología)
SENSACIONES = [
    ("q-punzante", "Punzante, como piquetes o pinchazos", "q-punzante"),
    ("q-ardor", "Ardor o quemazón", "q-ardor"),
    ("q-apretado", "Apretado, como un peso (opresivo)", "q-apretado"),
    ("q-colico", "Como retortijón que va y viene (cólico)", "q-colico"),
    ("q-late", "Le late, pulsa (pulsátil)", "q-late"),
    ("q-toques", "Toques, descargas eléctricas", "q-toques"),
    ("q-sordo", "Dolor sordo, pesado, constante", "q-sordo"),
    ("q-hormigueo", "Hormigueo", "q-hormigueo"),
    ("q-dormido", "Dormido, entumido", "q-dormido"),
    ("q-frio", "Frío que duele", "q-frio"),
    ("q-comezon", "Comezón o escozor", "q-comezon"),
    ("q-calambre", "Calambre", "q-calambre"),
]

PROFUNDIDAD = [
    ("d-dentro", "Por dentro", "d-dentro"),
    ("d-fuera", "Por fuera, en la piel", "d-fuera"),
    ("d-ambos", "Por dentro y por fuera", "d-ambos"),
]

INICIO = [
    ("i-repente", "De repente", "i-repente"),
    ("i-poco", "Poco a poco", "i-poco"),
]

PATRON = [
    ("t-siempre", "Todo el tiempo", "t-siempre"),
    ("t-va-viene", "Va y viene", "t-va-viene"),
    ("t-noche", "Más en la noche", "t-noche"),
    ("t-manana", "Más en la mañana", "t-manana"),
]

EMPEORA = [
    ("e-moverse", "Al moverse", "e-moverse"),
    ("e-caminar", "Al caminar", "e-caminar"),
    ("e-comer", "Al comer", "e-comer"),
    ("e-respirar", "Al respirar hondo", "e-respirar"),
    ("e-toser", "Al toser", "e-toser"),
    ("e-orinar", "Al orinar", "orinar"),
    ("e-acostarse", "Al acostarse", "e-acostarse"),
    ("e-tocar", "Al tocar o apretar", "e-tocar"),
    ("e-esfuerzo", "Al hacer esfuerzo o cargar", "e-esfuerzo"),
    ("e-frio", "Con el frío", "e-frio"),
    ("e-nada", "Nada lo empeora", "e-nada"),
]

ALIVIA = [
    ("a-descanso", "Descansar", "a-descanso"),
    ("a-medicina", "Medicina", "pastilla"),
    ("a-comer", "Comer", "e-comer"),
    ("a-calor", "Calor (fomentos calientes)", "a-calor"),
    ("a-frio", "Frío (hielo)", "a-frio"),
    ("a-postura", "Cambiar de posición", "a-postura"),
    ("a-nada", "Nada lo alivia", "e-nada"),
]

TRATAMIENTOS = [
    ("r-pastilla", "Pastillas o jarabe", "pastilla"),
    ("r-inyeccion", "Inyección", "inyeccion"),
    ("r-pomada", "Pomada", "r-pomada"),
    ("r-te", "Té o plantas", "planta"),
    ("r-remedio", "Remedio de la comunidad (sobada, limpia…)", "r-remedio"),
    ("r-nada", "Nada todavía", "e-nada"),
]

# Antecedentes (NOM-004: personales patológicos, heredofamiliares y hábitos)
ENFERMEDADES = [
    ("ant-diabetes", "Diabetes (azúcar alta)", "diabetes"),
    ("ant-presion", "Presión alta", "presion"),
    ("ant-corazon", "Enfermedad del corazón", "ant-corazon"),
    ("ant-rinon", "Enfermedad de los riñones", "ant-rinon"),
    ("ant-pulmon", "Asma o enfermedad de los pulmones", "ant-pulmon"),
    ("ant-epilepsia", "Epilepsia (ataques)", "convulsion"),
    ("ant-tuberculosis", "Tuberculosis", "ant-tuberculosis"),
    ("ant-higado", "Hepatitis o enfermedad del hígado", "ant-higado"),
    ("ant-vih", "VIH", "ant-vih"),
    ("ant-cancer", "Cáncer", "ant-cancer"),
    ("ant-anemia", "Anemia (sangre débil)", "ant-anemia"),
    ("ant-tiroides", "Tiroides", "ant-tiroides"),
    ("ant-embolia", "Embolia o derrame cerebral", "ant-embolia"),
    ("ant-ninguna", "Ninguna", "ant-ninguna"),
    ("ant-no-sabe", "No sabe", "duda"),
]

HABITOS = [
    ("h-fuma", "Fuma", "h-fuma"),
    ("h-alcohol", "Toma bebidas alcohólicas", "h-alcohol"),
    ("h-lena", "Cocina con leña (humo)", "h-lena"),
    ("h-drogas", "Usa otras drogas", "h-drogas"),
    ("h-ninguno", "Ninguno", "ant-ninguna"),
]

# Escenarios y frases nuevas. Las frases de «sistema» suenan dentro del mapa del
# cuerpo (cuando se toca una zona) y no son pasos de un recorrido.
ESCENARIOS = [
    {"id": "sintomas", "prefix": "sin", "title": "Síntomas y dolor", "pictogram": "g-sintomas",
     "notice": "Síntomas ordenados por aparatos y sistemas (NOM-004-SSA3-2012 y capítulos de la CIAP-2). Las preguntas del dolor siguen la semiología clínica. Las señales de alarma vienen de normas oficiales y protocolos del IMSS. Falta la revisión clínica firmada.",
     "sources": ["nom-004", "ciap-2", "msd-dolor", "udea-dolor", "dn4-es", "imss-codigo-infarto", "imss-codigo-cerebro"]},
    {"id": "antecedentes", "prefix": "ant", "title": "Enfermedades y antecedentes", "pictogram": "g-antecedentes",
     "notice": "Antecedentes personales, familiares y hábitos que pide la NOM-004-SSA3-2012. Falta la revisión clínica firmada.",
     "sources": ["nom-004"]},
]

FRASES = [
    # Tipo «pictogram» de la especificación, con los síntomas agrupados por
    # aparatos y sistemas («grouped»: la app los muestra por grupos).
    {"id": "sin-001", "es_text": "¿Qué siente? Toque todo lo que tenga.", "answer_type": "pictogram", "pictogram": "g-sintomas", "priority": "normal", "multiple": True, "grouped": True, "options": [s[0] for g in GRUPOS for s in g[3]]},
    {"id": "sin-002", "es_text": "¿Dónde le duele o le molesta? Toque cada lugar.", "answer_type": "body_map", "pictogram": "dolor", "priority": "normal", "detail": True},
    {"id": "sin-003", "es_text": "¿El dolor se va hacia otra parte del cuerpo?", "answer_type": "yes_no", "pictogram": "s-dolor-brazo", "priority": "normal"},
    {"id": "sin-004", "es_text": "¿Hacia dónde se va? Toque el lugar.", "answer_type": "body_map", "pictogram": "dolor", "priority": "normal"},
    {"id": "sin-005", "es_text": "¿Cómo empezó: de repente o poco a poco?", "answer_type": "pictogram", "pictogram": "i-repente", "priority": "normal", "options": [o[0] for o in INICIO]},
    {"id": "sin-006", "es_text": "¿Desde cuándo le pasa?", "answer_type": "duration", "pictogram": "calendario", "priority": "normal"},
    {"id": "sin-007", "es_text": "¿Le pasa todo el tiempo o va y viene?", "answer_type": "pictogram", "pictogram": "t-va-viene", "priority": "normal", "options": [o[0] for o in PATRON]},
    {"id": "sin-008", "es_text": "¿Qué lo hace sentir peor? Toque todo lo que sea.", "answer_type": "pictogram", "pictogram": "e-moverse", "priority": "normal", "multiple": True, "options": [o[0] for o in EMPEORA]},
    {"id": "sin-009", "es_text": "¿Qué lo alivia? Toque todo lo que sea.", "answer_type": "pictogram", "pictogram": "a-descanso", "priority": "normal", "multiple": True, "options": [o[0] for o in ALIVIA]},
    {"id": "sin-010", "es_text": "¿Cuánto le duele ahora?", "answer_type": "pain_scale", "pictogram": "escala-dolor", "priority": "normal"},
    {"id": "sin-011", "es_text": "¿Ya tomó o se puso algo para esto? Toque lo que usó.", "answer_type": "pictogram", "pictogram": "planta", "priority": "normal", "multiple": True, "options": [o[0] for o in TRATAMIENTOS]},
    {"id": "ant-001", "es_text": "¿Tiene alguna de estas enfermedades? Toque las que tenga.", "answer_type": "pictogram", "pictogram": "g-antecedentes", "priority": "normal", "multiple": True, "options": [o[0] for o in ENFERMEDADES]},
    {"id": "ant-002", "es_text": "¿Alguien de su familia tiene alguna de estas enfermedades?", "answer_type": "pictogram", "pictogram": "familia", "priority": "normal", "multiple": True, "options": [o[0] for o in ENFERMEDADES]},
    {"id": "ant-003", "es_text": "¿Lo han operado alguna vez?", "answer_type": "yes_no", "pictogram": "ant-operado", "priority": "normal"},
    {"id": "ant-004", "es_text": "¿Le han puesto sangre alguna vez?", "answer_type": "yes_no", "pictogram": "ant-transfusion", "priority": "normal"},
    {"id": "ant-005", "es_text": "¿Fuma, toma bebidas alcohólicas o cocina con leña? Toque lo que haga.", "answer_type": "pictogram", "pictogram": "h-lena", "priority": "normal", "multiple": True, "options": [o[0] for o in HABITOS]},
    {"id": "ant-006", "es_text": "¿Tiene todas sus vacunas?", "answer_type": "yes_no", "pictogram": "cartilla", "priority": "normal"},
]

# Estas dos preguntas suenan dentro del mapa del cuerpo, al tocar una zona
# («embedded»): no son un paso del recorrido, pero se graban como las demás.
FRASES_SISTEMA = []
FRASES += [
    {"id": "sin-012", "es_text": "¿Cómo se siente el dolor ahí? Toque lo que sienta.", "answer_type": "pictogram", "pictogram": "q-punzante", "priority": "normal", "multiple": True, "embedded": True, "options": [o[0] for o in SENSACIONES]},
    {"id": "sin-013", "es_text": "¿Lo siente por dentro o por fuera?", "answer_type": "pictogram", "pictogram": "d-dentro", "priority": "normal", "embedded": True, "options": [o[0] for o in PROFUNDIDAD]},
]

# Más tiempos para «¿Desde cuándo?»
DURACIONES = [
    ("horas", "Hace unas horas", "horas"),
    ("hoy", "Hoy", "hoy"),
    ("dias", "Hace días", "dias"),
    ("semanas", "Hace semanas", "semanas"),
    ("meses", "Hace meses o más", "meses-tiempo"),
]

# ---------------------------------------------------------------- Resumen
# Lo que sigue no cambia ninguna pregunta: solo dice cómo se ordena el resumen
# para el personal. Nada de esto es diagnóstico.

# Capítulo de la CIAP-2 al que corresponde cada grupo de síntomas. Letras de la
# CIAP-2: A general, B sangre, D digestivo, F ojo, H oído, K circulatorio,
# L locomotor, N nervioso, P psicológico, R respiratorio, S piel, T endocrino y
# metabolismo, U urinario, W embarazo y planificación familiar, X genital
# femenino, Y genital masculino, Z social. «Bebés y niños» no es un capítulo:
# junta, por edad, síntomas de varios capítulos.
CAPITULO_CIAP = {
    "general": "A, B, T",
    "cabeza": "N",
    "ojos": "F",
    "oidos": "H, R, D",
    "respiracion": "R",
    "corazon": "K",
    "estomago": "D",
    "orina": "U",
    "piel": "S",
    "huesos": "L",
    "mujer": "X, W",
    "intimas": "X, Y",
    "nino": "varios (por edad)",
    "animo": "P",
    "accidentes": "A, S, L",
}

# Nombre corto de cada fuente, para el resumen.
CORTO = {
    "ciap-2": "CIAP-2 (OMS/WONCA)",
    "nom-007": "NOM-007 (embarazo)",
    "imss-maternidad": "IMSS (embarazo)",
    "ssaver-2024": "SS Veracruz (embarazo)",
    "nom-031": "NOM-031 (niñez)",
    "ops-aiepi": "OPS/OMS AIEPI (niñez)",
    "sspuebla-2025": "SS Puebla (niñez)",
    "nom-004": "NOM-004 (expediente clínico)",
    "imss-codigo-infarto": "IMSS Código Infarto",
    "imss-codigo-cerebro": "IMSS Código Cerebro",
    "nom-033": "NOM-033 (alacrán)",
    "ssaver-alacran": "SS Veracruz (alacrán)",
    "tb-tarjeta": "Secretaría de Salud (tuberculosis)",
    "insp-diabetes": "INSP (diabetes)",
    "cdc-dengue": "CDC (dengue)",
    "dn4-es": "Cuestionario DN4",
    "msd-dolor": "Manual MSD (dolor)",
    "udea-dolor": "Semiología del dolor (U. de Antioquia)",
}

# Fuentes que describen señales de DETECCIÓN (qué síntomas buscar), no de
# urgencia. Un síntoma que solo aparece en ellas no va en «alarma».
DETECCION = {"tb-tarjeta", "insp-diabetes", "cdc-dengue"}

# Síntomas que una fuente marca como alarma SOLO en cierto contexto (embarazo,
# piquete de alacrán, dengue): en el resumen se mencionan, sin llamarlos alarma.
CONTEXTO = {"s-zumbido", "s-saliva", "s-garganta-atorado", "s-dolor-estomago"}

# Respuestas de sí o no que son señal de alarma (van arriba del resumen).
# Fuentes: las de la lista; con None, las del escenario. Las de urgencias sin
# fuente son preguntas críticas del propio proyecto.
ALARMA_RESPUESTA = {
    "urg-001": ("si", INF), "urg-002": ("si", INF), "urg-003": ("si", []),
    "urg-008": ("si", INF), "urg-009": ("si", []), "urg-011": ("si", CER),
    "emb-003": ("si", None), "emb-004": ("si", None), "emb-005": ("si", None),
    "emb-006": ("si", None), "emb-007": ("si", None), "emb-008": ("si", None),
    "emb-009": ("si", None), "emb-010": ("si", None), "emb-011": ("si", None),
    "nin-003": ("no", None), "nin-004": ("si", None), "nin-006": ("si", None),
    "nin-007": ("si", None), "nin-009": ("si", None), "nin-011": ("si", None),
}

# Datos que el personal debe ver antes de recetar o atender (no son alarma).
IMPORTANTE_RESPUESTA = {"med-006": "si", "med-005": "si", "emb-001": "si", "urg-016": "si", "urg-017": "si"}

# Respuestas que conviene confirmar con intérprete o con calma.
CONFIRMAR_RESPUESTA = {"med-013": "no", "con-007": "no", "con-008": "no", "ala-012": "no", "con-009": "si", "con-012": "si"}

# Cómo se llama cada pregunta en el resumen (términos de la historia clínica).
ETIQUETA_RESUMEN = {
    "sin-001": "Síntomas, por aparatos y sistemas",
    "sin-002": "Dónde duele (localización), cómo se siente y si es por dentro o por fuera",
    "sin-003": "¿El dolor se va a otra parte? (irradiación)",
    "sin-004": "Hacia dónde se va el dolor",
    "sin-005": "Cómo empezó",
    "sin-006": "Desde cuándo (tiempo de evolución)",
    "sin-007": "Cuándo se presenta",
    "sin-008": "Qué lo empeora",
    "sin-009": "Qué lo alivia",
    "sin-010": "Intensidad del dolor (0 a 10)",
    "sin-011": "Qué ha tomado o se ha puesto",
    "ant-001": "Antecedentes personales patológicos",
    "ant-002": "Antecedentes heredofamiliares",
    "ant-003": "Cirugías previas",
    "ant-004": "Transfusiones previas",
    "ant-005": "Hábitos y exposición al humo de leña",
    "ant-006": "Vacunas completas",
}
