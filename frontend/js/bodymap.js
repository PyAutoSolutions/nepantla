/* Nepantla: mapa corporal con un cuerpo humano realista.

   Las imágenes son renders del modelo 3D de MakeHuman (CC0), de mujer y de
   hombre: de frente, de espalda, la cara de cerca y, también de cerca, los
   pies por arriba, las plantas, las palmas y el dorso de las manos. Las zonas
   salen del mismo modelo 3D, así que todo queda cubierto: toque donde toque,
   hay una zona. Cada zona es un botón de verdad: se puede usar con teclado y
   un lector de pantalla dice su nombre. La zona elegida cambia de color Y
   recibe una palomita, para no depender solo del color.

   Si la frase lo pide (`detail`), al tocar una zona se pregunta cómo se siente
   el dolor ahí y si es por dentro o por fuera. */

import { BODY_ZONES, zoneLabel } from "./core.js";
import { CUERPOS } from "./cuerpo-datos.js";
import { h, icon, s } from "./dom.js";

const VIEWS = [
  ["frente", "Frente", "Cuerpo de frente"],
  ["espalda", "Espalda", "Cuerpo de espalda"],
  ["cara", "Cara", "La cara de cerca"],
];
const CLOSE_VIEWS = [
  ["pies", "Pies", "Los pies vistos desde arriba"],
  ["plantas", "Plantas", "Las plantas de los pies"],
  ["manos", "Palmas", "Las palmas de las manos"],
  ["dorso", "Dorso", "El dorso de las manos"],
];
const VIEW_TEXT = {
  frente: "visto de frente",
  espalda: "visto de espalda",
  cara: "la cara de cerca",
  pies: "los pies por arriba",
  plantas: "las plantas de los pies",
  manos: "las palmas de las manos",
  dorso: "el dorso de las manos",
};
const BODIES = [
  ["mujer", "Mujer"],
  ["hombre", "Hombre"],
];
const WHOLE_BODY = "todo-cuerpo";

/* Solo en memoria mientras la app está abierta: no se guarda en el teléfono. */
let lastBody = "mujer";

/** La vista donde aparece la primera zona elegida. */
function viewFor(selected, body) {
  const zones = selected.filter((id) => id !== WHOLE_BODY);
  if (!zones.length) return "frente";
  for (const [name] of [...VIEWS, ...CLOSE_VIEWS]) {
    const data = CUERPOS[body][name];
    if (data && data.zonas.some(([id]) => id === zones[0])) return name;
  }
  return "frente";
}

function thumb(src) {
  return h("img", { class: "cuerpo-mini", src, alt: "", width: 40, height: 52, decoding: "async", draggable: "false" });
}

/** Crea el mapa. `selected` es la lista de zonas ya elegidas.
    `detail` (opcional): { data, qualities, depth, values, onDetail, play } */
