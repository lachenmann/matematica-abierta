## 11.1. Del proceso racional a la cortadura {#sec-ta-11-1}

Sea

$$
a=(a_n)_{n\in\mathbb N}\in\mathcal C_{\mathbb Q}.
$$

Por el lema 10.4.5, la sucesión de términos $\iota_C(a_n)$ converge en $\mathbb R_C$ a la clase $[a]_C$. Queremos reconocer, a partir de los términos racionales de $a$, qué racionales $q$ satisfacen $\iota_C(q)<_C[a]_C$.

El criterio de orden estricto del capítulo 9 sugiere la condición adecuada. A partir de cierto índice, todos los términos de $a$ deben superar a $q$ por un mismo margen racional positivo.

### Definición 11.1.1 — Lado inferior asociado a una sucesión racional de Cauchy {#ta-i-11-1-1}

Para $a\in\mathcal C_{\mathbb Q}$ definimos

$$
\boxed{
\mathcal L_C(a)
:=
\left\{
q\in\mathbb Q:
\begin{array}{l}
\exists\varepsilon\in\mathbb Q\;\exists N\in\mathbb N\;\bigl(
0<\varepsilon\\[1mm]
\qquad\land\ \forall n\in\mathbb N\,
(N\le n\Rightarrow q+\varepsilon<a_n)
\bigr)
\end{array}
\right\}.
}
$$

En forma abreviada,

$$
q\in\mathcal L_C(a)
\iff
\exists\varepsilon>0\;\exists N\in\mathbb N\;
\forall n\ge N,
\quad
q+\varepsilon<a_n.
$$

El conjunto $\mathcal L_C(a)$ existe por Separación sobre $\mathbb Q$. La condición solo cuantifica sobre $\mathbb Q$ y $\mathbb N$ y utiliza la evaluación de $a$, la suma racional y los órdenes de ambos conjuntos.

**Por qué hace falta un margen.** Volvamos a los intervalos de la bisección de §8.7. Denotemos por $u_n$ y $v_n$ sus extremos inferior y superior. Comparemos las dos sucesiones

$$
d_n=v_n-u_n=2_{\mathbb Q}^{-n},
\qquad
z_n=0_{\mathbb Q}.
$$

En efecto, la anchura inicial vale uno y cada bisección la reduce a la mitad. Por los lemas 8.7.4 y 8.7.5, las anchuras son positivas y convergen a cero. Las sucesiones $d$ y $z$ son nulas y, por la proposición 9.2.2, ambas son de Cauchy. Su diferencia es $d$, que converge a cero. Por consiguiente, son equivalentes.

Para $q=0_{\mathbb Q}$, la desigualdad $q<d_n$ se cumple en todos los índices, mientras que $q<z_n$ no se cumple en ninguno. Si exigiéramos solo la desigualdad estricta a partir de cierto índice, dos representantes de la misma clase darían respuestas distintas.

Con el margen positivo, el cero queda fuera de ambos lados inferiores. En efecto, dado $\varepsilon>0$, para todo $n$ suficientemente grande tenemos $d_n<\varepsilon$. Por ello es imposible que $0_{\mathbb Q}+\varepsilon<d_n$ en toda una cola de la sucesión.

### Proposición 11.1.2 — Caracterización mediante el orden de $\mathbb R_C$ {#ta-i-11-1-2}

Para todo $a\in\mathcal C_{\mathbb Q}$ y todo $q\in\mathbb Q$,

$$
\boxed{
q\in\mathcal L_C(a)
\iff
\iota_C(q)<_C[a]_C.
}
$$

**Demostración.**

