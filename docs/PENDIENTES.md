# Lo que falta y solo pueden hacer personas

El software está completo y probado. **La herramienta todavía no puede
usarse con pacientes.** Lo que falta no se resuelve con código, y nada de
esto se puede inventar.

## Antes de grabar una sola frase

- [ ] **Revisión clínica firmada** de las 102 frases en español, los 168
      síntomas, las 12 formas de describir el dolor, la lista de
      enfermedades y qué respuestas van como «señal de alarma»
      (`docs/FUENTES.md` explica qué revisar). El 24 nov se pidió ayuda por
      correo a Compañeros En Salud (Chiapas); falta su respuesta.
- [ ] **Acuerdo con la comunidad** de la primera variante: quiénes serán sus
      guardianes, qué licencia eligen y si quieren una etiqueta comunitaria.
- [ ] **Intérpretes certificados** de esa variante para la doble revisión.
      Una pista para buscarlos: el Padrón Nacional de Intérpretes y
      Traductores en Lenguas Indígenas (PANITLI) del INALI. Hay que confirmar
      con la institución que el padrón siga vigente. El 24 nov se pidió
      orientación por correo a la Unidad de Profesionalización en Lenguas
      Indígenas Nacionales del INALI; falta su respuesta.
- [ ] **Audio del consentimiento** grabado por una persona, guardado en
      `frontend/audio/consentimiento.es.opus`. Cuando el archivo existe, el
      botón «Escuchar esta explicación» aparece solo.

## Antes de usarla en una clínica

- [ ] **Revisión legal** por una persona abogada: normativa de la COFEPRIS
      sobre software como dispositivo médico, protección de datos personales
      y la Ley Federal de Protección del Patrimonio Cultural de los Pueblos
      y Comunidades Indígenas y Afromexicanas.
- [ ] **Registros del proveedor de hospedaje**: ya se sabe qué guarda
      Railway (IP, navegador, ruta, hora) y cuánto se puede consultar (3 a
      90 días según el plan), y que no se puede apagar; falta preguntarle
      cuándo se borra de verdad (ver `docs/PRIVACY.md`).
- [ ] **Al menos un idioma** con todas las frases grabadas y con doble
      revisión, publicado por sus guardianes.
- [ ] **Prueba piloto** con personal de salud y un hablante, con notas.
- [ ] **Probar en teléfonos reales**: ya funciona en un Android en modo avión
      (21 nov), y la versión del 29 nov también (29 nov, 23:50: abrió sin
      internet, con los dibujos a color, y sonaron el saludo y la primera
      frase de Emergencia); faltan un Android de gama baja y un iPhone. Simulado el
      24 nov: con el procesador 6 veces más lento y sin red, el mapa del
      cuerpo abre en 182 ms y responde al toque en unos 90 ms, y en una
      pantalla de 320 px no se sale de la orilla. Safari (iPhone) no se pudo
      simular: el navegador WebKit no se pudo descargar en el entorno de
      trabajo. Una simulación no sustituye al teléfono real.
- [ ] **Mapa del cuerpo**: que personal de salud y hablantes revisen que las
      117 zonas y sus nombres («Boca del estómago», «Paleta», «Rabadilla»,
      «Arco del pie», «Dorso de la mano»…) se entienden en consulta.
- [ ] **Dibujos a color**: que hablantes de cada comunidad digan si los 297
      dibujos se entienden (sobre todo los de síntomas y las formas del
      dolor) y cuáles conviene cambiar. Ver la plantilla de notas.
- [x] **Lighthouse** (16 nov 2026, PageSpeed Insights, móvil): rendimiento
      99, accesibilidad 96, buenas prácticas 100, SEO 60 (`noindex` a
      propósito). La barra fija que tapa los últimos enlaces del inicio se
      queda como está (decisión del 22 nov, `PROJECT_PROGRESS.md`, sección 11).
      La versión del 29 nov dio, en Lighthouse 12 local: 96, 96 y 100.
- [x] **Lighthouse otra vez** (29 nov 2026, 23:17, PageSpeed Insights,
      móvil, Lighthouse 13.6.0) sobre la versión del 29 nov ya desplegada en
      https://pyautosolutions.github.io/nepantla/demo/: rendimiento 99,
      accesibilidad 96, buenas prácticas 100, SEO 60 (`noindex` a propósito).
- [ ] **TalkBack**: recorrer la app con el lector de pantalla de Android.

## Para la prueba piloto (plantilla de notas)

Anotar sin nombres de pacientes:

1. ¿La persona reconoció su variante con el saludo? ¿Al primer intento?
2. ¿Qué frases marcó «No entendí»? ¿Cuáles tuvo que escuchar dos veces?
3. ¿Entendió los dibujos de sí y no? ¿Los grupos de síntomas? ¿El mapa del
   cuerpo, los pies y las manos de cerca? ¿Las formas del dolor y «por
   dentro o por fuera»? ¿Las caritas?
4. ¿Cuánto tardó la consulta comparada con una sin la app?
5. ¿El resumen le sirvió al médico? ¿Las señales de alarma de arriba eran
   las correctas? ¿Qué le faltó?
6. ¿En qué momento hizo falta llamar a un intérprete?
7. ¿Algo resultó incómodo, ofensivo o confuso?

Mientras esas notas no existan, no se debe afirmar que la herramienta
«funciona» ni dar cifras de impacto.

## Pasos de publicación

- [x] Código en GitHub: `PyAutoSolutions/nepantla`.
- [x] Demo en Railway: https://nepantla-demo-production.up.railway.app
- [x] Borrar la llave de despliegue temporal que se usó para subir el código.
- [ ] **Registros de Railway**: guardan IP y navegador de cada petición.
      Preguntar cuándo se borran de verdad antes de usar la app con pacientes
      (ver `docs/PRIVACY.md`).
- [ ] **Plan de Railway**: la prueba gratis dura 30 días o 5 dólares, lo que
      pase primero (la cuenta es del 4 nov 2026). Al terminar, el demo con
      servidor se apaga hasta pasar al plan Free (gratis, sin tarjeta, se
      duerme cuando nadie lo usa) o a uno de pago. Lo decide Gabriel.
- [ ] **Copias fuera del volumen**: antes de grabar voces reales, activar
      *Backups* en Railway (cuesta por GB) y exportar cada paquete publicado
      a una computadora de la coordinación.
- [x] **GitHub Pages** activo desde el 23 nov 2026: sitio del proyecto en
      https://pyautosolutions.github.io/nepantla/ y demo sin servidor en
      https://pyautosolutions.github.io/nepantla/demo/, gratis y sin fecha de
      vencimiento.
- [x] Video demo de 90 s (versión del 29 nov) con subtítulos y la cinta de
      «AUDIO DE PRUEBA» siempre visible (está en el sitio del proyecto).
