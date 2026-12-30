## 4.1. Cuerpos ordenados {#sec-ta-4-1}

### Definición 4.1.1 — Cuerpo ordenado {#ta-cuerpo-ordenado}

Un **cuerpo ordenado** es un cuerpo

$$
(F,+,\cdot,0_F,1_F)
$$

provisto de un orden total $\leq_F$ que satisface las dos condiciones siguientes para cualesquiera $x,y,z\in F$.

1. Si $x\leq_F y$, entonces $x+z\leq_F y+z$.
2. Si $0_F\leq_F x$ y $0_F\leq_F y$, entonces $0_F\leq_F xy$.

Omitiremos los subíndices de $0$, $1$, $\leq$ y $<$ cuando se entienda en qué cuerpo trabajamos. Como en la definición [0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto), escribimos $x<y$ si $x\leq y$ y $x\neq y$.

La primera condición permite trasladar una desigualdad. Para deshacer la traslación basta sumar $-z$. La segunda condición afirma que el producto de dos elementos no negativos es no negativo. ¿Cómo se deduce de ella que podemos multiplicar una desigualdad por un elemento positivo? Empezaremos por recordar algunas identidades que valen en cualquier cuerpo.

### Lema 4.1.2 — Identidades algebraicas elementales en un cuerpo {#ta-identidades-elementales-cuerpo}

Sea $F$ un cuerpo. Para cualesquiera $x,y,r\in F$ se cumplen las siguientes afirmaciones.

1. $x0_F=0_F=0_Fx$.
2. $(-x)y=-(xy)=x(-y)$ y $(-x)(-y)=xy$.
3. Si $r\neq0_F$ y $rx=ry$, entonces $x=y$.
4. Si $xy=0_F$, entonces $x=0_F$ o $y=0_F$.

También se puede probar directamente, sin recurrir a la disyunción del punto 4, que

$$
\boxed{x\neq0_F\ \text{y}\ y\neq0_F\ \Longrightarrow\ xy\neq0_F.}
$$

**Demostración.**

Por distributividad,

$$
x0_F=x(0_F+0_F)=x0_F+x0_F.
$$

Al sumar $-(x0_F)$ a ambos miembros queda $0_F=x0_F$. La conmutatividad del producto da $0_Fx=0_F$.

Para reconocer el opuesto de $xy$, calculamos

$$
(-x)y+xy=((-x)+x)y=0_Fy=0_F.
$$

La unicidad del opuesto da $(-x)y=-(xy)$. Por conmutatividad, $x(-y)=(-y)x=-(yx)=-(xy)$. Al cambiar los dos signos resulta

$$
(-x)(-y)=-((-x)y)=-(-(xy))=xy.
$$

Supongamos ahora que $r\neq0_F$ y $rx=ry$. Al multiplicar por $r^{-1}$ obtenemos

$$
x=r^{-1}(rx)=r^{-1}(ry)=y.
$$

En particular, si $x\neq0_F$ y $xy=0_F$, entonces $xy=x0_F$ y la cancelación da $y=0_F$. De aquí se sigue directamente que, si ambos factores son distintos de cero, el producto también lo es.

Para probar el punto 4 supongamos ahora que el producto es cero. Por el tercero excluido, $x=0_F$ o $x\neq0_F$. En el primer caso ya tenemos una de las alternativas buscadas. En el segundo, la cancelación que acabamos de justificar da $y=0_F$. En ambos casos concluimos que

$$
xy=0_F\Longrightarrow x=0_F\lor y=0_F.
$$

En esta demostración usamos el tercero excluido para obtener la disyunción del punto 4. La disyunción implica la forma negativa por sí sola. En efecto, si ambos factores son distintos de cero, cada una de las dos alternativas conduce a contradicción. La prueba directa de la forma negativa evita esa distinción de casos. ∎

### Lema 4.1.3 — Cálculo elemental de signos en un cuerpo ordenado {#ta-calculo-signos-cuerpo-ordenado}

Sea $F$ un cuerpo ordenado. Para cualesquiera $x,y,z,r\in F$ se cumplen las siguientes propiedades.

