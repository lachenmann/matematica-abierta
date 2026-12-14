# Ejercicios resueltos de Matemática Abierta

Los ejercicios llevan **voz de IA**. Las [clases](../manim/README_CPM_YT_C01_V01.md) llevan **la voz grabada del autor**. La [política de narración](../narracion.json) separa ambas líneas. Un cambio de sintetizador afecta a las nuevas tomas que se decida producir. Las entregas anteriores se recuperan directamente desde sus archivos de audio.

## Segundo episodio de Cálculo I

El autor aprobó [Tres inecuaciones difíciles](calculo-i/02/README.md) el 13 de diciembre de 2026. El episodio 02 sirve de referencia para la dirección de voz C con el timbre MA-VOICE-v1.0. El episodio 01 conserva las tomas y el montaje originales.

Para comparar la entonación de nuevas lecturas, escucha las preguntas de las tomas [03a](calculo-i/02/aprobado/tomas/03a.flac) y [12c](calculo-i/02/aprobado/tomas/12c.flac) y la caída final de [11f](calculo-i/02/aprobado/tomas/11f.flac) y [13c](calculo-i/02/aprobado/tomas/13c.flac). La [guía del episodio](calculo-i/02/README.md#pausas-de-repaso) recoge las pausas para pensar y las sugerencias de repaso.

## Reconstruir el primer episodio

[Valor absoluto](calculo-i/01-valor-absoluto/README.md) incluye el guion, el desarrollo, las tomas definitivas, la animación, las marcas de tiempo y los archivos de publicación. Para revisar el material o reconstruirlo se puede prescindir del sintetizador, los modelos y Praat.

Se probó con Python 3.12.16, Manim Community 0.19.2 y Pillow 11.3.0 en Linux. Usa un entorno separado del de las clases de CPM. Se necesitan Cairo, Pango, LaTeX con `standalone`, `amsmath` y `amssymb`, `dvisvgm`, las familias DM Sans, DM Mono y Lora, y FFmpeg con `ffprobe`, FLAC, H.264 y AAC. Comprueba las fuentes instaladas antes de renderizar. Una sustitución tipográfica puede cambiar el tamaño de una fórmula o un rótulo.

Desde la raíz del repositorio, en una terminal con Python 3.12 y `uv` disponible, ejecuta lo siguiente.

```sh
cd audiovisual/ejercicios/calculo-i/01-valor-absoluto
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -r requirements.txt
python -m unittest discover -s pruebas -v
python ../../voz/test_narrar.py
python ../../produccion/restaurar.py
python ../../produccion/renderizar.py --procesos 3
python ../../produccion/montaje.py
python pruebas/verificar_video.py
```

En PowerShell activa el entorno con `.venv\Scripts\Activate.ps1`. Las dos pruebas iniciales usan solo la biblioteca estándar. Si el equipo dispone de poca memoria, omite `--procesos 3` para renderizar una escena a la vez. Cada proceso usa su propia carpeta temporal de TeX.

Los WAV restaurados quedan en `audio/`. Los clips y las marcas locales quedan en `media/`. El MP4, su SHA-256, los tiempos globales y el SRT se generan en `exports/`. Estas tres carpetas son de trabajo. La restauración verifica las tomas existentes y se detiene si se han modificado. Reserva `--reponer` para descartar explícitamente una modificación local.

## Qué se puede cambiar por separado

| Tarea | Pieza que se modifica | Qué revisar después |
| --- | --- | --- |
| Corregir una frase | `guion.json` y el WAV de esa clave | Dicción, duración, cortes de subtítulos y sincronía |
| Probar otro motor | [Importación o síntesis](voz/README.md) | Comparar dos tomas con sus versiones aprobadas antes de producir el lote |
| Dar énfasis a una palabra | [Ajuste expresivo opcional](voz/expresar.py) | Naturalidad de la frase completa y número de muestras |
| Cambiar una fórmula o una pausa | Módulo de la escena o `pausas` en `episodio.json` | Renderizar esa escena, montar y revisar |
| Corregir la notación de los subtítulos | `cortes.txt` | Regenerar el SRT y el montaje si lleva pista interna |
| Cambiar la miniatura o los textos de YouTube | [Publicación](calculo-i/01-valor-absoluto/publicacion/README.md) | Legibilidad, tiempos y créditos |

La interfaz de voz es un WAV PCM mono de 16 bits a 24 kHz por frase. Por ejemplo, la toma `06b` se guarda como `06b.wav` y la escena P06 la inicia con `self.voz("b")`. Manim lee la duración. El montaje coloca la señal en la marca que emite la escena. Se puede cambiar de proveedor sin tocar el código de las animaciones.

Para ensayar una voz futura, sigue la [guía de voz](voz/README.md). Trabaja en una revisión aparte y copia a `audio/` solo las tomas elegidas tras escucharlas. Si cambia la duración o la posición del énfasis, vuelve a generar las escenas afectadas. Por ejemplo, desde el episodio con el resto de clips ya generados se puede ejecutar lo siguiente.

```sh
python ../../produccion/renderizar.py P06
python ../../produccion/montaje.py
python publicacion/capitulos.py exports/Valor-absoluto-dos-metodos.mp4
```

El montaje rechaza tomas con duración distinta de la que figura en las marcas. Comprueba también la sincronía de las palabras con las operaciones en pantalla, incluso cuando la duración total sea la misma. Para recuperar únicamente la frase aprobada usa `python ../../produccion/restaurar.py --reponer 06b` y repite el render de P06 si procede.

## Preparar el ejercicio siguiente

1. Usa una carpeta independiente para cada episodio. La del [episodio 02](calculo-i/02/) ya contiene su ficha de voz. Escribe los enunciados, la solución comprobada, la lectura de referencia y el plan de escenas. La numeración de los ejercicios es independiente de la de las clases.
2. Toma como modelo [episodio.json](calculo-i/01-valor-absoluto/episodio.json). Actualiza serie, número, título, nombre de exportación, perfil de voz y rótulo. Enumera las escenas consecutivamente desde `P01`. Cada entrada lleva módulo, título del capítulo y parte de la explicación. Ajusta las pausas en segundos por clave. La semilla de Python se puede fijar por escena para que Manim ordene de forma estable los términos de una transformación.
3. Redacta `guion.json` con una frase por clave, en orden de locución. Escribe las fórmulas como deben sonar. Prueba primero una frase introductoria y otra con signos matemáticos. Revisa en especial negaciones, signos, fracciones y cuantificadores. Coloca las tomas seleccionadas en `audio/`.
4. Reutiliza la pizarra y los recursos de MA. Crea los módulos matemáticos que necesite el tema. Con `self.en(0.4)` la acción espera hasta el 40 % de la frase actual. Sincroniza cada transformación con la palabra u operación que la explica. Renderiza y revisa por escena.
5. En `cortes.txt` escribe clave, duración de referencia y texto visible. Usa `/` para separar líneas y `@2.00` para abrir otro bloque a los dos segundos de la toma. Revisa cada corte al oído. Al cambiar el guion, el generador informa la nueva huella. Actualiza `guion_subtitulado_sha256` en la ficha después de cotejar el texto y los cortes.
6. Monta el video. Revisa la apertura completa, el inicio de la voz, la legibilidad de cada paso, los extremos de intervalos, los subtítulos y el cierre. Prepara la miniatura, el mapa de capítulos y la descripción con los créditos. Adapta las pruebas a las cifras y los resultados matemáticos del nuevo episodio.
7. Tras la aprobación, conserva las tomas sin pérdida, sus huellas, las marcas locales, los tiempos globales y el SRT de la misma versión. Documenta la revisión y la huella del máster en `QA_FINAL.md`. Conserva el MP4 entregado fuera de Git. No incluyas grabaciones personales, proyectos de REAPER, modelos, cachés ni exportaciones de prueba.

## Identidad audiovisual

La [apertura](produccion/intro24.py) utiliza los módulos comunes de MA y dura siete segundos. El [emblema](recursos/logo-a-cuadrado.png) conserva el dibujo oficial. El [WAV de la cortina](recursos/intro-musica.wav) es la [copia del repositorio de MA](https://github.com/lachenmann/matematica-abierta/blob/5f53205367cfe2fccb9f054c08ac7f26ae168b95/audiovisual/manim/experimentos/MA_VIDEO_EXP003/recursos/intro-musica.wav).

«[Simple Piano Logo](https://freesound.org/people/_MC5_/sounds/524847/)», de \_MC5\_, se utiliza con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). El WAV ya incluye el recorte a siete segundos y el fundido final de 0,65 s. El montaje aplica una ganancia de −18 dB a la cortina y nivela la narración por separado. Conserva los créditos y las adaptaciones en la descripción de cada video.

## Conservar la voz aprobada de un episodio nuevo

Desde la carpeta del episodio, archiva el conjunto revisado de WAV en un directorio nuevo.

```sh
python ../../produccion/archivar_voz.py candidatos/respaldo-01
```

El programa compara las claves con el guion, comprime por frase en FLAC y vuelve a decodificar cada toma para comprobar que todas las muestras se conservan. Rechaza destinos existentes. Una vez cotejado el resultado, incorpora `tomas/` y `tomas.json` del respaldo a la carpeta `aprobado/` del nuevo episodio, junto con `media/marcas/` y `exports/tiempos.json`. Si es una revisión, conserva la versión anterior en Git y revisa las diferencias antes de darla por cerrada.
