# AIE-I-3-23 — Auditoría audiovisual

Fecha: 2026-12-23 · Formato: Lectura animada de demostraciones, v1.0

## Alcance

- Máster: `MA-Lectura-Teor-3.23.mp4` · 5:18 · 1920×1080 · 24 fps · H.264 · AAC estéreo 48 kHz
- SHA-256 del máster: `24ac9b59c0cf09d63cd10328a91050e15ef73d37efa7bbb45d495d1a21462241`
- SHA-256 de la locución: `f763687f163cc82f2ed9773fd8223b08f81dab611d96f8b1aa640a88088fc287`

## Diferencias entre la lectura y el libro

El formato pide una lectura literal, y este video no la cumple del todo. El texto en pantalla es el del libro, abreviado; la voz dice las fórmulas con palabras y resume algunas frases.

- **Definición 3.21:** se omiten «acotado superiormente» y el máximo.
- **Caso *s*² < 2:** la voz dice que *h* < 1 porque *s* ≥ 1, sin la cuenta (numerador menor que 2, denominador al menos 6).
- **Desigualdades:** en pantalla van en dos líneas; la voz las resume como «menor que el promedio entre *s*² y 2».
- **Caso *s*² > 2:** no se dice que *s* − *h* ni *x* son positivos, que es lo que permite aplicar el Lema 3.22.
- **Remisiones:** el Lema 3.22 está en pantalla, pero no se nombra.

## Decisiones de la figura

- Los dibujos usan *s* = 1 y *s* = 2, y la pantalla lo dice. Con *s* = 1 la tira se arma con tres pedazos iguales; en general solo se conserva el área.
- Los saltos desde 2 (3/2, 17/12) son los del método babilónico; los que salen de 1 usan la *h* del primer caso.
- La esquina del cuadrado girado se marca con «?», sin afirmar que ahí haya un número.

## Validación

- Voz y video: desfase de 0,00 ms en tres puntos, correlación de al menos 0,9996.
- Sonoridad: −16,2 LUFS; pico −4,2 dBFS.
- Un reconocedor de voz transcribió las 57 tomas. Todas se entendieron.
- Inspección visual: dos fotogramas por frase en un ensayo a 640×360 y una muestra de fotogramas del máster.
- `montar_voz.py` y `subtitulos.py`, ejecutados desde esta carpeta, reproducen la locución, los tiempos y los subtítulos.

## Uso de esta versión

El 23 de diciembre de 2026 Alevi decidió grabar él mismo la voz de los videos del libro y reservar la voz sintética para los ejercicios resueltos. Esta versión queda como referencia de guion, ritmo y animación.

## Pendiente de revisión humana

- **Escucha completa.** Quien produjo el video no puede oír.
- **Decidir si la lectura debe ser literal** y, en ese caso, rehacer los pasajes de la lista.
- **Subtítulos activados:** en la posición habitual tapan la lista de condiciones.

No se declara `PRODUCTION_READY` hasta completar estas revisiones.
