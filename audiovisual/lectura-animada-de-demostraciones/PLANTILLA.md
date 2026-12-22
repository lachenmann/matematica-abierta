# Plantilla de guion y revisión · Lectura animada de demostraciones

[Lineamientos del formato](README.md) · [Informe de auditoría audiovisual](../manim/QA_FINAL_TEMPLATE.md)

Copia esta plantilla en el directorio de trabajo del episodio. Sustituye el ejemplo por los pasos de la demostración elegida. Mantén la numeración del libro.

## Ficha

| Dato | Registro |
| --- | --- |
| Obra, tomo o volumen, capítulo y sección | |
| Resultado, número y título | |
| Edición o versión, archivo y página o ancla | |
| Definiciones y resultados previos que se usan | |
| Qué se supone y qué hay que demostrar | |
| Voz y referencia a las tomas aprobadas | |
| Fuente Manim, archivo de tiempos y subtítulos | |
| Resolución, fotogramas por segundo y duración | |

## Guion por pasaje

**Incluye una fila de lectura por cada fragmento del original** y tantas glosas como requiera el argumento. En las filas de lectura transcribe el pasaje, incluidas sus fórmulas. Registra aparte la pronunciación cuando haga falta. Al montar el vídeo, asocia cada fila a su toma y a su intervalo real.

| Toma o intervalo | Lectura o glosa | Texto | Pantalla, movimiento y pausa | Qué queda demostrado |
| --- | --- | --- | --- | --- |
| | Lectura | | | |
| | Glosa | | | |
| | Lectura | | | |

### Ejemplo de un paso

*Análisis in extenso*, volumen I, capítulo 4, versión 1.6, proposición 4.2. Se acaba de construir el punto medio $m=(p+r)/2$ para un $p\in r^{\ast}$ arbitrario.

| Momento | Texto | Acción |
| --- | --- | --- |
| Lectura | «Como $p<r$, la Proposición 3.19 dice que $m$ es racional y que $p<m<r$.» | Mostrar la referencia y situar $m$ entre $p$ y $r$. |
| Glosa | «¿Para qué necesitamos las dos desigualdades?» | Mantener los tres puntos visibles y dar tiempo para comparar. |
| Lectura | «La desigualdad $m<r$ dice que $m\in r^{\ast}$, y la desigualdad $p<m$ dice que $m$ supera a $p$.» | Destacar primero el tramo derecho y después el izquierdo. |
| Lectura | «Por lo tanto, ningún elemento de $r^{\ast}$ es su máximo.» | Marcar «no tiene máximo». Conservar la conclusión antes de pasar al ejemplo numérico. |

## Revisión del montaje

- [ ] Cotejé el enunciado y la demostración completos con la edición indicada. Se distinguen las glosas y se reconoce la vuelta al libro.
- [ ] Cada paso usa resultados ya disponibles. Las animaciones mantienen las hipótesis y muestran qué justifica la inferencia.
- [ ] El caso particular queda vinculado al argumento general. El cierre responde al enunciado.
- [ ] Ninguna conclusión aparece antes de su lectura. Las comprobaciones se marcan después de justificarlas.
- [ ] Escuché las fórmulas y comprobé las agrupaciones, los signos, las pausas y la correspondencia entre voz y pantalla.
- [ ] Revisé el MP4 completo, las transiciones y la lectura con subtítulos. El texto, las figuras y las comprobaciones quedan visibles.
- [ ] Registré las correcciones y el resultado de la nueva inspección en `QA_FINAL.md`.
