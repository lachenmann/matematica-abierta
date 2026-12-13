# Voz de los ejercicios

Las clases llevan la voz grabada del autor. Los ejercicios resueltos llevan una voz de IA. El primer episodio emplea el perfil **sintético** MA-VOICE v1.0. Las grabaciones personales de clase quedan fuera de la síntesis.

El punto de intercambio es una toma por frase, en WAV PCM de 16 bits, mono, 24 000 Hz. El nombre coincide con la clave del guion, por ejemplo `06b.wav`. El guion guarda lo que se pronuncia y los subtítulos conservan la notación matemática. Las pausas entre frases se deciden en la escena.

## Probar un motor nuevo

Desde `audiovisual/ejercicios`, guarda las lecturas externas en una carpeta local y prueba primero una introducción y una explicación matemática. Estas órdenes usan únicamente la biblioteca estándar de Python 3.12.

```sh
python voz/narrar.py --guion calculo-i/01-valor-absoluto/guion.json --origen candidatos/externos --destino candidatos/prueba-01 01i 06b
python voz/narrar.py --guion calculo-i/01-valor-absoluto/guion.json --destino candidatos/prueba-01 --revisar
python voz/test_narrar.py
```

La importación conserva los bytes de cada WAV. Para generar o importar se usa un directorio nuevo. Sin claves se procesan todas las frases. Cada lote incluye `candidatos.json` con texto, muestras, duración y SHA-256 por toma. La revisión vuelve a medir y contrasta los datos del lote con el guion y los WAV. En directorios que carecen de manifiesto solo se valida el formato, el contenido no vacío y la duración.

Escucha la dicción, el ritmo y los signos matemáticos frente a la toma aprobada. Si se acepta el cambio, trabaja en una revisión del episodio con sus propias copias de audio. Revisa la duración, las marcas, la animación de la escena, los subtítulos y el montaje. El programa no promueve candidatos automáticamente. Una nueva tecnología puede usar la misma importación sin modificar el código de Manim.

## Proveedor opcional de la primera edición

El perfil se encuentra en [MA-VOICE-v1.0](https://github.com/lachenmann/matematica-abierta/tree/5f53205367cfe2fccb9f054c08ac7f26ae168b95/audiovisual/voz/perfiles/MA-VOICE-v1.0). Basta con `perfil.json` y `voice_clone_prompt.safetensors`. El proveedor comprueba el identificador y la huella del archivo de referencia y lee su transcripción, códigos y representación acústica.

La edición del 13 de diciembre de 2026 utilizó Linux x86-64, Python 3.12.16, NumPy 2.5.5, SoundFile 0.14.0 y [qwentts-cpp-python 0.5.0+cpu](https://huggingface.co/datasets/andito/qwentts-cpp-python-wheels/tree/main/whl/cpu). Para otras plataformas hay que elegir una distribución compatible o importar los WAV. Los pesos se guardan fuera del proyecto de Manim.

| Archivo de [Qwen3-TTS-GGUF](https://huggingface.co/Serveurperso/Qwen3-TTS-GGUF) | SHA-256 |
| --- | --- |
| `qwen-talker-1.7b-base-Q4_K_M.gguf` | `ea393ebaf2167ea23ce9fc18b093822851358a950d7075cd47ab4f6ce23e887d` |
| `qwen-tokenizer-12hz-Q8_0.gguf` | `1883beeed99348fc35e23dd225e9082f93f6f8c109330a33d935baa8acdbfd94` |

Para probar el proveedor, sustituye las rutas del perfil y de los pesos por sus ubicaciones locales.

```sh
python voz/narrar.py --guion calculo-i/01-valor-absoluto/guion.json --destino candidatos/qwen-01 --qwen --perfil "ruta/MA-VOICE-v1.0" --modelos "ruta/gguf" --ajustes voz/ajustes-01.json 06b
```

`ajustes-01.json` conserva la receta de regeneración de este episodio. La lectura base emplea semilla 20261023 y temperatura 0,90. Las nuevas lecturas emplean 20261027 y 0,935. El límite de generación pasó de 170 a 184 tokens. Se sintetiza cada frase por separado. El recorte conserva pausas internas y deja márgenes de hasta 91 ms al inicio y 150 ms al final, con fundidos de 12 ms. Para una nueva entrega se puede omitir el archivo o sustituirlo por otro.

## Dirección de voz y control

En la primera edición, la transcripción auxiliar con faster-whisper 1.2.1 ayudó a localizar palabras. Se trabajó el énfasis con envolventes de amplitud y, en 42 tomas, se ajustó la curva melódica con Praat mediante praat-parselmouth 0.4.7. Se midió el tono entre 62 y 255 Hz cada 10 ms. Los desplazamientos se limitaron al intervalo de −0,65 a +1,28 semitonos y se conservó el número de muestras. Estos parámetros describen esta edición. El proveedor genera la lectura base y deja la edición expresiva para la escucha.

Las tomas finales `01i` y `06b` se reescribieron y sintetizaron de nuevo. En la segunda, «El cuadrado de un número real nunca es negativo» evita una respuesta fragmentada. En el entorno de referencia se regeneró `06b` con 155 520 muestras (6,48 s) y el mismo SHA-256 que el WAV aprobado, `88fa2805fda9152e448b67b157b0f517b979f4863ba195c439e3f8a5ee0ae473`. Otros equipos pueden producir diferencias. Para reconstruir el episodio aprobado se conservan las tomas finales, incluidas sus decisiones de edición.

## Ajuste expresivo opcional de una toma

`expresar.py` usa NumPy, SoundFile y praat-parselmouth. Puede procesar un WAV de cualquier motor. El destino debe ser un archivo nuevo fuera de la carpeta `audio`. Si la lectura ya suena natural, omite esta etapa.

En la toma `01b` se destacaron «todos» y «menor». Estas órdenes generan la lectura base y aplican los dos focos en segundos desde el inicio de ese WAV.

```sh
python voz/narrar.py --guion calculo-i/01-valor-absoluto/guion.json --destino candidatos/base-01b --qwen --perfil "ruta/MA-VOICE-v1.0" --modelos "ruta/gguf" --ajustes voz/ajustes-01.json 01b
python voz/expresar.py candidatos/base-01b/01b.wav candidatos/expresiva/01b.wav --foco 1.50 1.86 --foco 5.74 6.06
```

Añade `--solo-volumen` para conservar el tono original. Si cambian el texto, la dicción o la velocidad, escucha la nueva lectura y mide de nuevo los intervalos.

Para reproducir los ajustes registrados, usa en su lugar la receta del episodio. Se comprueba el SHA-256 de la lectura base para evitar aplicar los tiempos a otra versión. El programa trabaja solo con la clave indicada por el nombre del archivo.

```sh
python voz/expresar.py candidatos/base-01b/01b.wav candidatos/receta/01b.wav --receta voz/focos-01.json
```

La receta recoge palabras, intervalos y huellas de las 75 lecturas editadas. En los casos de lista vacía se mantuvo únicamente la corrección global de la toma. Las dos lecturas definitivas `01i` y `06b` pasaron directamente de la síntesis al montaje. Al aplicar las recetas a las 75 lecturas base originales se recuperaron los 75 WAV aprobados byte por byte. En `01b` también se reprodujo la cadena desde la síntesis, con 163 200 muestras y SHA-256 final `7399188854ad6f48859b58b127ef8b1699373b11637b93964d4b5c7585a716c5`.
