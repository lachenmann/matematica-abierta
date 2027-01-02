# Registro de videos

Cada video del canal tiene aquí una carpeta con sus metadatos, y su ficha en PDF queda en la página del curso. El MP4 y los audios no se guardan en el repositorio.

## Qué se guarda de cada video

| Archivo | Contenido | ¿Obligatorio? |
|---|---|---|
| `video.json` | Título, enlace, fecha, duración, listas, etiquetas, ficha y declaraciones de YouTube | Sí |
| `descripcion.txt` | La descripción tal como está en YouTube, con los capítulos | Sí |
| `subtitulos.srt` | Los subtítulos subidos | En los videos nuevos |
| `miniatura.png` | La miniatura publicada | En los videos nuevos |
| `comentario-fijado.txt` | El comentario fijado | Si lo hay |
| `ficha.tex` | La fuente de la ficha en PDF. Se compila con XeLaTeX y necesita las familias Lora, DM Sans y DM Mono en una carpeta `fuentes/` | En los videos nuevos con ficha |

La ficha en PDF va en `cursos/<curso>/fichas/` y se enlaza desde la sección «Fichas de ejercicios» del curso. Todo video de ejercicios lleva ficha. La primera página reúne los enunciados y deja espacio para trabajar; las soluciones empiezan en la segunda.

El guion, las escenas y los tiempos de producción no van aquí: tienen su propia carpeta dentro de `audiovisual/`.

## Procedimiento para cada video nuevo

La ficha se publica antes que el video. Así la descripción sale con un enlace que ya funciona.

1. **Preparar.** Terminar el video, los subtítulos, la miniatura, la ficha y los textos. La descripción sigue el orden ficha, pregunta inicial, resumen, capítulos, recursos y créditos.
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
| Preparado | [El límite de una sucesión – Cálculo I · Ejercicios resueltos 10](videos/calculo-i-ejercicios-10-limite-de-una-sucesion/video.json) | 7:32 | [PDF](../../cursos/calculo-i/fichas/limite-de-una-sucesion.pdf) | propios |
| Preparado | [Sucesiones por recurrencia – Cálculo I · Ejercicios resueltos 11](videos/calculo-i-ejercicios-11-sucesiones-por-recurrencia/video.json) | 8:41 | [PDF](../../cursos/calculo-i/fichas/sucesiones-por-recurrencia.pdf) | propios |
| 2027-01-01 | [La aritmética del plano complejo – Leyendo a Tristan Needham · 01](videos/leyendo-a-tristan-needham-01-aritmetica-en-el-plano-complejo/video.json) | 9:05 | — | propios |
| 2026-12-30 | [Maratón de inecuaciones y desigualdades: 28 ejercicios resueltos – Cálculo I](videos/calculo-i-maraton-01-inecuaciones-y-desigualdades/video.json) | 47:00 | [PDF](../../cursos/calculo-i/fichas/maraton-inecuaciones-y-desigualdades.pdf) | propios |
| 2026-12-28 | [Interior, frontera y puntos de acumulación – Cálculo I · Ejercicios resueltos 09](videos/calculo-i-ejercicios-09-interior-frontera-acumulacion/video.json) | 9:08 | [PDF](../../cursos/calculo-i/fichas/interior-frontera-acumulacion.pdf) | propios |
| 2026-12-28 | [Tres desigualdades con una sola idea – Cálculo I · Ejercicios resueltos 08](videos/calculo-i-ejercicios-08-tres-desigualdades/video.json) | 8:49 | [PDF](../../cursos/calculo-i/fichas/tres-desigualdades.pdf) | propios |
| 2026-12-27 | [Prueba de números reales resuelta: 3 preguntas, 60 puntos – Cálculo I · Prueba 01](videos/calculo-i-prueba-01-numeros-reales/video.json) | 5:29 | [PDF](../../cursos/calculo-i/fichas/prueba-numeros-reales.pdf) | propios |
| 2026-12-27 | [Propiedad arquimediana y densidad – Cálculo I · Ejercicios resueltos 07](videos/calculo-i-ejercicios-07-arquimedes-y-densidad/video.json) | 4:41 | [PDF](../../cursos/calculo-i/fichas/arquimedes-y-densidad.pdf) | propios |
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
