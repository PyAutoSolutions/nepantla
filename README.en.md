# Nepantla (English summary)

[![Tests](https://github.com/PyAutoSolutions/nepantla/actions/workflows/pruebas.yml/badge.svg)](https://github.com/PyAutoSolutions/nepantla/actions/workflows/pruebas.yml)

*Nepantla* is a Nahuatl word: "in the middle", the place between two shores.

Nepantla is an **offline-first** web app that helps a person who speaks an
Indigenous language of Mexico and the health staff caring for them understand
each other during a visit. It uses **only recordings made and reviewed by
speakers**, color drawings, a body map with close-ups of the feet and hands,
and a pain scale.

It is **not** a translator, a chatbot or a diagnostic tool. It uses no
generative AI and no speech recognition, has no user accounts and stores no
patient data. It does not replace interpreters: the "Pedir intérprete"
(request an interpreter) button is on every screen.

The app, the project site and the rest of the documentation are in Spanish.
The full README is [`README.md`](README.md).

- **Project site, with a 90-second video:** https://pyautosolutions.github.io/nepantla/
- **Demo without a server:** https://pyautosolutions.github.io/nepantla/demo/
- **Demo with the server:** https://nepantla-demo-production.up.railway.app

Both demos only have **TEST AUDIO**: computer-generated tones, not a real
language.

## Status, plainly

| | |
|---|---|
| Software | Complete and tested (177 automated tests) |
| Lighthouse (mobile, PageSpeed Insights, 29 Nov 2026) | Performance 99 · Accessibility 96 · Best practices 100 · SEO 60 (`noindex` on purpose) |
| Accessibility (axe-core 4.14.1, WCAG 2.2 A and AA) | No violations on 25 screens and states |
| Real language packs | **None yet** |
| Phrases, symptoms and warning signs | Draft, **not yet clinically reviewed** |
| Can it be used with patients? | **Not yet.** See `docs/PENDIENTES.md` |

## Why

More than 7.3 million people aged 3 and over speak an Indigenous language in
Mexico, and more than 865 thousand of them do not speak Spanish (INEGI,
Population and Housing Census 2020). INALI recognizes 68 languages and 364
variants, and each variant needs its own voices (INALI, Catalog of National
Indigenous Languages, 2008). If nobody at the clinic speaks their language,
how does a patient explain where it hurts, or understand when to come back?

## What it does

**During the visit**

- The patient chooses the language variant **by ear**: a short greeting plays
  in each variant and they tap the one they understand.
- 102 phrases in 8 scenarios: emergencies, pregnancy, sick child, medicines,
  consent, warning signs, symptoms and pain, and existing conditions.
- Each phrase has two sides: Spanish text for the staff on top; the recording
  and the answers for the patient below.
- Answers without writing, with **297 color drawings**: yes / no / don't
  know, picture choices, a 0–10 pain scale with faces, and "since when".
- **168 symptoms in 15 groups** by body system, following Mexico's NOM-004
  and the ICPC-2 chapters.
- A realistic **body map** (female or male; front, back, face, and close-ups
  of the top of the feet, the soles, the palms and the backs of the hands):
  117 zones covering the whole body, plus "it hurts everywhere".
- For each painful spot, the app asks (with audio and drawings) **how it
  feels** (stabbing, burning, pressure, cramping, electric, tingling…) and
  **whether it is inside or on the surface**.
- "Understood" and "Didn't understand" on every phrase. After two "didn't
  understand", it suggests calling an interpreter.
- Patient mode (no reading required, buttons of 56 px or more) and emergency
  mode (five critical questions in one tap).
- A Spanish **summary for the clinician**, ordered like a clinical note:
  warning signs first, each with its official source; key facts (allergies,
  pregnancy…); what to confirm with an interpreter. It is labeled "Assisted
  communication, not a diagnosis".
- An exit card with drawings and a QR code.
- It installs on the phone like an app (a button on Android; the share menu on iPhone), which helps the phone keep the saved packs.

**In the recording studio** (needs internet)

- Each speaker gets a private link, accepts the consent, receives a
  withdrawal code and records one phrase at a time.
- Two people review every recording; one of them must be an interpreter of
  that language.
- The community's guardians publish the pack and can withdraw phrases or the
  whole pack.
- Any speaker can withdraw their voice at any time.

## Principles

- **Human voices only.** Every phrase is recorded by a speaker and reviewed
  by two people. No generative AI, no synthetic voices, no speech
  recognition.
- **Zero patient data.** Answers live only in the phone's memory and are
  erased when the visit ends. No accounts, no tracking, no ads, no cookies,
  nothing loaded from third-party servers.
- **The voices belong to their community.** Each community chooses the
  license of its voices and has guardians.
- **Always a human interpreter.** The app does not replace interpreters: the
  button to request one is on every screen.
- **No diagnosis.** Diagnosis and treatment belong to the health staff.
- **Accessible and open.** Large buttons, the Atkinson Hyperlegible typeface,
  MIT-licensed code.

## How it is built

- Progressive web app in plain JavaScript (no frameworks), with a service
  worker and IndexedDB, so it works in airplane mode once a language pack is
  saved.
- FastAPI and SQLite on the server; audio is Opus in an Ogg container.
- Strict Content Security Policy; nothing is loaded from other servers.
- Tests: 147 for the server (pytest), 13 for the app logic (node) and 16 in a
  real browser (Playwright), including full airplane mode, audio playback,
  the summary, usage counters that store nothing identifiable, accessibility,
  a first load on simulated 3G and the whole studio flow with a fake
  microphone. GitHub Actions runs all of them on every change.

## Try it locally

Requires Python (tested with 3.13) and ffmpeg.

```bash
pip install -r requirements.txt
NEPANTLA_DEV_MODE=1 uvicorn backend.main:app --port 8000 --no-access-log
```

Open http://localhost:8000, then: **Paquetes de lengua** → "Guardar para usar
sin internet"; back home → **Empezar** → choose the variant by ear; open a
scenario and answer. Turn on airplane mode and reload: everything keeps
working.

## Known limitations

- **Audio format.** Opus in Ogg plays in Chrome and Firefox, and in Safari
  since iOS 18.4. On older iPhones the app detects it and shows a warning.
- **Recording on iPhone** in the studio has not been checked on a real
  iPhone yet.
- **Phones that never reconnect** keep a withdrawn voice until they connect
  again.
- **What needs people:** a clinical review of the phrases, symptoms and
  warning signs; the first real language, with a community, its speakers,
  interpreters and guardians; a legal review of privacy and consent; and a
  pilot with health staff. Until then, Nepantla is not used with patients.

## Licenses

Code: MIT. Spanish phrases and Nepantla's drawings: CC BY 4.0 (with modified
illustrations from Servier Medical Art, CC BY 3.0, and DBCLS TogoTV,
CC BY 4.0). Interface icons: MIT (Fluent UI System Icons, Microsoft). Body
images: CC0. **The voices are not covered by these licenses**: each pack
carries the license its community chose. Details in `docs/ATTRIBUTIONS.md`.

A project by Gabriel Enrique Hernández Vallejo, Mexico City.
