/* Nepantla: lógica pura.
   Aquí no hay pantalla, ni red, ni almacenamiento: solo reglas. Por eso este
   archivo se puede probar con `node --test` sin abrir un navegador. */

export const GREETING_ID = "greeting";

export const DURATIONS = [
  { id: "horas", es: "Hace unas horas", icon: "horas" },
  { id: "hoy", es: "Hoy", icon: "hoy" },
  { id: "dias", es: "Hace días", icon: "dias" },
  { id: "semanas", es: "Hace semanas", icon: "semanas" },
  { id: "meses", es: "Hace meses o más", icon: "meses-tiempo" },
];

export const YES_NO = [
  { id: "si", es: "Sí", icon: "si" },
  { id: "no", es: "No", icon: "no" },
  { id: "nose", es: "No sabe", icon: "duda" },
];

/* Motivos cerrados para reportar un audio. No hay texto libre a propósito:
   un campo abierto es donde terminan escribiéndose datos de pacientes. */
export const REPORT_REASONS = [
  { id: "wrong_meaning", es: "Dice otra cosa" },
  { id: "wrong_variant", es: "Es de otra variante o aquí no se entiende" },
  { id: "bad_audio", es: "Se oye mal, cortado o con ruido" },
  { id: "offensive", es: "Resulta ofensivo o inapropiado" },
  { id: "other", es: "Otro problema" },
];

/* Zonas del mapa corporal. "f-" es de frente, "e-" de espalda y "c-" de la
   cara vista de cerca. Derecha e izquierda son las del paciente, no las de
   quien mira. Las formas están en cuerpo-datos.js. */
export const BODY_ZONES = {
  "f-cabeza": "Cabeza",
  "f-cuello": "Cuello",
  "f-hombro-der": "Hombro derecho",
  "f-hombro-izq": "Hombro izquierdo",
  "f-pecho": "Centro del pecho",
  "f-pecho-der": "Pecho, lado derecho",
  "f-pecho-izq": "Pecho, lado izquierdo",
  "f-abdomen-alto": "Boca del estómago",
  "f-hipocondrio-der": "Abajo de las costillas, lado derecho",
  "f-hipocondrio-izq": "Abajo de las costillas, lado izquierdo",
  "f-ombligo": "Alrededor del ombligo",
  "f-flanco-der": "Costado derecho del abdomen",
  "f-flanco-izq": "Costado izquierdo del abdomen",
  "f-fosa-iliaca-der": "Parte baja del abdomen, lado derecho",
  "f-fosa-iliaca-izq": "Parte baja del abdomen, lado izquierdo",
  "f-abdomen-bajo": "Bajo vientre",
  "f-genitales": "Partes íntimas",
  "f-ingle-der": "Ingle derecha",
  "f-ingle-izq": "Ingle izquierda",
  "f-brazo-der": "Brazo derecho",
  "f-brazo-izq": "Brazo izquierdo",
  "f-codo-der": "Codo derecho",
  "f-codo-izq": "Codo izquierdo",
  "f-antebrazo-der": "Antebrazo derecho",
  "f-antebrazo-izq": "Antebrazo izquierdo",
  "f-mano-der": "Mano derecha",
  "f-mano-izq": "Mano izquierda",
  "f-muslo-der": "Muslo derecho",
  "f-muslo-izq": "Muslo izquierdo",
  "f-rodilla-der": "Rodilla derecha",
  "f-rodilla-izq": "Rodilla izquierda",
  "f-espinilla-der": "Espinilla derecha",
  "f-espinilla-izq": "Espinilla izquierda",
  "f-pie-der": "Pie derecho",
  "f-pie-izq": "Pie izquierdo",
  "e-cabeza": "Cabeza (atrás)",
  "e-nuca": "Nuca",
  "e-hombro-der": "Hombro derecho (atrás)",
  "e-hombro-izq": "Hombro izquierdo (atrás)",
  "e-paleta-der": "Paleta derecha (omóplato)",
  "e-paleta-izq": "Paleta izquierda (omóplato)",
  "e-espalda-alta": "Espalda alta, en medio",
  "e-espalda-media": "Espalda, a media altura",
  "e-rinon-der": "Espalda, lado derecho (riñón)",
  "e-rinon-izq": "Espalda, lado izquierdo (riñón)",
  "e-espalda-baja": "Espalda baja (cintura)",
  "e-coxis": "Rabadilla (coxis)",
  "e-nalga-der": "Nalga derecha",
  "e-nalga-izq": "Nalga izquierda",
  "e-brazo-der": "Brazo derecho (atrás)",
  "e-brazo-izq": "Brazo izquierdo (atrás)",
  "e-codo-der": "Codo derecho (atrás)",
  "e-codo-izq": "Codo izquierdo (atrás)",
  "e-antebrazo-der": "Antebrazo derecho (atrás)",
  "e-antebrazo-izq": "Antebrazo izquierdo (atrás)",
  "e-mano-der": "Mano derecha (dorso)",
  "e-mano-izq": "Mano izquierda (dorso)",
  "e-muslo-der": "Muslo derecho (atrás)",
  "e-muslo-izq": "Muslo izquierdo (atrás)",
  "e-corva-der": "Corva derecha (atrás de la rodilla)",
  "e-corva-izq": "Corva izquierda (atrás de la rodilla)",
  "e-pantorrilla-der": "Pantorrilla derecha",
  "e-pantorrilla-izq": "Pantorrilla izquierda",
  "e-talon-der": "Talón y tobillo derecho",
  "e-talon-izq": "Talón y tobillo izquierdo",
  "c-frente": "Frente",
  "c-sien-der": "Sien derecha",
  "c-sien-izq": "Sien izquierda",
  "c-ojo-der": "Ojo derecho",
  "c-ojo-izq": "Ojo izquierdo",
  "c-oido-der": "Oído derecho",
  "c-oido-izq": "Oído izquierdo",
  "c-nariz": "Nariz",
  "c-cachete-der": "Cachete derecho (mejilla)",
  "c-cachete-izq": "Cachete izquierdo (mejilla)",
  "c-boca": "Boca y dientes",
  "c-quijada-der": "Quijada derecha (muelas)",
  "c-quijada-izq": "Quijada izquierda (muelas)",
  "c-garganta": "Garganta",
  "c-cuello-der": "Cuello, lado derecho",
  "c-cuello-izq": "Cuello, lado izquierdo",
  "todo-cuerpo": "Todo el cuerpo",
};

