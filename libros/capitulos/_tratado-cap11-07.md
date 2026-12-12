## 11.7. Sobreyectividad {#sec-ta-11-7}

Dada una cortadura arbitraria

$$
\alpha\in\mathbb R_D,
$$

debemos construir un elemento de $\mathbb R_C$ cuya imagen por $\Phi$ sea exactamente $\alpha$.

Por el lema 6.3.1, para cada precisión racional positiva $h$ existe algún $a\in\alpha$ tal que $a+h\notin\alpha$. Para formar una sucesión necesitamos especificar un aproximante para cada una de las precisiones que vamos a emplear. ¿Cómo hacerlo sin invocar el axioma de elección numerable?

En el capítulo 10 fijamos una enumeración sobreyectiva $e_{\mathbb Q}:\mathbb N\to\mathbb Q$. Tomaremos el primer término de esa enumeración que satisfaga la condición de frontera.

### Definición 11.7.1 — Selector canónico de frontera de Dedekind

Sean $\alpha\in\mathbb R_D$ y $h\in\mathbb Q$ con $0<h$. Consideremos

$$
K_D(\alpha,h)
:=
\left\{
\begin{array}{l}
k\in\mathbb N:\ e_{\mathbb Q}(k)\in\alpha\\[1mm]
\qquad\land\ e_{\mathbb Q}(k)+h\notin\alpha
\end{array}
\right\}.
$$

Por el lema 6.3.1 existe $a\in\alpha$ tal que $a+h\notin\alpha$. Como $e_{\mathbb Q}$ es sobreyectiva por la proposición 10.2.6, existe $k\in\mathbb N$ con

$$
e_{\mathbb Q}(k)=a,
$$

de modo que $k\in K_D(\alpha,h)$. Por el buen orden de $\mathbb N$ (teorema 1.6.13), este conjunto tiene un mínimo, único por la proposición 0.7.6. Lo denotaremos por $m_D(\alpha,h)$.

Definimos entonces

$$
\boxed{
\operatorname{sel}_D(\alpha,h)
:=
e_{\mathbb Q}\bigl(m_D(\alpha,h)\bigr)
\qquad(0<h).
}
$$

Para obtener una función total en la segunda variable, fijamos además

$$
\operatorname{sel}_D(\alpha,h):=0_{\mathbb Q}
\qquad(h\le 0_{\mathbb Q}).
$$

Así queda determinada una función

$$
\boxed{
\operatorname{sel}_D:
\mathbb R_D\times\mathbb Q
\longrightarrow
\mathbb Q.
}
$$

Conjuntistamente, los conjuntos $K_D(\alpha,h)$ se obtienen por Separación dentro de $\mathbb N$, y el grafo de $\operatorname{sel}_D$ se obtiene por Separación dentro de $(\mathbb R_D\times\mathbb Q)\times\mathbb Q$. La totalidad del orden racional separa de manera exhaustiva los casos $0<h$ y $h\le0$.

Para $h>0$ puede haber muchos racionales $a\in\alpha$ tales que $a+h\notin\alpha$. Lo que determina unívocamente el valor del selector es el menor índice admisible en la enumeración fijada. Esta regla permite efectuar todas las selecciones sin recurrir al axioma de elección.

> **Nota fundacional.** Para localizar el primer índice admisible mediante una búsqueda sucesiva haría falta poder decidir, para cada $k$, si
> $$ e_{\mathbb Q}(k)\in\alpha \quad\text{y}\quad e_{\mathbb Q}(k)+h\notin\alpha. $$
> Para una cortadura arbitraria no disponemos de tal procedimiento. La existencia y unicidad del mínimo no bastan para concluir que podamos calcularlo.

### Proposición 11.7.2 — Corrección del selector de frontera

Si $\alpha\in\mathbb R_D$ y $h\in\mathbb Q$ satisfacen $0<h$, entonces

$$
\boxed{
\operatorname{sel}_D(\alpha,h)\in\alpha
\qquad\text{y}\qquad
\operatorname{sel}_D(\alpha,h)+h\notin\alpha.
}
$$

**Demostración.**

Por la definición 11.7.1, el índice $m_D(\alpha,h)$ pertenece a $K_D(\alpha,h)$. Desplegando la definición de este conjunto,

$$
e_{\mathbb Q}\bigl(m_D(\alpha,h)\bigr)\in\alpha
$$

y

$$
e_{\mathbb Q}\bigl(m_D(\alpha,h)\bigr)+h\notin\alpha.
$$

Como

$$
\operatorname{sel}_D(\alpha,h)
=
e_{\mathbb Q}\bigl(m_D(\alpha,h)\bigr),
$$

se obtienen las dos afirmaciones. ∎

### Definición 11.7.3 — Sucesión canónica asociada a una cortadura

Para $n\in\mathbb N$ escribiremos localmente

