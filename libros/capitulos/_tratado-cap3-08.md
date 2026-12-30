## 3.8. Incrustación natural, densidad y propiedad arquimediana {#sec-ta-3-8}

Entre dos racionales distintos siempre podemos intercalar otro. También podemos superar cualquier racional dado mediante la imagen de un natural. La primera propiedad se llama *densidad* y la segunda, *propiedad arquimediana*. Para formular esta última precisamos cómo se incorporan los naturales a $\mathbb Q$.

### Definición 3.8.1 — Incrustación canónica de $\mathbb N$ en $\mathbb Q$ {#ta-incrustacion-natural-nq}

La incrustación de los naturales en los enteros tiene por codominio $\mathbb Z$, que es exactamente el dominio de la incrustación de los enteros en los racionales. Definimos, según [0.6.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-identidad-composicion-funciones),

$$
\nu_{\mathbb N}^{\mathbb Q}
:=\jmath_{\mathbb Z}^{\mathbb Q}\circ\iota_{\mathbb N}^{\mathbb Z}.
$$

Abreviando las tres incrustaciones por $\nu$, $\jmath$ e $\iota$, el triple resultante es

$$
\nu=\langle\mathbb N,\mathbb Q,G_{\jmath}\circ G_{\iota}\rangle.
$$

Para $n\in\mathbb N$ y $q\in\mathbb Q$, el par $\langle n,q\rangle$ pertenece a su grafo si y solo si existe $a\in\mathbb Z$ con $\langle n,a\rangle\in G_{\iota}$ y $\langle a,q\rangle\in G_{\jmath}$. El único valor intermedio posible es $a=\iota(n)$. Por tanto,

$$
\boxed{\nu(n)=\jmath(\iota(n))=\frac{\iota(n)}{1_{\mathbb Z}}.}
$$

### Corolario 3.8.2 — Propiedades de la incrustación natural {#ta-propiedades-incrustacion-natural-nq}

La función $\nu:\mathbb N\to\mathbb Q$ es inyectiva, preserva $0$, $1$, la suma y el producto, y preserva y refleja el orden.

**Demostración.**

Si $\nu(m)=\nu(n)$, la inyectividad de $\jmath$ da $\iota(m)=\iota(n)$ y la de $\iota$ da $m=n$. Como ambas funciones preservan el cero y la unidad, tenemos $\nu(0)=0_{\mathbb Q}$ y $\nu(1)=1_{\mathbb Q}$. Aplicando las leyes aritméticas de 2.7.2 y 3.5.2 obtenemos

$$
\begin{aligned}
\nu(m+n)&=\jmath(\iota(m)+\iota(n))=\nu(m)+\nu(n),\\
\nu(mn)&=\jmath(\iota(m)\iota(n))=\nu(m)\nu(n).
\end{aligned}
$$

Por [Proposición 2.9.5](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-orden) y [Proposición 3.7.9](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-incrustacion-zq-preserva-refleja-orden) se cumple

$$
m\leq n
\iff\iota(m)\leq_{\mathbb Z}\iota(n)
\iff\nu(m)\leq_{\mathbb Q}\nu(n).
$$

∎

### Teorema 3.8.3 — Densidad del orden racional {#ta-densidad-orden-racional}

Si $x,y\in\mathbb Q$ y $x<_{\mathbb Q}y$, existe $z\in\mathbb Q$ tal que

$$
x<_{\mathbb Q}z<_{\mathbb Q}y.
$$

**Demostración.**

Por el lema 3.7.1 podemos escribir $x=a/b$ e $y=c/d$ con $b,d>0$. Por [Corolario 3.7.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-estricto-orden-racional) la hipótesis equivale a $ad<bc$. Sumemos los numeradores entre sí y los denominadores entre sí para formar la fracción *mediante*

$$
z:=\frac{a+c}{b+d}.
$$

El denominador es positivo, pues de $0\leq d$ se sigue que $0<b=b+0\leq b+d$. Si $b+d=0$, tendríamos $b\leq0$, lo que contradice $0<b$.

Por [Corolario 3.7.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-estricto-orden-racional) basta probar $a(b+d)<b(a+c)$ y $(a+c)d<(b+d)c$. Ambas desigualdades se obtienen trasladando $ad<bc$. En efecto, [Lema 3.1.2](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-invariancia-orden-traslacion-enteros) conserva la desigualdad no estricta al sumar un mismo entero, y la cancelación aditiva excluye que los resultados sean iguales. Sumando $ab$ en el primer caso y $cd$ en el segundo, obtenemos