/* Vistas de cerca del pie y de la mano: "p-" son los pies y "m-" las manos.
   Derecha e izquierda son las del paciente. */
for (const [lado, el, la] of [["der", "derecho", "derecha"], ["izq", "izquierdo", "izquierda"]]) {
  Object.assign(BODY_ZONES, {
    [`p-dedo-gordo-${lado}`]: `Dedo gordo del pie ${el}`,
    [`p-dedos-${lado}`]: `Dedos del pie ${el}`,
    [`p-empeine-${lado}`]: `Empeine del pie ${el} (arriba)`,
    [`p-tobillo-dentro-${lado}`]: `Tobillo ${el}, lado de adentro`,
    [`p-tobillo-fuera-${lado}`]: `Tobillo ${el}, lado de afuera`,
    [`p-dedos-abajo-${lado}`]: `Dedos del pie ${el}, por abajo`,
    [`p-planta-${lado}`]: `Planta del pie ${el}, adelante`,
    [`p-arco-${lado}`]: `Arco del pie ${el} (en medio de la planta)`,
    [`p-talon-${lado}`]: `Talón ${el}`,
    [`p-orilla-${lado}`]: `Orilla de afuera del pie ${el}`,
    [`m-pulgar-${lado}`]: `Pulgar de la mano ${la}`,
    [`m-indice-${lado}`]: `Dedo índice de la mano ${la}`,
    [`m-medio-${lado}`]: `Dedo de en medio de la mano ${la}`,
    [`m-anular-${lado}`]: `Dedo anular de la mano ${la}`,
    [`m-menique-${lado}`]: `Dedo meñique de la mano ${la}`,
    [`m-palma-${lado}`]: `Palma de la mano ${la}`,
    [`m-dorso-${lado}`]: `Dorso de la mano ${la}`,
    [`m-muneca-${lado}`]: `Muñeca ${la}`,
  });
}