1. $x\leq y$ si y solo si $0\leq y-x$.
2. $x\leq y$ si y solo si $-y\leq -x$.
3. $0<1$.
4. $x^2\geq0$.
5. Si $x>0$ y $y>0$, entonces $xy>0$.
6. Si $x>0$, entonces $x^{-1}>0$.
7. Si $0<x<y$, entonces $0<y^{-1}<x^{-1}$.
8. $x<y$ si y solo si $x+z<y+z$.
9. Si $r>0$, entonces $x<y$ si y solo si $xr<yr$.

**Demostración.**

**Traslaciones y opuestos.** Para el punto 1, sumar $-x$ transforma $x\leq y$ en $0\leq y-x$. Sumar $x$ devuelve la desigualdad inicial. Para el punto 2, si sumamos $-x-y$ a $x\leq y$ obtenemos $-y\leq -x$. La misma regla aplicada a esta última desigualdad da $x\leq y$.

Podemos probar ya el punto 8. Si $x<y$, tenemos $x+z\leq y+z$. Una igualdad implicaría $x=y$ al sumar $-z$, de modo que $x+z<y+z$. La implicación recíproca se obtiene trasladando esta última desigualdad por $-z$.

**Cuadrados y unidad.** Probemos primero el punto 4. Por totalidad, $0\leq x$ o $x\leq0$. En el primer caso, la segunda condición de la definición de cuerpo ordenado da $0\leq x^2$. En el segundo, el punto 2 da $0\leq -x$ y el lema anterior permite escribir

$$
0\leq(-x)^2=x^2.
$$

En particular, $0\leq1^2=1$. Como en un cuerpo $0\neq1$, se sigue $0<1$. Esto prueba el punto 3.

**Productos e inversos.** Para el punto 5, si $0<x$ y $0<y$, tenemos $0\leq xy$. Como ambos factores son distintos de cero, también $xy\neq0$ por el argumento directo del lema anterior. Así, $0<xy$. En este paso se prescinde de la disyunción de `TA-LEM-00019(4)`.

Para el punto 6, supongamos $0<x$. Entonces existe $x^{-1}$ y el punto 4 da $0\leq(x^{-1})^2$. Como $x$ y $(x^{-1})^2$ son no negativos, obtenemos

$$
0\leq x(x^{-1})^2=(xx^{-1})x^{-1}=x^{-1}.
$$

Si $x^{-1}=0$, tendríamos $1=xx^{-1}=0$, lo que es imposible. Por tanto $0<x^{-1}$.

**Multiplicación de una desigualdad.** Para el punto 9 conviene empezar con $x\leq y$ y $0\leq r$. Por el punto 1, $0\leq y-x$. La segunda condición de la definición y las reglas de los signos del lema anterior dan

$$
0\leq(y-x)r=yr-xr.
$$

De nuevo por el punto 1, $xr\leq yr$. Si además $x<y$ y $0<r$, la igualdad $xr=yr$ daría $x=y$ por cancelación. Luego $xr<yr$.

Recíprocamente, supongamos $xr<yr$ con $0<r$. Por el punto 6, $0<r^{-1}$. Aplicando la implicación que acabamos de probar al factor $r^{-1}$, resulta

$$
x=(xr)r^{-1}<(yr)r^{-1}=y.
$$

Queda el punto 7. De $0<x<y$ se sigue que ambos inversos son positivos. Por el punto 5, su producto es positivo. Al multiplicar $x<y$ por ese producto obtenemos

$$
y^{-1}=x(x^{-1}y^{-1})<y(x^{-1}y^{-1})=x^{-1}.
$$

Por tanto $0<y^{-1}<x^{-1}$. ∎

> **Nota fundacional.** La totalidad del orden interviene en la forma $a\leq b\lor b\leq a$. Cuando ambas desigualdades se cumplen, cualquiera de los dos argumentos es válido. La prueba no requiere decidir la igualdad de dos elementos arbitrarios de $F$.

### Proposición 4.1.4 — $\mathbb Q$ es un cuerpo ordenado {#ta-q-cuerpo-ordenado}

Con la suma, el producto y el orden construidos en el capítulo anterior, el sistema

