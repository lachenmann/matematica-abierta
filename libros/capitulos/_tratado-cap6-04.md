## 6.4. Producto de cortaduras positivas {#sec-ta-6-4}

Para sumar dos cortaduras bastó sumar sus elementos. ¿Qué ocurre si multiplicamos sus elementos de dos en dos? Incluso para $\alpha=\beta=0_D$ el conjunto de productos contiene a todo racional $t>0$, pues

$$
-1\in0_D,\qquad -t\in0_D,\qquad (-1)(-t)=t.
$$

Tampoco se resuelve la dificultad tomando cortaduras positivas. En ese caso $0_D\subseteq\alpha$ y $0_D\subseteq\beta$, de modo que siguen siendo admisibles esos mismos factores. Un conjunto que contiene todos los racionales positivos y es cerrado hacia abajo coincide con $\mathbb Q$.

Si restringimos ambos factores a los racionales positivos, al aumentar cualquiera de ellos aumenta el producto. Veremos que basta entonces un racional exterior a cada cortadura para obtener una cota superior de todos los productos.

### Definición 6.4.1 — Cortaduras estrictamente positivas {#ta-i-6-4-1}

Las cortaduras **estrictamente positivas** forman el conjunto

$$
\boxed{\mathbb R_D^{>0}:=\{\alpha\in\mathbb R_D:0_D<_D\alpha\}.}
$$

Por 5.4.3, la condición sobre $\alpha$ significa que $0_D\subsetneq\alpha$. Veremos que, para reconocer la positividad, basta comprobar la pertenencia de un solo racional.

### Lema 6.4.2 — Caracterizaciones de la positividad {#ta-i-6-4-2}

Para $\alpha\in\mathbb R_D$ son equivalentes las tres condiciones siguientes.

1. $0_D<_D\alpha$.
2. $0_{\mathbb Q}\in\alpha$.
3. Existe $a\in\alpha$ tal que $0<a$.

**Demostración.**

**De 1 a 2.** Como $0_D\subsetneq\alpha$, la inclusión $\alpha\subseteq0_D$ daría una igualdad imposible. Del fallo de esta inclusión obtenemos, por lógica clásica, un racional $x\in\alpha\setminus0_D$. Puesto que $0_D$ consta de los racionales estrictamente negativos, la tricotomía racional deja dos posibilidades. Si $x=0$, ya tenemos $0\in\alpha$. Si $0<x$, la clausura inferior de $\alpha$ da $0\in\alpha$.

**De 2 a 3.** Aplicamos a $0\in\alpha$ la condición de ausencia de máximo. Obtenemos un $a\in\alpha$ con $0<a$.

**De 3 a 1.** Sea $a\in\alpha$ con $0<a$. Todo $r\in0_D$ cumple $r<0<a$ y pertenece a $\alpha$ por clausura inferior. La inclusión $0_D\subseteq\alpha$ es propia porque $a$ queda fuera de $0_D$. Por tanto, $0_D<_D\alpha$. ∎

### Definición 6.4.3 — Parte positiva de una cortadura {#ta-i-6-4-3}

Para cada $\alpha\in\mathbb R_D$ llamamos **parte positiva** de $\alpha$ al conjunto

$$
\boxed{\alpha_{>0}:=\{a\in\alpha:0<a\}.}
$$

Si $\alpha\in\mathbb R_D^{>0}$, por [Lema 6.4.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-2) existe un elemento de $\alpha_{>0}$ y, en particular, $\alpha_{>0}\neq\varnothing$. En este caso $\alpha_{>0}$ contiene algún racional positivo y excluye el cero, de modo que carece de clausura inferior.

### Definición 6.4.4 — Candidato a producto positivo {#ta-i-6-4-4}

Para $\alpha,\beta\in\mathbb R_D^{>0}$ definimos por separación en $\mathbb Q$ el conjunto

$$
\boxed{
\Pi_D^+(\alpha,\beta)
:=
\{q\in\mathbb Q:\exists a\in\alpha_{>0}\;\exists b\in\beta_{>0}\;(q<ab)\}.
}
$$

La condición de positividad recae sobre los factores $a,b$. El racional $q$ puede tener cualquier signo. Al admitir todos los $q$ estrictamente menores que algún producto $ab$, obtenemos la clausura inferior y dejamos espacio para aumentar $q$ sin cambiar de factores.

### Proposición 6.4.5 — El producto positivo es una cortadura positiva {#ta-i-6-4-5}

Si $\alpha,\beta\in\mathbb R_D^{>0}$, entonces

$$
\boxed{\Pi_D^+(\alpha,\beta)\in\mathbb R_D^{>0}.}
$$

**Demostración.**

Escribamos $C=\Pi_D^+(\alpha,\beta)$. Por 6.4.2 existen $a_0\in\alpha_{>0}$ y $b_0\in\beta_{>0}$. Como $0<a_0b_0$, se tiene $0\in C$. En particular, $C\ne\varnothing$.

Para encontrar un racional que quede fuera de $C$, tomemos