/* Nombres de zonas de versiones anteriores del mapa, para leer respuestas viejas. */
const OLD_BODY_ZONES = {
  "f-pierna-der": "Pierna derecha",
  "f-pierna-izq": "Pierna izquierda",
  "e-cadera": "Cadera y glúteos",
  "e-pierna-der": "Pierna derecha (atrás)",
  "e-pierna-izq": "Pierna izquierda (atrás)",
  "e-pie-der": "Talón derecho",
  "e-pie-izq": "Talón izquierdo",
};

/** Nombre en español de una zona del cuerpo. */
export function zoneLabel(id) {
  return BODY_ZONES[id] || OLD_BODY_ZONES[id] || id;
}

const norm = (name) => String(name).trim().replace(/\s+/g, " ").toLowerCase();

/** Revisores distintos (sin contar dos veces a la misma persona). */
export function distinctReviewers(list) {
  const seen = new Map();
  for (const name of Array.isArray(list) ? list : []) {
    if (typeof name === "string" && name.trim()) {
      if (!seen.has(norm(name))) seen.set(norm(name), name.trim());
    }
  }
  return [...seen.values()];
}

/** Regla dura del proyecto: sin dos revisores distintos, la frase no existe. */
export function isDoubleReviewed(entry) {
  return Boolean(entry) && distinctReviewers(entry.reviewed_by).length >= 2;
}

/** Entradas del manifest que la app puede usar, saludo incluido. */
export function playableEntries(manifest) {
  const out = new Map();
  if (!manifest) return out;
  for (const entry of manifest.phrases || []) {
    if (entry && typeof entry.id === "string" && isDoubleReviewed(entry)) out.set(entry.id, entry);
  }
  if (isDoubleReviewed(manifest.greeting)) out.set(GREETING_ID, manifest.greeting);
  return out;
}

/** Un paquete en borrador (o de prueba) solo existe en modo demostración. */
export function packVisible(pack, devMode) {
  if (!pack || pack.status === "withdrawn") return false;
  if (pack.is_test) return Boolean(devMode) && pack.status === "draft";
  if (pack.status === "approved") return true;
  return Boolean(devMode) && pack.status === "draft";
}

export function compareVersions(a, b) {
  const parse = (v) => String(v || "0").split(".").map((x) => parseInt(x, 10) || 0);
  const [x, y] = [parse(a), parse(b)];
  for (let i = 0; i < Math.max(x.length, y.length); i += 1) {
    const d = (x[i] || 0) - (y[i] || 0);
    if (d !== 0) return d > 0 ? 1 : -1;
  }
  return 0;
}

/** Huella de una grabación: si cambia, el audio guardado ya no sirve. */
export function audioSignature(entry) {
  return [entry.bytes, entry.approved_at, entry.recorded_by, distinctReviewers(entry.reviewed_by).join("+")].join("|");
}

/** Compara lo guardado en el teléfono con el manifest nuevo del servidor.
    `remove`: audios que hay que borrar ya (voz retirada o regrabada).
    `missing`: audios que faltan por descargar. */
export function diffManifest(have, manifest) {
  const wanted = playableEntries(manifest);
  const remove = [];
  const missing = [];
  for (const id of Object.keys(have || {})) {
    const entry = wanted.get(id);
    if (!entry || audioSignature(entry) !== have[id]) remove.push(id);
  }
  for (const [id, entry] of wanted) {
    if (!have || have[id] !== audioSignature(entry)) missing.push(id);
  }
  return { remove, missing };
}

export function audioUrl(packId, phraseId) {
  return phraseId === GREETING_ID
    ? `./api/packs/${packId}/greeting.opus`
    : `./api/packs/${packId}/audio/${phraseId}.opus`;
}

