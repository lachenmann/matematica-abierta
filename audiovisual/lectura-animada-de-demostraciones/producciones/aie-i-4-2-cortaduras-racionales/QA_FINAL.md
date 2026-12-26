# AIE-I-4-2 — Auditoría audiovisual final

Fecha: 2026-12-22 · Formato: Lectura animada de demostraciones, v1.0 · Segunda edición, con la voz de Matemática Abierta

## Alcance

- Máster: `MA-Lectura-Prop-4.2-voz-MA.mp4` · 7:02 · 1920×1080 · 24 fps · H.264 · AAC estéreo 48 kHz
- SHA-256 del máster: `193a4949f4db8bdf7d3e5400bede0772ddc9c0f05128025d68ce142e356f0250`
- SHA-256 de la locución: `d89c911a0942ec55d56ea863490c3e932e205c258dcf335f73f3af81b4e06320`
- Encargo: sustituir la locución del piloto (Kokoro) por `MA-Voz-Ejercicios-C` y corregir las diferencias con el libro.

## Voz

- Perfil `MA-VOICE-v1.0`, 68 tomas. Como control, la toma base `01b` del ejercicio 02 se regeneró y coincidió byte a byte con la registrada (`dd6f49f9…`).
- Cinco tomas se repitieron: s14-1 y s14-2, porque un reconocedor oía «amplíamos», y s10-0, s10-1 y s10-2b, porque «es» y «cu» quedaban débiles. En s14-1 se sintetizó «ampliámos», con tilde, para fijar el acento; el guion conserva «ampliamos».
- Acentos de la prosodia C puestos por medición sobre la vocal tónica, no de oído. Sin ajustes de ritmo ni inflexiones.

## Diferencias corregidas entre la locución y el libro

| Tramo | Ahora |
|---|---|
| Definición 4.1, tercera condición | Se lee «existe un erre en alfa con pe menor que erre» |
| Definición 4.1, última frase | Se lee y se muestra: ℝ y los números reales |
| Cerrado hacia abajo | Se oye la remisión a la Proposición 3.9 |
| No tiene máximo | «el conjunto de la parte inferior de la figura», con las dos figuras en pantalla |
| Punto medio | «la suma de pe y erre, dividida por dos» |
| Contraste | «de la parte inferior de la figura» y «como vimos antes de la definición», en la voz y en pantalla |

## Validación

- Voz y video: desfase de 0,00 ms en tres puntos (0:27, 3:27 y 6:42), correlación 0,9996.
- Sonoridad: −16,2 LUFS, pico −3,9 dBTP.
- Animaciones fuera de su tiempo: 0 avisos. Cada una sigue a la misma palabra que en el piloto (`mapa` en `tiempos.json`).
- Un reconocedor de voz transcribió las 68 lecturas base. Las confusiones que quedan son de letras sueltas («cu», «a pe»).
- Inspección visual: 124 fotogramas de un ensayo a 640×360, dos por frase, y 6 del máster.

## Pendiente de revisión humana

- **Escucha completa.** Quien produjo el video no puede oír. Atender a «cu pertenece» (s10-2b), «ampliamos» (s14-1 y s14-2) y a los acentos.
- **Subtítulos activados.** En la posición inferior habitual tapan la lista de condiciones. Van desactivados por defecto.
- **Reproducción completa en tiempo real**, para juzgar el ritmo.

## Cierre

BLOCKER abiertos: 0 · MAJOR abiertos: 0 · Pendientes: las tres revisiones humanas. No se declara `PRODUCTION_READY` hasta completarlas.
