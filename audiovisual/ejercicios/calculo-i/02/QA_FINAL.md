# Cálculo I · Ejercicios 02 · Control del montaje

Versión del 13 de diciembre de 2026 para revisión del autor. Sin publicación en YouTube.

## Matemática y lectura

Las siete [pruebas](pruebas/test_inecuaciones.py) pasan. Se cotejaron los enunciados, las tres soluciones y sus rectas con la ficha en tamaño carta. Se revisaron las cuatro páginas del PDF compilado.

- En el primer ejercicio, la fracción original sigue indefinida en −2. La recta conserva el punto abierto y los extremos 1 y 7/3 cerrados.
- En el segundo, los dos sumandos se permutan al cambiar el signo de la variable. En ±1/3 y ±3 la suma es 5/2.
- En el tercero, el segundo cuadrado requiere que el miembro derecho sea no negativo. El candidato x = 2 queda descartado. La ficha comprueba por separado los cuatro extremos que sí se incluyen.

## Narración y montaje

La revisión conserva los tres ejercicios y las 67 frases originales en su orden. El audio de 45 tomas se conservó íntegro. En otras 22 se insertaron 19,70 segundos de silencio en total, en pausas existentes entre palabras. Las muestras de voz originales se mantuvieron intactas. Se agregaron ocho tomas del perfil sintético MA-VOICE-v1.0 con 45,755 segundos de narración para las tres pausas de repaso. Hay 86 marcas de acentuación en 62 de las 75 tomas. El ajuste de la duración de las animaciones es del 15 %.

| Tiempo de lectura | Primera versión | Revisión |
| --- | --- | --- |
| Duración | 8 min 18 s | 11 min 06 s |
| Mediana entre frases de una misma escena | 0,56 s | 1,65 s |
| Mediana entre escenas, incluidos los fundidos | 2,32 s | 3,67 s |
| Tras la pregunta sobre el signo del miembro derecho | 1,31 s | 3,89 s |
| Antes de comprobar el candidato $u=0$ | 1,32 s | 3,78 s |

Se revisaron los ejemplos de factorización, distancia y orden, las pausas previas a sus respuestas y la presentación de los resultados. El [verificador](pruebas/verificar_video.py) decodificó imagen y sonido completos y comparó la pista de subtítulos con el archivo SRT. Las posiciones de [los repasos](episodio.json) se obtienen de las tomas 02f, 08f y 11f de [tiempos.json](aprobado/tiempos.json).

| Comprobación | Resultado |
| --- | --- |
| Imagen | H.264, 1920 × 1080, 24 fps, 15 996 fotogramas |
| Duración del video | 666,491 s |
| Sonido | AAC estéreo, 48 kHz |
| Mezcla completa | −17,2 LUFS integrados, rango de 5,3 LU y pico real de −4,4 dBTP |
| Apertura y primera frase | 7 s de apertura, voz desde 7,5 s |
| Capítulos | 15 internos y 17 entradas en la descripción, incluidos los tres repasos |
| Subtítulos | 153 bloques en español, desactivados al abrir el video |

La huella SHA-256 del MP4 de revisión es `f6b284342cd48dc08b448d162b6fe60846dcc4442fa3edaf6bae2361b477ff18`. Al reconstruirlo en otro entorno pueden variar la codificación o los metadatos.
