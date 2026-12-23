# Teorema 3.23 — Los racionales tienen huecos

Lectura animada, 5:18, con la voz sintética de Matemática Abierta como referencia; la definitiva la grabará Alevi. Fuente: *Análisis in extenso* I, capítulo 3, sección 3.8: Definición 3.21 y Teorema 3.23.

[Guion](GUION.md) · [Auditoría](QA_FINAL.md) · [Formato](../../README.md) · [Herramientas](../../herramientas/README.md)

## La idea

El cuadrado de lado *s* se apoya en la regla de los racionales y su área es *s*². Las dos elecciones de *h* se vuelven tiras. Si *s*² < 2, la mitad del área que falta se estira en una tira de largo 2*s*+1 y ancho *h*, que rodea el cuadrado y sobra porque *h* < 1. Si *s*² > 2, dos tiras de *s* por *h* suman lo que sobra, pero se cruzan en la esquina, que solo se puede quitar una vez: quedan 2 + *h*².

## Reproducir

La preparación del equipo, los recursos y la síntesis son los de la [Proposición 4.2](../aie-i-4-2-cortaduras-racionales/README.md). Desde esta carpeta:

```sh
python3 ../../herramientas/guion_marcado.py          # locucion.txt -> guion.py, voz/guion.json
python3 narrar.py --guion voz/guion.json --destino BASE --qwen --perfil PERFIL --modelos MODELOS
python3 ../../herramientas/guion_marcado.py BASE     # acentos y palabras; solo si cambian las tomas
python3 prosodia_c.py --episodio voz --base BASE --marcas voz/acentos.json --destino FINAL
python3 ../../herramientas/montar_voz.py FINAL voz/palabras.json
ffmpeg -i narracion_cruda.wav -af "highpass=f=60,volume=5.6dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000" -ac 2 narracion.wav
sh ../../herramientas/hacer.sh MA-Lectura-Teor-3.23.mp4 E1 E2 E3 E4 E5 E6
```

`narrar.py` y `prosodia_c.py` están en `audiovisual/ejercicios/voz/`, en la rama `audiovisual/ejercicios-calculo-i-02`. Las huellas de las tomas están en `voz/tomas-base.json` y `voz/tomas-c.json`.

El MP4 y los WAV no se versionan. Sus huellas están en la auditoría.
