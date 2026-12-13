# Cálculo I · Ejercicios 02 · Control del montaje

Versión del 13 de diciembre de 2026 para revisión del autor. Sin publicación en YouTube.

## Matemática y lectura

Las siete [pruebas](pruebas/test_inecuaciones.py) pasan. Se cotejaron los enunciados, las tres soluciones y sus rectas con la ficha en tamaño carta. Se revisaron las cuatro páginas del PDF compilado.

- En el primer ejercicio, la fracción original sigue indefinida en −2. La recta conserva el punto abierto y los extremos 1 y 7/3 cerrados.
- En el segundo, los dos sumandos se permutan al cambiar el signo de la variable. En ±1/3 y ±3 la suma es 5/2.
- En el tercero, el segundo cuadrado requiere que el miembro derecho sea no negativo. El candidato x = 2 queda descartado. La ficha comprueba por separado los cuatro extremos que sí se incluyen.

## Narración y montaje

Se emplearon 67 tomas sintéticas MA-VOICE-v1.0. La dirección C aplicó 75 marcas de acento en 54 tomas y ajustes de ritmo en 48. Las otras 13 tomas conservaron su lectura inicial. Cada frase mantuvo su número de muestras. La diferencia máxima de sonoridad registrada en las tomas editadas fue 0,1 LU, con pico real máximo de −1,1 dBTP antes de la mezcla.

Se revisaron fotogramas de las 14 escenas y de la apertura. El montaje validó el inicio y la duración de cada intervención, sin solapamientos. El [verificador](pruebas/verificar_video.py) decodificó la imagen y el sonido completos y comparó la pista de subtítulos con el archivo SRT.

| Comprobación | Resultado |
| --- | --- |
| Imagen | H.264, 1920 × 1080, 24 fps, 11 962 fotogramas |
| Duración del video | 498,414 s |
| Sonido | AAC estéreo, 48 kHz |
| Mezcla completa | −17,2 LUFS integrados, rango de 3,1 LU y pico real de −4,4 dBTP |
| Apertura y primera frase | 7 s de apertura, voz desde 7,5 s |
| Capítulos | 15 internos y 14 en la descripción, que reúne la apertura y los enunciados |
| Subtítulos | 133 bloques en español, desactivados al abrir el video |

La huella SHA-256 del MP4 entregado es `2b1a71db81d844d5be7dbb5cbf38f2b3d7932d0770f229bd8bf5f32b74b93e98`. Al reconstruirlo en otro entorno pueden variar la codificación o los metadatos.
