# Tres inecuaciones difíciles · Cálculo I · Ejercicios resueltos 02

Materiales del [episodio 02](../README.md) correspondientes al montaje de 11 min 10 s aprobado el 13 de diciembre de 2026.

[![Miniatura de 3 inecuaciones difíciles](MA-Inecuaciones-Ejercicios-02.png)](MA-Inecuaciones-Ejercicios-02.png)

## Archivos de publicación

| Material | Uso |
| --- | --- |
| [Miniatura PNG](MA-Inecuaciones-Ejercicios-02.png) · [Original SVG](MA-Inecuaciones-Ejercicios-02.svg) | El PNG de 1920 × 1080 está listo para YouTube. El SVG contiene el fondo con el título, las fórmulas vectoriales y el emblema en capas separadas. |
| [Textos en HTML](MA-YouTube-Inecuaciones.html) · [Texto plano](MA-YouTube-Inecuaciones.txt) | Descarga el HTML y ábrelo en un navegador para copiar cada campo. La respuesta al ejercicio del comentario está en un desplegable aparte. |
| [Descripción](Descripcion-YouTube-Inecuaciones.txt) | Contiene los tres enunciados, las 17 marcas de tiempo, la lectura complementaria y el crédito de la música de apertura. |
| [Subtítulos en español](MA-Calculo-I-02-Tres-inecuaciones.srt) | Los 154 bloques incluyen los siete segundos de apertura. La voz empieza a los 7,5 s. |
| [Guion de narración](MA-Calculo-I-02-Guion.txt) | Las 75 intervenciones del [guion de producción](../guion.json) en orden de lectura, agrupadas por capítulo. |
| [Ficha PDF](../ficha/MA-Calculo-I-02-Inecuaciones.pdf) · [Fuente XeLaTeX](../ficha/MA-Calculo-I-02-Inecuaciones.tex) | Cuatro páginas en tamaño carta con los enunciados y las tres soluciones. |

## Comprobación del respaldo

Desde la carpeta del episodio, verifica los ocho archivos de la [lista de huellas SHA-256](SHA256SUMS) con `sha256sum -c publicacion/SHA256SUMS` en Linux o `shasum -a 256 -c publicacion/SHA256SUMS` en macOS.

El MP4 se conserva fuera de Git. El [informe de control](../QA_FINAL.md) identifica el archivo aprobado por su huella. Para reconstruirlo, sigue las [instrucciones del episodio](../README.md#reconstruir-el-episodio). Si el video está en `exports/`, puedes cotejar la descripción con el montaje desde la carpeta del episodio.

```sh
python publicacion/capitulos.py exports/MA-Calculo-I-02-Tres-inecuaciones.mp4
```

El [mapa de capítulos](capitulos.txt) reúne la apertura y el planteamiento en una sola entrada. Los tres repasos toman sus tiempos de las intervenciones 02f, 08f y 11f del [montaje aprobado](../aprobado/tiempos.json).
