# Cálculo I · Ejercicios resueltos · Episodio 02

La **dirección de voz C** quedó aprobada el 13 de diciembre de 2026 para este episodio. Se conserva el timbre sintético MA-VOICE-v1.0. El primer video, *Valor absoluto*, está cerrado y conserva su montaje original. Las clases siguen con la voz grabada del autor.

La [ficha de voz](voz.json) deja preparada la locución. El tema, los enunciados y el guion del episodio 02 quedan pendientes. Las frases de prueba sirven únicamente para calibrar la voz.

## Criterio de lectura

Antes de editar, identifica qué palabra cambia el razonamiento. En «el cociente vale uno, pero debe ser menor que uno», la segunda aparición de «uno» recoge un dato conocido. El acento principal recae sobre la **o** de «menor». En «negativo» y «positivo», el contraste se articula sobre la **i** de «ti» en ambas palabras.

- **Principal** marca la condición decisiva o el resultado.
- **Contraste** distingue dos casos. Reserva el acento más intenso para el término que resuelve la cuestión.
- **Apoyo** hace audible un dato intermedio.
- **Enlace** atenúa una sílaba vecina cuando compite con la palabra principal.

Escucha primero cada toma en su contexto. Conserva las preguntas que ya tengan una inflexión natural. En la versión C se sostiene la vocal tónica y se compensa ese tiempo en una pausa o un tramo menos relevante de la misma frase. El guion y las marcas de la animación determinan cuánto puede durar la pausa. Evita prolongar las eses finales.

## Preparar las tomas

Desde `audiovisual/ejercicios`, con el [entorno de voz](../../voz/README.md), instala NumPy, SoundFile y praat-parselmouth 0.4.7. FFmpeg debe estar disponible en el sistema. El sintetizador y la dirección de voz se ejecutan por separado. Para la síntesis con Qwen instala el proveedor descrito en esa guía. Sustituye las dos rutas de ejemplo por la carpeta con `perfil.json` y `voice_clone_prompt.safetensors` del [perfil aprobado](https://github.com/lachenmann/matematica-abierta/tree/5f53205367cfe2fccb9f054c08ac7f26ae168b95/audiovisual/voz/perfiles/MA-VOICE-v1.0) y la carpeta con los pesos del motor. Una vez escrito `calculo-i/02/guion.json`, genera las lecturas base con el proveedor de MA o importa las tomas sintéticas seleccionadas.

```sh
python voz/narrar.py --guion calculo-i/02/guion.json --destino candidatos/base-02 --qwen --perfil ruta/a/MA-VOICE-v1.0 --modelos ruta/a/modelos
python voz/prosodia_c.py --episodio calculo-i/02 --base candidatos/base-02 --plantilla calculo-i/02/acentos.json
```

Mide en el WAV base el centro de la vocal de cada palabra elegida. Cada entrada de `acentos` recoge la palabra, el centro en segundos y la función. Cada entrada de `ritmo` recoge el inicio y el fin en segundos y el ajuste en milisegundos. Los tramos se ordenan sin solaparse y los ajustes deben sumar cero.

Este ejemplo corresponde a la prueba «Pero ¿cómo sabemos que es la única?». En la toma del episodio hay que volver a medir los tiempos. Conserva en la plantilla la huella `sha256_base` de cada WAV.

```json
{
  "acentos": [["la", 1.227, "enlace"], ["única", 1.359, "principal"]],
  "ritmo": [[0.480, 0.822, -22], [0.957, 1.112, -16], [1.275, 1.441, 38]]
}
```

Si la lectura ya es satisfactoria, deja las dos listas vacías. La toma se copiará sin alteración. El programa verifica el texto y la huella antes de aplicar las marcas.

```sh
python voz/prosodia_c.py --episodio calculo-i/02 --base candidatos/base-02 --marcas calculo-i/02/acentos.json --destino candidatos/voz-c-02
python voz/narrar.py --guion calculo-i/02/guion.json --destino candidatos/voz-c-02 --revisar
python voz/test_prosodia_c.py
```

Se genera un lote nuevo con sus marcas, huellas y medidas. Cada toma editada conserva el número de muestras, con una tolerancia de 0,2 LU en sonoridad integrada y un pico real máximo de −1 dBTP. El audio queda en WAV mono de 16 bits a 24 kHz. Revisa las palabras junto a la animación antes de seleccionar las tomas definitivas. Para una segunda edición, parte siempre de las lecturas base.
