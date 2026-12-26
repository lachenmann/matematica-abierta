# Hipaso · Montaje de la edición ampliada

[Decisiones del episodio](../README.md) · [Plan de cortes](plan.json) · [Capítulos del máster](capitulos.ffmeta) · [Inventario y huellas SHA-256](entrega.json)

La [edición ampliada](edicion-ampliada/GUION.md) quedó privada. Sirve de base al [montaje definitivo](../revision-narrativa/MONTAJE.md).

**La unidad de montaje es el fotograma a 24 fps.** Los intervalos cuentan desde cero, incluyen el inicio y excluyen el fin. En el audio de 48 kHz corresponden 2 000 muestras por canal a cada fotograma. El máster de 1920 × 1080 tiene 39 415 fotogramas y 78 830 000 muestras por canal, equivalentes a 27 min 22,292 s redondeados al milisegundo.

## Qué se tocó en la película base

| Operación | Fotogramas de la base | Fotogramas de la edición ampliada | Variación |
| --- | --- | --- | ---: |
| A · Sustituir la breve mención de «los de dentro» | [5730, 5925) | [5730, 6796) | +871 |
| B · Insertar «Acusmáticos y matemáticos» | Antes del 8028 | [8899, 10408) | +1509 |

La base tenía 37 035 fotogramas. Se retiraron 195 y se añadieron 1 066 y 1 509. El montaje copió exactamente 36 664 fotogramas codificados de la base. Se recodificaron los 176 contiguos a los cortes hasta los límites de los grupos de imágenes. El vídeo de las demostraciones posteriores conserva su codificación. Su posición se desplaza en 2 380 fotogramas.

El primero de los 18 capítulos del máster comienza en cero. El segundo agrupa cabecera oficial y título, desde el fotograma 1044 hasta el 1332, con el cambio en el 1212. YouTube incluye ese tramo dentro de la apertura y muestra 17 capítulos con el segundo de inicio redondeado hacia abajo. Los capítulos de la descripción siguen la exposición y pueden durar más que los fragmentos insertados. Los tiempos del [SRT](edicion-ampliada/subtitulos.srt) corresponden a la edición ampliada.

## Verificación independiente de los medios

Desde la raíz del repositorio, con Python 3.11 o posterior, se puede verificar la correspondencia entre guion, subtítulos, capítulos, montaje, ficha, descripción y miniatura sin acceder a la voz ni al canal.

```sh
python3 audiovisual/divulgacion/hipaso/montaje/verificar.py
```

El verificador acepta también rutas de los originales que se quiera comprobar. Cada nombre se busca en [entrega.json](entrega.json) y se comprueban el tamaño en bytes y el SHA-256. Los dos archivos de entrega tienen contenedores distintos. El máster incluye capítulos y subtítulos seleccionables. La copia preparada para YouTube contiene las mismas pistas de audio y video, con la descripción y los subtítulos suministrados por separado. Las huellas corresponden a los archivos previos al procesamiento de la plataforma.

## Cómo repetir el montaje a partir de la primera edición

Se necesitan los seis archivos del inventario marcados como `montaje`. Son la película base, su mezcla sin comprimir, los dos fragmentos de imagen y sus dos pistas de audio. La mezcla base ya contiene la cabecera. Las dos huellas de `cabecera` identifican las fuentes usadas para ella. La licencia y los ajustes musicales están en los [créditos de la descripción](edicion-ampliada/descripcion.txt).

Usar una carpeta nueva de **Taller** en el entorno de producción en la nube, fuera de la bóveda y del repositorio. Colocar los seis archivos directamente en su subcarpeta `medios`. Conservar la estructura del repositorio, pues de él se leen el SRT, el plan y los capítulos. En la comprobación se usaron Python 3.12, PyAV 16.1.0, NumPy 2.5.5, FFmpeg y FFprobe 7.1.6 con libx264. Mantener activas las comprobaciones de Python y ajustar la primera ruta.

```sh
fuentes=/ruta/al/repositorio/audiovisual/divulgacion/hipaso/montaje
python3 "$fuentes/verificar.py" medios/*.mp4 medios/*.wav
python3 "$fuentes/montar.py"
python3 "$fuentes/youtube.py"
python3 "$fuentes/verificar.py" salida/Hipaso-MA-Edicion-ampliada.mp4 salida/Hipaso-MA-YouTube.mp4
```

[montar.py](montar.py) genera los empalmes, combina la mezcla con los nuevos pasajes y comprueba los tiempos, el contenido de los paquetes de imagen, los capítulos, los subtítulos y la sincronía del audio. La opción `--ensayo` prueba el procedimiento con un montaje corto de la base. [youtube.py](youtube.py) prepara la copia de subida y comprueba que ambas pistas se conservan paquete a paquete. Ambos programas trabajan en `salida` y pueden reemplazar resultados de ejecuciones anteriores. No publican nada en el canal.

## Resultado de la prueba de recuperación

Con los seis medios originales, los programas de esta carpeta produjeron de nuevo los dos MP4 de entrega. **Ambos coincidieron byte por byte con sus respectivos originales**. También se comprobó la sincronía a ambos lados de cada empalme. El resultado depende de los medios y las versiones de las bibliotecas. Volver a dibujar una escena o sintetizar de nuevo la voz produciría otros archivos.

Las huellas identifican los medios, pero no permiten recuperarlos por sí solas. Los MP4, el audio y las imágenes de producción a resolución completa se mantienen fuera de GitHub. Las referencias visuales del episodio son copias de consulta.
