# Control de la edición 01 · Valor absoluto

**13 de diciembre de 2026.** La referencia editorial es el máster aprobado de «Cálculo I · Ejercicios resueltos · 01». Esta revisión comprueba la recuperación del trabajo desde las fuentes separadas. El máster conserva su identidad y se guarda fuera de Git.

## Referencias de entrega

| Archivo | SHA-256 |
| --- | --- |
| Valor-absoluto-dos-metodos.mp4 entregado | `8095a7166fa973b64af725df200527822cdc865e29953d5b5e60680ff19d9711` |
| Valor-absoluto-dos-metodos-Manim.zip original | `cb4ed2931c279a2b7eb93461e10f747b8edcb8960d93475b21e86eea59e51a9e` |
| [SRT entregado](publicacion/Valor-absoluto-dos-metodos.srt) | `cb648a7063e5269bf9b6d6bf712ef2518354398c60da0c184a70d476ed7268df` |
| MP4 reconstruido en la prueba de los módulos | `cd8a801ef73308e7c197474e39a01e0f92de2099d45422ea341c8f49673d8279` |

El [inventario de voz](aprobado/tomas.json) registra el número de muestras y las huellas SHA-256 del PCM y del FLAC de cada frase. El [inventario de recursos](aprobado/recursos.json) identifica la cortina, el emblema, las fuentes de la apertura, la miniatura y los textos finales. Las [marcas](aprobado/marcas) y los [tiempos](aprobado/tiempos.json) permiten cotejar el montaje a dos escalas.

## Comprobaciones

| Elemento | Resultado |
| --- | --- |
| Video | 1920 × 1080, H.264, 24 fps nominales, 14 329 fotogramas y 597,040 s de montaje. Decodificación completa sin errores. |
| Identidad | Intro de 168 fotogramas, emblema oficial en las 14 escenas y cortina de MA en PCM de 48 kHz, estéreo, 16 bits. La primera toma comienza a los 7,5 s. |
| Audio entregado | AAC estéreo a 48 kHz. Sonoridad integrada de −17,1 LUFS y pico real de −4,4 dBFS según la medición del máster. |
| Voz | Las 77 tomas recuperadas coinciden con sus WAV originales. Se verificó también el recorrido inverso de WAV a FLAC y su decodificación sin pérdida. |
| Texto | 184 subtítulos en español, activables y desactivados por defecto. Primer inicio a los 7,500 s y último fin a los 592,687 s. El SRT reconstruido coincide byte por byte con el entregado. |
| Capítulos | 15 capítulos internos. Los 13 tiempos de la descripción de YouTube concuerdan con el montaje. El texto tiene 2056 caracteres y evita los signos de ángulo. |
| Pruebas | Seis pruebas del episodio y cinco de voz superadas. La importación de WAV externos funciona sin el sintetizador opcional. |

La toma `01i` presenta la evaluación del álgebra escolar en la primera prueba de Cálculo I. La lectura definitiva de `06b` dura 6,48 s y comienza con «El cuadrado de un número real nunca es negativo». Las dos salieron directamente de la síntesis. Para las otras 75 se comprobó la receta de edición sobre las lecturas base de producción. Las tomas archivadas contienen ya el resultado final. No vuelvas a aplicarles la receta.

## Reconstrucción desde el repositorio

Se hicieron dos renders completos de la versión modular y pruebas parciales de las transformaciones de P04, P10 y P13. En la primera pasada se detectaron diferencias de dibujo en el cruce de términos de P10. Se fijó la semilla de Python de las tres escenas con `TransformMatchingTex`. En la segunda pasada los 15 clips mudos, las 14 hojas de marcas y los tiempos globales coincidieron byte por byte con sus referencias.

Se utilizó Python 3.12.16, Manim Community 0.19.2, Pillow 11.3.0 y FFmpeg 7.1.6. La pista H.264 del máster y la del nuevo montaje dieron el mismo SHA-256, `6623133ad8caaa6e0b486c21ad04ba0b3e78477a946562bd4123f24661fd958d`, al usar `ffmpeg -v error -i archivo.mp4 -c:v copy -map 0:v -f hash -`.

El máster se cerró conservando la locución AAC de la edición aprobada al cambiar la cortina. El montaje modular codifica el audio desde los WAV restaurados. Por eso se identifican por separado ambos MP4. Cambiar de entorno, fuentes o codificador también puede alterar el archivo resultante.

No quedaron defectos bloqueantes, mayores o menores conocidos en la edición entregada. Este control de recuperación no acredita una nueva revisión humana de cada fotograma. Las comprobaciones se pueden repetir con la [guía de producción](../../README.md). Las evidencias de trabajo se generan en `media/` y `exports/`. Para cada nueva edición corresponde revisar el MP4 final, incluida la sincronía entre palabras, fórmulas y subtítulos.
