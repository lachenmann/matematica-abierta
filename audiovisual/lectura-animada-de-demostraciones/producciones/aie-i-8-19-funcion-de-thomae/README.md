# Teorema 8.19 — La función de Thomae

Lectura animada, 4:31, con la voz sintética de Matemática Abierta como referencia; la definitiva la grabará Alevi. Fuente: *Análisis in extenso* I, capítulo 8: Definición 8.2 y Teorema 8.19.

[Guion](GUION.md) · [Auditoría](QA_FINAL.md) · [Formato](../../README.md) · [Herramientas](../../herramientas/README.md)

## La idea

La regla de los racionales se estira hasta que cada marca mide exactamente 1/*b*, y pasa a ser el gráfico de la función. La continuidad en un irracional es un movimiento: baja una barra y se cierra una ventana. Las marcas que alcanzan la barra son finitas y se dibujan todas, de modo que en ese paso la figura es exacta y no una muestra.

## Reproducir

La preparación del equipo, los recursos y la síntesis son los de la [Proposición 4.2](../aie-i-4-2-cortaduras-racionales/README.md). Desde esta carpeta:

```sh
python3 ../../herramientas/guion_marcado.py          # locucion.txt -> guion.py, voz/guion.json
python3 narrar.py --guion voz/guion.json --destino BASE --qwen --perfil PERFIL --modelos MODELOS
python3 ../../herramientas/guion_marcado.py BASE     # acentos y palabras; solo si cambian las tomas
python3 prosodia_c.py --episodio voz --base BASE --marcas voz/acentos.json --destino FINAL
python3 ../../herramientas/montar_voz.py FINAL voz/palabras.json
ffmpeg -i narracion_cruda.wav -af "highpass=f=60,volume=5.6dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000" -ac 2 narracion.wav
sh ../../herramientas/hacer.sh MA-Lectura-Teor-8.19.mp4 E1 E2 E3 E4 E5 E6
```

`narrar.py` y `prosodia_c.py` están en `audiovisual/ejercicios/voz/`, en la rama `audiovisual/ejercicios-calculo-i-02`. Las huellas de las tomas están en `voz/tomas-base.json` y `voz/tomas-c.json`. Las cinco tomas repetidas usan las semillas 20261027 (temperatura 0,9: s02-0a, s03-0, s15-0) y 20261028 (0,8: s05-0, s10-0).

El MP4 y los WAV no se versionan. Sus huellas están en la auditoría.
