# Registro de videos

Cada video del canal tiene aquí una carpeta con sus metadatos, y su ficha en PDF queda en la página del curso. El MP4 y los audios no se guardan en el repositorio.

## Qué se guarda de cada video

| Archivo | Contenido | ¿Obligatorio? |
|---|---|---|
| `video.json` | Título, enlace, fecha, duración, listas, etiquetas, ficha y declaraciones de YouTube | Sí |
| `descripcion.txt` | La descripción tal como está en YouTube, con los capítulos | Sí |
| `subtitulos.srt` | Los subtítulos subidos | En los videos nuevos |
| `miniatura.png` o `miniatura.jpg` | La miniatura publicada | En los videos nuevos |
| `comentario-fijado.txt` | El comentario fijado | Si lo hay |
| `ficha.tex` | La fuente de la ficha en PDF. Se compila con XeLaTeX y necesita las familias Lora, DM Sans y DM Mono en una carpeta `fuentes/` | En los videos nuevos con ficha |

La ficha en PDF va en `cursos/<curso>/fichas/` y se enlaza desde la sección «Fichas de ejercicios» del curso. Todo video de ejercicios lleva ficha. La primera página reúne los enunciados y deja espacio para trabajar; las soluciones empiezan en la segunda.

El guion, las escenas y los tiempos de producción no van aquí: tienen su propia carpeta dentro de `audiovisual/`.

## Cierre de los videos de divulgación

**Los créditos y las atribuciones van exclusivamente en la descripción de YouTube.** Conservar allí los autores, las fuentes, los enlaces de licencia y las adaptaciones que corresponda indicar. El episodio termina con la última intervención y la firma de MA. Se excluyen las diapositivas de créditos y los capítulos de créditos.

Antes de subir el video, reproducir el cierre con subtítulos y comprobar que la última frase se oye entera. Revisar el último fotograma, el índice del máster y los capítulos de la descripción.

## Procedimiento para cada video nuevo

La ficha se publica antes que el video. Así la descripción sale con un enlace que ya funciona.

