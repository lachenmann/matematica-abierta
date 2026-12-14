# Cálculo I · Ejercicios resueltos · Episodio 02

**Tres inecuaciones difíciles.** La apertura pregunta si $x=-2$ es solución de las dos inecuaciones que se muestran, de una sola o de ninguna. Cada una se considera en su propio dominio. El primer ejercicio recupera una restricción que deja de verse al simplificar. El segundo permite resolver la inecuación en media recta. El tercero muestra dónde se introduce una solución falsa si se olvida comprobar el signo.

**Versión aprobada por el autor el 13 de diciembre de 2026.** El video dura 11 min 10 s y emplea la [dirección de voz C](voz.json) con las inflexiones de interrogación y de cierre de la [edición aprobada](QA_FINAL.md). El episodio 01, *Valor absoluto*, conserva su montaje. Las clases siguen con la voz grabada del autor.

[Materiales de publicación](publicacion/README.md) · [Miniatura](publicacion/MA-Inecuaciones-Ejercicios-02.png) · [Textos de YouTube](publicacion/MA-YouTube-Inecuaciones.txt) · [Ficha en PDF](ficha/MA-Calculo-I-02-Inecuaciones.pdf)

| Inicio | Contenido | Escenas y código |
| --- | --- | --- |
| 00:00 | Apertura y enunciados | [P01](balance.py) tras la [apertura de MA](../../produccion/intro24.py) |
| 00:39 | La fracción y su dominio | [P02–P05](fraccion.py) |
| 03:50 | Los cocientes recíprocos y la simetría | [P06–P09](reciprocos.py) |
| 07:06 | Dos radicales y una condición de signo | [P10–P13](radicales.py) |
| 10:34 | ¿Podemos recorrer el camino de vuelta? | [P14](balance.py) |

## Pausas de repaso

Cada repaso conserva a la vista la expresión del ejercicio. La pregunta da tiempo para intentar el paso y el ejemplo muestra cómo retomarlo.

| Inicio | Tema | Qué intentar antes de seguir |
| --- | --- | --- |
| 01:04 | Factorización de trinomios | Multiplicar $(x+m)(x+n)$ y buscar dos números cuyo producto sea $-6$ y cuya suma sea $-1$. |
| 05:56 | Valor absoluto y distancia | Dibujar los puntos que distan al menos tres unidades del cero. Usar las mismas dos semirrectas como modelo para separar los casos del ejercicio. |
| 08:39 | El orden al elevar al cuadrado | Comparar los cuadrados de $-3$ y $2$, y volver a la condición $u^2-6\ge 0$. |

En [episodio.json](episodio.json), `pausas` mide la espera antes de cada frase y `lectura_final` el tiempo de lectura antes del fundido. El multiplicador `duracion_animaciones` afecta a los movimientos y trazos, con las esperas medidas aparte. El registro `silencios_internos` indica la posición en segundos y la duración de los silencios que ya contienen las tomas FLAC. La pizarra lo consulta para retrasar la revelación de cada paso sin duplicar esos silencios.

## Material de estudio