$$
(\mathbb Q,+,\cdot,0_{\mathbb Q},1_{\mathbb Q},\leq_{\mathbb Q})
$$

es un cuerpo ordenado en el sentido de [Definición 4.1.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado).

**Demostración.**

[Teorema 3.6.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-q-es-cuerpo) establece las leyes de cuerpo en $\mathbb Q$ y [Teorema 3.7.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-orden-racional-total) establece que $\leq_{\mathbb Q}$ es un orden total.

Verifiquemos las dos condiciones de [Definición 4.1.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado). La primera, que permite pasar de $x\leq y$ a $x+z\leq y+z$, es la primera afirmación de [Proposición 3.7.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-orden-racional-compatible-operaciones).

Para la segunda, supongamos $0\leq x$ y $0\leq y$. Aplicamos la segunda parte de [Proposición 3.7.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-orden-racional-compatible-operaciones) a la desigualdad $0\leq x$ con el factor no negativo $y$. Resulta

$$
0\cdot y\leq xy.
$$

Por `TA-LEM-00019(1)`, aplicado al cuerpo $\mathbb Q$, el primer miembro es cero. Tenemos así $0\leq xy$, como exige [Definición 4.1.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado). ∎

En $\mathbb Q$ disponíamos de una copia de los naturales obtenida por composición de dos incrustaciones. ¿Cómo reconocer los naturales en un cuerpo ordenado cualquiera? Basta comenzar en el cero del cuerpo y sumar repetidamente su unidad.

### Definición 4.1.5 — Aplicación de numerales naturales en un cuerpo ordenado {#ta-numerales-naturales-cuerpo-ordenado}

Sea $F$ un cuerpo ordenado. A cada $x\in F$ le corresponde un único elemento $x+1_F$ de $F$. Esta regla define una función de $F$ en $F$. Tomándola como paso de la recursión y partiendo de $0_F$, el teorema [1.3.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-teorema-recursion-naturales) da una única función

$$
\nu_F:\mathbb N\to F
$$

tal que, para todo $n\in\mathbb N$,

$$
\boxed{
\nu_F(0)=0_F,\qquad
\nu_F(S(n))=\nu_F(n)+1_F.
}
$$

Llamaremos a $\nu_F$ **aplicación canónica de numerales naturales** de $F$. El índice $n$ pertenece a $\mathbb N$ y el numeral $\nu_F(n)$ pertenece a $F$.

También se puede dejar variable el punto de partida. Por el corolario [1.3.8](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-recursion-parametros), con $P=X=F$, $b(a)=a$ y $r(a,x)=x+1_F$, obtenemos una función $u:F\times\mathbb N\to F$ con $u(a,0)=a$ y $u(a,S(n))=u(a,n)+1_F$. Por unicidad, $\nu_F(n)=u(0_F,n)$.

### Proposición 4.1.6 — Aritmética y orden de los numerales naturales {#ta-aritmetica-orden-numerales}

Sea $F$ un cuerpo ordenado. Para cualesquiera $m,n\in\mathbb N$ se cumplen las siguientes afirmaciones.

1. $\nu_F(1)=1_F$.
2. $\nu_F(m+n)=\nu_F(m)+\nu_F(n)$.
3. $\nu_F(mn)=\nu_F(m)\nu_F(n)$.
4. Si $m<n$, entonces $\nu_F(m)<\nu_F(n)$.
5. La aplicación $\nu_F$ es inyectiva y preserva y refleja el orden natural.

**Demostración.**

**Unidad y suma.** De la definición de la unidad natural obtenemos

$$
\nu_F(1)=\nu_F(S(0))=\nu_F(0)+1_F=1_F.
$$

Fijemos $m$. Probaremos la fórmula de la suma por inducción sobre $n$. Para $n=0$ resulta

$$
\nu_F(m+0)=\nu_F(m)=\nu_F(m)+\nu_F(0).
$$

Si la fórmula vale para $n$, la recursión de la suma natural y la de $\nu_F$ dan

