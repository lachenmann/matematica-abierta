# Proposición 4.2 · Cortaduras racionales

*Análisis in extenso*, volumen I, capítulo 4 (v1.6). Lectura animada, 7:02, con la voz sintética de Matemática Abierta, 1920×1080, 24 fps. Es el caso de referencia del [formato](../../README.md).

- [Guion con intervalos](GUION.md)
- [Auditoría](QA_FINAL.md), con las diferencias respecto del libro y las revisiones pendientes

**Estado:** en revisión. Faltan la escucha completa y la prueba con subtítulos activados.

## Reproducir

```sh
sh ../../herramientas/instalar.sh
sh ../../herramientas/preparar_recursos.sh RUTA/MA-Estilo-visual-Manim.zip
```

**Voz.** `narrar.py` y `prosodia_c.py` están en `audiovisual/ejercicios/voz/`, en la rama `audiovisual/ejercicios-calculo-i-02`; su README explica cómo obtener el motor, el perfil y los pesos.

```sh
python3 narrar.py --guion voz/guion.json --destino BASE --qwen --perfil PERFIL --modelos MODELOS
python3 voz/marcar.py BASE                       # solo si cambian las tomas
python3 prosodia_c.py --episodio voz --base BASE --marcas voz/acentos.json --destino FINAL
python3 ../../herramientas/montar_voz.py FINAL voz/palabras.json voz/tiempos-kokoro.json
ffmpeg -i narracion_cruda.wav -af "highpass=f=60,volume=5.6dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000" -ac 2 narracion.wav
```

Las semillas de las cinco tomas repetidas están en `voz/tomas-base.json`, y las huellas de todas, en ese archivo y en `voz/tomas-c.json`. La primera edición usaba Kokoro; está en el historial de esta carpeta.

**Video.**

```sh
VOZ="perfil MA-VOICE-v1.0 (Qwen3-TTS), prosodia C" sh ../../herramientas/hacer.sh MA-Lectura-Prop-4.2-voz-MA.mp4 E1 E2 E3 E4 E5 E6
```

El MP4 y los WAV no se versionan. Sus huellas están en la auditoría.

## Créditos

Música de apertura: [«Simple Piano Logo», de _MC5_](https://freesound.org/people/_MC5_/sounds/524847/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), adaptada.