$$
h_n
:=
\bigl(\nu_{\mathbb N}^{\mathbb Q}(n)+1_{\mathbb Q}\bigr)^{-1}.
$$

Esta es la escala racional de la definición 10.3.1, que aquí denotamos por $(h_n)_{n\in\mathbb N}$.

Para cada $\alpha\in\mathbb R_D$ definimos la sucesión racional

$$
\boxed{
\operatorname{seq}_D(\alpha)
\in\mathbb Q^{\mathbb N},
\qquad
\bigl(\operatorname{seq}_D(\alpha)\bigr)_n
:=
\operatorname{sel}_D(\alpha,h_n).
}
$$

Una vez fijada $\alpha$, el selector determina un único término para cada $n$. El grafo de la sucesión se obtiene por Separación en $\mathbb N\times\mathbb Q$. Por tanto, la asignación

$$
\boxed{
\operatorname{seq}_D:
\mathbb R_D\longrightarrow\mathbb Q^{\mathbb N}
}
$$

es una función. Su grafo puede obtenerse por Separación dentro de $\mathbb R_D\times\mathbb Q^{\mathbb N}$.

De este modo, la misma regla determina todos los términos de todas las sucesiones. Para construir los grafos han bastado los productos disponibles y la Separación, sin recurrir a Reemplazo.

### Proposición 11.7.4 — La sucesión canónica es de Cauchy

Para toda cortadura $\alpha\in\mathbb R_D$,

$$
\boxed{
\operatorname{seq}_D(\alpha)
\in\mathcal C_{\mathbb Q}.
}
$$

**Demostración.**

Fijemos $\alpha\in\mathbb R_D$ y escribamos

$$
a_n:=\bigl(\operatorname{seq}_D(\alpha)\bigr)_n.
$$

Por la definición 10.3.1 y la proposición 10.3.2,

$$
0<h_n
\qquad(n\in\mathbb N)
$$

y, para todo $\varepsilon\in\mathbb Q$ con $0<\varepsilon$, existe $N\in\mathbb N$ tal que

$$
N\le n
\Longrightarrow
h_n<\varepsilon.
$$

Por la proposición 11.7.2, para todo $n$,

$$
a_n\in\alpha
\qquad\text{y}\qquad
a_n+h_n\notin\alpha.
$$

Sea ahora $\varepsilon>0$ racional y tomemos $N$ como arriba. Si $m,n\ge N$, entonces

$$
h_m<\varepsilon,
\qquad
h_n<\varepsilon.
$$

Como $a_m\in\alpha$ y $a_n+h_n\notin\alpha$, al aplicar el lema 6.1.1 al punto exterior $a_n+h_n$ obtenemos

$$
a_m<a_n+h_n,
$$

y por tanto

$$
a_m-a_n<h_n<\varepsilon.
$$

Intercambiando $m$ y $n$ obtenemos también

$$
a_n-a_m<h_m<\varepsilon.
$$

Equivalentemente,

$$
-\varepsilon<a_m-a_n<\varepsilon.
$$

Por la proposición 8.2.3, esto significa que

$$
d_{\mathbb Q}(a_m,a_n)<\varepsilon.
$$

Esto vale para cualesquiera $m,n\ge N$. Por la definición 8.4.1, $(a_n)$ es de Cauchy, y por la definición 8.4.2,

$$
\operatorname{seq}_D(\alpha)\in\mathcal C_{\mathbb Q}.
$$

∎

**Restricción del codominio.** Acabamos de probar que el grafo de $\operatorname{seq}_D$ está contenido en $\mathbb R_D\times\mathcal C_{\mathbb Q}$. Podemos, pues, conservar el dominio y el grafo y restringir el codominio al conjunto de las sucesiones racionales de Cauchy. Escribiremos

$$
\widehat{\operatorname{seq}}_D
:=\langle\mathbb R_D,\mathcal C_{\mathbb Q},G_{\operatorname{seq}_D}\rangle.
$$

Para toda cortadura $\alpha$ se tiene $\widehat{\operatorname{seq}}_D(\alpha)=\operatorname{seq}_D(\alpha)$. Según la definición 0.6.1, el codominio forma parte del triple que define la función. Ahora podemos componer $\widehat{\operatorname{seq}}_D$ con la proyección $\pi_{\sim_C}$.

### Proposición 11.7.5 — Recuperación exacta de la cortadura

Para toda $\alpha\in\mathbb R_D$,

$$
\boxed{
\mathcal L_C\bigl(\operatorname{seq}_D(\alpha)\bigr)
=
\alpha.
}
$$

**Demostración.**

Fijemos $\alpha\in\mathbb R_D$ y pongamos

$$
a_n:=\bigl(\operatorname{seq}_D(\alpha)\bigr)_n.
$$

Por la proposición 11.7.4, esta sucesión pertenece a $\mathcal C_{\mathbb Q}$, de modo que la definición 11.1.1 puede aplicarse a ella.