$$
\begin{aligned}
\nu_F(m+S(n))
&=\nu_F(S(m+n))\\
&=\nu_F(m+n)+1_F\\
&=(\nu_F(m)+\nu_F(n))+1_F\\
&=\nu_F(m)+\nu_F(S(n)).
\end{aligned}
$$

**Producto.** Con el mismo $m$ fijo, la absorción del cero del lema 4.1.2 da

$$
\nu_F(m\cdot0)=0_F=\nu_F(m)\nu_F(0).
$$

Si la fórmula del producto vale para $n$, recurrimos a la fórmula de la suma ya probada y a la distributividad en $F$ para obtener

$$
\begin{aligned}
\nu_F(m\cdot S(n))
&=\nu_F(mn+m)\\
&=\nu_F(mn)+\nu_F(m)\\
&=\nu_F(m)\nu_F(n)+\nu_F(m)\\
&=\nu_F(m)(\nu_F(n)+1_F)\\
&=\nu_F(m)\nu_F(S(n)).
\end{aligned}
$$

**Orden.** Como $0_F<1_F$, una traslación da, para cualquier natural $r$,

$$
\nu_F(r)<\nu_F(r)+1_F=\nu_F(S(r)).
$$

De aquí se sigue por inducción que $0_F\leq\nu_F(r)$ para todo $r$. En efecto, el caso inicial es la igualdad $\nu_F(0)=0_F$. Si $0_F\leq\nu_F(r)$, la desigualdad anterior da $0_F<\nu_F(S(r))$ y, en particular, $0_F\leq\nu_F(S(r))$.

Si $k$ es un natural distinto de cero, [Teorema 1.2.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-predecesor-natural) da un $r\in\mathbb N$ tal que $k=S(r)$. La desigualdad estricta del paso de inducción muestra entonces que $0_F<\nu_F(k)$.

Supongamos $m\leq n$. Por la definición del orden natural existe $k\in\mathbb N$ tal que $n=m+k$. De la fórmula de la suma se sigue

$$
\nu_F(m)\leq\nu_F(m)+\nu_F(k)=\nu_F(n).
$$

Si $m<n$, necesariamente $k\neq0$, pues $k=0$ daría $n=m$. Ahora $0_F<\nu_F(k)$ y la traslación por $\nu_F(m)$ da $\nu_F(m)<\nu_F(n)$.

**Inyectividad y reflexión del orden.** Por [Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales) podemos decidir cuál de las tres alternativas $m<n$, $m=n$, $n<m$ se cumple. Si $\nu_F(m)=\nu_F(n)$, las dos desigualdades estrictas son imposibles por el punto 4. Por tanto $m=n$.

Si $\nu_F(m)\leq\nu_F(n)$, el caso $n<m$ daría $\nu_F(n)<\nu_F(m)$, en contradicción con la antisimetría. Por [Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales) queda $m=n$ o $m<n$. En ambos casos $m\leq n$. ∎

¿Qué elementos de $F$ pertenecen necesariamente a todos sus subcuerpos? Para responder conviene precisar qué operaciones debe admitir un subconjunto de $F$.

### Definición 4.1.7 — Subcuerpo {#ta-subcuerpo}

Sea $F$ un cuerpo. Un subconjunto $K\subseteq F$ es un **subcuerpo** de $F$ si satisface las cuatro condiciones siguientes.

1. $0_F,1_F\in K$.
2. Si $x,y\in K$, entonces $x+y\in K$ y $xy\in K$.
3. Si $x\in K$, entonces $-x\in K$.
4. Si $x\in K$ y $x\neq0_F$, entonces $x^{-1}\in K$.

Las dos operaciones de $F$, restringidas a $K\times K$, toman sus valores en $K$. Con el codominio restringido a $K$ obtenemos así la suma y el producto en $K$. Las identidades de cuerpo siguen siendo válidas para elementos de $K$, que contiene los dos neutros, los opuestos y los inversos de sus elementos no nulos. Por tanto, $K$ es un cuerpo con estas operaciones.

### Definición 4.1.8 — Subcuerpo primo {#ta-subcuerpo-primo}

Sea $F$ un cuerpo. Por separación en $\mathcal P(F)$ formamos la familia de todos sus subcuerpos,

