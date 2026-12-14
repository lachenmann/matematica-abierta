# Cálculo I · Ejercicios 02 · Control del montaje

**El autor aprobó el montaje final el 13 de diciembre de 2026.** El archivo `MA-Calculo-I-02-Tres-inecuaciones.mp4` corresponde a la [revisión de las interrogaciones y los cierres](https://github.com/lachenmann/matematica-abierta/commit/d0cc3dbf63ab5914fc260e54bb1429674f04fa0a). Al registrar la aprobación, el video seguía sin publicarse en YouTube.

## Matemática y lectura

Las siete [pruebas](pruebas/test_inecuaciones.py) pasan. Se cotejaron los enunciados, las tres soluciones y sus rectas con la ficha en tamaño carta. Se revisaron las cuatro páginas del PDF compilado.

- En el primer ejercicio, la fracción original sigue indefinida en −2. La recta conserva el punto abierto y los extremos 1 y 7/3 cerrados.
- En el segundo, los dos sumandos se permutan al cambiar el signo de la variable. En ±1/3 y ±3 la suma es 5/2.
- En el tercero, el segundo cuadrado requiere que el miembro derecho sea no negativo. El candidato x = 2 queda descartado. La ficha comprueba por separado los cuatro extremos que sí se incluyen.

## Narración y montaje

La apertura plantea si $x=-2$ es solución de ambas inecuaciones, de una sola o de ninguna. Las dos figuran en pantalla desde el comienzo de la pregunta. Se dejan 4,48 s para considerar cada dominio antes de presentar el temario. La respuesta aparece al evaluar ambas expresiones en el primer ejercicio y se recuerda en el cierre.

La dirección C conserva los 89 acentos de la lectura anterior. Se ajustó la entonación de diez preguntas y 24 cierres en 27 tomas. Las preguntas de 02g y 08a ya tenían una inflexión clara. En 03a se destacó «cómo» y se levantó la vocal de «casos». En 11f y 13c se hizo más perceptible la caída de «al cuadrado» y «derecha».

Se partió de la lectura base de cada toma y se aplicaron las marcas en una sola síntesis. Ninguna de las 27 tomas varió más de 0,1 LU respecto de su base. Se conservaron las otras 48 tomas, el número de muestras de las 75 y las 22 pausas internas. El flujo H.264, los tiempos de la pizarra y el SRT coinciden con la edición de la pregunta inicial.

| Tiempo de lectura | Primera versión | Revisión |
| --- | --- | --- |
| Duración | 8 min 18 s | 11 min 10 s |
| Mediana entre frases de una misma escena | 0,56 s | 1,65 s |
| Mediana entre escenas, incluidos los fundidos | 2,32 s | 3,67 s |
| Tras la pregunta sobre el signo del miembro derecho | 1,31 s | 3,89 s |
| Antes de comprobar el candidato $u=0$ | 1,32 s | 3,78 s |

Se revisaron los ejemplos de factorización, distancia y orden, las pausas previas a sus respuestas y la presentación de los resultados. El [verificador](pruebas/verificar_video.py) decodificó imagen y sonido completos y comparó la pista de subtítulos con el archivo SRT. Las posiciones de [los repasos](episodio.json) se obtienen de las tomas 02f, 08f y 11f de [tiempos.json](aprobado/tiempos.json).

| Comprobación | Resultado |
| --- | --- |
| Imagen | H.264, 1920 × 1080, 24 fps, 16 081 fotogramas |
| Duración del video | 670,032 s |
| Sonido | AAC estéreo, 48 kHz |
| Mezcla completa | −17,2 LUFS integrados, rango de 5,3 LU y pico real de −4,3 dBTP |
| Apertura y primera frase | 7 s de apertura, voz desde 7,5 s |
| Capítulos | 15 internos y 17 entradas en la descripción, incluidos los tres repasos |
| Subtítulos | 154 bloques en español, desactivados al abrir el video |

La huella SHA-256 del MP4 aprobado es `b8847f73a46efcf0eac6fc9538a338902f26861bc9f7829b074e934687d4f1b3`. Al reconstruirlo en otro entorno pueden variar la codificación o los metadatos.
