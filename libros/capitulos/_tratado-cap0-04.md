## 0.4. Relaciones {#sec-ta-0-4}

Una vez formado el producto $A\times B$, podemos precisar qué pares de elementos de $A$ y $B$ están relacionados. Basta indicar un subconjunto de ese producto. Con esta misma definición estudiaremos las relaciones de equivalencia, los grafos de las funciones y las relaciones de orden.

### Definición 0.4.1 — Relación binaria {#ta-relacion-binaria}

Dados dos conjuntos $A$ y $B$, una relación binaria de $A$ en $B$ es un conjunto

$$
R\subseteq A\times B.
$$

Cuando $A=B$, diremos simplemente que $R$ es una relación sobre $A$.

Escribiremos

$$
aRb
$$

como abreviatura de

$$
\langle a,b\rangle\in R.
$$

### Definición 0.4.2 — Dominio y recorrido de una relación {#ta-dominio-recorrido-relacion}

Si $R\subseteq A\times B$, definimos

$$
\operatorname{dom}R
:=
\{a\in A:\exists b\in B\;(aRb)\},
$$

y

$$
\operatorname{ran}R
:=
\{b\in B:\exists a\in A\;(aRb)\}.
$$

Escribiremos $\operatorname{ran}R$ para el recorrido de la relación $R$. En §0.6.9 introduciremos la notación $f[X]$ para la imagen de un subconjunto por una función.

### Definición 0.4.3 — Relación inversa {#ta-relacion-inversa}

Si $R\subseteq A\times B$, definimos

$$
R^{-1}
:=
\{\langle b,a\rangle\in B\times A:aRb\}.
$$

Esta escritura abrevia una separación sobre pares. Para expresar la condición que debe cumplir un elemento $p$ de $B\times A$, lo escribimos como $p=\langle b,a\rangle$ y exigimos que $aRb$. El teorema característico del par ordenado garantiza que las coordenadas quedan determinadas por $p$.

### Definición 0.4.4 — Composición de relaciones {#ta-composicion-relaciones}

Sean

$$
R\subseteq A\times B,
\qquad
S\subseteq B\times C.
$$

Definimos la composición de $S$ después de $R$ por

$$
S\circ R
:=
\{
\langle a,c\rangle\in A\times C:
\exists b\in B\;(aRb\land bSc)
\}.
$$

La composición se lee de derecha a izquierda. El elemento $b$ que enlaza $a$ con $c$ pertenece al conjunto intermedio $B$.

### Proposición 0.4.5 — Tipo de la inversa y de la composición {#ta-i-0-4-5}

Si $R\subseteq A\times B$ y $S\subseteq B\times C$, entonces

$$
R^{-1}\subseteq B\times A
$$

y

$$
S\circ R\subseteq A\times C.
$$

**Demostración.**

En [Definición 0.4.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-relacion-inversa) y [Definición 0.4.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-composicion-relaciones), cada relación se obtiene por separación dentro del producto cartesiano correspondiente. De ahí ambas inclusiones. ∎

### Definición 0.4.6 — Propiedades de una relación {#ta-propiedades-relacion}

Sea $R$ una relación sobre $A$. En las condiciones siguientes se entiende que las variables $a,b,c$ recorren $A$ y que las implicaciones han de valer para todos los valores de esas variables.

- $R$ es reflexiva si $\forall a\in A,\ aRa$.
- $R$ es simétrica si $aRb\Rightarrow bRa$.
- $R$ es antisimétrica si $(aRb\land bRa)\Rightarrow a=b$.
- $R$ es transitiva si $(aRb\land bRc)\Rightarrow aRc$.
- $R$ es total o conexa si para cualesquiera $a,b\in A$ se cumple $aRb$ o $bRa$, incluso cuando $a=b$.

### Definición 0.4.7 — Relación de equivalencia {#ta-relacion-equivalencia}

Una relación $\sim$ sobre $A$ es una relación de equivalencia si es reflexiva, simétrica y transitiva.

*Consulta* · [relación binaria](../otros/tratado-de-analisis-glosario.md#gl-relacion-binaria) · [dominio de una relación](../otros/tratado-de-analisis-glosario.md#gl-dominio-relacion) · [recorrido de una relación](../otros/tratado-de-analisis-glosario.md#gl-recorrido-relacion) · [relación inversa](../otros/tratado-de-analisis-glosario.md#gl-relacion-inversa) · [composición de relaciones](../otros/tratado-de-analisis-glosario.md#gl-composicion-relaciones) · [reflexividad](../otros/tratado-de-analisis-glosario.md#gl-reflexividad) · [simetría](../otros/tratado-de-analisis-glosario.md#gl-simetria) · [antisimetría](../otros/tratado-de-analisis-glosario.md#gl-antisimetria) · [transitividad](../otros/tratado-de-analisis-glosario.md#gl-transitividad) · [totalidad](../otros/tratado-de-analisis-glosario.md#gl-totalidad) · [relación de equivalencia](../otros/tratado-de-analisis-glosario.md#gl-relacion-equivalencia)

[Demostraciones de §0.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C00.md#s0-4)
