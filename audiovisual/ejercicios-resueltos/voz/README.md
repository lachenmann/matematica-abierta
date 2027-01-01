# Voz oficial de los ejercicios · v2.0.0

**Matemática Abierta · Voz 17** · `MA-VOICE-EJERCICIOS-17` · Aprobada el 1 de enero de 2027.

[Parámetros en JSON](perfil/perfil.json) · [Referencia WAV de 4,48 s](perfil/referencia.wav) · [Parámetros acústicos](perfil/voice_clone_prompt.safetensors) · [Escuchar el ejercicio de la final](perfil/muestra-ejercicio-11.mp3)

## Instrucción para compartir con otra IA

> Para narrar los nuevos ejercicios de Matemática Abierta, usa la voz oficial 17, `MA-VOICE-EJERCICIOS-17` v2.0.0. Consulta [la versión fijada en GitHub](https://github.com/lachenmann/matematica-abierta/tree/ma-voice-ejercicios-v2.0.0/audiovisual/ejercicios-resueltos/voz) y [la ficha JSON](https://raw.githubusercontent.com/lachenmann/matematica-abierta/ma-voice-ejercicios-v2.0.0/audiovisual/ejercicios-resueltos/voz/perfil/perfil.json). Conserva la carpeta completa de la voz. Verifica los archivos con `python narrar.py --verificar` desde esa carpeta. Usa Qwen3-TTS Base con la referencia y los parámetros acústicos aprobados. Si te falta algún archivo, indica cuál y detén la síntesis. El texto de diseño solo documenta el origen de la voz.

En una copia del repositorio la carpeta es `audiovisual/ejercicios-resueltos/voz/`. La etiqueta Git `ma-voice-ejercicios-v2.0.0` permite recuperar esta edición. [config.json](config.json) identifica el perfil y comprueba la huella SHA-256 de su ficha. Para identificar una toma, registra el nombre del perfil y su versión.

## Parámetros de producción

| Ajuste | Valor |
| --- | --- |
| Modelo | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` |
| Revisión | `fd4b254389122332181a7c3db7f27e918eec64e3` |
| Idioma | `Spanish`, español latinoamericano neutro |
| Transcripción exacta del WAV | Avancemos un índice. Ahora ene vale un millón más uno. |
| Referencia | WAV mono, PCM de 16 bits, 24 000 Hz. Conservar el archivo original íntegro |
| Condicionamiento | `icl_mode=true`, `x_vector_only_mode=false`. Usar los códigos acústicos y el vector de voz juntos |
| Semilla de narración | `20261023`, reiniciada para cada toma |
| Muestreo | `temperature=0.9`, `top_k=50`, `top_p=1.0`, `repetition_penalty=1.05`. Los ajustes del segundo generador figuran en `sampling` |
| Ejecución | CPU, `float32`, atención `eager`, 6 hilos de cálculo y 1 de coordinación |
| Tomas | Una por llamada, máximo 260 tokens nuevos y menos de 18 segundos de audio |

La [ficha del perfil](perfil/perfil.json) distingue la semilla de narración de la semilla de diseño `7919`. El texto en `design_origin` describe cómo se creó la identidad sintética con VoiceDesign. Volver a generarla a partir de ese texto puede cambiar el timbre.

## Verificación y uso

Desde la carpeta de la voz, con Python 3.11, estas comprobaciones funcionan sin red ni bibliotecas externas.

```sh
python -B -X utf8 narrar.py --verificar
python -B -X utf8 test_perfil.py -v
```

Para sintetizar, utiliza un entorno aislado con las [dependencias de voz](requirements.txt) y la revisión de Qwen Base de la tabla. Los pesos se guardan fuera de Git. Si ya los tienes en el equipo, indica su carpeta con `--modelo`. El generador verifica los archivos del modelo y trabaja sin conexión.

```sh
python -B -X utf8 narrar.py --verificar --modelo /ruta/a/base17
python -B -X utf8 narrar.py --modelo /ruta/a/base17 --texto "Te propongo un juego. Yo tengo una lista infinita de números y afirmo que se acercan al tres." --salida /ruta/a/tomas/apertura.wav
```

En el equipo de producción se puede ejecutar desde la raíz del repositorio con el entorno y el modelo locales.

```powershell
$pythonVoz = "audiovisual/voz/experimentos/MA_VOICE_002/.venv/Scripts/python.exe"
$narrador = "audiovisual/ejercicios-resueltos/voz/narrar.py"
& $pythonVoz -B -X utf8 $narrador --texto "Te propongo un juego. Yo tengo una lista infinita de números y afirmo que se acercan al tres." --salida ".ma-build/voz-ejercicios/apertura.wav"
```

El resultado es un WAV mono de 24 kHz y 16 bits y un JSON con texto, perfil, versión, semilla y huellas. Elige un nombre de salida nuevo. Revisa cada toma siguiendo la [guía de ejercicios](../README.md). La interpretación puede variar con el equipo, las bibliotecas y el tamaño del lote.

## Historial y alcance

- **v2.0.0 · 1 de enero de 2027.** El autor eligió la 17 entre las dos finalistas de `MA_VOICE_004`. Sustituye a `MA-VOICE-v1.0` en los nuevos ejercicios resueltos y de prueba. El cambio de identidad motiva el cambio de versión mayor. Las clases, las lecturas y los episodios anteriores conservan su voz.
- **v1.0 · 24 de octubre de 2026.** [Perfil anterior](https://github.com/lachenmann/matematica-abierta/blob/ec91f76ea376a61c6af6f81a92c9db0acc159d56/audiovisual/voz/perfiles/MA-VOICE-v1.0/perfil.json), empleado en los ejercicios 10 y 11.

La muestra de 53,255 s es la lectura de la final del tercer problema de *Ejercicios resueltos 11*. Se grabó en un lote comparativo con la voz 01. El bloque `audition` documenta ese lote. Para la producción individual se aplican los ajustes de la tabla.

En el Estudio de voz local, la referencia figura como **Matemática Abierta · Ejercicios · 17 (oficial)**. Para reutilizar el programa de lotes `voz_ma.py` de los episodios 10 y 11, usa este directorio como proveedor y `perfil/` como perfil. El adaptador GGUF de [proveedor_qwen.py](proveedor_qwen.py) requiere el entorno Linux con `qwentts_cpp` de esos lotes.
