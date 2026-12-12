## 2.10. Qué hemos construido {#sec-ta-2-10}

El conjunto de los enteros es el cociente

$$
\boxed{\mathbb Z=(\mathbb N\times\mathbb N)/{\sim_{\mathbb Z}}},
$$

donde

$$
(a,b)\sim_{\mathbb Z}(c,d)
\iff a+d=b+c.
$$

Si escribimos $x=[(a,b)]$ e $y=[(c,d)]$, las operaciones se calculan mediante las fórmulas

$$
\begin{aligned}
x+y&=[(a+c,b+d)],\\
-x&=[(b,a)],\\
xy&=[(ac+bd,ad+bc)].
\end{aligned}
$$

El problema planteado al comienzo del capítulo ha quedado resuelto. Dados $x,z\in\mathbb Z$, la ecuación $x+y=z$ tiene una única solución para $y$, a saber,

$$
\boxed{y=z-x=z+(-x).}
$$

La función $\iota=\iota_{\mathbb N}^{\mathbb Z}$ lleva cada natural $n$ a la clase $[(n,0)]$. Es inyectiva y, para $m,n\in\mathbb N$, satisface

$$
\begin{aligned}
\iota(0)&=0_{\mathbb Z},&
\iota(1)&=1_{\mathbb Z},\\
\iota(m+n)&=\iota(m)+\iota(n),&
\iota(mn)&=\iota(m)\iota(n).
\end{aligned}
$$

La imagen de esta función permite describir el orden entero. Pasar de $x$ a un entero mayor o igual que él equivale a sumarle la imagen de algún natural. Así,

$$
x\leq_{\mathbb Z}y
\iff
\exists n\in\mathbb N\;\bigl(y=x+\iota(n)\bigr).
$$

Para $x=[(a,b)]$ e $y=[(c,d)]$, basta comparar dos sumas de naturales. En efecto,

$$
[(a,b)]\leq_{\mathbb Z}[(c,d)]
\iff a+d\leq c+b.
$$

Al aplicar este criterio a los pares $(m,0)$ y $(n,0)$ obtenemos

$$
m\leq n\iff\iota(m)\leq_{\mathbb Z}\iota(n).
$$

Hemos construido un dominio de integridad totalmente ordenado. Dentro de él, $\iota[\mathbb N]\subseteq\mathbb Z$ reproduce la suma, el producto y el orden de $\mathbb N$. Si en adelante identificamos un natural con su imagen, lo haremos mediante esta incrustación.