Demostraremos las dos inclusiones.

**Primera inclusión: $\alpha\subseteq\mathcal L_C(\operatorname{seq}_D(\alpha))$.** Sea $q\in\alpha$. Como una cortadura no tiene máximo, la definición 5.1.1 proporciona localmente un racional $r\in\alpha$ tal que

$$
q<r.
$$

Definamos

$$
\varepsilon
:=
\frac{r-q}{2_{\mathbb Q}}.
$$

Entonces

$$
0<\varepsilon
$$

y

$$
r-\varepsilon=q+\varepsilon.
$$

Por la nulidad de la escala explícita, la proposición 10.3.2 proporciona $N\in\mathbb N$ tal que, para todo $n\ge N$,

$$
h_n<\varepsilon.
$$

Fijemos uno de esos $n$. Por la proposición 11.7.2,

$$
a_n+h_n\notin\alpha.
$$

Como $r\in\alpha$, el lema 6.1.1 aplicado al punto exterior $a_n+h_n$ da

$$
r<a_n+h_n.
$$

Restando $h_n$ y usando $h_n<\varepsilon$,

$$
a_n>r-h_n>r-\varepsilon=q+\varepsilon.
$$

Por tanto, para todo $n\ge N$,

$$
q+\varepsilon<a_n.
$$

Por la definición 11.1.1, concluimos que

$$
q\in\mathcal L_C\bigl(\operatorname{seq}_D(\alpha)\bigr).
$$

**Segunda inclusión: $\mathcal L_C(\operatorname{seq}_D(\alpha))\subseteq\alpha$.** Sea

$$
q\in\mathcal L_C\bigl(\operatorname{seq}_D(\alpha)\bigr).
$$

Por la definición 11.1.1, existen $\varepsilon>0$ y $N\in\mathbb N$ tales que

$$
q+\varepsilon<a_n
$$

para todo $n\ge N$. En particular,

$$
q<a_N.
$$

Por la proposición 11.7.2,

$$
a_N\in\alpha.
$$

Como $\alpha$ es cerrada hacia abajo (definición 5.1.1),

$$
q<a_N\in\alpha
\Longrightarrow
q\in\alpha.
$$

Así

$$
\mathcal L_C\bigl(\operatorname{seq}_D(\alpha)\bigr)
\subseteq
\alpha.
$$

Por extensionalidad (teorema 0.2.4),

$$
\mathcal L_C\bigl(\operatorname{seq}_D(\alpha)\bigr)
=
\alpha.
$$

∎

> **Nota fundacional.** Una vez dada la sucesión con sus propiedades de frontera, las dos inclusiones se obtienen directamente. En particular, para la segunda bastan el término $a_N$ y la clausura inferior. El recurso a la lógica clásica en la selección de los aproximantes se ha hecho explícito en la definición 11.7.1.
>

### Teorema 11.7.6 — Sobreyectividad de $\Phi$

La aplicación

$$
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
$$

es sobreyectiva. Más precisamente, para cada $\alpha\in\mathbb R_D$ el elemento

$$
\boxed{
x_\alpha
:=
\left[\operatorname{seq}_D(\alpha)\right]_C
\in\mathbb R_C
}
$$

satisface

$$
\boxed{
\Phi(x_\alpha)=\alpha.
}
$$

**Demostración.**

Sea $\alpha\in\mathbb R_D$. Por la proposición 11.7.4,

$$
\operatorname{seq}_D(\alpha)\in\mathcal C_{\mathbb Q},
$$

de modo que su clase

$$
x_\alpha
=
\left[\operatorname{seq}_D(\alpha)\right]_C
$$

pertenece a $\mathbb R_C$.

La fórmula característica de $\Phi$ sobre clases de Cauchy (proposición 11.3.2) da

$$
\Phi(x_\alpha)
=
\mathcal L_C\bigl(\operatorname{seq}_D(\alpha)\bigr).
$$

Por la proposición 11.7.5, el miembro derecho es exactamente $\alpha$. Por tanto

$$
\Phi(x_\alpha)=\alpha.
$$

Como $\alpha$ era arbitraria, todo elemento de $\mathbb R_D$ posee una preimagen. Por la definición 0.6.6, $\Phi$ es sobreyectiva. ∎

### Corolario 11.7.7 — Biyectividad de la aplicación canónica

La aplicación canónica

$$
\boxed{
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
\text{ es biyectiva.}
}
$$

**Demostración.**

La proposición 11.6.1 demuestra que $\Phi$ es inyectiva y el teorema 11.7.6 demuestra que es sobreyectiva. Por la definición 0.6.6, es biyectiva. ∎

Ya sabemos que $\Phi$ es biyectiva y preserva la suma, el producto y el orden. Por el teorema 0.6.7 admite una función inversa. Antes de describirla conviene precisar qué ocurre con los racionales.
