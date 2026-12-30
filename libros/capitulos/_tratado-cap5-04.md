## 5.4. El orden de Dedekind {#sec-ta-5-4}

Al comparar dos cortaduras podemos preguntar qué racionales admite cada una. Si todo racional de la primera pertenece también a la segunda, el segmento inferior que describe la primera queda contenido en el que describe la segunda. Tomaremos esta inclusión como criterio de orden.

### Definición 5.4.1 — Orden de Dedekind {#ta-i-5-4-1}

Para $\alpha,\beta\in\mathbb R_D$ definimos

$$
\boxed{
\alpha\leq_D\beta
\quad\Longleftrightarrow\quad
\alpha\subseteq\beta.
}
$$

Llamaremos **orden de Dedekind** a esta relación. Para formarla como conjunto, separamos en $\mathbb R_D\times\mathbb R_D$ los pares $\langle\alpha,\beta\rangle$ para los que todo elemento de $\alpha$ pertenece a $\beta$.

En la familia de todos los subconjuntos de $\mathbb Q$ hay pares incomparables por inclusión. Por ejemplo, como $0_{\mathbb Q}\ne1_{\mathbb Q}$, ninguno de los conjuntos $\{0_{\mathbb Q}\}$ y $\{1_{\mathbb Q}\}$ está contenido en el otro. ¿Qué impide que ocurra lo mismo entre dos cortaduras?

### Teorema 5.4.2 — La inclusión ordena totalmente las cortaduras {#ta-i-5-4-2}

La relación $\leq_D$ es un orden total sobre $\mathbb R_D$.

**Demostración.**

Cada cortadura está contenida en sí misma. Si $\alpha\subseteq\beta$ y $\beta\subseteq\gamma$, todo elemento de $\alpha$ pertenece a $\beta$ y por tanto a $\gamma$. Tenemos así la reflexividad y la transitividad. Por [Teorema 0.2.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-4), de $\alpha\subseteq\beta$ y $\beta\subseteq\alpha$ se sigue $\alpha=\beta$. Esto prueba la antisimetría.

**Qué nos dice un solo racional.** Sean $\alpha,\beta\in\mathbb R_D$. Supongamos que conocemos un racional $a\in\alpha$ tal que $a\notin\beta$. Veremos que

$$
a\in\alpha\setminus\beta
\quad\Longrightarrow\quad
\beta\subseteq\alpha.
$$

Sea $b\in\beta$. Por la tricotomía racional de [3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales), se cumple exactamente una de las relaciones

$$
b<a,\qquad b=a,\qquad a<b.
$$

La igualdad daría $a\in\beta$. Si $a<b$, la clausura inferior de $\beta$ daría también $a\in\beta$. Solo queda $b<a$. Ahora bien, $a\in\alpha$, de modo que la clausura inferior de $\alpha$ da $b\in\alpha$. Como $b$ era arbitrario, $\beta\subseteq\alpha$.

**Comparación de dos cortaduras arbitrarias.** Aplicamos el tercero excluido a la afirmación $\alpha\subseteq\beta$. Si se cumple, tenemos $\alpha\leq_D\beta$.

Supongamos que $\alpha\not\subseteq\beta$. Para aplicar el argumento anterior necesitamos un elemento de $\alpha\setminus\beta$. Si no hubiera ninguno, para cada $a\in\alpha$ sería imposible que $a\notin\beta$. Por lógica clásica tendríamos $a\in\beta$ y, por tanto, $\alpha\subseteq\beta$, contra lo supuesto. Concluimos clásicamente que existe tal elemento. Por lo ya probado, $\beta\leq_D\alpha$.

En ambos casos obtenemos la disyunción

$$
\boxed{
\alpha\leq_D\beta
\quad\text{o}\quad
\beta\leq_D\alpha.
}
$$

Junto con las tres propiedades anteriores, esto prueba que el orden es total. ∎

La clausura inferior se usó dos veces, una en cada cortadura. Bastó esta propiedad para que un solo racional de $\alpha\setminus\beta$ determinara la inclusión inversa. La ausencia de máximo no intervino.

> **Nota fundacional.** El argumento que parte de un testigo de la diferencia se apoya en la tricotomía de los racionales. La prueba de la comparabilidad de dos cortaduras arbitrarias usa además la lógica clásica al distinguir los casos de inclusión y al obtener el testigo si falla la inclusión. La posibilidad de comparar dos racionales dados por sus fracciones no suministra por sí sola un procedimiento para decidir la inclusión o la igualdad de dos cortaduras arbitrarias.

### Corolario 5.4.3 — El orden estricto es inclusión propia {#ta-i-5-4-3}

Para $\alpha,\beta\in\mathbb R_D$ se tiene

$$
\boxed{
\alpha<_D\beta
\quad\Longleftrightarrow\quad
\alpha\subsetneq\beta.
}
$$

**Demostración.**

De [Teorema 5.4.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-2) basta tomar las tres propiedades de orden parcial. Por la definición de orden estricto asociado ([Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto)),

$$
\alpha<_D\beta
\quad\Longleftrightarrow\quad
\alpha\leq_D\beta\ \land\ \alpha\ne\beta.
$$

Por [Definición 5.4.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-1), el lado derecho equivale a

$$
\alpha\subseteq\beta\ \land\ \alpha\ne\beta.
$$

Esta es la definición de $\alpha\subsetneq\beta$ adoptada en [0.2.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-subconjunto). ∎

También podemos caracterizar la inclusión propia mediante

$$
\alpha\subseteq\beta
\quad\text{y}\quad
\beta\not\subseteq\alpha.
$$

En efecto, dada la primera inclusión, la inversa implicaría la igualdad por doble inclusión. Recíprocamente, si falla la inclusión inversa, la igualdad es imposible.

> **Nota lógica.** Ni el corolario ni esta última caracterización requieren la parte de [Teorema 5.4.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-2) que establece la totalidad. Tampoco se ha necesitado obtener un elemento de $\beta\setminus\alpha$ a partir de la negación de la inclusión inversa.

Queda por comprobar que, al comparar las secciones inferiores de dos racionales por inclusión, recuperamos precisamente el orden que ya teníamos en $\mathbb Q$.

Un testigo del fallo de $\alpha\subseteq\beta$ es un racional $r\in\alpha$ con $r\notin\beta$. Si solo conocemos la negación de la inclusión, el paso a ese testigo usa la negación clásica del cuantificador universal.

*Consulta* · [orden de Dedekind](../otros/tratado-de-analisis-glosario.md#gl-orden-dedekind)

[Demostraciones de §5.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C05.md#s5-4)
