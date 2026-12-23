# Herramientas de la lectura animada

Código de producción del formato [Lectura animada de demostraciones](../README.md). Lo usan la [Proposición 4.2](../producciones/aie-i-4-2-cortaduras-racionales/README.md), el [Teorema 3.23](../producciones/aie-i-3-23-racionales-con-huecos/README.md) y el [Teorema 8.19](../producciones/aie-i-8-19-funcion-de-thomae/README.md).

| Archivo | Función |
| --- | --- |
| `instalar.sh` | Instala Manim, el motor de voz y el reconocedor (Ubuntu o Debian) |
| `preparar_recursos.sh` | Extrae apertura, música, emblema y tipografías del paquete de estilo y verifica sus huellas |
| `voz.py` | De `guion.py` a `narracion_cruda.wav` y `tiempos.json`; imprime lo que entiende un reconocedor |
| `guion_marcado.py` | De `locucion.txt`, con los acentos marcados en el texto, a `guion.py`, `voz/guion.json` y `voz/acentos.json` |
| `alinear.py` | Localiza cada palabra del guion en una toma (faster-whisper) y la vocal tónica para los acentos |
| `montar_voz.py` | Une las tomas de la voz de MA en `narracion_cruda.wav` y `tiempos.json`; si cambia la voz, traslada las animaciones a las mismas palabras |
| `visual_ma.py` | Pizarra, regla de racionales, ampliación exacta, texto que se enciende, lista de condiciones |
| `subtitulos.py` | De `tiempos.json` a `subtitulos.srt` |
| `hacer.sh` | Dibuja las escenas que falten y monta el MP4 con la apertura |

## Un video nuevo

Crea una carpeta en `producciones/` con `guion.py`, `ficha.py` y `escenas.py`, a partir de los de la Proposición 4.2. Desde esa carpeta:

```sh
python3 ../../herramientas/voz.py
Q=1 sh ../../herramientas/hacer.sh ensayo.mp4 E1 E2    # ensayo a 640x360
sh ../../herramientas/hacer.sh final.mp4 E1 E2         # 1920x1080, 24 fps
```

Para rehacer una escena, borra su archivo en `fin/`. Un aviso «ATRASO» señala una animación que no cabe en su tiempo.

## La regla de racionales

Cada racional irreducible *a/b* es una marca cuya altura decrece con *b*. No hay una línea continua debajo. Para ampliar alrededor de un punto se usa `anclada`, que subdivide la regla por un factor entero: todas las marcas son racionales exactos y la figura se repite. Ampliar `Regla` sin subdividirla vacía el entorno del punto y sugiere que ahí no hay racionales.
