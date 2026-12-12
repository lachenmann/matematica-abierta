# MA — Compilación incremental v2

12 de diciembre de 2026 · Quarto 1.10.18

## Qué se vuelve a compilar

El plan se calcula sobre todos los cambios desde la última base publicada y
verificada. Si solo cambiaron el planificador, sus dos pruebas o este protocolo,
se reutiliza la web. En ese caso se ejecutan por separado los pasos de
`pre-render` que preparan las descargas y figuras en el directorio de fuentes.
Esos archivos quedan fuera de la caché del sitio y los controles también los
verifican. Una instrucción de preparación desconocida devuelve el control a
Quarto mediante una compilación limpia.

- Una corrección de texto o fórmulas actualiza la página, los consumidores de
  fragmentos y los listados dinámicos. Las páginas con `listing: false` quedan
  fuera del conjunto de listados.
- Una página pública nueva con título en Markdown o Quarto puede incorporarse
  junto con sus enlaces locales, tarjetas de portada e imágenes nuevas. Se
  comprueba que la salida HTML sea nueva y que aparezca en búsqueda y sitemap.
  El índice editorial manual debe incluirse entre los cambios de la fuente.
- Un enlace directo nuevo en `website.navbar.left` con `href` y `text` actualiza
  la portada y su destino. Quarto genera el elemento. Al quitarlo debe quedar
  el menú anterior exacto. En cada HTML con menú compatible se inserta el
  elemento ajustando la ruta relativa y se verifica el resultado. Se conservan
  el enlace activo y todos los bytes ajenos a la inserción. No se edita el
  contenido del paquete offline.
- Por ejemplo, el alta de un catálogo con una entrada, enlace en el menú,
  tarjeta en Inicio y tarjeta en Explorar requiere cuatro páginas. Una nueva
  ficha con su enlace en el índice del catálogo requiere dos.

Se reconstruye el sitio si hay eliminaciones, colisiones de rutas, cambios
globales de diseño, reorganización de menús, cambios de barras laterales,
perfiles desconocidos en las altas, código ejecutable o dependencias no
previstas. También si la base es inválida o hay más de 30 páginas que
renderizar. Las páginas que solo reciben el nuevo enlace no cuentan para
ese límite.

## Base publicada

`Quarto Publish` recupera un cache de `_site`, `.quarto` y `.ma-build/base.json`.
El manifiesto registra commit fuente, versión, política offline y SHA-256 de
todos los archivos del sitio y del estado de Quarto. Antes de reutilizarlo se
verifican identidad, ascendencia e integridad. Un cache ausente, expirado o
corrupto es una optimización perdida; nunca bloquea un render completo.

El diff se calcula desde el commit de la base hasta HEAD. Incluye todos los
commits acumulados aunque haya ejecuciones canceladas. La base siguiente solo
se guarda después de que el paso de publicación en gh-pages termine con éxito.
Los PR leen bases publicadas, pero no guardan bases para producción.

Se conserva el formato de la base verificada de la versión 1.
GitHub puede eliminar caches por inactividad o espacio; el siguiente build
completo vuelve a crearlos. No hay credenciales ni fuentes privadas en el cache.

## Verificación y retorno automático

Quarto 1.10.18 puede leer en distinto orden los archivos de componentes de
`bslib` en dos máquinas. Los nombres de las hojas de Bootstrap dependen del
contenido. Si aparece otra hoja clara u oscura, se cotejan las reglas completas
de los componentes, incluidas las consultas de medios, y las variables exportadas.
El resto del CSS debe coincidir byte por byte. Si solo varía el orden de esos
elementos, las páginas nuevas conservan las URL y los bytes de la versión
publicada. Así se preserva el orden original de la cascada. Una regla distinta,
un cambio en los estilos propios o una referencia ambigua exigen reconstrucción.

Antes de propagar el menú se exige el inventario anterior más los HTML e
imágenes previstos. Se compara el SHA-256 de cada imagen añadida con su fuente.
Solo pueden cambiar los HTML seleccionados, búsqueda, sitemap y catálogo de la
app. Se comprueban los registros de búsqueda ajenos al cambio y la conservación
de las URL anteriores del sitemap.
Se comprueban las salidas requeridas y la estructura de los índices. Una pérdida
de archivos, modificación inesperada o error de render descarta únicamente
`_site` y `.quarto` y reconstruye todo desde las fuentes. Si esa reconstrucción
falla, no se publica ni se guarda la base.

El catálogo se genera siempre. El paquete offline piloto MA-BOK-0005 se verifica
por hashes y tamaños y se reutiliza si sus capítulos no cambiaron. Se regenera
en una compilación completa, si se añade o modifica un capítulo del paquete o
si falta o está corrupto. Los controles existentes de catálogo y manifiestos
permanecen en Quarto Check. Se eliminó el doble render del paquete del PR.

## Operación

No cambia la orden habitual: actualizar las fuentes, abrir PR, superar QA y
fusionar a main. `Quarto Check` y `Quarto Publish` eligen automáticamente el modo.

Para forzar un render completo, ejecutar Quarto Publish mediante
`workflow_dispatch` con `full_render: true`. Revertir este cambio en Git restaura
el workflow anterior; el cache no es necesario para recuperar el sitio.

Cada ejecución registra modo, motivo, base, páginas, tratamiento offline y
tiempo en el resumen del job y en `.ma-build/report.json`, conservado como
artefacto durante 14 días. `.ma-build` no forma parte de la web.

## Evidencia y alcance

Prueba inicial: PR #260, run 37411220527. Corrección temporal en licencia.qmd:
3,60 s incremental frente a 439,40 s completo. Las 559 salidas fueron idénticas
por SHA-256; la búsqueda mantuvo 3282 registros. No se publicó esa corrección.

`tests/test_smart_render.py` controla selección, dependencias, diferencias
acumuladas, integridad y fallbacks. `tests/smart_render_integration.py` usa Quarto
real con un checkout nuevo y estado transferido por archivo, dos commits,
fragmentos compartidos, comparación exacta y retirada de una página eliminada.
La prueba también compara una sección nueva con menú y una segunda alta
consecutiva contra compilaciones limpias independientes. Se comparan todos
los registros de los índices sin exigir un orden concreto de serialización.

Para reproducir las pruebas desde la raíz del repositorio se ejecutan

```sh
python3 -m unittest discover -s tests -p 'test_smart_render.py'
python3 tests/smart_render_integration.py
```

El ahorro de render no equivale al tiempo de despliegue: checkout, instalación,
recuperación/verificación de la base, QA visual específico y publicación siguen
teniendo coste. Los workflows visuales especializados conservan sus puertas.
