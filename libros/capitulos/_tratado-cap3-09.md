## 3.9. Incompletitud de $\mathbb Q$ {#sec-ta-3-9}

Entre dos racionales distintos siempre hay otro racional. ¿Basta esta propiedad para que todo subconjunto no vacío de $\mathbb Q$ acotado superiormente tenga una menor cota superior en $\mathbb Q$?

Estudiaremos la pregunta mediante la comparación de los cuadrados racionales con $2$. Primero probaremos que ningún racional tiene cuadrado igual a $2$. Después veremos qué ocurre cuando buscamos la menor cota superior de los racionales no negativos cuyo cuadrado es menor que $2$. En ambos argumentos trabajaremos sin presuponer que la ecuación $x^2=2$ tenga solución en algún sistema más amplio.

### Notación 3.9.1 — El número dos en los tres sistemas {#ta-numero-dos-tres-sistemas}

En los naturales ponemos

$$
2_{\mathbb N}:=S(1)=1+1.
$$

La última igualdad se sigue de la definición de la suma, pues $1+S(0)=S(1+0)=S(1)$. En los enteros y en los racionales ponemos

$$
2_{\mathbb Z}:=\iota_{\mathbb N}^{\mathbb Z}(2_{\mathbb N}),
\qquad
2_{\mathbb Q}:=\jmath_{\mathbb Z}^{\mathbb Q}(2_{\mathbb Z})
              =\nu_{\mathbb N}^{\mathbb Q}(2_{\mathbb N}).
$$

Las incrustaciones preservan la unidad y la suma. Así, en cada sistema, $2$ es la suma de la unidad consigo misma y $2x=x+x$ por distributividad. Omitiremos el subíndice cuando el contexto determine el sistema. Esta abreviatura conserva la distinción entre un número y su imagen.

En $\mathbb N$ tenemos $0<1<2$, pues cada natural pertenece a su sucesor. La incrustación del corolario 3.8.2 da, en particular,

$$
0_{\mathbb Q}<1_{\mathbb Q}<2_{\mathbb Q}.
$$

El segundo sucesor de cero pertenece a $\omega$ por dos aplicaciones de la clausura por sucesor. De ahí que podamos tomar su imagen primero en los enteros y luego en los racionales.

### Definición 3.9.2 — Paridad natural {#ta-paridad-natural}

Un natural $n$ es **par** si existe $k\in\mathbb N$ tal que $n=2k$. Es **impar** si existe $k\in\mathbb N$ tal que $n=2k+1$.

### Lema 3.9.3 — Dicotomía de paridad {#ta-dicotomia-paridad}

Todo natural es par o impar y ningún natural tiene ambas propiedades.

**Demostración.**

Probaremos las dos afirmaciones en una misma inducción. Usaremos las identidades

$$
S(2k)=2k+1,\qquad
S(2k+1)=(2k+1)+1=2k+2=2S(k).
$$

La primera se sigue de $S(x)=x+1$. Para la segunda agrupamos las dos unidades y aplicamos la distributividad a $2(k+1)$.

El cero es par, pues $0=2\cdot0$. Si fuera impar, tendríamos $0=2k+1=S(2k)$ para algún $k$, en contradicción con [Proposición 1.2.4](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-cero-no-sucesor).

Supongamos que $n$ tiene exactamente una de las dos propiedades.

**Si $n$ es par**, escribimos $n=2k$. Entonces $S(n)=2k+1$ es impar. Si además $S(n)=2r$, tendríamos $r\ne0$, pues $S(n)\ne0$. Por [Teorema 1.2.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-predecesor-natural) existe $t$ tal que $r=S(t)$. Resultaría

$$
S(n)=2S(t)=S(2t+1).
$$

La inyectividad del sucesor daría $n=2t+1$, en contradicción con la hipótesis de inducción.

**Si $n$ es impar**, escribimos $n=2k+1$. Entonces $S(n)=2S(k)$ es par. Si también fuera impar, tendríamos $S(n)=2r+1=S(2r)$ para algún $r$. Por inyectividad, $n=2r$, de nuevo en contradicción con la hipótesis de inducción.