export function createBodyMap({ selected = [], onChange = () => {}, detail = null } = {}) {
  const chosen = new Set(selected.filter((id) => id in BODY_ZONES));
  let body = lastBody;
  let view = viewFor([...chosen], body);
  const details = { ...(detail && detail.values ? detail.values : {}) };

  const canvas = h("div", { class: "cuerpo-lienzo" });
  /* Qué lado es cuál: siempre el del paciente. */
  const sides = h("div", { class: "cuerpo-lr", "aria-hidden": "true" });
  const chips = h("div", { class: "cuerpo-elegidas", "aria-live": "polite" });
  const panel = h("div", { class: "zona-detalle", hidden: true });
  const viewButtons = {};
  const bodyButtons = {};
  const groups = new Map();

  const changed = () => {
    drawChips();
    onChange([...chosen]);
  };

  function toggle(id) {
    const turningOn = !chosen.has(id);
    if (turningOn) chosen.add(id);
    else {
      chosen.delete(id);
      if (details[id]) {
        delete details[id];
        if (detail) detail.onDetail({ ...details });
      }
    }
    const group = groups.get(id);
    if (group) paint(group);
    wholeButton.setAttribute("aria-pressed", chosen.has(WHOLE_BODY) ? "true" : "false");
    changed();
    if (turningOn && detail) openDetail(id);
    else if (!turningOn && panel.dataset.zona === id) closeDetail();
  }

  function paint(group) {
    const on = chosen.has(group.dataset.zona);
    group.setAttribute("aria-pressed", on ? "true" : "false");
    group.querySelector(".zona").classList.toggle("elegida", on);
    for (const old of group.querySelectorAll(".zona-palomita, .zona-palomita-fondo")) old.remove();
    if (on) {
      const [x, y] = group._mark;
      const d = `M${x - 8} ${y}l5.5 6.5 11-13`;
      group.append(s("path", { class: "zona-palomita-fondo", d }), s("path", { class: "zona-palomita", d }));
    }
  }

  function draw() {
    const data = CUERPOS[body][view];
    const what = `Cuerpo de ${body}: ${VIEW_TEXT[view]}`;
    const svg = s("svg", {
      viewBox: `0 0 ${data.w} ${data.h}`,
      role: "group",
      "aria-label": `${what}. Toque donde le duele.`,
      dataset: { cuerpo: body, vista: view },
    });
    svg.append(s("image", { href: data.img, x: 0, y: 0, width: data.w, height: data.h, class: "cuerpo-foto", "aria-hidden": "true" }));
    groups.clear();
    for (const [id, d, x, y] of data.zonas) {
      const group = s(
        "g",
        { role: "button", tabindex: 0, "aria-label": zoneLabel(id), "aria-pressed": "false", dataset: { zona: id } },
        s("path", { class: "zona", d }),
      );
      group._mark = [x, y];
      group.addEventListener("click", () => toggle(id));
      group.addEventListener("keydown", (event) => {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          toggle(id);
        }
      });
      groups.set(id, group);
      svg.append(group);
      paint(group);
    }
    canvas.replaceChildren(svg);
    const [left, right] = view === "espalda" ? ["Izquierda", "Derecha"] : ["Derecha", "Izquierda"];
    sides.replaceChildren(h("span", null, `← ${left}`), h("span", null, `${right} →`));
    for (const [name, node] of Object.entries(viewButtons)) {
      node.setAttribute("aria-pressed", name === view ? "true" : "false");
      node.querySelector("img").src = CUERPOS[body][name].img;
    }
    for (const [name, node] of Object.entries(bodyButtons)) node.setAttribute("aria-pressed", name === body ? "true" : "false");
    wholeButton.querySelector("img").src = CUERPOS[body].frente.img;
  }

  /* ---- cómo se siente en cada zona ---- */

  function detailText(id) {
    const d = details[id];
    if (!d || !detail) return "";
    const parts = [];
    if (d.q && d.q.length) parts.push(d.q.map((q) => detail.data.options[q].es.split(",")[0]).join(", "));
    if (d.d) parts.push(detail.data.options[d.d].es.toLowerCase());
    return parts.join(" · ");
  }

  function choice(id, pressed, onclick) {
    const option = detail.data.options[id];
    return h(
      "button",
      { class: "opcion", type: "button", "aria-pressed": pressed ? "true" : "false", "aria-label": option.es, dataset: { valor: id }, onclick },
      icon(option.pictogram),
      h("span", { class: "etiqueta-opcion" }, option.es),
    );
  }

  const playable = (phraseId) => Boolean(detail.play) && (!detail.canPlay || detail.canPlay(phraseId));

  function listen(phraseId) {
    if (!detail.play) return null;
    return h(
      "button",
      {
        class: "btn-audio btn-audio-chico",
        type: "button",
        disabled: !playable(phraseId),
        "aria-label": "Escuchar la pregunta en la lengua del paciente",
        onclick: () => detail.play(phraseId),
      },
      icon("altavoz"),
    );
  }

  function openDetail(id) {
    const current = details[id] || { q: [], d: null };
    const save = () => {
      details[id] = { q: [...current.q], d: current.d };
      detail.onDetail({ ...details });
      drawChips();
    };
    const qualities = h(
      "div",
      { class: "opciones sensaciones" },
      detail.qualities.map((q) => {
        const node = choice(q, current.q.includes(q), () => {
          current.q = current.q.includes(q) ? current.q.filter((x) => x !== q) : [...current.q, q];
          node.setAttribute("aria-pressed", current.q.includes(q) ? "true" : "false");
          save();
        });
        return node;
      }),
    );
    const depthNodes = detail.depth.map((d) => {
      const node = choice(d, current.d === d, () => {
        current.d = current.d === d ? null : d;
        for (const other of depthNodes) other.setAttribute("aria-pressed", other.dataset.valor === current.d ? "true" : "false");
        save();
      });
      return node;
    });
    panel.dataset.zona = id;
    panel.replaceChildren(
      h("div", { class: "zona-detalle-titulo" }, h("strong", null, zoneLabel(id))),
      h("div", { class: "zona-detalle-pregunta" }, listen(detail.phrases.quality), h("span", null, "¿Cómo se siente ahí?")),
      qualities,
      h("div", { class: "zona-detalle-pregunta" }, listen(detail.phrases.depth), h("span", null, "¿Por dentro o por fuera?")),
      h("div", { class: "opciones profundidad" }, depthNodes),
      h("button", { class: "btn btn-maiz btn-ancho", type: "button", onclick: closeDetail }, icon("ok"), h("span", null, "Listo con esta parte")),
    );
    panel.hidden = false;
    panel.scrollIntoView({ block: "nearest", behavior: "smooth" });
    if (playable(detail.phrases.quality)) detail.play(detail.phrases.quality);
  }

  function closeDetail() {
    panel.hidden = true;
    delete panel.dataset.zona;
    panel.replaceChildren();
    canvas.scrollIntoView({ block: "nearest", behavior: "smooth" });
  }

  function drawChips() {
    chips.replaceChildren(
      ...[...chosen].map((id) => {
        const more = detailText(id);
        return h(
          "span",
          { class: "chip-zona" },
          detail && id !== WHOLE_BODY
            ? h(
                "button",
                { class: "chip", type: "button", "aria-label": `Cómo se siente: ${zoneLabel(id)}`, onclick: () => openDetail(id) },
                zoneLabel(id),
                more ? h("span", { class: "chip-detalle" }, ` — ${more}`) : null,
              )
            : h("span", { class: "chip" }, zoneLabel(id)),
          h(
            "button",
            {
              class: "chip chip-quitar",
              type: "button",
              "aria-label": `Quitar: ${zoneLabel(id)}`,
              onclick: () => {
                toggle(id);
                chips.querySelector("button")?.focus();
              },
            },
            h("span", { "aria-hidden": "true" }, "×"),
          ),
        );
      }),
    );
  }

  const viewButton = ([name, label, longLabel]) => {
    viewButtons[name] = h(
      "button",
      {
        class: "opcion",
        type: "button",
        "aria-pressed": "false",
        "aria-label": longLabel,
        dataset: { lado: name },
        onclick: () => {
          view = name;
          draw();
        },
      },
      thumb(CUERPOS[body][name].img),
      h("span", { class: "etiqueta-opcion" }, label),
    );
    return viewButtons[name];
  };
  const mainViews = VIEWS.map(viewButton);
  const closeViews = CLOSE_VIEWS.filter(([name]) => CUERPOS[body][name]).map(viewButton);
  for (const [name, label] of BODIES) {
    bodyButtons[name] = h(
      "button",
      {
        class: "opcion",
        type: "button",
        "aria-pressed": "false",
        "aria-label": label,
        dataset: { tipo: name },
        onclick: () => {
          body = name;
          lastBody = name;
          draw();
        },
      },
      thumb(CUERPOS[name].frente.img),
      h("span", { class: "etiqueta-opcion" }, label),
    );
  }

  const wholeButton = h(
    "button",
    {
      class: "opcion cuerpo-todo",
      type: "button",
      // Sin aria-label: el nombre es el texto que se ve («Me duele todo el
      // cuerpo»), así quien usa control por voz lo puede decir tal cual.
      "aria-pressed": chosen.has(WHOLE_BODY) ? "true" : "false",
      dataset: { zona: WHOLE_BODY },
      onclick: () => toggle(WHOLE_BODY),
    },
    thumb(CUERPOS[body].frente.img),
    h("span", { class: "etiqueta-opcion" }, "Me duele todo el cuerpo"),
  );

  const node = h(
    "div",
    { class: "cuerpo" },
    h(
      "div",
      { class: "cuerpo-controles" },
      h("div", { class: "cuerpo-tipo", role: "group", "aria-label": "Cuerpo" }, ...Object.values(bodyButtons)),
      h("div", { class: "cuerpo-lados", role: "group", "aria-label": "Vista" }, ...mainViews),
    ),
    closeViews.length
      ? h("div", { class: "cuerpo-cerca", role: "group", "aria-label": "De cerca" }, h("span", { class: "cuerpo-cerca-titulo" }, "De cerca:"), ...closeViews)
      : null,
    canvas,
    sides,
    panel,
    wholeButton,
    chips,
  );
  draw();
  drawChips();
  return { node, getSelected: () => [...chosen], getDetails: () => ({ ...details }) };
}
