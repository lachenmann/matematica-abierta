# Apertura canónica de Matemática Abierta

La referencia aprobada por el autor el 29 de diciembre de 2026 es **Sucesiones por recurrencia**, ejercicio 11 de Cálculo I. Se usa una vez al comienzo de cada vídeo del canal, incluidas las clases, las demostraciones independientes y los ejercicios. Solo una decisión explícita del autor puede sustituirla.

La animación incluye el desplazamiento de las fórmulas, la identidad de Euler, el radio que gira en el círculo, la tangente que recorre la parábola y el triángulo de altura variable. El movimiento del logotipo por sí solo es insuficiente. Se retiró la reconstrucción anterior de `IntroCanal` que usaba otra composición de fondo.

## Fuente visual

El archivo [intro_recurrencia.mkv](intro_recurrencia.mkv) es un recurso de producción sin audio. Contiene los fotogramas del 0 al 166 del montaje aprobado a 1920 × 1080, 24 fps, YUV 4:2:0. Se archivaron sin pérdida. El fotograma 167 ya muestra la primera pizarra y se excluye. No usar el archivo de trabajo de 185 fotogramas entero.

| Referencia | SHA-256 |
| --- | --- |
| MP4 de referencia `MA-Calculo-I-11-Sucesiones-por-recurrencia.mp4` | `5596d5a42c6a39260ec532b17d2cb94fabc22855ea88d60603838a43fa94ab33` |
| Máster visual MKV | `6dfefadecdd00842ac0c5fbf54528b9af2d704bd6637977cdf8f1672994d7405` |
| 167 imágenes YUV420P decodificadas, tanto del original como del MKV | `f26ce965bb1848ff50f3c9db96112edbe583ead1642eb674fb7b14db6585fdf5` |

## Producción

Desde la raíz del repositorio, con FFmpeg, FFprobe, Python y NumPy disponibles, generar el clip mudo con la cadencia de destino. Este ejemplo produce 420 fotogramas a 60 fps.

```sh
python audiovisual/manim/escenas/comunes/apertura_ma.py IntroMA.mp4 --fps 60
```

Se mantiene el último fotograma durante 1/24 s adicional para completar exactamente 7,000 s. A 24 fps se obtienen 168 fotogramas, a 30 fps se obtienen 210 y a 60 fps se obtienen 420. El cambio de cadencia repite cuadros sin interpolar ni acelerar los originales.

Para producciones integradas en Manim, [IntroCanal](intro_canal.py) reproduce el mismo recurso. La variante `IntroCanalConMusica` incorpora la cortina. En montajes por clips usar la versión muda, mezclar una sola vez la cortina autorizada del canal y conservar la atribución musical. La voz y los capítulos de contenido se sitúan a partir del segundo 7.

## Control de entrega

Comprobar el **MP4 final** con la cadencia correspondiente. Un fallo bloquea la entrega. Si el recurso falta o su huella no coincide, recuperar el máster de Git antes de continuar.

```sh
python audiovisual/manim/escenas/comunes/apertura_ma.py episodio.mp4 --fps 60 --verificar
```

El control valida la huella del máster y compara cada imagen de los siete segundos a 480 × 270. Examina la imagen completa y las regiones de la sumatoria, el radio, la tangente y el triángulo. Admite una pequeña desviación uniforme por la conversión de color de Manim. Comprobar además el paso a la primera escena, el inicio de la voz y que la música aparezca una sola vez.

Para auditar la identidad del recurso sin pérdida se puede ejecutar el siguiente comando sobre el MKV y sobre el MP4 de referencia. El resultado debe coincidir con la tercera huella de la tabla.

```sh
ffmpeg -v error -i intro_recurrencia.mkv -map 0:v:0 -frames:v 167 -pix_fmt yuv420p -f hash -
```