En ambos casos el sucesor tiene exactamente una de las dos propiedades. La inducción concluye la prueba. ∎

### Lema 3.9.4 — Si un cuadrado natural es par, su raíz es par {#ta-cuadrado-par-raiz-par}

Si $n\in\mathbb N$ y $n^2$ es par, entonces $n$ es par.

**Demostración.**

Por [Lema 3.9.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-dicotomia-paridad), $n$ es par o impar. En el segundo caso, $n=2k+1$ para algún natural $k$. Al distribuir los productos obtenemos

$$
\begin{aligned}
n^2&=(2k+1)(2k+1)\\
   &=(2k)^2+2k+2k+1\\
   &=2(2k^2+2k)+1.
\end{aligned}
$$

El natural $2k^2+2k$ atestiguaría que $n^2$ es impar. Esto contradice la hipótesis de que $n^2$ es par, por la exclusión mutua demostrada en [Lema 3.9.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-dicotomia-paridad). Queda el caso en que $n$ es par. ∎

### Teorema 3.9.5 — No existe una raíz cuadrada racional de $2$ {#ta-no-raiz-racional-dos}

No existe $q\in\mathbb Q$ tal que $q^2=2_{\mathbb Q}$.

**Demostración.**

Supongamos que $q^2=2_{\mathbb Q}$. Por [Lema 3.7.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-representante-denominador-positivo) podemos escribir

$$
q=\frac{a}{\iota(n)},\qquad a\in\mathbb Z,\quad n\in\mathbb N,\quad n\ne0.
$$

Aquí $\iota$ es la incrustación de los naturales en los enteros. Si $a=0_{\mathbb Z}$, el criterio de nulidad de una fracción daría $q=0_{\mathbb Q}$ y, por tanto, $q^2=0_{\mathbb Q}$, en contradicción con $2_{\mathbb Q}>0_{\mathbb Q}$.

**Paso a los naturales.** Por la forma normal con signo de los enteros, existe un natural $m\ne0$ tal que $a=\iota(m)$ o $a=-\iota(m)$. En el primer caso, $\iota$ preserva el producto y por eso $a^2=\iota(m^2)$. En el segundo, el cálculo de la proposición [2.8.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-ausencia-divisores-cero-enteros) da $[(0,m)]\,[(0,m)]=[(m^2,0)]$. Así, también en este caso $a^2=\iota(m^2)$.

Al escribir $q^2=2_{\mathbb Q}$ en términos de los representantes obtenemos

$$
\frac{a^2}{\iota(n)^2}=\frac{2_{\mathbb Z}}{1_{\mathbb Z}}.
$$

Por el criterio de igualdad racional, $a^2=2_{\mathbb Z}\,\iota(n)^2$. Así, $\iota(m^2)=\iota(2n^2)$ y la inyectividad de $\iota$ da

$$
\boxed{m^2=2n^2.}
$$

**Descenso en el denominador.** A partir de una solución con $m,n\ne0$ obtendremos otra con denominador estrictamente menor. De este modo la prueba servirá para cualquier representante de $q$, sin exigir que la fracción esté reducida.

Sea $P(n)$ la afirmación de que, si $n\ne0$, ningún natural $m\ne0$ satisface $m^2=2n^2$. Fijemos $n$ y supongamos $P(s)$ para todo $s<n$. Para demostrar $P(n)$, tomemos $n\ne0$ y supongamos que $m\ne0$ cumple la igualdad.

Como $m^2$ es par, [Lema 3.9.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-cuadrado-par-raiz-par) da $m=2r$ con $r\ne0$. Al sustituir obtenemos

$$
2(2r^2)=(2r)^2=2n^2.
$$

