## 5.6. Qué hemos construido {#sec-ta-5-6}

Al comenzar el capítulo buscábamos cómo describir una frontera para la que faltaba un racional. Ahora podemos situarla entre dos racionales conocidos. Recordemos que

$$
\left(\frac75\right)^2=\frac{49}{25}<2,
\qquad
\left(\frac{10}{7}\right)^2=\frac{100}{49}>2.
$$

Así, $7/5$ pertenece a $\alpha_2$ y $10/7$ queda fuera de ella. En el orden de las cortaduras esto se traduce en las inclusiones estrictas

$$
\boxed{\delta_{7/5}\subsetneq\alpha_2
\subsetneq\delta_{10/7}.}
$$

En efecto, por clausura inferior, $\alpha_2$ contiene a todos los racionales menores que $7/5$. Contiene además al propio $7/5$, que no pertenece a $\delta_{7/5}$. En el otro extremo, cada elemento de $\alpha_2$ es menor que $10/7$, pues este racional es exterior a la cortadura. La segunda inclusión también es estricta, ya que por 5.3.3 ninguna sección racional coincide con $\alpha_2$.

La construcción se hizo dentro de $\mathcal P(\mathbb Q)$. Por separación reunimos en $\mathbb R_D$ los subconjuntos de $\mathbb Q$ que cumplen las cuatro condiciones de 5.1.1. La inclusión define allí el orden

$$
\alpha\leq_D\beta
\iff
\alpha\subseteq\beta.
$$

Para demostrar la totalidad de este orden distinguimos en 5.4.2 los casos en que una cortadura está incluida en la otra y en que hay un racional que pertenece solo a la primera. En el paso de la falta de inclusión a la existencia de ese racional interviene la lógica clásica. No hubo que escoger a la vez un racional para cada par de cortaduras.

La aplicación $\iota_D(q)=\delta_q$ sitúa en este conjunto una copia de los racionales. Es inyectiva y, para cualesquiera $p,q\in\mathbb Q$, se cumple

$$
\begin{aligned}
p\leq q &\iff \iota_D(p)\leq_D\iota_D(q),\\
p<q &\iff \iota_D(p)<_D\iota_D(q).
\end{aligned}
$$

Para estas comparaciones basta el orden racional. El ejemplo inicial nos da ahora un elemento concreto de $\mathbb R_D$ que queda fuera de la imagen de $\iota_D$. Hemos obtenido una extensión ordenada propia de $\mathbb Q$.

**Alcance del cálculo.** Si se dan fracciones que representan a $r$ y a $q$, podemos decidir si $r\in\delta_q$. Con una fracción que represente a $r$ también podemos decidir si $r\in\alpha_2$. En ambos casos se conserva la respuesta al cambiar las fracciones por otras equivalentes. Saber que dos cortaduras cualesquiera son comparables deja abierta una pregunta distinta. ¿Con qué datos y por qué procedimiento podríamos decidir cuál de las dos está incluida en la otra?

**Nota de verificación.** La certificación fundacional de las quince entradas de este capítulo ([Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1)–[Corolario 5.5.4](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-4)) figura en TA-LEAN-0004 y en el registro histórico de verificación. El [cotejo de las declaraciones de Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/CIERRE-C05.md) identifica las pruebas de corrección de ambos procedimientos de pertenencia cuando se suministran los datos fraccionarios.
