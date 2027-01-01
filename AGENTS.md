# Videos de ejercicios de Matemática Abierta

Solo para producir o retomar videos de **ejercicios resueltos o de prueba**, sigue el [prompt de producción](audiovisual/ejercicios-resueltos/PROMPT-PRODUCCION.md). La **voz 17** (`MA-VOICE-EJERCICIOS-17` v2.0.0) con Qwen3-TTS Base ya está aprobada. Úsala por defecto tras la aprobación del guion, sin pedir otra elección ni una grabación personal. Esta regla prevalece sobre las indicaciones de voz de paquetes antiguos de ejercicios.

Desde la raíz, ejecuta `python -B -X utf8 audiovisual/ejercicios-resueltos/voz/narrar.py --verificar`. Si falta el perfil, recupera el [paquete oficial v2.0.0](https://github.com/lachenmann/matematica-abierta/releases/tag/ma-voice-ejercicios-v2.0.0). Si la verificación falla, detén la síntesis e indica el motivo. Conserva la voz de las clases, las lecturas y los videos ya publicados.
