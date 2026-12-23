# Lectura animada de demostraciones

**Matemática Abierta · Formato audiovisual canónico · Versión 1.0 · Vigente desde el 22 de diciembre de 2026**

[Índice audiovisual](../README.md) · [Plantilla de guion y revisión](PLANTILLA.md) · [Protocolo de producción en Manim](../manim/AUDIOVISUAL_PRODUCTION_PROTOCOL.md) · [Herramientas](herramientas/README.md) · [Proposición 4.2](producciones/aie-i-4-2-cortaduras-racionales/README.md) · [Teorema 3.23](producciones/aie-i-3-23-racionales-con-huecos/README.md) · [Teorema 8.19](producciones/aie-i-8-19-funcion-de-thomae/README.md)

El lector debe poder abrir el libro, seguir la demostración frase a frase y reconocer el lugar exacto en que la voz se detiene a explicar un paso. Al volver al texto, debe poder decir **qué se acaba de probar, por qué y qué falta por probar**.

La unidad de trabajo es una demostración completa de una obra de Matemática Abierta. El formato sirve tanto para una pieza autónoma como para un pasaje de una clase. El texto de la obra fija el argumento. El [principio MA-M01](../README.md#principio-ma-m01) guía la animación.

## 1. Preparar la lectura

Identifica la obra, el tomo o volumen, el capítulo, la sección, el resultado y la versión consultada. Coteja el guion con esa fuente. Registra los resultados anteriores que se invocan y qué puede darse por conocido en ese punto de la obra.

Distingue en el guion y en el montaje dos momentos.

- **Lectura.** Lee íntegros el enunciado y la demostración. Conserva el orden, las hipótesis, los cuantificadores, los casos, las remisiones y los ejemplos del original. En pantalla se mantiene la notación del libro. En la voz se explicitan los agrupamientos que podrían oírse de dos maneras. Así, $(p+r)/2$ se lee «la suma de pe y erre, dividida por dos».
- **Glosa.** Haz una pausa al llegar a una inferencia que merezca examinarse. Formula la dificultad concreta y muestra cómo se resuelve. Distingue la intervención mediante la voz y la composición de la escena. Al terminar, vuelve a la frase siguiente del libro. El lector debe poder reconocer cuáles son las palabras del autor y cuáles añadió el equipo audiovisual.

Si aparece una posible errata, registra el pasaje para revisión editorial. Evita corregir el original en silencio.

## 2. Conducir la demostración

1. **Situar.** Identifica el resultado en pantalla. Recupera la definición o hipótesis que el lector necesitará de inmediato.
2. **Leer.** Presenta cada frase cuando la voz llegue a ella. Destaca el fragmento activo y conserva visibles los antecedentes que aún cumplen una función. Se puede reservar espacio para lo que sigue sin adelantar la conclusión.
3. **Detenerse y animar.** Decide qué cambia y qué permanece fijo. Haz visible una relación matemática por vez. Deja tiempo para inspeccionar el resultado antes de retomar la lectura.
4. **Registrar el avance.** Si hay condiciones, casos o implicaciones, muéstralos a medida que se enuncian. Marca cada uno cuando quede demostrado. En un argumento lineal puede bastar la última igualdad obtenida junto a la meta. Evita duplicar este seguimiento con otra barra de avance.
5. **Cerrar.** Vuelve al enunciado y reúne las conclusiones parciales. Señala el final de la prueba. Si el texto conduce a otro resultado, deja planteada la pregunta que le da origen y distingue ese adelanto del argumento ya cerrado.

Repite el ciclo de lectura, glosa y retorno según lo pida el razonamiento. La duración de las pausas depende de lo que el lector tenga que comparar, calcular o reconocer.

## 3. Diseñar la prueba visual

Conserva las hipótesis durante cada transformación. Si un objeto se mueve, comprueba que siga satisfaciendo las condiciones del argumento en los estados intermedios. Si la escena cambia deliberadamente una hipótesis, señala el cambio.

Una figura debe respetar las construcciones disponibles en ese capítulo. Distingue la afirmación general de lo que se observa en una muestra finita. Al terminar un ejemplo, vuelve al paso que explica por qué el razonamiento funciona para un objeto arbitrario.

### Caso de referencia · Cortaduras racionales

*Análisis in extenso*, volumen I, capítulo 4, § 4.2, proposición 4.2. Para cada $r\in\mathbb{Q}$ se prueba que $r^{\ast}=\{q\in\mathbb{Q}:q<r\}$ es una cortadura.

| Paso del libro | Qué hace la animación | Qué debe poder explicar el lector |
| --- | --- | --- |
| Definición 4.1 | Muestra una selección de racionales como marcas ordenadas, sin trazar una recta continua debajo. Agrupa las dos partes de la primera condición. | Se trabaja con el orden de los racionales. La prueba tiene tres condiciones y cuatro comprobaciones. |
| Conjunto no vacío y distinto de $\mathbb{Q}$ | Desplaza juntos el cero y el uno hasta que el uno coincida con $r$. Señala después el extremo excluido. | Sumar $r-1$ conserva el orden. Así, $r-1$ pertenece al conjunto y $r$ queda fuera. |
| Cierre hacia abajo | Conserva $p<r$ y sitúa $q$ a la izquierda de $p$. Destaca los dos tramos que justifican la transitividad. | De $q<p$ y $p<r$ se deduce $q<r$. |
| Ausencia de máximo | Para un $p<r$ arbitrario, construye el racional $m=(p+r)/2$. Destaca por separado $m<r$ y $p<m$. | La primera desigualdad asegura la pertenencia de $m$. La segunda descarta a $p$ como máximo. |
| Ejemplo y ampliación | Fija $r=1$. Parte de $9/10$, obtiene $19/20$ y luego $39/40$. Duplica la escala alrededor de $r$. El punto medio ocupa en pantalla el lugar anterior de $p$. | Como $2(r-m)=r-p$, la construcción puede repetirse. La prueba general ya explica por qué funciona en cada paso. |
| Comparación final | Alinea las dos figuras. Cambia únicamente la inclusión de $r$ y vuelve a comprobar las condiciones para $q\le r$. | Ahora $r$ es el máximo. El intento de superarlo por el mismo procedimiento da $(r+r)/2=r$. |

El círculo hueco indica que $r$ queda excluido. **La construcción del punto medio demuestra que no hay máximo.** Esta distinción debe quedar clara aunque el espectador escuche el razonamiento sin mirar la figura.

La proposición 4.3 ofrece un cierre natural. ¿Puede haber una cortadura que ningún racional produzca? La figura puede sugerir la pregunta. La ausencia de una marca en una muestra finita jamás bastaría para responderla.

## 4. Aplicar la identidad de Matemática Abierta

- Usa la apertura oficial una sola vez en la pieza autónoma. En la cabecera, conserva el emblema a², la obra y la referencia al resultado. Si la lectura forma parte de una clase, basta la apertura de la clase.
- Reserva un lugar estable para el pasaje leído, otro para la construcción y, cuando haga falta, una franja para las comprobaciones. En la glosa, la figura puede ocupar el espacio del párrafo. Al retomar el texto, devuelve al lector su punto de lectura.
- Usa Lora para títulos, DM Sans para el texto, DM Mono para las etiquetas y `MathTex` para las fórmulas. Conserva la jerarquía y los símbolos matemáticos del original. Si un párrafo no cabe, divídelo en unidades de sentido.
- Usa fondo `#0B1725`, texto `#F7F4E9` y gris secundario `#AABFD2`. Los acentos de la pizarra son azul `#90BDFF`, menta `#69E6C3`, dorado `#FFD078` y coral `#FF927D`. Mantén estable el significado de cada color dentro de la prueba y refuérzalo con signos, formas o rótulos.
- Toma como referencias de implementación la [pizarra de MA](https://github.com/lachenmann/matematica-abierta/blob/5d233bb78b96578def1212d003838c27a1a929e1/audiovisual/ejercicios/calculo-i/02/pizarra.py), los [recursos de identidad](https://github.com/lachenmann/matematica-abierta/tree/5d233bb78b96578def1212d003838c27a1a929e1/audiovisual/ejercicios/recursos) y el [montaje de la apertura y su atribución musical](https://github.com/lachenmann/matematica-abierta/blob/5d233bb78b96578def1212d003838c27a1a929e1/audiovisual/ejercicios/produccion/montaje.py). Adapta la cabecera y el avance a la obra que se lee.

## 5. Voz, sincronización y control final

El piloto de la proposición 4.2 sirve de referencia pedagógica. La elección de voz se registra por producción.

- En una adaptación exclusivamente visual, conserva la narración y las pausas originales.
- Para una locución nueva, usa la voz aprobada para el episodio y vuelve a ajustar las entradas, las pausas y los subtítulos a las tomas definitivas. Si el encargo pide la voz sintética de la serie de desigualdades, el perfil de referencia es `MA-Voz-Ejercicios-C`.

Conserva el guion cotejado, el plan visual, las fuentes Manim, los tiempos y los subtítulos junto con la referencia al audio definitivo. Aplica el [protocolo de producción](../manim/AUDIOVISUAL_PRODUCTION_PROTOCOL.md) y documenta la revisión en `QA_FINAL.md` con la [plantilla de auditoría](../manim/QA_FINAL_TEMPLATE.md).

Revisa el MP4 completo con sonido. Comprueba también las transiciones críticas a resolución final y la composición con los subtítulos activados. Antes de cerrar, coteja de nuevo la lectura con el libro y verifica que cada marca de avance coincida con una conclusión justificada. La [plantilla de trabajo](PLANTILLA.md) recoge estas comprobaciones.