Fijemos $a\in\mathcal C_{\mathbb Q}$ y $q\in\mathbb Q$. La sucesión constante $\underline q$ pertenece a $\mathcal C_{\mathbb Q}$ por [Proposición 8.4.4](tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md#ta-i-8-4-4), y por definición de la incrustación de Cauchy,

$$
\iota_C(q)=[\underline q]_C.
$$

Por [Proposición 9.8.6](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-8-6),

$$
[\underline q]_C<_C[a]_C
$$

si y solo si existen $\varepsilon\in\mathbb Q$ y $N\in\mathbb N$ tales que

$$
0<\varepsilon
$$

y, para todo $n\ge N$,

$$
\underline q_n+\varepsilon<a_n.
$$

Como $\underline q_n=q$ para todo $n$, esta última condición equivale a

$$
\exists\varepsilon>0\;\exists N\in\mathbb N\;
\forall n\ge N,
\quad
q+\varepsilon<a_n,
$$

que es exactamente, por [Definición 11.1.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-1), la afirmación

$$
q\in\mathcal L_C(a).
$$

Por tanto,

$$
q\in\mathcal L_C(a)
\iff
\iota_C(q)<_C[a]_C.
$$

∎

> La definición de $\mathcal L_C(a)$ se formula enteramente en términos racionales. La proposición permite leer esa condición en el orden del cuerpo de Cauchy.

### Proposición 11.1.3 — El lado inferior de Cauchy es una cortadura de Dedekind {#ta-i-11-1-3}

Para toda sucesión

$$
a\in\mathcal C_{\mathbb Q},
$$

se tiene

$$
\boxed{
\mathcal L_C(a)\in\mathbb R_D.
}
$$

**Demostración.**

Fijemos $a\in\mathcal C_{\mathbb Q}$. Por [Teorema 8.6.3](tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md#ta-i-8-6-3), existe $B\in\mathbb Q$ con

$$
0_{\mathbb Q}\le B
$$

y

$$
|a_n|\le B
\qquad(n\in\mathbb N).
$$

Por [Proposición 4.2.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-propiedades-elementales-valor-absoluto), para todo $n$,

$$
-B\le a_n\le B.
$$

Verificaremos directamente las cuatro condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1) para $\mathcal L_C(a)$.

**1. No vaciedad.** Definamos

$$
q_-:=-B-1_{\mathbb Q}.
$$

Tomemos

$$
\varepsilon:=\frac{1_{\mathbb Q}}{2_{\mathbb Q}}>0.
$$

Como $-B\le a_n$ para todo $n$,

$$
q_-+\varepsilon
=
-B-\frac{1_{\mathbb Q}}{2_{\mathbb Q}}
<
-B
\le a_n
$$

para todo $n$. Por [Definición 11.1.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-1),

$$
q_-\in\mathcal L_C(a).
$$

Así $\mathcal L_C(a)$ está habitada y, en particular,

$$
\mathcal L_C(a)\neq\varnothing.
$$

**2. Existencia de un racional exterior.** Definamos

$$
q_+:=B+1_{\mathbb Q}.
$$

Afirmamos que

$$
q_+\notin\mathcal L_C(a).
$$

En efecto, si $q_+\in\mathcal L_C(a)$, existirían $\varepsilon>0$ y $N\in\mathbb N$ tales que

$$
q_++\varepsilon<a_n
$$

para todo $n\ge N$. Tomando $n=N$ y usando $a_N\le B$,

$$
B+1_{\mathbb Q}
<
q_++\varepsilon
<
a_N
\le B,
$$

contradicción. Luego

$$
q_+\in\mathbb Q\setminus\mathcal L_C(a),
$$

y por tanto

$$
\mathcal L_C(a)\neq\mathbb Q.
$$

**3. Clausura inferior.** Sean

$$
r\in\mathcal L_C(a),
\qquad
s<r.
$$

Por [Definición 11.1.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-1) existen $\varepsilon>0$ y $N$ tales que

$$
r+\varepsilon<a_n
\qquad(n\ge N).
$$

Como $s<r$, la compatibilidad del orden racional con la suma da

$$
s+\varepsilon<r+\varepsilon<a_n
\qquad(n\ge N).
$$

Por tanto

$$
s\in\mathcal L_C(a).
$$

**4. Ausencia de máximo.** Sea

$$
r\in\mathcal L_C(a).
$$

Elijamos testigos locales $\varepsilon>0$ y $N$ con

$$
r+\varepsilon<a_n
\qquad(n\ge N).
$$

Definamos canónicamente

$$
s:=r+\frac{\varepsilon}{2_{\mathbb Q}}.
$$

Entonces

$$
r<s
$$

y

$$
s+\frac{\varepsilon}{2_{\mathbb Q}}
=
r+\varepsilon
<
a_n
\qquad(n\ge N).
$$

Por [Definición 11.1.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-1),

$$
s\in\mathcal L_C(a).
$$

Así ningún elemento de $\mathcal L_C(a)$ es máximo.

Se cumplen las cuatro condiciones de una cortadura de Dedekind. Por [Definición 5.1.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-3),

$$
\mathcal L_C(a)\in\mathbb R_D.
$$

∎

> **Nota fundacional.** La acotación de la sucesión y los márgenes racionales explícitos bastan para la prueba. Los testigos se obtienen para la sucesión o el racional fijados. Así se prescinde tanto de la densidad de la copia racional en $\mathbb R_C$ como del axioma de elección.

### Definición 11.1.4 — Aplicación de representantes de Cauchy a cortaduras {#ta-i-11-1-4}

Por [Proposición 11.1.3](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-3), para cada $a\in\mathcal C_{\mathbb Q}$ el conjunto $\mathcal L_C(a)$ pertenece a $\mathbb R_D$. Definimos entonces

$$
\boxed{
\Lambda_C:
\mathcal C_{\mathbb Q}
\longrightarrow
\mathbb R_D,
\qquad
\Lambda_C(a):=\mathcal L_C(a).
}
$$

Conjuntistamente, su grafo es

$$
G_{\Lambda_C}
:=
\left\{
\langle a,\alpha\rangle
\in
\mathcal C_{\mathbb Q}\times\mathbb R_D:
\alpha=\mathcal L_C(a)
\right\}.
$$

El producto cartesiano existe, y el subconjunto indicado se obtiene por Separación. Para cada $a\in\mathcal C_{\mathbb Q}$ existe exactamente una $\alpha\in\mathbb R_D$ que satisface la condición, pues $\mathcal L_C(a)$ es un conjunto unívocamente determinado por [Definición 11.1.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-1) y pertenece a $\mathbb R_D$ por [Proposición 11.1.3](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-3). Por tanto $G_{\Lambda_C}$ es el grafo de una función.

El dominio de $\Lambda_C$ es $\mathcal C_{\mathbb Q}$. Para que la aplicación induzca una función sobre el cociente debemos probar que

$$
a\sim_C b
\Longrightarrow
\Lambda_C(a)=\Lambda_C(b).
$$

De ello nos ocuparemos en la sección siguiente.

[Demostraciones de §11.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-1)
