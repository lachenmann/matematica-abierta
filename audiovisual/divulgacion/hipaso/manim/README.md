# Hipaso · Fuentes de las animaciones de Manim

Esta selección conserva el código editable de las tres demostraciones, su introducción sobre la medida común, el recuento de vértices del dodecaedro y la escena que distingue «explicó» de «descubrió». Separamos los argumentos matemáticos de la atribución histórica. Que una prueba funcione no establece quién la formuló.

## Qué aparece en la edición ampliada

Los intervalos cuentan fotogramas desde cero a 24 fps e incluyen el inicio y excluyen el final. Los números de bloque son los de producción. Los capítulos públicos dividen algunos bloques en varios temas.

| Bloque | Fotogramas finales | Duración en fotogramas | Fuente y función |
| --- | ---: | ---: | --- |
| 01 · Verbo | [2028, 2772) | 744 | `film/src/verb.py` desplaza «nos» y sustituye «explicó» por «descubrió» para hacer visible el salto interpretativo. |
| 05 · Inicio | [12499, 12995) | 496 | `film/poliedro/film5.py`, función `ball`. La proyección del sólido muestra la esfera circunscrita y por qué 12 × 5 ÷ 3 da 20 vértices. |
| 05 · Bloque entero | [12499, 15643) | 3144 | El mismo archivo enlaza la geometría con los testimonios, las inferencias y la vuelta a la leyenda. Incluye los 496 fotogramas anteriores. |
| 08 · Medida | [21143, 23651) | 2508 | `film/cuadrado/medidas.py` plantea qué significaría medir ambas longitudes con la misma unidad. |
| 09 · Descenso | [23651, 27790) | 4139 | `film/cuadrado/descenso.py` construye un cuadrado menor y sigue la supuesta unidad común. |
| 10 · Paridad | [27790, 30691) | 2901 | `film/pentagono/paridad.py` muestra la contradicción al suponer una fracción irreducible para la raíz de dos. |
| 11 · Pentágono | [30691, 36033) | 5342 | `film/pentagono/escena.py` y `pentagono.py` desarrollan la semejanza y el descenso en el pentágono regular. |

`trazos.py` y `escenario.py` contienen las utilidades de dibujo, composición y temporización. El pentágono reutiliza una construcción de `paridad.py`. Conviene conservar la estructura de directorios.

Los tiempos internos están en segundos de la voz original. `voz/edit/secciones.json` guarda únicamente títulos y marcas temporales. Para los bloques 05 y 08–11, el fotograma final correspondiente al instante `t` se obtiene con `round(24*t) + 2668`. La cabecera y el título suman 288 fotogramas. Los dos insertos filológicos suman 2380 netos (1066 − 195 + 1509). La escena del verbo precede a ambos insertos, por lo que solo suma 288. El cotejo se hizo con la secuencia de `film/src/master.py`, los tramos y el verificador del montaje Esbozo y el plan e índice de la ampliación.

## Entorno y ejecución

Se usaron Python 3.12.16, Manim Community 0.19.2, ManimPango 0.7.1, Pycairo 1.29.2, NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.10.8, Pillow 13.0.0, PyAV 16.1.0 y FFmpeg 7.1.6 con libx264. Instalar Cairo y Pango y hacer visibles a Fontconfig las familias Lora, Inter, Lato y DejaVu Sans. Las fórmulas usan MathText con STIX. Las tipografías y las bibliotecas se obtienen por separado. Cambiar fuentes o versiones puede alterar la composición y la codificación.

Ejecutar desde el directorio de este README en una copia de trabajo. Los programas reemplazan las salidas del mismo nombre. Estos comandos generan los capítulos matemáticos sin sonido, el fragmento del dodecaedro y la escena del verbo, a 1920 × 1080.

```sh
mkdir -p film/chapters film/verb
(cd film/cuadrado && python medidas.py run && python descenso.py run)
(cd film/pentagono && python paridad.py && python escena.py)
(cd film/poliedro && python run5.py dodecaedro)
(cd film/verb && python -m manim --disable_caching --fps 24 -r 1920,1080 ../src/verb.py Verb)
```

Las salidas son `film/chapters/{08,09,10,11}.mp4`, `film/chapters/05-dodecaedro.mp4` y `film/verb/media/videos/verb/1080p24/Verb.mp4`. Para revisar solo imágenes de prueba se pueden usar los siguientes comandos. Los tiempos 1100 y 1220 pertenecen al reloj de la voz.

```sh
(cd film/cuadrado && python medidas.py && python descenso.py)
(cd film/pentagono && python paridad.py vista 1100 && python escena.py vista 1220)
```

## La sustitución de «¿Y el empujón?» en el bloque 05

El programa `run5.py` reúne las dos variantes de producción. Compartían las mismas funciones de dibujo y solo cambiaban los directorios de imágenes y de salida. Se añadió el modo `dodecaedro` para aislar la geometría sin exigir imágenes externas. El bloque entero requiere dos facsímiles (`img01.jpeg` e `img04.jpeg`) y la acuarela `sal.png` en cada directorio de imágenes. Los facsímiles son iguales en ambas variantes. La segunda acuarela es la de Umbral. Las seis huellas de `insumos-05.sha256` permiten cotejar los originales externos si se dispone de ellos.

```sh
sha256sum -c insumos-05.sha256
mkdir -p film/chapters umbral/chapters
(cd film/poliedro && python run5.py render && python run5.py umbral)
(cd umbral/poliedro && python ensamblar.py)
```

El montaje original de Umbral compara los paquetes de vídeo y sustituye el intervalo local [2749, 2945) en `umbral/chapters/05.mp4`. El montaje posterior de Esbozo usó esa copia para la zona solicitada [2751, 2902), ampliada a [2748, 2945) por los límites de codificación. Son 197 fotogramas, [12867, 13064) en la película base y [15247, 15444) en la ampliada. El recuento del dodecaedro queda intacto. El ensamblador comprueba los fotogramas clave y puede rechazar una nueva codificación si cambian sus posiciones. Conservar esas comprobaciones.

## Alcance

El bloque 04 procede de imágenes ya renderizadas del primer piloto y tiene su propio montaje. No se encontró en esas piezas un proyecto editable de Manim para ese bloque. Este respaldo excluye material audiovisual, facsímiles, tipografías, código de terceros y cachés. Por sí solo no reconstruye la película completa.

## Comprobaciones de esta copia

Compilaron los 12 módulos con `py_compile`. En una copia temporal se generaron 197 vistas de los bloques 08 y 09, una vista del 10 y otra del 11. Se renderizaron los 744 fotogramas del verbo y los 496 del dodecaedro a 1080p y 24 fps. Al comparar los fotogramas decodificados del recorte autónomo del dodecaedro con el inicio del bloque 05 original, 491 de 496 dieron la misma suma de comprobación. Para conservar la codificación original se necesita el montaje de producción. No se repitió el render completo de los bloques 05 y 08–11.
