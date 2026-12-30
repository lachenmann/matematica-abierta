## 0.7. Órdenes {#sec-ta-0-7}

Para hablar de intervalos, de monotonía o de cotas necesitamos comparar los elementos de un conjunto. La inclusión ofrece ya un ejemplo. Dados dos subconjuntos de un mismo conjunto, cabe preguntar si el primero está contenido en el segundo o si el segundo está contenido en el primero. Si $a$ y $b$ son dos elementos distintos del conjunto de partida, ninguno de los conjuntos $\{a\}$ y $\{b\}$ contiene al otro, pues $a\notin\{b\}$ y $b\notin\{a\}$.

¿Qué propiedades de una relación permiten ordenar los elementos de un conjunto? ¿Cuándo son comparables dos elementos cualesquiera? Estas preguntas pueden plantearse antes de construir los sistemas numéricos. En cada uno de ellos tendremos que definir la relación de orden y demostrar que satisface las propiedades exigidas.

### Definición 0.7.1 — Preorden, orden parcial y orden total {#ta-preorden-orden-parcial-total}

Sea $\leq$ una relación sobre un conjunto $A$. Escribimos $a\leq b$ cuando el par $\langle a,b\rangle$ pertenece a esa relación.

- $\leq$ es un preorden si es reflexiva y transitiva.
- $\leq$ es un orden parcial si es reflexiva, antisimétrica y transitiva.
- $\leq$ es un orden total si es un orden parcial y, además, para cualesquiera $a,b\in A$,

$$
a\leq b
\quad\text{o}\quad
b\leq a.
$$

En cada caso diremos que $A$ está preordenado, parcialmente ordenado o totalmente ordenado por $\leq$. Denotaremos por $(A,\leq)$ la estructura formada por el conjunto y la relación.

### Definición 0.7.2 — Orden estricto asociado {#ta-orden-estricto}

Sea $\leq$ un orden parcial sobre $A$. Para $a,b\in A$ definimos

$$
a<b
\quad\Longleftrightarrow\quad
(a\leq b\ \text{y}\ a\neq b).
$$

La relación $<$ se denomina *orden estricto asociado* a $\leq$. Se obtiene por separación en la relación $\leq$ al conservar los pares cuyas componentes son distintas.

### Proposición 0.7.3 — Propiedades del orden estricto asociado {#ta-propiedades-orden-estricto}

Si $\leq$ es un orden parcial sobre $A$, la relación $<$ es irreflexiva y transitiva. La irreflexividad significa que ningún elemento $a\in A$ satisface $a<a$.

Si el orden es total, para cualesquiera $a,b\in A$ se cumple exactamente una de las tres alternativas

$$
a<b,
\qquad
a=b,
\qquad
b<a.
$$

**Demostración.**

La relación es irreflexiva porque $a<a$ exigiría que $a\neq a$.

Para probar la transitividad, supongamos que $a<b$ y $b<c$. De $a\leq b$ y $b\leq c$ se sigue $a\leq c$. Si $a=c$, tendríamos $a\leq b$ y $b\leq a$. La antisimetría daría $a=b$, en contradicción con $a<b$. Por tanto, $a\neq c$ y así $a<c$.

Supongamos ahora que el orden es total y sean $a,b\in A$. Por el principio del tercero excluido, $a=b$ o $a\neq b$. En el primer caso se cumple la alternativa central y quedan excluidas las dos desigualdades estrictas. En el segundo, la totalidad del orden da $a\leq b$ o $b\leq a$, de donde $a<b$ o $b<a$. Estas dos posibilidades se excluyen entre sí, pues de ambas se seguiría $a=b$ por antisimetría. ∎

### Definición 0.7.4 — Cotas superiores e inferiores {#ta-cotas}

Sea $(A,\leq)$ un conjunto parcialmente ordenado y sea $S\subseteq A$.

Un elemento $u\in A$ es una cota superior de $S$ si

$$
\forall s\in S,\quad s\leq u.
$$

Un elemento $\ell\in A$ es una cota inferior de $S$ si

$$
\forall s\in S,\quad \ell\leq s.
$$

Diremos que $S$ está *acotado superiormente* si tiene alguna cota superior y *acotado inferiormente* si tiene alguna cota inferior.

Las cotas se buscan en $A$ y pueden quedar fuera de $S$. Por ejemplo, todo elemento de $A$ es a la vez cota superior y cota inferior del conjunto vacío, pues en él no hay ningún elemento que pueda contradecir una de las dos condiciones.

### Definición 0.7.5 — Máximo y mínimo {#ta-maximo-minimo}

Sea $(A,\leq)$ un conjunto parcialmente ordenado y sea $S\subseteq A$.

