# Audiovisual de Matemática Abierta

Este directorio contiene la capa audiovisual canónica de Matemática Abierta.

## Tres niveles

- **MA-VIZ**: visualización breve de una relación matemática concreta.
- **MA-EXP**: explicación de un concepto o argumento, compuesta por una o varias MA-VIZ.
- **MA-CLS**: clase completa asociada a una unidad del tratado.

El vídeo no sustituye al texto canónico. Cada pieza audiovisual declara de qué capítulo, sección, definición, proposición, teorema o ejercicio depende.

## Formatos audiovisuales

**[Lectura animada de demostraciones](lectura-animada-de-demostraciones/README.md)** · Formato canónico de Matemática Abierta. La lectura íntegra del enunciado y de la demostración alterna con pausas en las que una animación hace visible la inferencia que acaba de leerse. El lector puede seguir el vídeo con el libro abierto.

El formato describe cómo se presenta el argumento. Los tres niveles anteriores indican el alcance de la pieza. Una lectura puede constituir una explicación autónoma o formar parte de una clase.

El caso de referencia es la proposición 4.2 de *Análisis in extenso*, volumen I, «Cortaduras racionales». Para preparar otra lectura, usa la [plantilla de guion y revisión](lectura-animada-de-demostraciones/PLANTILLA.md).

## Divulgación

**[Las palabras y su historia](divulgacion/README.md)** · Criterio editorial canónico para todos los videos de divulgación de MA. Al abreviar el guion, conserva los términos de valor cultural. Pronúncialos, muestra su escritura original y explica qué aportan al relato y qué relación guardan con el vocabulario actual.

**[Fórmulas en Manim](divulgacion/formulas-en-manim.md)** · En todos los videos de divulgación, cada fórmula se dibuja progresivamente con Manim al ritmo de la locución, también cuando aparece en medio de una historia.

**[Papel y sombra · Cinemáticas de divulgación](cinematicas-de-divulgacion/README.md)** · Dirección visual de las escenas narrativas en acuarela. *La tablilla del umbral* fija la luz y la paleta. El montaje final de *Hipaso* fija la pincelada y el grado de detalle de los rostros.

**[Hipaso · Decisiones y fuentes de producción](divulgacion/hipaso/README.md)** · Guion de la edición definitiva, muestras de acuarela, locución, demostraciones en Manim, montaje y comprobación de los archivos publicados. El registro distingue las decisiones del piloto de los criterios para la serie.

## Dónde guardar el desarrollo de vídeo

Documenta el desarrollo audiovisual en este directorio del repositorio. Si un material no corresponde al repositorio, guárdalo en la carpeta **Taller**, fuera de la bóveda. La bóveda de Obsidian se reserva exclusivamente para los manuscritos de lectura humana. Mantén fuera de ella las guías de producción, las plantillas, el código, las pruebas, los recursos y los archivos de montaje.

## Publicación

El [registro de videos](publicaciones/README.md) guarda los metadatos de cada video publicado y describe el procedimiento, desde la ficha en PDF hasta el comentario fijado. Los MP4 no se guardan en el repositorio.

## Principio MA-M01

**No animar información: animar relaciones.**

El movimiento debe corresponder a una transformación matemática: refinamiento, aproximación, cambio de base, proyección, deformación, paso al límite, dependencia paramétrica o construcción de una demostración.

## Fuente y derivados

La fuente Manim es canónica para la animación. De ella se prevén derivados MP4/WebM y fotogramas estáticos reutilizables en la web y en los libros.

El primer prototipo es MA-CLS-C13-P01, para el capítulo visible 13 de Cálculo para matemáticos. Su fuente interna es T1-C14.md — Del área y las sumas a la integral.