export function formatBytes(n) {
  const bytes = Number(n) || 0;
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${Math.round(bytes / 1024)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

export function packTitle(pack) {
  if (!pack) return "";
  return pack.variant ? `${pack.language}: ${pack.variant}` : pack.language;
}

/* ---------- Frases y recorridos ---------- */

export function indexPhrases(data) {
  const byId = new Map();
  for (const phrase of data.phrases) byId.set(phrase.id, phrase);
  return byId;
}

export function scenarioById(data, id) {
  return data.scenarios.find((s) => s.id === id) || null;
}

/** Lista ordenada de frases de un recorrido ("emergencia" o un escenario). */
export function flowPhrases(data, flowId) {
  if (flowId === "emergencia") {
    const byId = indexPhrases(data);
    return data.emergency.map((id) => byId.get(id)).filter(Boolean);
  }
  // Las frases «embedded» suenan dentro de otra pantalla (el mapa del cuerpo).
  return data.phrases.filter((p) => p.scenario === flowId && !p.embedded);
}

export function flowTitle(data, flowId) {
  if (flowId === "emergencia") return "Emergencia";
  const scenario = scenarioById(data, flowId);
  return scenario ? scenario.title : "";
}

/** Indicaciones (frases sin respuesta) que pueden ir en la tarjeta de salida. */
export function cardPhrases(data) {
  const pick = (scenario) => data.phrases.filter((p) => p.scenario === scenario && p.answer_type === "none");
  return { medicina: pick("medicinas"), alarma: pick("alarma") };
}

/* ---------- Respuestas y resumen ---------- */

export function isAnswered(answer) {
  if (!answer) return false;
  const v = answer.value;
  return Array.isArray(v) ? v.length > 0 : v !== null && v !== undefined && v !== "";
}

/** Etiqueta de una opción de respuesta (síntoma, sensación…). */
export function optionLabel(data, id) {
  return data.options && data.options[id] ? data.options[id].es : String(id);
}

/** Síntomas agrupados por aparato: [[grupo, [etiquetas]], …] en el orden del catálogo. */
export function symptomsByGroup(data, ids) {
  const picked = new Set(Array.isArray(ids) ? ids : [ids]);
  const out = [];
  for (const group of data.symptom_groups || []) {
    const labels = group.options.filter((id) => picked.has(id)).map((id) => optionLabel(data, id));
    if (labels.length) out.push([group.es, labels, group.ciap || ""]);
  }
  const known = new Set((data.symptom_groups || []).flatMap((g) => g.options));
  const others = [...picked].filter((id) => !known.has(id)).map((id) => optionLabel(data, id));
  if (others.length) out.push(["Otros", others, ""]);
  return out;
}

/** ¿Es la pregunta de síntomas agrupados por aparatos y sistemas? */
function isGrouped(phrase) {
  return phrase.answer_type === "symptoms" || (phrase.answer_type === "pictogram" && phrase.grouped === true);
}

/** Una zona del cuerpo con cómo se siente y si es por dentro o por fuera. */
export function zoneDetailText(id, detail, data) {
  const d = detail && detail[id];
  if (!d) return zoneLabel(id);
  const parts = [];
  if (Array.isArray(d.q) && d.q.length) parts.push(d.q.map((q) => optionLabel(data, q).toLowerCase()).join(" + "));
  if (d.d) parts.push(optionLabel(data, d.d).toLowerCase());
  return parts.length ? `${zoneLabel(id)}: ${parts.join("; ")}` : zoneLabel(id);
}

/** Texto en español de una respuesta, para el personal de salud. */
export function answerText(phrase, answer, data) {
  if (!isAnswered(answer)) {
    return phrase.answer_type === "none" ? "Indicación reproducida" : "Sin respuesta";
  }
  const v = answer.value;
  if (isGrouped(phrase)) {
    return symptomsByGroup(data, v).map(([group, labels]) => `${group}: ${labels.join(", ")}`).join(". ");
  }
  switch (phrase.answer_type) {
    case "yes_no":
      return (YES_NO.find((o) => o.id === v) || { es: "Sin respuesta" }).es;
    case "pictogram":
      return (Array.isArray(v) ? v : [v]).map((id) => (data.options[id] ? data.options[id].es : id)).join(", ");
    case "body_map": {
      const ids = Array.isArray(v) ? v : [v];
      const withDetail = answer.detail && ids.some((id) => answer.detail[id]);
      return withDetail ? ids.map((id) => zoneDetailText(id, answer.detail, data)).join(". ") : ids.map(zoneLabel).join(", ");
    }
    case "pain_scale":
      return `${Number(v)} de 10`;
    case "duration":
      return (DURATIONS.find((d) => d.id === v) || { es: String(v) }).es;
    default:
      return "Indicación reproducida";
  }
}

export function newSession() {
  return { answers: {}, order: [], interpreterRequested: false, summaryCounted: false, scenariosOpened: [] };
}

/** Guarda o cambia una respuesta sin perder el orden en que se preguntó. */
export function recordAnswer(session, phraseId, patch) {
  const current = session.answers[phraseId] || { value: null, understood: null, plays: 0, notUnderstood: 0 };
  session.answers[phraseId] = { ...current, ...patch };
  if (!session.order.includes(phraseId)) session.order.push(phraseId);
  return session.answers[phraseId];
}

function pad(n) {
  return String(n).padStart(2, "0");
}

export function formatDateTime(date) {
  return `${pad(date.getDate())}/${pad(date.getMonth() + 1)}/${date.getFullYear()} ${pad(date.getHours())}:${pad(date.getMinutes())}`;
}

export const LEGEND = "Comunicación asistida, no es diagnóstico.";

/** Nombre corto de una fuente («IMSS Código Infarto»). */
export function sourceShort(data, key) {
  const s = data.sources && data.sources[key];
  return s ? s.short || s.title : key;
}

function sourcesFor(data, phrase, keys) {
  const scenario = scenarioById(data, phrase ? phrase.scenario : null);
  const list = Array.isArray(keys) ? keys : (scenario && scenario.sources) || [];
  return list.map((k) => sourceShort(data, k));
}

function yesNoText(value) {
  return (YES_NO.find((o) => o.id === value) || { es: String(value) }).es;
}

/** Recorre lo que se respondió, en el orden en que se preguntó. */
function answered(data, session) {
  const byId = indexPhrases(data);
  const out = [];
  for (const id of session.order) {
    const phrase = byId.get(id);
    const answer = session.answers[id];
    if (phrase && isAnswered(answer)) out.push([phrase, answer, Array.isArray(answer.value) ? answer.value : [answer.value]]);
  }
  return out;
}

/** Señales de alarma que la persona marcó: [{ text, sources }].
    Vienen de dos lados: síntomas que una fuente oficial pone como señal de
    alarma, y preguntas de sí o no cuya respuesta es de alarma («alarm_if»).
    Solo ordena lo que la persona tocó: no es diagnóstico. */
export function alarmSigns({ data, session }) {
  const out = [];
  const seen = new Set();
  for (const [phrase, answer, values] of answered(data, session)) {
    if (phrase.alarm_if && answer.value === phrase.alarm_if && !seen.has(phrase.id)) {
      seen.add(phrase.id);
      out.push({ text: `${phrase.es_text} → ${yesNoText(answer.value)}`, sources: sourcesFor(data, phrase, phrase.alarm_sources) });
    }
    for (const value of values) {
      const option = data.options && data.options[value];
      if (option && Array.isArray(option.alarm) && option.alarm.length && !seen.has(value)) {
        seen.add(value);
        out.push({ text: option.es, sources: option.alarm.map((k) => sourceShort(data, k)) });
      }
    }
  }
  return out;
}

/** Síntomas que guías oficiales de DETECCIÓN mencionan (no son alarma):
    [{ text, sources }]. */
export function guideMentions({ data, session }) {
  const out = [];
  const seen = new Set();
  for (const [, , values] of answered(data, session)) {
    for (const value of values) {
      const option = data.options && data.options[value];
      if (option && Array.isArray(option.mention) && option.mention.length && !seen.has(value)) {
        seen.add(value);
        out.push({ text: option.es, sources: option.mention.map((k) => sourceShort(data, k)) });
      }
    }
  }
  return out;
}

/** Datos que el personal debe tener a la vista (alergias, embarazo…). */
export function importantFacts({ data, session }) {
  return answered(data, session)
    .filter(([phrase, answer]) => phrase.important_if && answer.value === phrase.important_if)
    .map(([phrase, answer]) => ({ text: `${phrase.es_text} → ${yesNoText(answer.value)}` }));
}

/** Lo que conviene confirmar con intérprete: respuestas marcadas en los
    datos («confirm_if») y toda frase donde se tocó «No entendí». */
export function toConfirm({ data, session }) {
  const byId = indexPhrases(data);
  const out = [];
  for (const id of session.order) {
    const phrase = byId.get(id);
    const answer = session.answers[id];
    if (!phrase || !answer) continue;
    const flagged = phrase.confirm_if && isAnswered(answer) && answer.value === phrase.confirm_if;
    const lost = answer.understood === false;
    if (flagged && lost) out.push({ text: `${phrase.es_text} → ${yesNoText(answer.value)} (además marcó «No entendí»)` });
    else if (flagged) out.push({ text: `${phrase.es_text} → ${yesNoText(answer.value)}` });
    else if (lost) out.push({ text: `Marcó «No entendí» en: ${phrase.es_text}` });
  }
  return out;
}

/** Partes de una respuesta larga, para verlas una por renglón. */
function answerItems(phrase, answer, data) {
  if (!isAnswered(answer)) return [];
  const v = answer.value;
  if (isGrouped(phrase)) {
    return symptomsByGroup(data, v).map(([group, labels, ciap]) => `${group}${ciap ? ` (CIAP-2: ${ciap})` : ""}: ${labels.join(", ")}`);
  }
  if (phrase.answer_type === "body_map" && answer.detail) {
    const ids = Array.isArray(v) ? v : [v];
    if (ids.some((id) => answer.detail[id])) return ids.map((id) => zoneDetailText(id, answer.detail, data));
  }
  return [];
}

/* Orden de las secciones del resumen, como una nota clínica: urgencia,
   padecimiento actual, situaciones especiales, antecedentes e indicaciones. */
const SECTION_ORDER = ["urgencias", "sintomas", "embarazo", "nino", "antecedentes", "medicinas", "consentimiento", "alarma"];

/** Resumen para el médico: preguntas y respuestas en español.
    Solo incluye lo que de verdad pasó en la pantalla: una frase aparece si se
    respondió, si se marcó "entendí / no entendí" o si se reprodujo.
    Va ordenado como una nota clínica, pero NO es diagnóstico. */
export function buildSummary({ data, pack, session, now = new Date() }) {
  const byId = indexPhrases(data);
  const lines = [];
  for (const id of session.order) {
    const phrase = byId.get(id);
    const answer = session.answers[id];
    if (!phrase || !answer) continue;
    const touched = isAnswered(answer) || answer.understood !== null || answer.plays > 0;
    if (!touched) continue;
    let note = "";
    let alert = false;
    if (answer.understood === false) {
      note = "Marcó «No entendí». Conviene confirmar con intérprete.";
      alert = true;
    } else if (answer.understood === true) {
      note = "Marcó «Entendí».";
    }
    lines.push({
      id,
      scenario: phrase.scenario,
      label: phrase.summary_label || phrase.es_text,
      question: phrase.es_text,
      answer: answerText(phrase, answer, data),
      items: answerItems(phrase, answer, data),
      note,
      alert,
    });
  }

  // Secciones: cada escenario con sus frases en el orden del catálogo.
  const position = new Map(data.phrases.map((p, i) => [p.id, i]));
  const order = [...SECTION_ORDER, ...data.scenarios.map((s) => s.id).filter((s) => !SECTION_ORDER.includes(s))];
  const sections = [];
  for (const scenarioId of order) {
    const own = lines.filter((l) => l.scenario === scenarioId).sort((a, b) => position.get(a.id) - position.get(b.id));
    if (!own.length) continue;
    const scenario = scenarioById(data, scenarioId);
    sections.push({ id: scenarioId, title: scenario ? scenario.title : scenarioId, lines: own });
  }

  const alarms = alarmSigns({ data, session });
  const important = importantFacts({ data, session });
  const confirm = toConfirm({ data, session });
  const mentions = guideMentions({ data, session });
  const header = [];
  if (pack) {
    header.push(`Lengua: ${packTitle(pack)} (paquete ${pack.pack_id}, versión ${pack.version})`);
    if (pack.is_test) header.push("ATENCIÓN: se usó un paquete de AUDIO DE PRUEBA. No es una lengua real.");
  }
  header.push(`Intérprete solicitado durante la consulta: ${session.interpreterRequested ? "sí" : "no"}`);

  const footer = [
    "Las respuestas se dieron tocando la pantalla después de escuchar audios grabados por hablantes y revisados por dos personas.",
    "Las señales de alarma y las guías citadas solo indican qué fuente oficial menciona cada respuesta. No son un diagnóstico.",
    "Las frases en español todavía no tienen revisión clínica firmada.",
    "Nepantla ayuda a comunicarse: no sustituye a un intérprete ni hace valoraciones clínicas.",
  ];

  const bullets = (title, list) =>
    list.length ? ["", title, ...list.map((x) => `- ${x.text}${x.sources && x.sources.length ? ` [${x.sources.join("; ")}]` : ""}`)] : [];
  const text = [
    LEGEND.toUpperCase(),
    `Resumen de Nepantla, ${formatDateTime(now)}`,
    ...header,
    ...bullets("SEÑALES DE ALARMA QUE MARCÓ (según fuentes oficiales; no es diagnóstico):", alarms),
    ...bullets("DATOS IMPORTANTES:", important),
    ...bullets("CONFIRMAR CON INTÉRPRETE:", confirm),
    ...(sections.length
      ? sections.flatMap((s) => [
          "",
          s.title.toUpperCase(),
          ...s.lines.flatMap((l, i) => [
            `${i + 1}. ${l.label}${l.label !== l.question ? ` («${l.question}»)` : ""} R: ${l.answer}${l.note ? ` [${l.note}]` : ""}`,
          ]),
        ])
      : ["", "(Todavía no hay respuestas.)"]),
    ...bullets("SÍNTOMAS QUE MENCIONAN GUÍAS OFICIALES DE DETECCIÓN (para tomar en cuenta; no es diagnóstico):", mentions),
    "",
    ...footer,
  ].join("\n");

  return { legend: LEGEND, header, alarms, important, confirm, mentions, lines, sections, footer, text };
}

/* ---------- Tarjeta de salida y su QR ---------- */

const CARD_ID = /^[a-z]{3}-\d{3}$/;
const PACK_ID = /^[a-z0-9][a-z0-9-]{1,62}[a-z0-9]$/;

/** La tarjeta viaja en la parte de la dirección que va después de "#".
    Esa parte nunca se envía al servidor: el QR no le cuenta nada a nadie. */
export function encodeCard({ packId, phraseIds, days }) {
  const ids = [...new Set(phraseIds)].filter((id) => CARD_ID.test(id)).slice(0, 20);
  const pack = packId && PACK_ID.test(packId) ? packId : "-";
  const tail = Number.isInteger(days) && days >= 1 && days <= 90 ? `/${days}` : "";
  return `#/t/${pack}/${ids.join(".") || "-"}${tail}`;
}

export function decodeCard(hash) {
  const match = /^#\/t\/([a-z0-9-]+)\/([a-z0-9.-]+)(?:\/(\d{1,2}))?$/.exec(String(hash || ""));
  if (!match) return null;
  const [, pack, list, days] = match;
  const phraseIds = list === "-" ? [] : list.split(".").filter((id) => CARD_ID.test(id)).slice(0, 20);
  const n = days ? parseInt(days, 10) : null;
  return {
    packId: pack !== "-" && PACK_ID.test(pack) ? pack : null,
    phraseIds: [...new Set(phraseIds)],
    days: n && n >= 1 && n <= 90 ? n : null,
  };
}

/** Cara de la escala de dolor que acompaña a cada número (0 a 10). */
export function painFace(n) {
  return `cara-${Math.ceil(Math.max(0, Math.min(10, n)) / 2)}`;
}
