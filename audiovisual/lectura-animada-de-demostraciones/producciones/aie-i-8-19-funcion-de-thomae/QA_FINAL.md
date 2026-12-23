# AIE-I-8-19 — Auditoría audiovisual

Fecha: 2026-12-23 · Formato: Lectura animada de demostraciones, v1.0

## Alcance

- Máster: `MA-Lectura-Teor-8.19.mp4` · 4:31 · 1920×1080 · 24 fps · H.264 · AAC estéreo 48 kHz
- SHA-256 del máster: `4a25f9c673ae22f99a3c551a30428efe79cd15affaff97e4730ac9d471792ad9`
- SHA-256 de la locución: `233775fc40934e9df5ab7684814c02172aa8056918c331e353a1ccfc8ba96fed`

## Diferencias entre la lectura y el libro

El formato pide una lectura literal, y este video no la cumple del todo. El texto en pantalla es el del libro, abreviado; la voz dice las fórmulas con palabras y resume algunas frases.

- **Finitud de *F*:** se omiten el paréntesis que justifica «a lo sumo 2*b*+1» y la cota *N*(2*N*+1).
- **Uso de δ ≤ 1:** no se dice que *y* está en (*x* − 1, *x* + 1) porque δ ≤ 1. Es un paso de la demostración, y convendría reponerlo.
- ***F* y *x*:** «ninguno de ellos es *x*, que es irracional» está en pantalla y se comenta en la glosa, no en la lectura.
- **Racional *p*:** la voz no lee «*T*(*p*) = 1/*b*», que está en pantalla.
- **Símbolos:** los valores absolutos se dicen con palabras.

## Decisiones de la figura

- Las alturas de la regla de la 4.2 no son 1/*b*; el video muestra el cambio y lo dice.
- Marcas que alcanzan la barra entre √2 − 1 y √2 + 1: 8, 20, 92 y 540 para *N* = 3, 5, 12 y 29. Contadas por dos caminos.
- La ampliación es (1+√2)² en horizontal y 1+√2 en vertical. El dibujo casi se repite; no es idéntico, y no se dice que lo sea.
- En la ampliación continua, la ventana dibujada nunca es mayor que la admisible.

## Validación

- Voz y video: desfase de 0,00 ms en tres puntos, correlación de al menos 0,9996.
- Sonoridad: −16,3 LUFS; pico −4,1 dBFS.
- Un reconocedor de voz transcribió las 41 tomas. Cinco se repitieron: «Thomae» salía distinto en cada frase, «continua» se oía «continúa», y dos sonaban confusas. Las variantes escriben «Tomáe» y «contínua» solo para la síntesis.
- Inspección visual: dos fotogramas por frase en un ensayo a 640×360 y una muestra de fotogramas del máster. Tras ese ensayo se corrigieron dos rótulos que se tocaban y se acortó una animación.
- `montar_voz.py` y `subtitulos.py`, ejecutados desde esta carpeta, reproducen la locución, los tiempos y los subtítulos.

## Uso de esta versión

El 23 de diciembre de 2026 Alevi decidió grabar él mismo la voz de los videos del libro y reservar la voz sintética para los ejercicios resueltos. Esta versión queda como referencia de guion, ritmo y animación.

## Pendiente de revisión humana

- **Escucha completa.** Quien produjo el video no puede oír. Atender a «Thomae», «continua» y «discontinua».
- **Decidir si la lectura debe ser literal** y, en ese caso, rehacer los pasajes de la lista.
- **Subtítulos activados:** en la posición habitual tapan la lista de condiciones.

No se declara `PRODUCTION_READY` hasta completar estas revisiones.
