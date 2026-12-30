## 0.2. Conjuntos, inclusión y operaciones {#sec-ta-0-2}

Para comparar dos conjuntos podemos preguntar si cada elemento del primero pertenece también al segundo. Esta pregunta nos lleva de la pertenencia a la inclusión. Con esta distinción podremos precisar qué significa que dos conjuntos sean iguales y estudiar las operaciones que nos permitirán formar productos, relaciones y funciones.

### Definición 0.2.1 — Subconjunto {#ta-subconjunto}

Sean $A$ y $B$ conjuntos. Definimos

$$
A\subseteq B
\quad\Longleftrightarrow\quad
\forall x\,(x\in A\rightarrow x\in B).
$$

Si $A\subseteq B$ y $A\neq B$, escribiremos $A\subsetneq B$.

### Proposición 0.2.2 — Reflexividad de la inclusión {#ta-i-0-2-2}

Para todo conjunto $A$,

$$
A\subseteq A.
$$

**Demostración.**

Para todo $x$, la implicación $x\in A\Rightarrow x\in A$ es una tautología. Por [Definición 0.2.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-subconjunto), $A\subseteq A$. ∎

### Proposición 0.2.3 — Transitividad de la inclusión {#ta-i-0-2-3}

Si $A\subseteq B$ y $B\subseteq C$, entonces $A\subseteq C$.

**Demostración.**

Sea $x\in A$. De $A\subseteq B$ se sigue que $x\in B$ y de $B\subseteq C$, que $x\in C$. Por [Definición 0.2.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-subconjunto), $A\subseteq C$. ∎

### Teorema 0.2.4 — Criterio extensional por doble inclusión {#ta-i-0-2-4}

Para cualesquiera conjuntos $A$ y $B$,

$$
A=B
\quad\Longleftrightarrow\quad
(A\subseteq B\ \text{y}\ B\subseteq A).
$$

**Demostración.**

Si $A=B$, la reflexividad de la inclusión ([Proposición 0.2.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-2)) da $A\subseteq B$ y $B\subseteq A$.

Recíprocamente, supongamos $A\subseteq B$ y $B\subseteq A$. Entonces, para todo $x$,

$$
x\in A\iff x\in B.
$$

Por extensionalidad, $A=B$. ∎

### Proposición 0.2.5 — Existencia y unicidad del conjunto vacío {#ta-existencia-vacio}

Existe un único conjunto que no tiene elementos.

**Demostración.**

**Existencia.** El axioma de infinito garantiza que existe al menos un conjunto $A$. Por separación podemos formar

$$
E:=\{x\in A:x\neq x\}.
$$

Ningún $x$ pertenece a $E$, pues la condición $x\neq x$ contradice la reflexividad de la igualdad.

**Unicidad.** Sean $E$ y $F$ conjuntos sin elementos. Para todo $x$,

$$
x\in E\iff x\in F,
$$

pues ambas proposiciones son falsas. Por extensionalidad, $E=F$. ∎

### Notación 0.2.6 — Conjunto vacío {#ta-conjunto-vacio}

Denotaremos por

$$
\varnothing
$$

el conjunto cuya existencia y unicidad acabamos de probar en [Proposición 0.2.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-existencia-vacio).

### Proposición 0.2.7 — El vacío está contenido en todo conjunto {#ta-i-0-2-7}

Para todo conjunto $A$,

$$
\varnothing\subseteq A.
$$

**Demostración.**

Como ningún $x$ pertenece a $\varnothing$, la implicación $x\in\varnothing\Rightarrow x\in A$ es verdadera para todo $x$. Por [Definición 0.2.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-subconjunto), $\varnothing\subseteq A$. ∎

### Notación 0.2.8 — Pares no ordenados y singletons {#ta-par-no-ordenado-singleton}

Dados $a$ y $b$, el axioma del par garantiza que existe un conjunto cuyos elementos son exactamente $a$ y $b$. Por extensionalidad, ese conjunto es único. Lo denotaremos por

$$
\{a,b\}.
$$

Al tomar $b=a$ obtenemos el conjunto unitario, o *singleton*, cuyo único elemento es $a$. Escribimos

$$
\{a\}:=\{a,a\}.
$$

En particular, $x\in\{a\}$ equivale a $x=a$.

### Definición 0.2.9 — Unión binaria {#ta-union-binaria}

Sean $A,B$ conjuntos. Definimos

$$
A\cup B:=\bigcup\{A,B\}.
$$

El axioma del par permite formar $\{A,B\}$ y el de unión garantiza la existencia de $A\cup B$.

### Definición 0.2.10 — Intersección binaria {#ta-interseccion-binaria}

Sean $A,B$ conjuntos. Definimos

$$
A\cap B:=\{x\in A:x\in B\}.
$$

### Definición 0.2.11 — Diferencia conjuntista {#ta-diferencia-conjuntista}

Sean $A,B$ conjuntos. Definimos

$$
A\setminus B:=\{x\in A:x\notin B\}.
$$

Reservaremos la notación $A-B$ para los contextos algebraicos.

### Definición 0.2.12 — Conjunto potencia {#ta-conjunto-potencia}

Para cada conjunto $A$, el axioma del conjunto potencia garantiza la existencia de un conjunto, único por extensionalidad, que denotaremos por

$$
\mathcal P(A),
$$

y que se caracteriza por la equivalencia

$$
X\in\mathcal P(A)
\quad\Longleftrightarrow\quad
X\subseteq A.
$$

### Proposición 0.2.13 — Leyes de pertenencia de las operaciones binarias {#ta-i-0-2-13}

Para cualesquiera conjuntos $A,B$ y cualquier $x$,

$$
x\in A\cup B
\iff
(x\in A\lor x\in B),
$$

$$
x\in A\cap B
\iff
(x\in A\land x\in B),
$$

y

$$
x\in A\setminus B
\iff
(x\in A\land x\notin B).
$$

**Demostración.**

Las dos últimas equivalencias se siguen de [Definición 0.2.10](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-interseccion-binaria) y [Definición 0.2.11](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-diferencia-conjuntista).

Para la primera, observemos que

$$
x\in\bigcup\{A,B\}
$$

si y solo si existe $C\in\{A,B\}$ tal que $x\in C$. Como $C=A$ o $C=B$, esto equivale a que $x\in A$ o $x\in B$. ∎

### Definición 0.2.14 — Conjuntos disjuntos {#ta-conjuntos-disjuntos}

Dos conjuntos $A$ y $B$ son disjuntos si

$$
A\cap B=\varnothing.
$$

*Consulta* · [subconjunto](../otros/tratado-de-analisis-glosario.md#gl-subconjunto) · [conjunto vacío](../otros/tratado-de-analisis-glosario.md#gl-conjunto-vacio) · [par no ordenado](../otros/tratado-de-analisis-glosario.md#gl-par-no-ordenado) · [singleton](../otros/tratado-de-analisis-glosario.md#gl-singleton) · [unión](../otros/tratado-de-analisis-glosario.md#gl-union) · [intersección](../otros/tratado-de-analisis-glosario.md#gl-interseccion) · [diferencia conjuntista](../otros/tratado-de-analisis-glosario.md#gl-diferencia-conjuntista) · [conjunto potencia](../otros/tratado-de-analisis-glosario.md#gl-conjunto-potencia) · [conjuntos disjuntos](../otros/tratado-de-analisis-glosario.md#gl-conjuntos-disjuntos)

[Demostraciones de §0.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C00.md#s0-2)
