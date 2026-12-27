# Hipaso · Locución y mezcla de la edición ampliada

**Matemática Abierta · 26 de diciembre de 2026 · Duración final de 27 min 22,292 s**

## Qué significa «dicción B»

Se aprobó el ritmo de la toma B y se pidió más aire entre ideas. El modelo de escucha es el pasaje de **Hipaso y los doce pentágonos**, desde la pregunta por el nombre de Hipaso hasta la explicación de las caras del sólido. Al llegar a «doce…», la voz deja en suspenso el nombre de la figura. El oyente tiene tiempo para preguntarse «¿Doce qué?» antes de que se vuelva la hoja.

La toma de referencia pasó de 75,92 a 85,70 segundos. Se ampliaron 22 silencios en un total de 9,78 segundos, conservando la velocidad del habla. Esta toma, ya editada, se reutilizó íntegra. La letra B designa la interpretación escogida. No hay un valor numérico de velocidad documentado que permita recuperar por sí solo esa dicción.

El guion inicial tenía 3.676 palabras. Para planificarlo se estimaron unas 150 palabras por minuto. La pista de voz aprobada, incluidas sus pausas y antes de insertar la cabecera y los créditos, duró 25 min 21,133 s, unas 145 palabras por minuto. Son referencias para el oído y la planificación.

## Cómo se dio aire al relato

- Se separaron las unidades de pensamiento con puntos y cambios de párrafo. Los títulos y los tiempos de trabajo quedaron fuera de la locución.
- En las restantes tomas se ampliaron 262 pausas en 85,348 segundos en total. El ajuste habitual entre frases fue de 0,59 a 0,63 s de silencio total. Las preguntas solían dejar unos 0,86 s. La mediana de los 189 objetivos de pausa entre párrafos fue de 1,07 s.
- Se conservaron las pausas que ya duraban lo suficiente. Se omitieron ampliaciones inferiores a 40 ms. Los cortes se hicieron en el punto de menor energía de cada silencio, con fundidos de 11 ms a ambos lados.
- Después de «Y lo arrojaron al mar» se reservaron tres segundos sin voz para el agua y la reacción del espectador. La pregunta «¿Quién nos contó que lo empujaron?» precede a la cabecera.
- Los doce apartados de grabación se montaron en orden. El noveno y el undécimo se dividieron en dos tomas cada uno. Los capítulos que ve el público responden a las ideas del relato y tienen otros límites.

[Mapa de pausas](pausas.json) conserva los alargamientos de la referencia B, los objetivos por párrafo de las demás tomas, las separaciones de montaje y los 29 ajustes de la ampliación. Los valores originales pertenecen a esas tomas. Si se vuelve a grabar una frase, hay que localizar de nuevo sus silencios antes de cortar.

## Dos escenas nuevas

La ampliación conserva la voz autorizada del narrador y la configuración de la locución anterior. Se generó una toma en español con ElevenLabs, modelo `eleven_v4`, en MP3 mono a 44,1 kHz y 128 kb/s. Se trabajó a 48 kHz para el montaje. En la toma de 94,96 s, la separación entre las dos escenas se situó a los 39,88 s. Las letras A y B del montaje identifican estas escenas. Ambas siguen la misma dicción B.

| Escena | Corte sobre la primera edición | Intervalo en la edición final | Audio nuevo | Pausas ampliadas |
| --- | --- | --- | --- | --- |
| A · La cortina de lino | Sustituye [5730, 5925) | [5730, 6796) | 44,4167 s | 10 ajustes, +3,60 s |
| B · Acusmáticos y matemáticos | Inserta antes del fotograma 8028 | [8899, 10408) | 62,875 s | 19 ajustes, +7,39 s |

Los intervalos cuentan fotogramas desde cero e incluyen el primero y excluyen el último. A 24 fotogramas por segundo corresponden 2.000 muestras de audio por canal y fotograma. Para evitar un salto de cadencia se buscaron tramos de baja energía dentro de cada pausa, respetando 75 ms a cada extremo. Se aplicaron fundidos de 10 ms junto al silencio añadido. El pequeño relleno de cada final se calculó después del montaje para completar un número entero de fotogramas.

### Control de pronunciación

Las ayudas de lectura reproducen las grafías que se pasaron a la voz sintética. La pantalla muestra el griego y los subtítulos conservan la transliteración. La aproximación sigue una lectura de base clásica adaptada al español. En las tres formas acabadas en *-koí*, se oye una sola sílaba final acentuada, «kói», con el diptongo de «hoy».

| Griego | Subtítulos | Entrada para la voz | Dónde escuchar en la edición final |
| --- | --- | --- | --- |
| ἐσωτερικοί | *esōterikoí* | esotericói | 04:08 y 04:29 |
| ἀκουσματικοί | *akousmatikoí* | acusmaticói | 06:17 |
| μαθηματικοί | *mathēmatikoí* | matematicói | 06:19 y 06:38 |
| ἀκούσματα | *akoúsmata* | acúsmata | 06:23 |
| μάθημα | *máthēma* | mátema | 06:41 |

Escuchar cada palabra en la frase completa. Comprobar que se percibe el acento, que la traducción tiene espacio y que la palabra reaparece con la misma pronunciación. La transcripción automática puede desplazar el acento incluso cuando el audio resulta correcto.

## Mezcla y comprobación

La locución inicial se editó en mono a 44,1 kHz. Las tomas se ajustaron a −18,1 LUFS integrados, con margen para los picos, y se exportaron en PCM de 24 bits a 48 kHz. Al incorporarlas al video se aplicaron −0,8 dB y se duplicó la señal en los dos canales. Las dos escenas nuevas se ajustaron directamente a −18,9 LUFS en mono. Al unirlas se copiaron a ambos canales sin volver a reducir el nivel.

El ambiente de cubierta deja oír el impacto del agua a los 38,04 s. La cabecera oficial ocupa de 43,5 a 50,5 s, con su música a −18 dB respecto del archivo de referencia y sin voz ni oleaje superpuestos. Después vienen cinco segundos de título con mar. El mar vuelve al retomar el barco y en los diez segundos de créditos. La atribución completa se conserva en la descripción publicada.

| Material medido | Sonoridad integrada | Rango | Pico real |
| --- | --- | --- | --- |
| Escena A, PCM mono | −18,9 LUFS | 4,4 LU | −2,7 dBTP |
| Escena B, PCM mono | −18,9 LUFS | 4,0 LU | −2,1 dBTP |
| Edición ampliada, AAC estéreo | −15,9 LUFS | 3,7 LU | −2,1 dBTP |

La entrega se codificó en AAC-LC estéreo a 48 kHz con tasa nominal de 256 kb/s. La pista comprende 78.830.000 muestras por canal para 39.415 fotogramas. Se comprobó la sincronía en cada empalme y se comparó el audio decodificado con la mezcla de referencia. La copia para YouTube conserva los mismos paquetes de audio y video que el máster descargable.

Para repetir la medición sobre un archivo local, sustituir el nombre de muestra por el del máster de entrega.

```sh
ffmpeg -hide_banner -nostdin -nostats -i Hipaso-MA-Edicion-ampliada.mp4 -map 0:a:0 -vn -af ebur128=peak=true:framelog=verbose -f null -
```

En futuras revisiones, conservar el audio aprobado de los pasajes que sigan vigentes. Al sustituir una frase, comprobar el enlace con la frase anterior y la siguiente, el nivel en mono y en estéreo, los rótulos, los subtítulos y los capítulos posteriores. El mapa de edición permite reproducir la pauta si se dispone de las tomas correspondientes. La réplica de voz y las pistas de grabación quedan fuera del repositorio público.