Podemos cancelar el factor $2$ en una igualdad natural $2u=2v$. En efecto, al aplicar $\iota$ resulta $2_{\mathbb Z}\,\iota(u)=2_{\mathbb Z}\,\iota(v)$. Puesto que $2_{\mathbb N}\ne0$ y $\iota$ es inyectiva y preserva el cero, $2_{\mathbb Z}\ne0_{\mathbb Z}$. Por la cancelación multiplicativa en $\mathbb Z$ de [Lema 3.1.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-cancelacion-multiplicativa-enteros) obtenemos $\iota(u)=\iota(v)$ y, por inyectividad, $u=v$.

Así pues, $2r^2=n^2$. Ahora $n^2$ es par y [Lema 3.9.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-cuadrado-par-raiz-par) da $n=2s$ con $s\ne0$. Al sustituir y volver a cancelar obtenemos

$$
2r^2=(2s)^2=2(2s^2)
\quad\Longrightarrow\quad
r^2=2s^2.
$$

Falta comprobar que el denominador ha disminuido. Como $s\ne0$, por [Teorema 1.2.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-predecesor-natural) existe $t$ con $s=S(t)$. De aquí

$$
n=2s=s+s=s+S(t).
$$

Por [Lema 1.6.11](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-incremento-positivo) se cumple $s\in n$ y por [Teorema 1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia) resulta $s<n$. La igualdad $r^2=2s^2$, con $r,s\ne0$, contradice entonces $P(s)$. Esto demuestra $P(n)$ bajo la hipótesis inductiva.

Por la inducción fuerte de [Corolario 1.6.15](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-induccion-fuerte), $P(n)$ vale para todo natural $n$. En particular, excluye la solución que obtuvimos de $q$. ∎

### Lema 3.9.6 — Estricta monotonía del cuadrado en los racionales no negativos {#ta-monotonia-cuadrado-no-negativos}

Si $x,y\in\mathbb Q$ y $0_{\mathbb Q}\leq x<y$, entonces $x^2<y^2$.

**Demostración.**

Al sumar $-x$ a $x\leq y$ obtenemos $0\leq y-x$. La igualdad implicaría $x=y$ al sumar $x$ a ambos miembros. Por tanto, $0<y-x$. Además, $0\leq x<y$ da $0<y$ y $y\leq y+x$, de donde $0<y+x$.

Por [Lema 3.7.10](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-positividad-escalamiento-estricto-q), el producto de estos dos factores es positivo. Al desarrollarlo queda

$$
0<(y-x)(y+x)=y^2-x^2.
$$

Sumando $x^2$ obtenemos $x^2\leq y^2$. La igualdad anularía la diferencia que acabamos de probar positiva. Luego $x^2<y^2$. ∎

### Definición 3.9.7 — El conjunto racional asociado a $x^2<2$ {#ta-conjunto-s2}

Definimos por separación en $\mathbb Q$ el conjunto

$$
\boxed{
S_2=\left\{q\in\mathbb Q:
0_{\mathbb Q}\leq q\ \text{y}\ q^2<2_{\mathbb Q}
\right\}.
}
$$

La condición de pertenencia solo exige comparar racionales. Podemos, pues, estudiar las cotas de $S_2$ sin disponer de una raíz cuadrada de $2$.

### Proposición 3.9.8 — $S_2$ es no vacío y está acotado superiormente {#ta-s2-no-vacio-acotado}

Se cumple $1_{\mathbb Q}\in S_2$ y $2_{\mathbb Q}$ es una cota superior de $S_2$.

**Demostración.**

Por la incrustación natural tenemos $0<1<2$ en $\mathbb Q$. Como $1^2=1<2$, se sigue que $1\in S_2$.

Multiplicando $1<2$ por el factor positivo $2$ obtenemos $2<2^2$. Sea ahora $q\in S_2$. Si $2\leq q$, podemos multiplicar esta desigualdad primero por $2$ y después por $q$, pues ambos son no negativos. Así,

$$
2<2^2\leq 2q\leq q^2,
$$

lo que contradice $q^2<2$. Por tricotomía racional, $q<2$. En particular, $q\leq2$ para todo $q\in S_2$. ∎

### Teorema 3.9.9 — $S_2$ no posee supremo racional {#ta-s2-sin-supremo-racional}