$$
\mathcal S_F
:=
\{K\in\mathcal P(F):K\text{ es un subcuerpo de }F\}.
$$

Tenemos $F\in\mathcal S_F$. La familia posee, pues, al menos un miembro. Llamamos **subcuerpo primo** de $F$ a la intersección

$$
\boxed{P_F:=\bigcap_{K\in\mathcal S_F}K.}
$$

En particular, para $x\in F$,

$$
x\in P_F\iff\forall K\in\mathcal S_F\;(x\in K).
$$

Comprobemos que esta intersección es a su vez un subcuerpo.

### Proposición 4.1.9 — Minimalidad del subcuerpo primo {#ta-minimalidad-subcuerpo-primo}

$P_F$ es un subcuerpo de $F$ y está contenido en todo subcuerpo de $F$.

**Demostración.**

Como $F\in\mathcal S_F$, se tiene $P_F\subseteq F$. Cada miembro de $\mathcal S_F$ contiene $0_F$ y $1_F$, de modo que ambos pertenecen a $P_F$.

Sean $x,y\in P_F$ y sea $K\in\mathcal S_F$ arbitrario. Tenemos $x,y\in K$, luego $x+y$, $xy$ y $-x$ pertenecen a $K$. Si $x\neq0_F$, también $x^{-1}\in K$. Como esto vale para todo $K$ de la familia, los mismos elementos pertenecen a $P_F$. Quedan verificadas las cuatro condiciones de [Definición 4.1.7](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-subcuerpo).

Por último, todo subcuerpo $K$ de $F$ pertenece a $\mathcal S_F$, por lo que $P_F\subseteq K$. ∎

### Corolario 4.1.10 — Los numerales naturales pertenecen al subcuerpo primo {#ta-numerales-subcuerpo-primo}

Si $F$ es un cuerpo ordenado, entonces

$$
\nu_F(n)\in P_F
$$

para todo $n\in\mathbb N$.

**Demostración.**

Por la proposición anterior, $P_F$ es un subcuerpo. En particular, $\nu_F(0)=0_F\in P_F$. Si $\nu_F(n)\in P_F$, como $1_F\in P_F$ y $P_F$ es cerrado bajo la suma, resulta

$$
\nu_F(S(n))=\nu_F(n)+1_F\in P_F.
$$

La inducción completa la prueba. ∎

### Teorema 4.1.11 — Todo cuerpo ordenado es densamente ordenado {#ta-cuerpo-ordenado-denso}

Si $x<y$ en un cuerpo ordenado $F$, existe $m\in F$ tal que

$$
x<m<y.
$$

**Demostración.**

Buscamos el punto medio de los dos elementos dados. Para dividir por $1+1$ observemos que, al sumar $1$ a $0<1$, resulta $1<1+1$. Por tanto $0<1+1$ y su inverso existe y es positivo. Pongamos

$$
m:=(x+y)(1+1)^{-1}.
$$

Al sumar $x$ a los dos miembros de $x<y$ obtenemos $x+x<x+y$. Al sumar $y$ obtenemos $x+y<y+y$. Junto con la distributividad, estas dos desigualdades dan

$$
(1+1)x<x+y<(1+1)y.
$$

La multiplicación por el factor positivo $(1+1)^{-1}$ conserva ambas desigualdades y da $x<m<y$. ∎

Así se explica que podamos intercalar un elemento entre dos elementos distintos sin saber todavía si el cuerpo es arquimediano o completo. El punto medio pertenece al cuerpo en el que hemos hecho el cálculo. ¿En qué condiciones habrá entre los dos extremos un elemento del subcuerpo primo?

*Consulta* · [cuerpo ordenado](../otros/tratado-de-analisis-glosario.md#gl-cuerpo-ordenado) · [aplicación canónica de numerales naturales](../otros/tratado-de-analisis-glosario.md#gl-numerales-naturales-cuerpo-ordenado) · [subcuerpo](../otros/tratado-de-analisis-glosario.md#gl-subcuerpo) · [subcuerpo primo](../otros/tratado-de-analisis-glosario.md#gl-subcuerpo-primo)

[Demostraciones de §4.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-1)