$$
\begin{aligned}
a(b+d)&=ab+ad<ab+bc=b(a+c),\\
(a+c)d&=ad+cd<bc+cd=(b+d)c.
\end{aligned}
$$

Los tres denominadores son positivos, de modo que [Corolario 3.7.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-estricto-orden-racional) da $x<z<y$. ∎

El valor intermedio puede depender de las fracciones elegidas. Por ejemplo, con $1/3$ y $1/2$ obtenemos $2/5$. Si escribimos el primer racional como $2/6$, obtenemos $3/8$. Ambos valores están entre los extremos. La densidad solo exige la existencia de uno.

### Definición 3.8.4 — Propiedad arquimediana de $\mathbb Q$ {#ta-propiedad-arquimediana-q}

Decimos que $\mathbb Q$ satisface la *propiedad arquimediana* respecto de su copia canónica de $\mathbb N$ cuando

$$
\forall q\in\mathbb Q\;\exists n\in\mathbb N\quad q<_{\mathbb Q}\nu(n).
$$

### Teorema 3.8.5 — $\mathbb Q$ es arquimediano {#ta-q-arquimediano}

$\mathbb Q$ satisface la propiedad arquimediana de [Definición 3.8.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-propiedad-arquimediana-q).

**Demostración.**

Sea $q\in\mathbb Q$. Por [Lema 3.7.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-representante-denominador-positivo) podemos escribir

$$
q=\frac a{\iota(k)},\qquad k\in\mathbb N,\qquad k\neq0,\qquad \iota(k)>0.
$$

Buscamos un natural $n$ tal que $a<\iota(k)\iota(n)$. Esta es la desigualdad cruzada que corresponde a $q<\nu(n)$, pues $\nu(n)$ tiene denominador uno.

**Si $a\leq0_{\mathbb Z}$**, basta tomar $n=1$. En efecto,

$$
a\leq0_{\mathbb Z}<\iota(k)=\iota(k)\iota(1)
$$

y [Corolario 3.7.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-estricto-orden-racional) da $q<\nu(1)$.

**Si $a>0_{\mathbb Z}$**, la forma normal con signo de [2.8.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-forma-normal-signo) da $a=\iota(m)$ para algún natural $m\neq0$. En efecto, la otra forma no nula sería $a=-\iota(m)$. Como $0\leq\iota(m)$, al sumar $-\iota(m)$ obtendríamos $a\leq0$, lo que contradice la hipótesis.

Tomemos $n=S(m)$. Tenemos $m<n$ porque $m\in S(m)$ por definición del sucesor y el orden estricto entre naturales coincide con la pertenencia por [1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia). Veamos por qué al multiplicar $n$ por $k$ se conserva la cota estricta sobre $m$.

Como $k\neq0$, por [Teorema 1.2.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-predecesor-natural) existe $r\in\mathbb N$ tal que $k=S(r)=1+r$. Por distributividad y por la ley de la unidad,

$$
kn=(1+r)n=n+rn.
$$

El sumando $rn$ muestra que $n\leq kn$. En consecuencia, $m<kn$. En efecto, por transitividad $m\leq kn$, y si $m=kn$ tendríamos $n\leq m$, en contradicción con $m<n$.

Por [Proposición 2.9.5](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-orden) se sigue que $\iota(m)\leq\iota(kn)$, y la inyectividad de $\iota$ ([Proposición 2.7.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-aritmetica)) excluye la igualdad. Como $\iota$ preserva productos ([Proposición 2.7.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-aritmetica)), concluimos que

$$
a=\iota(m)<\iota(kn)=\iota(k)\iota(n).
$$

Por [Corolario 3.7.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-estricto-orden-racional) obtenemos

$$
q=\frac{\iota(m)}{\iota(k)}<\frac{\iota(n)}{1_{\mathbb Z}}=\nu(n).
$$

En ambos casos hemos encontrado un natural cuya imagen es estrictamente mayor que $q$. ∎

*Consulta* · [densidad del orden racional](../otros/tratado-de-analisis-glosario.md#gl-densidad-orden-racional) · [propiedad arquimediana](../otros/tratado-de-analisis-glosario.md#gl-propiedad-arquimediana)

[Demostraciones de §3.8 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-8)
