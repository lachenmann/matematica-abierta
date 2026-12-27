# Hipaso · Revisión del cierre, la tumba y la firma

## Cierre de la edición publicada · 28 min 48 s

Se conservan los fotogramas 0 a 41 478, ambos inclusive, a 24 fps. Se retiraron los últimos 240 fotogramas del montaje de 28 min 58 s, correspondientes a la diapositiva de créditos, y la entrada del oleaje que la acompañaba. La firma cierra el episodio. El último subtítulo termina a los 28 min 47,417 s.

El [índice del máster final](cierre/indices.txt) conserva 20 capítulos. La [descripción de YouTube](../../../publicaciones/videos/divulgacion-hipaso/descripcion.txt) tiene 19 marcas porque la cabecera de siete segundos se integra en el capítulo inicial. La última marca es «27:39 La segunda clase». Los 547 subtítulos y la miniatura se mantienen.

| Archivo | Bytes | SHA-256 |
| --- | ---: | --- |
| Hipaso-MA-Final.mp4 | 493696938 | `bff1f70408f428109fa46e38c4741c47643d58101b66a8d84bb09bd417f2985b` |
| Hipaso-MA-Final-YouTube.mp4 | 493652338 | `d1984727f48b0932bc966419b9cb6de1c0dbcff311df9ec7e2fbbf24c3d771b4` |

## Montaje intermedio de 28 min 58 s

Los pasos siguientes conservan la preparación y las huellas de la versión previa al corte. El programa de ensamblaje utiliza el índice histórico de 21 capítulos.

El montaje parte del máster de la edición ampliada, con 39 415 fotogramas a 24 fps. Los intervalos de `plan.json` incluyen el inicio y excluyen el fin. Todos se miden **en el máster anterior a esta revisión**. El programa calcula el desplazamiento acumulado.

| Fragmento | Intervalo en la edición ampliada | Operación |
| --- | --- | --- |
| T | [8348, 8899) | Reemplazar la explicación de la tumba tras la pregunta del subtítulo 106. Conservar los 8348 fotogramas anteriores y reanudar en la entrada de los acusmáticos. |
| C | Antes de 37526 | Añadir la conclusión tras «quién más podía conocerla», conservando las dos frases enlazadas por «Pero sí sabemos». Retomar la frase del alumno. |
| F | [39018, 39271) | Sustituir la imagen de la firma, incluidas las transiciones y el comienzo de los créditos, sin modificar la duración ni el audio. |

## Materiales para repetir el montaje

Se usaron Python 3.12, PyAV 16.1.0, NumPy 2.5.5 y FFmpeg/FFprobe 7.1.6 con libx264. El programa se ejecuta en una carpeta de trabajo fuera de la bóveda. Crear una carpeta de salida nueva o conservar en otro lugar sus versiones anteriores.

El directorio de insertos requiere los videos mudos `T.mp4`, `C.mp4` y `F.mp4`, los archivos de voz `T.wav` y `C.wav`, el plan de cortes `plan.json`, la pista completa `final.srt` y los capítulos `indices.txt` en formato FFmetadata. Los videos H.264 a 1080p24 deben compartir los parámetros del original. Los WAV son mono a 48 kHz con 2000 muestras por fotograma y silencio en los extremos.

```sh
python3 montaje/ensamblar.py --original medios/Hipaso-MA-Edicion-ampliada.mp4 \
  --insertos insertos --destino salida --decodificar
```

La bandera opcional final comprueba la decodificación completa. El programa prepara el máster con capítulos y subtítulos y una copia para YouTube de solo imagen y sonido. Se cotejan los tiempos y bytes de todos los paquetes de ambas entregas.

## Conservación del montaje

Se copian sin recodificar 38 568 imágenes de la película anterior. Para poder reanudar la imagen después de C es necesario recrear la cabecera del grupo de imágenes que quedó partido. Se recodifican 43 fotogramas, del 37526 al 37568, con el cuantizador limitado a 1. En el ensayo dieron 67,61 dB de PSNR y un SSIM de 0,999873 frente al original. La copia exacta se retoma en el fotograma clave 37569.

A 48 kHz, 64 fotogramas corresponden exactamente a 125 paquetes AAC de 1024 muestras. El incremento de cada intervención es un múltiplo de 64 fotogramas para mantener el reloj original. Únicamente se retiran los 1075 paquetes completos contenidos dentro del tramo T. Se conservan los otros 75 908 paquetes, incluidos todos los de la firma y los créditos. La compensación se aplica al silencio de las nuevas tomas y la pista mono se duplica en ambos canales. El programa controla la correlación con las grabaciones y los niveles alrededor de cada empalme.

## Fuentes de los insertos

Trabajar sobre una copia en Taller, con esta carpeta como directorio actual. Los medios externos se identifican en [medios.sha256](medios.sha256). Las dos intervenciones conservan la dicción B. Las pausas, las entradas y los niveles se reproducen con [voz.py](material/voz.py).

Los módulos de dibujo proceden de [cinemáticas](../cinematicas/README.md) y [Manim](../manim/README.md). El programa lee las acuarelas y los fotogramas desde **medios**. Los tres enlaces son PNG extraídos de los fotogramas 8348, 8899 y 37526 del máster ampliado. Para la firma se emplearon CairoSVG 2.9.1 y Noto Serif Bold. Ejecutar los siguientes pasos si se necesita regenerar los insertos. La firma requiere una ruta de salida nueva.

```sh
python3 material/voz.py
python3 serie/escenas_cierre.py T C
python3 identidad/firma.py medios/Hipaso-MA-Edicion-ampliada.mp4 ../cinematicas/escenas.py insertos/F.mp4
sha256sum -c medios.sha256
```

Para ensamblar, indicar la ruta del máster ampliado con `--original medios/Hipaso-MA-Edicion-ampliada.mp4`. El [índice integrado](insertos/indices.txt) contiene 21 capítulos. Al igual que en la edición ampliada, la descripción de YouTube omite la marca independiente de la cabecera de siete segundos. La [pista de subtítulos](insertos/final.srt) tiene 547 entradas.

## Entregas del montaje intermedio de 28 min 58 s

| Archivo | Bytes | SHA-256 |
| --- | ---: | --- |
| Hipaso-MA-Conclusion.mp4 | 495051107 | `737deef1ae23a3eafbd504848bdce63c4288e605456cbafdb73d3a67ffb83d39` |
| Hipaso-MA-Conclusion-YouTube.mp4 | 495006454 | `d6271b3b52b0160c9a44126ee5f2d52a167572124cc70a4a596163803704aa28` |

Las dos copias contienen los mismos 41 719 fotogramas a 24 fps y 81 483 paquetes de sonido. La primera incorpora capítulos y subtítulos en español. La segunda permite cargarlos aparte. Los archivos audiovisuales quedan fuera del repositorio.