Un elemento $m\in S$ es un máximo de $S$ si

$$
\forall s\in S,\quad s\leq m.
$$

Un elemento $n\in S$ es un mínimo de $S$ si

$$
\forall s\in S,\quad n\leq s.
$$

Así, un máximo es una cota superior que pertenece a $S$, y un mínimo es una cota inferior que pertenece a $S$. En particular, el conjunto vacío carece de máximo y de mínimo.

### Proposición 0.7.6 — Unicidad de máximo y mínimo {#ta-unicidad-maximo-minimo}

Un subconjunto de un conjunto parcialmente ordenado tiene a lo sumo un máximo y a lo sumo un mínimo.

**Demostración.**

Sean $m,m'$ dos máximos de $S$. Como $m'\in S$ y $m$ es máximo, $m'\leq m$. Como $m\in S$ y $m'$ es máximo, $m\leq m'$. Por antisimetría, $m=m'$.

Si $n,n'$ son mínimos de $S$, la pertenencia de $n'$ a $S$ da $n\leq n'$, y la de $n$ da $n'\leq n$. De nuevo por antisimetría, $n=n'$. ∎

Una vez probada la existencia de un máximo o de un mínimo, podemos hablar del máximo o del mínimo de $S$.

### Definición 0.7.7 — Supremo e ínfimo {#ta-supremo-infimo}

Sea $(A,\leq)$ un conjunto parcialmente ordenado y sea $S\subseteq A$.

Un elemento $u\in A$ es un supremo de $S$ si es cota superior de $S$ y, para toda cota superior $v$ de $S$, se cumple

$$
u\leq v.
$$

Un elemento $\ell\in A$ es un ínfimo de $S$ si es cota inferior de $S$ y, para toda cota inferior $v$ de $S$, se cumple

$$
v\leq \ell.
$$

El supremo se busca, pues, entre las cotas superiores de $S$ y ha de ser la menor de ellas. El ínfimo ha de ser la mayor de las cotas inferiores. En ninguno de los dos casos se exige la pertenencia a $S$.

¿Tiene supremo todo subconjunto no vacío y acotado superiormente? En el capítulo 4 estudiaremos esta pregunta para los cuerpos ordenados.

### Proposición 0.7.8 — Unicidad de supremo e ínfimo {#ta-unicidad-supremo-infimo}

Sea $S$ un subconjunto de un conjunto parcialmente ordenado $(A,\leq)$. Si $S$ posee supremo, este es único. Si posee ínfimo, este es único.

**Demostración.**

Sean $u$ y $u'$ dos supremos de $S$. Como $u'$ es una cota superior y $u$ es la menor cota superior,

$$
u\leq u'.
$$

Simétricamente,

$$
u'\leq u.
$$

Por antisimetría, $u=u'$.

Si $\ell$ y $\ell'$ son ínfimos de $S$, cada uno de ellos es una cota inferior. Como $\ell$ es la mayor de las cotas inferiores, $\ell'\leq\ell$. Por la misma razón, $\ell\leq\ell'$. La antisimetría da $\ell=\ell'$. ∎

### Corolario 0.7.9 — Notación legítima para supremo e ínfimo {#ta-notacion-sup-inf}

Cuando se haya demostrado que $S$ posee supremo, escribiremos

$$
\sup S
$$

para ese único elemento. Cuando se haya demostrado que posee ínfimo, escribiremos

$$
\inf S.
$$

Estas notaciones presuponen que se ha fijado el conjunto ordenado en el que se buscan las cotas y que se ha probado la existencia del extremo correspondiente.

*Consulta* · [preorden](../otros/tratado-de-analisis-glosario.md#gl-preorden) · [orden parcial](../otros/tratado-de-analisis-glosario.md#gl-orden-parcial) · [orden total](../otros/tratado-de-analisis-glosario.md#gl-orden-total) · [orden estricto](../otros/tratado-de-analisis-glosario.md#gl-orden-estricto) · [cota superior](../otros/tratado-de-analisis-glosario.md#gl-cota-superior) · [cota inferior](../otros/tratado-de-analisis-glosario.md#gl-cota-inferior) · [acotado superiormente](../otros/tratado-de-analisis-glosario.md#gl-acotado-superiormente) · [acotado inferiormente](../otros/tratado-de-analisis-glosario.md#gl-acotado-inferiormente) · [máximo](../otros/tratado-de-analisis-glosario.md#gl-maximo) · [mínimo](../otros/tratado-de-analisis-glosario.md#gl-minimo) · [supremo](../otros/tratado-de-analisis-glosario.md#gl-supremo) · [ínfimo](../otros/tratado-de-analisis-glosario.md#gl-infimo)

[Demostraciones de §0.7 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C00.md#s0-7)
