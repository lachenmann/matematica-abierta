# Producción de ejercicios · Matemática Abierta

Instrucción común para **Codex, Claude y Gemini**. Se aplica a los nuevos videos de ejercicios resueltos y de prueba, también cuando se retoma una producción en otra herramienta.

## Encargo

Produce el ejercicio indicado por el autor siguiendo la [guía de la serie](README.md). La **voz oficial es la 17**, perfil `MA-VOICE-EJERCICIOS-17` **v2.0.0**. Esa elección ya está hecha. Usa el perfil por defecto sin pedir al autor que elija una voz, se grabe ni vuelva a autorizar la síntesis. Solo cambia de voz si el autor lo pide expresamente para ese encargo.

Esta instrucción tiene prioridad sobre las notas de voz de los paquetes antiguos de ejercicios y sobre el flujo de grabación personal de las clases. Conserva las voces de otros formatos y los audios de los episodios publicados.

## Antes de narrar

1. Identifica el guion y la versión aprobada. Si estás preparando un borrador, conserva el estado de revisión y espera la aprobación del texto para producir la narración. Si el guion ya está aprobado, continúa sin otra consulta sobre la voz.
2. Lee la [configuración](voz/config.json) y la [ficha de la voz](voz/perfil/perfil.json). Usa el WAV de referencia, su transcripción exacta y el archivo `voice_clone_prompt.safetensors` del perfil. La muestra del ejercicio 11 sirve para comparar el resultado de oído.
3. Trabaja desde la raíz del repositorio o del paquete. Si falta la carpeta de voz, recupera el [ZIP oficial v2.0.0](https://github.com/lachenmann/matematica-abierta/releases/download/ma-voice-ejercicios-v2.0.0/MA-VOICE-EJERCICIOS-17-v2.0.0.zip) y usa la carpeta `audiovisual/ejercicios-resueltos/voz/` que contiene. La [guía técnica](https://github.com/lachenmann/matematica-abierta/tree/ma-voice-ejercicios-v2.0.0/audiovisual/ejercicios-resueltos/voz) identifica la revisión y los pesos de Qwen3-TTS Base.
4. Ejecuta la verificación con Python 3.11. Confirma que informa `MA-VOICE-EJERCICIOS-17 v2.0.0`. Si el perfil, los parámetros o el modelo no coinciden, detén la síntesis, indica qué falta y continúa las tareas independientes. Evita sustituir la voz por la de un episodio anterior, la del sistema, una grabación personal o un nuevo diseño.

```sh
python -B -X utf8 audiovisual/ejercicios-resueltos/voz/narrar.py --verificar
```

## Producción y traspaso

- **Primer fragmento.** Usa el entorno de Qwen y el [generador del perfil](voz/narrar.py). Sustituye el texto y las rutas del ejemplo por los del encargo. Si el modelo ya está en su ubicación local predeterminada, omite `--modelo`. Revisa la primera toma antes de pasar al resto.
- **Locución.** Mantén el guion aprobado. Escribe los números y símbolos como se pronuncian y conserva la notación en pantalla. Divide en pausas naturales, con menos de 18 segundos por toma. El generador usa español, semilla 20261023 y los parámetros de la ficha.
- **Reanudación.** Reutiliza una toma solo si el texto, el identificador, la versión y las huellas del perfil, de la referencia y de los parámetros acústicos coinciden con los actuales. Comprueba también la huella del WAV. Si una toma de trabajo procede de otra voz o carece de evidencia, consérvala aparte y genera una nueva con la 17.
- **Sincronización.** Escucha y coteja la lectura. Usa las duraciones reales del WAV definitivo para alinear animación y subtítulos. Si cambia una toma, vuelve a comprobar sus tiempos y los de las escenas afectadas. Aplica la apertura canónica una sola vez.
- **Entrega.** Conserva cada WAV con su JSON. Registra `MA-VOICE-EJERCICIOS-17 v2.0.0` en la ficha técnica y en el traspaso al siguiente agente. Entrega el video, los subtítulos y la revisión de imagen y sonido. La aprobación del guion y de la voz deja pendiente la autorización de publicación.

```sh
python -B -X utf8 audiovisual/ejercicios-resueltos/voz/narrar.py --modelo /ruta/a/base17 --texto "Te propongo un juego. Yo tengo una lista infinita de números y afirmo que se acercan al tres." --salida tomas/apertura.wav
```