1. **Preparar.** En divulgación, aplicar al guion el [criterio sobre las palabras y su historia](../divulgacion/README.md) y planificar el [trazado progresivo de todas las fórmulas con Manim](../divulgacion/formulas-en-manim.md). Antes de publicar, revisar el montaje con la locución definitiva y comprobar tanto el [tratamiento de las palabras](../divulgacion/README.md#revisión-antes-de-publicar) como la [sincronización de las fórmulas](../divulgacion/formulas-en-manim.md#revisión-antes-de-publicar). Terminar el video, los subtítulos, la miniatura, la ficha y los textos. La descripción sigue el orden ficha, pregunta inicial, resumen, capítulos, recursos y créditos.
2. **Registrar.** Crear `videos/<curso>-<tipo>-<número>-<tema>/` con `"estado": "preparado"` y con `youtube`, `url` y `publicado` en `null`. Copiar el PDF a la carpeta de fichas y añadir su tarjeta en la página del curso.
3. **Comprobar.** Ejecutar `python3 audiovisual/publicaciones/comprobar.py --indice`, que revisa los datos y actualiza el índice.
4. **Publicar la ficha.** Abrir una PR. Alevi decide cuándo fusionarla. Después, abrir el PDF en matematicaabierta.cl.
5. **Subir el video.** Alevi elige los archivos en su computador. Se completan título, descripción, miniatura, lista, etiquetas, idioma y subtítulos. El video queda privado hasta que Alevi confirme la visibilidad.
6. **Declarar.** Responder las preguntas de YouTube sobre promoción de pago, público infantil y uso de IA. En las animaciones de Matemática Abierta el uso de IA se marca «No». Hay que revisarlo si el video imita la voz de una persona real, muestra escenas realistas generadas o tiene como foco música hecha con IA.
7. **Fijar el comentario**, si lo hay, con el video ya público.
8. **Cerrar el registro.** Cambiar el estado a `publicado`, anotar enlace, fecha y declaraciones, y repetir la comprobación. Si algo cambia después en YouTube, se cambia también aquí.

## Índice

<!-- indice:inicio -->
| Publicado | Video | Duración | Ficha | Subtítulos |
|---|---|---|---|---|
| 2026-12-26 | [¿Qué dice realmente Jámblico sobre Hipaso?](videos/divulgacion-hipaso/video.json) | 28:48 | — | propios |
| 2026-12-25 | [Supremo e ínfimo – Cálculo I · Ejercicios resueltos 06](videos/calculo-i-ejercicios-06-supremo-e-infimo/video.json) | 5:53 | [PDF](../../cursos/calculo-i/fichas/supremo-e-infimo.pdf) | propios |
| 2026-12-19 | [Desigualdad de Bernoulli – Demostración y 4 ejercicios resueltos](videos/calculo-i-desigualdad-de-bernoulli/video.json) | 7:17 | [PDF](../../cursos/calculo-i/fichas/bernoulli.pdf) | propios |
| 2026-12-19 | [Desigualdad triangular: demostración y ejercicios – Cálculo I](videos/calculo-i-desigualdad-triangular/video.json) | 7:44 | [PDF](../../cursos/calculo-i/fichas/desigualdad-triangular.pdf) | propios |
| 2026-12-19 | [Desigualdad de Cauchy–Schwarz: tres demostraciones – Cálculo I](videos/calculo-i-cauchy-schwarz-tres-demostraciones/video.json) | 7:16 | [PDF](../../cursos/calculo-i/fichas/cauchy-schwarz.pdf) | propios |
| 2026-12-19 | [Desigualdad de Cauchy–Schwarz – Cálculo I · Ejercicios resueltos 05](videos/calculo-i-ejercicios-05-cauchy-schwarz/video.json) | 10:51 | [PDF](../../cursos/calculo-i/fichas/cauchy-schwarz.pdf) | automáticos |
| 2026-12-19 | [Desigualdad de las medias aritmética y geométrica – Cálculo I · Ejercicios resueltos 04](videos/calculo-i-ejercicios-04-medias/video.json) | 14:44 | [PDF](../../cursos/calculo-i/fichas/mamg.pdf) | automáticos |
| 2026-12-14 | [Inecuaciones con un parámetro real – Cálculo I · Ejercicios resueltos 03](videos/calculo-i-ejercicios-03-parametro/video.json) | 10:05 | [PDF](../../cursos/calculo-i/fichas/parametro.pdf) | propios |
| 2026-12-13 | [Inecuaciones con valor absoluto y radicales – Cálculo I · Ejercicios resueltos 02](videos/calculo-i-ejercicios-02-inecuaciones/video.json) | 11:10 | [PDF](../../cursos/calculo-i/fichas/inecuaciones.pdf) | automáticos |
| 2026-12-13 | [Valor absoluto y distancia en la recta real – Cálculo I · Ejercicios resueltos 01](videos/calculo-i-ejercicios-01-valor-absoluto/video.json) | 9:57 | [PDF](../../cursos/calculo-i/fichas/valor-absoluto.pdf) | propios |
| 2026-10-05 | [Cálculo para matemáticos #2 — Teoremas derivados de los axiomas de cuerpo](videos/calculo-i-clase-02-teoremas-de-cuerpo/video.json) | 34:31 | — | automáticos |
| 2026-10-03 | [Cálculo para matemáticos #1 — Los axiomas de cuerpo](videos/calculo-i-clase-01-axiomas-de-cuerpo/video.json) | 13:41 | — | automáticos |
<!-- indice:fin -->

Los datos de los diez primeros videos se leyeron de sus páginas públicas de YouTube el 25 de diciembre de 2026. De ellos no se registraron la miniatura, los subtítulos, el comentario fijado ni las declaraciones.
