# YouTube · Valor absoluto

La publicación del ejercicio 01 reúne los materiales aprobados para el video de 9 min 57 s. La numeración de «Cálculo I · Ejercicios resueltos» es independiente de la de las clases teóricas.

| Archivo | Uso |
| --- | --- |
| [campos.txt](campos.txt) | Título, etiquetas, comentario para fijar y textos de las listas general y temática. |
| [Descripcion-YouTube-Valor-absoluto.txt](Descripcion-YouTube-Valor-absoluto.txt) | Texto plano UTF-8 listo para pegar, con 13 capítulos, lectura y créditos. Las desigualdades se expresan con palabras para evitar los signos de ángulo. |
| [Valor-absoluto-dos-metodos.srt](Valor-absoluto-dos-metodos.srt) | Subtítulos en español con tiempos. Los 184 segmentos incluyen el desplazamiento de la apertura. La primera frase empieza a los 7,5 s. |
| [MA-Valor-absoluto-Ejercicios-01.png](MA-Valor-absoluto-Ejercicios-01.png) | Miniatura de 1920 × 1080. |

## Si cambia el montaje

Desde la carpeta del episodio, pasa a [capitulos.py](capitulos.py) la ruta del MP4 con sus capítulos internos. El programa usa Python y `ffprobe`. La primera orden compara el índice con el video y señala cualquier diferencia. La segunda crea una propuesta de descripción con los nuevos tiempos. La carpeta de salida debe existir y el nombre de archivo debe estar libre.

```sh
python publicacion/capitulos.py exports/Valor-absoluto-dos-metodos.mp4
python publicacion/capitulos.py exports/Valor-absoluto-dos-metodos.mp4 --salida exports/descripcion-revision.txt
```

El [mapa](capitulos.txt) enumera los 15 capítulos internos del video en orden. Cada línea con `+` toma el título editorial siguiente del bloque CAPÍTULOS de la descripción. El signo `-` integra el tramo en el anterior. Así, la apertura y los enunciados comparten la primera marca y el cálculo de los dos factores queda dentro de la diferencia de cuadrados. Los tiempos del MP4 ya incluyen la apertura.

Para otro episodio, copia el mapa y prepara una descripción con una línea por título, en formato `00:00 Título`. Usa `--mapa` y `--plantilla` con las rutas de los dos archivos. El programa comprueba la correspondencia de los capítulos, el inicio en cero, la separación mínima de diez segundos y el límite de 5000 caracteres. Solo actualiza el índice. Si cambia la voz, vuelve a generar el SRT desde las nuevas marcas y contrástalo con la pista del MP4 antes de reemplazar el aprobado.

## Siguiente miniatura

1. Consulta la [guía de la serie](../../../../manim/assets/thumbnails/THUMBNAIL_STYLE_GUIDE.md) y la miniatura de este episodio. Mantén el fondo carbón, los arcos finos, el título en dos líneas con serif marfil y dorada y el subrayado corto.
2. Coloca el [emblema original](../../../recursos/logo-a-cuadrado.png) arriba a la izquierda, sin redibujarlo. En el pie conserva «Cálculo I · Ejercicios resueltos» y actualiza el número en dorado.
3. Compón en TeX las fórmulas del nuevo ejercicio y verifícalas contra el enunciado. Usa azul grisáceo tenue. Deja libre la esquina inferior derecha para la duración.
4. Exporta un PNG 16:9 y revisa la lectura del título y el reconocimiento de la marca a 320 × 180 y 160 × 90.

## Crédito de la apertura

El [WAV de MA](../../../recursos/intro-musica.wav) incorpora el recorte a siete segundos y el fundido de salida de 0,65 s. El montaje aplica la ganancia de −18 dB. Al reutilizar la apertura, conserva el bloque MÚSICA DE APERTURA de la descripción con el título, el autor, el enlace a Freesound, la licencia CC BY 4.0 y las adaptaciones.

## Respuesta al comentario fijado

El comentario propone otra terna de puntos. Para revisar las respuestas, la suma de las distancias a 1 y 4 es al menos 3. La distancia restante se anula únicamente en 3, donde la suma completa alcanza ese mínimo.