La [ficha imprimible](ficha/MA-Calculo-I-02-Inecuaciones.tex) se compila con XeLaTeX. La primera página contiene los tres enunciados. Las siguientes desarrollan una solución por página, con sus comprobaciones y la representación en la recta real. Las [notas](NOTAS.md) incluyen una segunda manera de resolver el problema de los recíprocos. La lectura del libro es el [§ 1.2, «Valor absoluto, distancia y desigualdades»](https://matematicaabierta.cl/libros/capitulos/cpm-c01-02.html).

## Reconstruir el episodio

Desde este directorio, con Python 3.12 y las [dependencias de la serie](../../README.md) instaladas, ejecuta las siguientes órdenes en un entorno virtual.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s pruebas -v
python ../../produccion/restaurar.py
python ../../produccion/renderizar.py --procesos 2
python ../../produccion/montaje.py
python pruebas/verificar_video.py
```

El restaurador lee las [75 tomas FLAC aprobadas](aprobado/tomas.json) y comprueba la señal de cada una. Se puede reconstruir el montaje sin el sintetizador.

La [pizarra](pizarra.py) coordina la animación con el [guion](guion.json), las [pausas](episodio.json) y los WAV. Las [marcas locales](aprobado/marcas) y los [tiempos globales](aprobado/tiempos.json) permiten cotejar el render con esta edición. Si cambia una frase, revisa sus [subtítulos](cortes.txt) y vuelve a renderizar las escenas afectadas.

La [descripción](publicacion/Descripcion-YouTube-Inecuaciones.txt) incluye los capítulos, la lectura y el crédito musical. El [SRT](publicacion/MA-Calculo-I-02-Tres-inecuaciones.srt) corresponde al video con apertura. El [informe de control](QA_FINAL.md) contiene la huella del MP4 de referencia.

## Criterio de lectura

Las [marcas de voz](acentos.json) se midieron en las tomas base antes de añadir los silencios internos y solo son válidas para las huellas registradas. Si reemplazas una frase, vuelve a medir las pausas correspondientes y revisa sus cortes de subtítulos.


Antes de editar, identifica qué palabra cambia el razonamiento. En «el cociente vale uno, pero debe ser menor que uno», la segunda aparición de «uno» recoge un dato conocido. El acento principal recae sobre la **o** de «menor». En «negativo» y «positivo», el contraste se articula sobre la **i** de «ti» en ambas palabras.

- **Principal** marca la condición decisiva o el resultado.
- **Contraste** distingue dos casos. Reserva el acento más intenso para el término que resuelve la cuestión.
- **Apoyo** hace audible un dato intermedio.
- **Enlace** atenúa una sílaba vecina cuando compite con la palabra principal.

Escucha primero cada toma en su contexto. Conserva las preguntas que ya tengan una inflexión natural. En la versión C se sostiene la vocal tónica y se compensa ese tiempo en una pausa o un tramo menos relevante de la misma frase. El guion y las marcas de la animación determinan cuánto puede durar la pausa. Evita prolongar las eses finales.

## Preparar las tomas

Desde `audiovisual/ejercicios`, con el [entorno de voz](../../voz/README.md), instala NumPy, SoundFile y praat-parselmouth 0.4.7. FFmpeg debe estar disponible en el sistema. El sintetizador y la dirección de voz se ejecutan por separado. Para la síntesis con Qwen instala el proveedor descrito en esa guía. Sustituye las dos rutas de ejemplo por la carpeta con `perfil.json` y `voice_clone_prompt.safetensors` del [perfil aprobado](https://github.com/lachenmann/matematica-abierta/tree/5f53205367cfe2fccb9f054c08ac7f26ae168b95/audiovisual/voz/perfiles/MA-VOICE-v1.0) y la carpeta con los pesos del motor. Para una lectura nueva, parte de una copia del guion y deja los ensayos fuera de la carpeta del episodio. Conserva las marcas de la versión de referencia.

```sh
python voz/narrar.py --guion calculo-i/02/guion.json --destino candidatos/base-02 --qwen --perfil ruta/a/MA-VOICE-v1.0 --modelos ruta/a/modelos
python voz/prosodia_c.py --episodio calculo-i/02 --base candidatos/base-02 --plantilla candidatos/acentos-02.json
```

Mide en el WAV base el centro de la vocal de cada palabra elegida. Cada entrada de `acentos` recoge la palabra, el centro en segundos y la función. Cada entrada de `ritmo` recoge el inicio y el fin en segundos y el ajuste en milisegundos. Los tramos se ordenan sin solaparse y los ajustes deben sumar cero.

Este ejemplo corresponde a la prueba «Pero ¿cómo sabemos que es la única?». En la toma del episodio hay que volver a medir los tiempos. Conserva en la plantilla la huella `sha256_base` de cada WAV.

```json
{
  "acentos": [["la", 1.227, "enlace"], ["única", 1.359, "principal"]],
  "ritmo": [[0.480, 0.822, -22], [0.957, 1.112, -16], [1.275, 1.441, 38]]
}
```

El campo opcional `inflexiones` recoge las preguntas y los cierres que necesitan una dirección de frase. Cada tramo indica su `funcion` (`pregunta` o `cierre`), el `texto` y sus `puntos`. Cada punto contiene el tiempo en segundos de la lectura base, la variación de altura en semitonos y la de intensidad en decibelios. Ambas variaciones se suman a los acentos y vuelven a cero en los extremos. Los tramos se ordenan sin superponerlos. Véanse la pregunta de [03a y el cierre de 11f](acentos.json).

Si la lectura ya es satisfactoria, deja vacías las listas de acentos y ritmo y omite `inflexiones`. La toma se copiará sin alteración. El programa verifica el texto y la huella antes de aplicar las marcas.

```sh
python voz/prosodia_c.py --episodio calculo-i/02 --base candidatos/base-02 --marcas candidatos/acentos-02.json --destino candidatos/voz-c-02
python voz/narrar.py --guion calculo-i/02/guion.json --destino candidatos/voz-c-02 --revisar
python voz/test_prosodia_c.py
```

Se genera un lote nuevo con sus marcas, huellas y medidas. Cada toma editada conserva el número de muestras, con una tolerancia de 0,2 LU en sonoridad integrada y un pico real máximo de −1 dBTP. El audio queda en WAV mono de 16 bits a 24 kHz. Revisa las palabras junto a la animación antes de seleccionar las tomas definitivas. Para una segunda edición, parte siempre de las lecturas base.
