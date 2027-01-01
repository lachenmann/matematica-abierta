# Guiones de ejercicios resueltos

Forma canónica de los guiones para los videos de ejercicios resueltos y de ejercicios de prueba.

[Prompt de producción para Codex, Claude y Gemini](PROMPT-PRODUCCION.md) · [Índice audiovisual](../README.md) · [Registro de videos](../publicaciones/README.md)

Los casos de referencia son [Tres desigualdades](https://youtu.be/WIABPLciexw) (08) e [Interior, frontera y puntos de acumulación](https://youtu.be/PY2cZ8_oYv0) (09), y los guiones de los ejercicios 10, «El límite de una sucesión», y 11, «Sucesiones por recurrencia».

## La idea

El guion es un texto corrido que se puede leer de principio a fin sin ver las imágenes. Cuenta cómo se llega a una solución: qué se mira primero, por qué se da cada paso y qué se aprende al terminar. Una lista de fórmulas leídas en voz alta no cumple esa función.

Cada video desarrolla una sola idea a través de tres ejercicios. En el 08 es restar, factorizar y mirar los signos. En el 10, el límite como un juego entre una tolerancia y un umbral. La idea se presenta en la apertura, trabaja en los ejercicios y se recoge en el cierre.

## Las partes

| Parte | Qué hace | Ejemplo |
| --- | --- | --- |
| **Apertura** | Explica por qué el tema importa en matemáticas y qué permite hacer. Dice qué se hará hoy. Sin ejemplos prácticos, salvo que el tema los pida. | El límite, la continuidad y el supremo se definen con desigualdades: sin ellas no hay cálculo (maratón de desigualdades) |
| **Repaso** | Fija los nombres y la notación, y reúne solo lo que los ejercicios van a usar. | «La distancia que tú me pides se llama tolerancia» (10) |
| **Ejercicio 1** | Aplica la idea de la forma más directa. | La lista del comienzo resulta ser (3n + 1)/(n + 2) (10) |
| **Ejercicio 2** | Lleva la misma idea a un caso que no se le parece, y la muestra también en un dibujo. | El cuadrado de lado n + 3 al que le falta la esquina (10) |
| **Ejercicio 3** | Pone la idea a prueba: un contraejemplo, un error frecuente o un caso en que falla. | Un límite que nunca existió (11) |
| **Cierre** | Dice en dos o tres frases qué tenían en común los ejercicios. | «Nos bastó una sola tolerancia que nadie pudiera cumplir» (10) |
| **Desafío** | Deja una pregunta que se responde con lo visto y da una pista. Su solución va en la ficha. | La misma sucesión, pero comenzando en 11 (11) |

El orden es estable. La cantidad de ejercicios puede cambiar si el tema lo pide. La duración habitual está entre ocho y diez minutos.

## Cómo se cuenta una solución

1. **Enunciado y pausa.** Se dice el problema completo, se invita a detener el video y se dejan unos tres segundos con el enunciado en pantalla.
2. **El motivo antes del cálculo.** Primero se dice qué se busca o por qué conviene un paso; después se hace.
3. **El cálculo, en palabras.** La voz cuenta lo que ocurre («los términos con n se cancelan») y la pantalla muestra el álgebra completa.
4. **La justificación a la vista.** Toda hipótesis se nombra en el momento en que se usa. Los ejemplos numéricos sirven para conjeturar, y se dice que no demuestran.
5. **El sentido del resultado.** Al terminar se vuelve al dibujo, a los números del comienzo o a la pregunta: dónde se usó la hipótesis, qué habría fallado sin ella.

## La voz del texto

- Frases completas, unidas entre sí. Un párrafo por cada paso del razonamiento, sin viñetas ni rótulos leídos.
- Trato de tú y primera persona del plural: «detén el video e inténtalo», «ahora lo demostramos».
- Palabras corrientes junto a las técnicas. El término exacto llega después de la imagen que lo explica: un techo y luego una cota superior; una lupa y luego un entorno.
- Las imágenes son matemáticas: la recta, un gráfico, una figura, una distancia. Se evitan las historias y los objetos cotidianos.
- Las preguntas son reales: el guion las responde, o las deja como desafío.
- Sin elogios al espectador, promesas de facilidad ni frases de relleno.
- Las palabras y la notación son las del libro del curso. Si el video usa otra convención, por ejemplo n ≥ 1, se indica en el enunciado.

## Los ejercicios

Los ejercicios son propios. Pueden partir de un concepto visto en guías, pruebas o libros, con otros datos y otra situación, de modo que enseñen lo mismo sin repetir el enunciado. Si uno se toma tal cual o conserva lo esencial de su fuente, el crédito va en la descripción. Los métodos históricos se nombran en la voz.

Antes de presentar el guion se comprueban todos los cálculos, los valores numéricos, los casos de borde y la solución del desafío.

## El documento de guion

Se escribe para que se pueda leer y corregir con comodidad:

- título del video y una frase sobre su tema;
- un apartado por cada parte, con la voz en texto corrido;
- después de cada párrafo que lo necesite, una línea en cursiva que empieza con «En pantalla:» y describe lo que se ve;
- la solución del desafío, para la ficha;
- la pregunta inicial de la descripción, la lectura complementaria y los créditos.

Alevi aprueba este documento antes de producir la voz o la animación. Después de esa aprobación, el texto no se cambia sin consultarle.

### Plantilla

```markdown
## Ejercicios NN: tema
Título: Tema – Cálculo I · Ejercicios resueltos NN

### Apertura
[Por qué importa el tema en matemáticas, qué permite hacer y qué se hará hoy.]
*En pantalla: …*

### Repaso
[Los nombres y resultados que se van a usar.]

### Ejercicio 1: nombre descriptivo
[Enunciado e invitación a intentarlo.]
*En pantalla: enunciado. Pausa de tres segundos.*
[Solución contada: motivo, cálculo, justificación, sentido.]

### Ejercicio 2: nombre descriptivo
### Ejercicio 3: nombre descriptivo

### Cierre y desafío
### Solución del desafío, para la ficha
### Textos para la descripción
```

## Del documento a la voz

El texto aprobado se divide en tomas, sin cambiar sus palabras.

La elección de voz ya está aprobada. Sigue el [prompt de producción](PROMPT-PRODUCCION.md) al iniciar o retomar un ejercicio. Con el guion aprobado, usa la voz 17 directamente, sin solicitar una grabación al autor.

- Cada toma dura menos de 18 segundos y termina en una pausa natural del razonamiento.
- La forma hablada escribe los números y los símbolos en palabras; el subtítulo conserva la notación matemática. Las dos tienen las mismas frases.
- Pausas orientativas: de 0,5 a 1 segundo entre tomas, de 1 a 1,5 al cerrar un paso, cerca de 2 al cambiar de parte y algo más de 3 después de un enunciado.
- La [voz oficial de los ejercicios](voz/README.md) es la **17** (`MA-VOICE-EJERCICIOS-17` **v2.0.0**). Para narrar nuevos ejercicios resueltos y de prueba, usa los [parámetros del perfil](voz/perfil/perfil.json) y registra la versión junto a la toma. Las publicaciones anteriores conservan su narración original.

La imagen sigue el principio MA-M01: cada fórmula entra cuando la voz la nombra, y el movimiento muestra una relación matemática.

Las expresiones matemáticas se dibujan en pantalla, trazo a trazo, con `Write` en Manim. No aparecen de golpe ni con un fundido (`FadeIn`). Cuando una expresión nace de otra, se transforma a partir de ella, y se dibuja solo lo nuevo.

## Revisión antes de pedir la aprobación

- [ ] El texto se entiende leído en voz alta, sin mirar la pantalla.
- [ ] Se puede decir en una frase cuál es la idea del video, y los tres ejercicios la usan.
- [ ] La apertura da un motivo matemático y no recurre a ejemplos prácticos.
- [ ] Cada paso tiene su motivo, y cada hipótesis se nombra donde se usa.
- [ ] El tercer ejercicio muestra un límite de la idea, un error o una excepción.
- [ ] La matemática está comprobada, con los casos de borde y el desafío.
- [ ] Los ejercicios son propios o llevan su crédito.
- [ ] El vocabulario coincide con el del libro.
