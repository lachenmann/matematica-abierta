# AIE-I-4-2 — Auditoría audiovisual final

Fecha: 2026-12-22 · Formato: Lectura animada de demostraciones, v1.0

## Alcance

- Máster: `MA-Lectura-Prop-4.2.mp4` · 6:43 · 1920×1080 · 24 fps · H.264 · AAC estéreo 48 kHz
- SHA-256 del máster: `3e10a05a157ab392448362d55abfb58bd0df55c0561cf968442adb4c130f6c5f`
- SHA-256 de la locución: `23c58b6cc96165b3e6bee4702c2392f0e252d6a59f7b14c132f9c6387d439137`
- Rama: `audiovisual/lectura-animada-prop-4-2`
- Encargo: adaptación exclusivamente visual. Se conservan la locución y las pausas del piloto.

## Hallazgos y correcciones

| Severidad | Tramo | Problema | Corrección |
|---|---|---|---|
| MAJOR | 6:31 | El rótulo de √2 presentaba como hecho la ausencia de una marca en una muestra finita | Ahora pregunta «¿algún racional produce este corte?» |
| MAJOR | 5:37 y 5:51 | Dos marcas de {q ≤ r} aparecían antes de la razón | Aparecen después de «porque…» |
| MAJOR | 0:46 | La definición se superponía con la figura | Recompuesta en cinco líneas |
| MINOR | todas las lecturas | El texto pendiente se podía leer por adelantado | Baja al 15 % de opacidad |
| MINOR | todo | No se distinguían lectura y glosa | Rótulo LECTURA / GLOSA en la cabecera |
| MINOR | todo | Avance duplicado | Se quitan las marcas de la cabecera |
| MINOR | 6:35 | Los subtítulos recortaban los créditos | Duración fijada por el video |
| COSMETIC | todo | Los títulos saltaban de altura | Línea de base común |

## Diferencias entre la locución y el libro

Heredadas del piloto. Corregirlas exige volver a grabar esas frases.

| Tramo | En el libro | En el video |
|---|---|---|
| Definición 4.1, tercera condición | «para cada p∈α existe un r∈α con p<r» | La voz dice «hay siempre otro elemento de alfa mayor que pe». La pantalla conserva el libro |
| Definición 4.1, última frase | Presenta ℝ y los números reales | No se lee ni se muestra |
| Cerrado hacia abajo | Remite a la Proposición 3.9 | La remisión se ve, pero no se oye |
| No tiene máximo | «el conjunto de la parte inferior de la figura» | «el conjunto de los racionales menores o iguales que erre» |
| Contraste | «Es la opción que, como vimos antes de la definición, la tercera condición deja fuera» | Se omite «como vimos antes de la definición» |
| Punto medio | (p+r)/2 | Se oye «pe más erre, partido por dos»; la norma pide «la suma de pe y erre, dividida por dos» |

## Validación

- Voz preservada: sí. Desfase de 0,00 ms en tres puntos (0:27, 3:27 y 6:22), con correlación 0,9999.
- Animaciones fuera de su tiempo: 0 avisos.
- Apertura oficial usada una vez, con la música a −18 dB.
- Inspección visual: 50 fotogramas del máster repartidos por toda la pieza, y hojas de contacto de las seis partes.

## Pendiente de revisión humana

- **Escucha completa.** Quien produjo el video no puede oír. La locución se comprobó con un reconocedor de voz.
- **Subtítulos activados.** En la posición inferior habitual tapan la lista de condiciones (y = −3,5). Van desactivados por defecto.
- **Reproducción completa en tiempo real**, para juzgar el ritmo.

## Cierre

BLOCKER abiertos: 0 · MAJOR abiertos: 0 · Pendientes: las tres revisiones humanas. No se declara `PRODUCTION_READY` hasta completarlas.
