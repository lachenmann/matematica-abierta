## 5.1. Definición y existencia de las cortaduras {#sec-ta-5-1}

### Definición 5.1.1 — Cortadura de Dedekind {#ta-i-5-1-1}

Una **cortadura de Dedekind** es un subconjunto $\alpha\subseteq\mathbb Q$ que satisface las cuatro condiciones siguientes.

1. **No vaciedad.** Se cumple $\alpha\neq\varnothing$.
2. **Subconjunto propio.** Se cumple $\alpha\neq\mathbb Q$.
3. **Clausura inferior.** Si $r\in\alpha$ y $s\in\mathbb Q$ cumple $s<r$, entonces $s\in\alpha$.
4. **Ausencia de máximo.** Para cada $r\in\alpha$ existe $s\in\alpha$ tal que $r<s$.

Las dos últimas condiciones describen la forma del lado inferior. Con cada elemento han de pertenecerle todos los racionales menores, y siempre se ha de poder avanzar desde él hasta un elemento mayor sin salir del conjunto.

¿Por qué se necesitan las dos primeras condiciones? En el conjunto vacío la clausura inferior y la ausencia de máximo se cumplen vacuamente. Ambas parten de un elemento del conjunto. También $\mathbb Q$ las satisface, pues contiene a todo racional y, dado $r\in\mathbb Q$, tenemos $r<r+1_{\mathbb Q}$. Debemos excluir ambos extremos.

Conviene distinguir un máximo de una cota superior. Si $u\in\mathbb Q$ queda fuera de $\alpha$, entonces

$$
r<u\qquad\text{para todo }r\in\alpha.
$$

En efecto, $u=r$ daría $u\in\alpha$, y $u<r$ daría la misma conclusión por clausura inferior. Por tricotomía solo queda $r<u$. Así, cada racional exterior es una cota superior estricta de la cortadura. Un máximo tendría que pertenecer a ella, y la cuarta condición lo impide.

> **Nota fundacional.** Las condiciones $\alpha\neq\varnothing$ y $\alpha\neq\mathbb Q$ están formuladas negativamente. En lógica clásica podemos obtener de ellas dos testigos
>
> $$
> a\in\alpha,\qquad u\in\mathbb Q\setminus\alpha.
> $$
>
> En efecto, si ningún racional perteneciera a $\alpha$, tendríamos $\alpha=\varnothing$. Si ninguno quedara fuera, por tercero excluido aplicado a la pertenencia de cada racional tendríamos $\mathbb Q\subseteq\alpha$ y, por tanto, $\alpha=\mathbb Q$. En ambos casos pasamos clásicamente de la imposibilidad de que falte el testigo a su existencia. Cuando se dispone de los testigos desde el principio, las desigualdades de conjuntos se siguen directamente.
>
> La cuarta condición afirma que para cada $r\in\alpha$ existe un elemento mayor en $\alpha$. No pide una función que elija simultáneamente tales elementos. En particular, al formularla no se usa el axioma de elección.

En una cortadura $\alpha$ conviene distinguir los dos testigos que usaremos al acotar. Uno es un racional $p\in\alpha$. El otro es un racional $q\notin\alpha$. Para obtener el segundo a partir de $\alpha\ne\mathbb Q$ podemos razonar clásicamente por contradicción. Si todos los racionales pertenecieran a $\alpha$, tendríamos la igualdad excluida.

### Proposición 5.1.2 — Existencia del conjunto de todas las cortaduras {#ta-i-5-1-2}

Existe un conjunto cuyos elementos son exactamente las cortaduras de Dedekind de $\mathbb Q$.

**Demostración.**

Cada candidato es un subconjunto de $\mathbb Q$. El axioma del conjunto potencia proporciona, pues, un conjunto en el que se encuentran todos los candidatos, a saber, $\mathcal P(\mathbb Q)$.

Para $\alpha\in\mathcal P(\mathbb Q)$, escribamos $\Phi(\alpha)$ para la conjunción de las cuatro condiciones de 5.1.1. Las dos últimas se expresan mediante las fórmulas

$$
\begin{aligned}
&\forall r\in\alpha\;\forall s\in\mathbb Q\;
  (s<r\Rightarrow s\in\alpha),\\
&\forall r\in\alpha\;\exists s\in\alpha\;(r<s).
\end{aligned}
$$

El orden que figura en ambas es el de los racionales. Podemos, por tanto, formar por separación el conjunto

$$
\mathcal D:=\{\alpha\in\mathcal P(\mathbb Q):\Phi(\alpha)\}.
$$

Todo elemento de $\mathcal D$ es una cortadura por las condiciones impuestas. Recíprocamente, toda cortadura pertenece a $\mathcal P(\mathbb Q)$ y satisface $\Phi$, luego pertenece a $\mathcal D$. ∎

> **Nota fundacional.** La construcción determina exactamente qué conjuntos pertenecen a $\mathcal D$. Por sí sola no da un nombre finito a cada cortadura ni una enumeración efectiva de todas ellas. Tampoco proporciona un procedimiento uniforme para decidir si un racional dado pertenece a una cortadura arbitraria.

### Definición 5.1.3 — Conjunto subyacente del modelo de Dedekind {#ta-i-5-1-3}

Denotaremos por $\mathbb R_D$ el conjunto de todas las cortaduras de Dedekind,

$$
\boxed{\mathbb R_D:=\mathcal D.}
$$

Llamaremos **real de Dedekind** a cada uno de sus elementos. Por ahora solo disponemos del conjunto subyacente. Aún hemos de definir su orden y sus operaciones y demostrar que tiene la propiedad del supremo.

*Consulta* · [cortadura de Dedekind](../otros/tratado-de-analisis-glosario.md#gl-cortadura-dedekind) · [real de Dedekind](../otros/tratado-de-analisis-glosario.md#gl-real-dedekind)

[Demostraciones de §5.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C05.md#s5-1)
