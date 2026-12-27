---
project: matematica-abierta
artifact: formulas-en-manim-para-divulgacion
version: '1.0'
status: canonico
approved: 2026-12-26
---

# Fórmulas en Manim para divulgación

**Criterio canónico de Matemática Abierta · Versión 1.0 · 26 de diciembre de 2026**

**En todos los videos de divulgación de MA, cada fórmula matemática que se presenta al público se dibuja progresivamente con Manim, en sincronía con la locución.** La regla vale para una expresión que aparece unos segundos dentro de un relato, para un ejemplo y para cada paso de una demostración.

La acuarela se reserva para las escenas narrativas. Si la historia nos lleva a una tablilla o a una pizarra, se deja libre el espacio de escritura y se compone allí la animación de Manim. Un facsímil se conserva íntegro como testimonio. Cuando se explica una fórmula del documento, se vuelve a trazar con Manim junto a la fuente o en el plano siguiente.

## Del guion a la pantalla

1. **Guion.** Anotar qué frase de la locución introduce cada expresión y qué necesita ver el espectador para seguirla. Marcar también el instante en que puede conocer el resultado.
2. **Escritura.** Componer la matemática con `MathTex` y dibujarla por unidades de sentido con `Write` o un trazado equivalente de Manim. Una captura, una fórmula pintada en la acuarela o un fundido de la expresión completa dejan fuera el proceso de escritura.
3. **Transformación.** Mostrar un cambio matemático por vez. Mantener a la vista las hipótesis que lo justifican. Conservar los términos que permanecen y hacer visible qué se sustituye, se cancela o se agrupa.
4. **Ritmo.** Ajustar el trazo a la voz definitiva. Si el narrador hace una pregunta, dejar tiempo para pensar antes de dibujar la respuesta. Al completar un paso, mantenerlo quieto el tiempo necesario para leerlo.

## Ejemplo de guion

Al preguntar si el cuadrado de un número impar puede ser par, conviene dejar que el público intente responder. Después, la voz y la imagen pueden avanzar juntas.

| Locución | Qué dibuja Manim |
| --- | --- |
| «Llamemos ka a un entero cualquiera.» | Escribir $k\in\mathbb{Z}$ y mantenerlo visible. |
| «Si lo duplicamos y le sumamos uno, obtenemos un número impar.» | Trazar $2k$ con «duplicamos» y añadir $+1$ al oír «le sumamos uno». |
| «Veamos qué ocurre al elevarlo al cuadrado.» | Rodear la expresión con paréntesis y añadir el exponente para obtener $(2k+1)^2$. |
| «Al desarrollar el cuadrado obtenemos cuatro ka al cuadrado, más cuatro ka, más uno.» | Añadir el signo igual y escribir $4k^2+4k+1$ en tres grupos, al nombrarlos. |
| «Saquemos un dos como factor común de los dos primeros términos. ¿Reconocen ahora la forma que tenía el número al principio?» | Agrupar los dos primeros términos en $2(2k^2+2k)$, conservar el $+1$ en su sitio y hacer una pausa. |
| «Volvemos a tener el doble de un entero más uno. Así que el cuadrado también es impar.» | Destacar el entero entre paréntesis y después el $+1$ en $2(2k^2+2k)+1$. Mantener la igualdad para que se reconozca por qué el cuadrado es impar. |

## Revisión antes de publicar

Reproducir el montaje completo con la locución definitiva. Si una fórmula aparece de golpe o se adelanta a la explicación, corregir la escena y volver a verla antes de publicar.

- [ ] Cada fórmula, incluidas las que aparecen durante el relato, se dibuja con Manim.
- [ ] La entrada de cada grupo de símbolos y cada transformación coinciden con la frase que les da sentido.
- [ ] El espectador tiene tiempo para pensar las preguntas y leer las expresiones completas.
- [ ] Las hipótesis siguen visibles mientras se usan. Los signos, exponentes y fracciones se distinguen con los subtítulos activados.

[Índice audiovisual](../README.md) · [Narración y demostración](narracion.md) · [Cinemáticas en acuarela](../cinematicas-de-divulgacion/README.md) · [Publicación](../publicaciones/README.md)
