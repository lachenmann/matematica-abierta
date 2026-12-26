# Hipaso · Puesta en escena y ampliación filológica

[escenas.py](escenas.py) reúne las rutinas de dibujo de `esbozo/src/movie.py` y `esbozo/src/film.py` y las dos secuencias de `ampliacion/serie/cine.py`. Se conservaron las funciones de cámara, composición, rótulos, dibujo vectorial y transiciones. Se sustituyeron las rutas de trabajo y la carga dinámica por un único módulo con selección por fotograma final.

## Qué se ve y por qué

| Bloque | Decisión aplicada al episodio |
| --- | --- |
| 01a | El rótulo «La leyenda» acompaña la navegación y la caída. Tras la espuma queda el mar vacío. La cabecera y el título separan el relato inicial de la pregunta por el testimonio. |
| 01b, 01c y 02 | El regreso del mar al dibujo del cuadrado prepara el paso de la historia contada a la lectura de Jámblico. |
| 03 | La sombra recorre el patio. Sobre esa escena se abren dos momentos para leer el griego y relacionarlo con las palabras actuales. |
| A · § 72 | Aparecen la referencia, ἐσωτερικοί, *esōterikoí* y «Los de dentro». En una segunda aparición se lee «esotérico». |
| B · §§ 81–82 y 88 | Se enfrentan ἀκουσματικοί y μαθηματικοί. Se despliegan ἀκούσματα y μάθημα. Tras «Lo que se aprende» aparece «matemática». El cuadrado, el lado y la diagonal llevan a «¿Podrían demostrarlo?». |
| 06, 07 y 12 | El recorrido entre manuscritos, el mar, el patio y la escena del aprendizaje articula la comparación de testimonios y el regreso a la pregunta inicial. |

Las láminas elegidas para esta edición conservan la paleta de «La tablilla del umbral» con rostros apenas esbozados. El movimiento se concentra en la cámara, la luz, las aves y los reflejos. En los planos base, `scene` usa la máscara irregular de `wetfront` en transiciones de al menos 0,80 s. A y B utilizan fundidos breves y una veladura oscura bajo el griego.

## Cómo leer el montaje

[plan.json](plan.json) conserva las marcas originales a 24 fps. Los intervalos comienzan en cero, incluyen el inicio y excluyen el fin. Cada `origen` señala el primer fotograma del bloque en el máster base. Los `tramos` proceden de los cortes efectivamente utilizados en la revisión de las acuarelas. Los tiempos de `secciones` están en segundos y sirven para calcular el reloj del dibujo.

| Secuencia | Tramo de la base | Tramo en la versión ampliada | Cambio neto |
| --- | --- | --- | --- |
| A | [5730, 5925) | [5730, 6796) | +871 fotogramas |
| B | Inserción en 8028 | [8899, 10408) | +1509 fotogramas |

La base tenía 37 035 fotogramas y la edición ampliada tiene 39 415. El módulo permite consultar 23 tramos que suman 11 542 fotogramas. Los huecos corresponden a imagen ya montada por otras vías. Al solicitar un fotograma fuera de estos tramos, el programa lo indica. El bloque 05 se conserva con las fuentes del poliedro.

## Revisión local

El entorno usado para revisar las funciones fue Python 3.12 con Cairo, pycairo 1.29.2, NumPy 2.5.5, opencv-python-headless 5.1.0.95 y qrcode 8.3.1. La tipografía depende de Lora, Inter y Noto Serif con soporte para griego politónico. La sustitución de fuentes puede afectar el ancho de los rótulos.

Desde este directorio, la primera orden permite revisar los tiempos sin imágenes. Las demás requieren las láminas originales correspondientes y escriben archivos nuevos.

```bash
python -B escenas.py --mapa
python -B escenas.py --fotograma 260 --salida plano-inicial.png
python -B escenas.py --fotograma 6025 --salida esoterikoi.png
python -B escenas.py --fotograma 9139 --salida grupos.png
python -B escenas.py --fotograma 10134 --salida diagonal.png
```

[recursos.tsv](recursos.tsv) identifica por nombre, SHA-256 y dimensiones los 32 recursos referenciados por el programa base y los 11 de la ampliación. Las carpetas locales por defecto son `cel/` e `insertos/`, junto al módulo. Se pueden elegir carpetas externas mediante `--cel` y `--insertos`. Los PNG, los facsímiles, las fuentes tipográficas y los vídeos quedan fuera del respaldo. Las huellas sirven para identificar los archivos si se recuperan.

- En la última revisión de retratos, las parejas superior e inferior de las hojas c, l, t y p fueron respectivamente `nav3/patio1`, `cotejo/pregunta`, `relato0/relato3` y `aprende1/aprende2`. Se recortaron con ancho original menos 6, alto de media hoja menos 7, margen izquierdo de 3 y superior de 4 por mitad. Se escalaron a 2104 × 1184 con Lanczos.
- En cada hoja de la ampliación, los paneles 0 a 3 siguen el orden de lectura de una cuadrícula de dos por dos. Cada panel mide 824 × 464 antes de escalar a 2024 × 1140 con Lanczos. El recorte empieza en `x = 6 + 836 × columna` e `y = 3 + 471 × fila`, desde cero.
- Los fondos `5730.png`, `5925.png` y `8028.png` se extrajeron del máster previo a la ampliación en el tiempo correspondiente al número de fotograma dividido por 24. Permiten entrar y salir de los insertos sin saltos de encuadre.

Se compararon 84 fotogramas antes de la compresión con las funciones de producción. Coincidieron los píxeles del inicio, centro y último fotograma de cada tramo y de 15 puntos interiores adicionales en A y B. La prueba cubre la composición visual con los recursos originales disponibles en el taller.