El conjunto $S_2$ es no vacío y está acotado superiormente en $\mathbb Q$. Ningún racional es su supremo.

**Demostración.**

Por [Proposición 3.9.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-s2-no-vacio-acotado), $1\in S_2$ y $2$ es una cota superior. Supongamos que $s\in\mathbb Q$ es el supremo de $S_2$. Según la definición [0.7.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-supremo-infimo), $s$ debe cumplir dos condiciones.

1. Para todo $x\in S_2$ se tiene $x\leq s$.
2. Para toda cota superior $u\in\mathbb Q$ de $S_2$ se tiene $s\leq u$.

La primera condición da $1\leq s$, de modo que $s>0$. Por [Teorema 3.9.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-no-raiz-racional-dos) sabemos que $s^2\ne2$. La tricotomía decidible de los racionales ([Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales)) deja dos posibilidades. Si $s^2<2$, buscaremos un elemento de $S_2$ mayor que $s$. Si $2<s^2$, buscaremos una cota superior menor que $s$.

Para decidir cuánto podemos aumentar o disminuir $s$, observemos que

$$
(s+h)^2-s^2=h(2s+h),\qquad
s^2-(s-h)^2=h(2s-h).
$$

En cada caso llamaremos $\delta$ a la diferencia positiva entre $s^2$ y $2$. Queremos que la variación del cuadrado sea menor que $\delta$. Para ello tomaremos

$$
D:=2(s+1),\qquad h:=\frac{\delta}{D}.
$$

Por [Lema 3.7.10](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-positividad-escalamiento-estricto-q), $D>0$ y su recíproco es positivo. Luego $h>0$ y $hD=\delta$. Bastará comparar el segundo factor de cada producto con $D$.

**Primer caso.** Supongamos $s^2<2$ y tomemos $\delta=2-s^2$. Al multiplicar $1\leq s$ por $s\geq0$ obtenemos $s\leq s^2$. Así, $1\leq s^2$ y

$$
0<\delta\leq1<s+1<2(s+1)=D.
$$

La última desigualdad estricta se obtiene multiplicando $1<2$ por $s+1>0$. Al multiplicar $\delta<D$ por $D^{-1}$ resulta $h<1$. Por tanto,

$$
2s+h<2s+1<2s+2=D.
$$

Multiplicando por $h>0$ hallamos $h(2s+h)<hD=\delta$. De aquí

$$
(s+h)^2=s^2+h(2s+h)<s^2+\delta=2.
$$

Como $s+h>s>0$, tenemos un elemento de $S_2$ mayor que $s$. Falla la primera condición.

**Segundo caso.** Supongamos $2<s^2$ y tomemos $\delta=s^2-2$. Esta vez necesitamos asegurar que $s-h$ siga siendo positivo. Puesto que $0<s$ y $s<s+1<D$, se cumple

$$
0<\delta<s^2<s(s+1)<sD.
$$

Al multiplicar por $D^{-1}$ obtenemos $h<s$. Así, $0<s-h<s$. Además,

$$
2s-h<2s<2s+2=D.
$$

Al multiplicar por $h>0$ obtenemos $h(2s-h)<hD=\delta$. Por consiguiente,

$$
(s-h)^2=s^2-h(2s-h)>s^2-\delta=2.
$$

Sea $x\in S_2$. Si $s-h<x$, como $s-h>0$, la monotonía estricta del cuadrado de [Lema 3.9.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-monotonia-cuadrado-no-negativos) daría

$$
2<(s-h)^2<x^2<2.
$$

Por tricotomía, $x\leq s-h$. Esto vale para todo $x\in S_2$, de modo que $s-h$ es una cota superior estrictamente menor que $s$. Falla la segunda condición.

Quedan excluidas las dos posibilidades. Por tanto, $S_2$ carece de supremo en $\mathbb Q$. ∎

*Consulta* · [paridad natural](../otros/tratado-de-analisis-glosario.md#gl-paridad-natural)

[Demostraciones de §3.9 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-9)