$$
u\in\mathbb Q\setminus\alpha,\qquad v\in\mathbb Q\setminus\beta.
$$

Tales racionales existen en virtud de $\alpha\ne\mathbb Q$ y $\beta\ne\mathbb Q$, por el argumento clásico de 5.1.1. Por [Lema 6.1.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-1) se tiene $0<a_0<u$ y $0<b_0<v$. El mismo lema da $a<u$ y $b<v$ para todo $a\in\alpha_{>0}$ y todo $b\in\beta_{>0}$. Al multiplicar la primera desigualdad por $b>0$ y la segunda por $u>0$, obtenemos en $\mathbb Q$

$$
ab<ub<uv.
$$

Así, ningún producto admisible supera a $uv$, de modo que $uv\notin C$ y $C\ne\mathbb Q$.

Sea ahora $x\in C$. Fijemos $a\in\alpha_{>0}$ y $b\in\beta_{>0}$ con $x<ab$. Para cada racional $r<x$ se cumple $r<ab$ y, por tanto, $r\in C$. Por densidad de $\mathbb Q$ existe además un racional $y$ con $x<y<ab$. Este mismo par de factores prueba que $y\in C$.

Hemos verificado las cuatro condiciones de cortadura. Ya podemos aplicar [Lema 6.4.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-2) a $C$ y concluir de $0\in C$ que $0_D<_D C$. ∎

### Definición 6.4.6 — Multiplicación positiva de Dedekind {#ta-i-6-4-6}

Escribamos $P=\mathbb R_D^{>0}$. Por separación en $(P\times P)\times P$ formamos el grafo

$$
G_{\cdot_D^+}:=
\{\langle\langle\alpha,\beta\rangle,\gamma\rangle\in(P\times P)\times P:
\gamma=\Pi_D^+(\alpha,\beta)\}.
$$

Para cada par $\langle\alpha,\beta\rangle\in P\times P$, [Proposición 6.4.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-5) asegura que el conjunto definido en 6.4.4 pertenece a $P$. Este valor es único, pues la condición del grafo fija $\gamma$ por igualdad. Se aplica así la regla unívoca de 0.6.3 bis.

De acuerdo con [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), la **multiplicación positiva de Dedekind** es el triple

$$
\cdot_D^+:=\langle P\times P,\langle P,G_{\cdot_D^+}\rangle\rangle.
$$

En consecuencia,

$$
\boxed{
\begin{aligned}
\cdot_D^+&:\mathbb R_D^{>0}\times\mathbb R_D^{>0}\longrightarrow\mathbb R_D^{>0},\\
\alpha\cdot_D^+\beta&=\Pi_D^+(\alpha,\beta).
\end{aligned}
}
$$

Reservamos $\cdot_D$ para el producto de dos cortaduras cualesquiera.

### Proposición 6.4.7 — Las imágenes de racionales positivos son positivas {#ta-i-6-4-7}

Si $p\in\mathbb Q$ y $0<p$, entonces

$$
\boxed{\iota_D(p)\in\mathbb R_D^{>0}.}
$$

**Demostración.**

La sección $\iota_D(p)=\delta_p$ contiene a $0$ porque $0<p$. Por [Lema 6.4.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-2), la sección es positiva. Aquí solo usamos las implicaciones de 2 a 3 y de 3 a 1. ∎

### Proposición 6.4.8 — El producto positivo prolonga el producto racional positivo {#ta-i-6-4-8}

Si $p,q\in\mathbb Q$ son positivos, entonces

$$
\boxed{\iota_D(pq)=\iota_D(p)\cdot_D^+\iota_D(q).}
$$

**Demostración.**

La proposición 6.4.7 permite formar $\delta_p\cdot_D^+\delta_q$. Si $x$ pertenece a este producto, hay racionales $0<a<p$ y $0<b<q$ tales que

$$
x<ab<pb<pq.
$$

Por tanto, $x\in\delta_{pq}$.

Recíprocamente, sea $x\in\delta_{pq}$, es decir, $x<pq$. Buscamos factores $0<a<p$ y $0<b<q$ cuyo producto sea mayor que $x$. Si $x\leq0$, basta elegir por densidad un racional en cada uno de los intervalos $(0,p)$ y $(0,q)$. Su producto es positivo y supera a $x$.

Si $0<x<pq$, elegiremos primero $a$ de modo que, aun después de sustituir $p$ por $a$, el producto con $q$ siga superando a $x$. Como $q>0$, se tiene $0<x/q<p$. Por densidad existe un racional $a$ con

$$
\frac{x}{q}<a<p.
$$

Entonces $a>0$ y $x<aq$. Al dividir por $a$ obtenemos $0<x/a<q$, de modo que otra aplicación de la densidad proporciona un racional $b$ con

$$
\frac{x}{a}<b<q.
$$

Así $0<a<p$, $0<b<q$ y $x<ab$. Hemos probado que $x\in\delta_p\cdot_D^+\delta_q$ en ambos casos. Por doble inclusión,

$$
\delta_{pq}=\delta_p\cdot_D^+\delta_q.
$$

∎

[Demostraciones de §6.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-4)
