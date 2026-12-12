## 0.5. Clases de equivalencia, particiones y cocientes {#sec-ta-0-5}

Un mismo objeto puede admitir varias representaciones. Para trabajar con todas ellas a la vez, fijamos una relación de equivalencia que exprese cuándo dos representaciones dan cuenta del mismo objeto. Reunimos entonces, en una sola clase, todas las representaciones equivalentes a una dada.

El paso de las representaciones al cociente se resume así.

$$
\text{representaciones}
\longrightarrow
\text{relación de equivalencia}
\longrightarrow
\text{clases}
\longrightarrow
\text{cociente}.
$$

Volveremos a encontrar este procedimiento al construir los enteros con pares de naturales, los racionales con pares de enteros cuyo segundo componente sea distinto de cero y los reales de Cauchy con sucesiones racionales de Cauchy. En cada caso podremos trabajar con la clase entera sin privilegiar a ninguno de sus representantes.

En toda esta sección, $\sim$ denota una relación de equivalencia sobre un conjunto $A$.

### Definición 0.5.1 — Clase de equivalencia {#ta-clase-equivalencia}

*Glosario: [clase de equivalencia](../otros/tratado-de-analisis-glosario.md#gl-clase-equivalencia) · [representante](../otros/tratado-de-analisis-glosario.md#gl-representante)*

Para $a\in A$, definimos la clase de equivalencia de $a$ por

$$
[a]_{\sim}
:=
\{x\in A:x\sim a\}.
$$

Cuando no haya riesgo de ambigüedad, escribiremos simplemente $[a]$.

### Proposición 0.5.2 — Existencia y pertenencia del representante {#ta-representante-clase}

*Glosario: [representante](../otros/tratado-de-analisis-glosario.md#gl-representante)*

Para todo $a\in A$, la clase $[a]$ es un conjunto, satisface $[a]\subseteq A$ y contiene a $a$.

**Demostración.**

La clase $[a]$ existe por separación en $A$ y, por construcción, es un subconjunto de $A$. Como $\sim$ es reflexiva, $a\sim a$. Por la definición 0.5.1, $a\in[a]$. ∎

### Lema 0.5.3 — Igualdad de clases {#ta-igualdad-clases}

*Glosario: [igualdad de clases](../otros/tratado-de-analisis-glosario.md#gl-igualdad-clases)*

Para $a,b\in A$,

$$
[a]=[b]
\quad\Longleftrightarrow\quad
a\sim b.
$$

**Demostración.**

Si $[a]=[b]$, la pertenencia $a\in[a]$ de la proposición 0.5.2 da $a\in[b]$. Por definición de $[b]$, $a\sim b$.

Recíprocamente, supongamos $a\sim b$. Si $x\in[a]$, entonces $x\sim a$. Por transitividad, $x\sim b$ y, por tanto, $x\in[b]$. Hemos obtenido $[a]\subseteq[b]$.

Por simetría, $b\sim a$, y el mismo argumento da $[b]\subseteq[a]$. Aplicando el teorema 0.2.4, $[a]=[b]$. ∎

### Proposición 0.5.4 — Clases iguales o disjuntas

Para $a,b\in A$, o bien $[a]=[b]$, o bien $[a]$ y $[b]$ son disjuntas.

**Demostración.**

Probemos primero que dos clases distintas son disjuntas. Supongamos $[a]\neq[b]$. Si algún $x$ perteneciera a $[a]\cap[b]$, tendríamos

$$
x\sim a,
\qquad
x\sim b.
$$

Por simetría, $a\sim x$ y, por transitividad, $a\sim b$. Del [lema 0.5.3](#ta-igualdad-clases) se seguiría $[a]=[b]$, en contradicción con la hipótesis. La intersección carece, pues, de elementos y por la unicidad del conjunto vacío es igual a $\varnothing$.

Por el principio del tercero excluido, $[a]=[b]$ o $[a]\neq[b]$. En este último caso, las clases son disjuntas por lo que acabamos de probar. ∎

### Definición 0.5.5 — Partición {#ta-particion}

*Glosario: [partición](../otros/tratado-de-analisis-glosario.md#gl-particion)*

Una partición de $A$ es un conjunto $\mathscr P$ de subconjuntos de $A$ que cumple las tres condiciones siguientes.

1. $\varnothing\notin\mathscr P$.
2. Si $C,D\in\mathscr P$ y $C\neq D$, entonces $C\cap D=\varnothing$.
3. Todo $a\in A$ pertenece a algún $C\in\mathscr P$.

### Teorema 0.5.6 — Las clases de equivalencia forman una partición

El conjunto de todas las clases de equivalencia de $\sim$ forma una partición de $A$.

**Demostración.**

Consideremos

$$
\mathscr P_{\sim}
:=
\{C\in\mathcal P(A):\exists a\in A\;(C=[a])\}.
$$

Este conjunto existe por los axiomas del conjunto potencia y de separación.

Por la proposición 0.5.2, cada clase $[a]$ contiene a $a$. Así, ninguna clase es vacía.

Para dos clases distintas basta la primera parte de la demostración de la proposición 0.5.4, que establece directamente que son disjuntas.

Finalmente, si $a\in A$, entonces $[a]\subseteq A$ y $a\in[a]$. El propio $a$ da testimonio de que $[a]\in\mathscr P_{\sim}$.

Por la definición 0.5.5, $\mathscr P_{\sim}$ es una partición de $A$. ∎

El argumento también vale si $A=\varnothing$. En ese caso no hay clases y la partición es el conjunto vacío. La condición que excluye el vacío como bloque se cumple igualmente.

El conjunto que acabamos de formar admite dos lecturas. Como partición, describe cómo se distribuyen los elementos de $A$ en bloques disjuntos. Como cociente, nos permite tratar cada bloque como un solo objeto.

### Definición 0.5.7 — Conjunto cociente {#ta-conjunto-cociente}

*Glosario: [conjunto cociente](../otros/tratado-de-analisis-glosario.md#gl-conjunto-cociente)*

Definimos el conjunto cociente de $A$ por $\sim$ mediante

$$
A/{\sim}
:=
\{C\in\mathcal P(A):\exists a\in A\;(C=[a])\}.
$$

Equivalentemente,

$$
A/{\sim}=\{[a]:a\in A\}.
$$

La primera expresión exhibe el conjunto ambiente en el que se efectúa la separación. La segunda abrevia la misma construcción.

<span id="ta-pro-00010"></span>

### Proposición 0.5.8 — Existencia del cociente

$A/{\sim}$ existe como conjunto y satisface

$$
A/{\sim}\subseteq\mathcal P(A).
$$

**Demostración.**

Por la definición 0.5.7, $A/{\sim}$ se obtiene por separación dentro de $\mathcal P(A)$. ∎
