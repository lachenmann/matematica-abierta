## 8.7. Incompletitud secuencial de $\mathbb Q$ {#sec-ta-8-7}

¿Tiene límite racional toda sucesión racional de Cauchy? Volvamos a la ecuación $x^2=2$. Partiremos de dos racionales positivos cuyos cuadrados estén a lados opuestos de $2$. En cada paso reduciremos a la mitad la distancia entre los extremos, conservando esa propiedad.

### Definición 8.7.1 — Completitud secuencial de $\mathbb Q$ {#ta-i-8-7-1}

Diremos que $\mathbb Q$ es *secuencialmente completo* si se cumple

$$
\boxed{
\forall q\in\mathcal C_{\mathbb Q}\;
\exists \ell\in\mathbb Q
\quad
q_n\to_{\mathbb Q}\ell.
}
$$

La fórmula afirma la existencia de un límite para cada sucesión de Cauchy. Por sí sola no especifica un algoritmo que lo calcule. Para refutarla basta exhibir una sucesión de Cauchy que carezca de límite racional.

### Definición 8.7.2 — Operador racional de bisección para $x^2=2$ {#ta-i-8-7-2}

Para $x,y\in\mathbb Q$ definimos su punto medio racional

$$
\mu(x,y)
:=
\frac{x+y}{2_{\mathbb Q}}.
$$

Como $2_{\mathbb Q}\neq0_{\mathbb Q}$, esta división está definida.

Definimos el operador racional de bisección

$$
\Phi_2:
\mathbb Q\times\mathbb Q
\longrightarrow
\mathbb Q\times\mathbb Q
$$

por

$$
\boxed{
\Phi_2(x,y)
=
\begin{cases}
(\mu(x,y),y),
&
\text{si }\mu(x,y)^2<2_{\mathbb Q},
\\[1mm]
(x,\mu(x,y)),
&
\text{si }\neg\bigl(\mu(x,y)^2<2_{\mathbb Q}\bigr).
\end{cases}
}
$$

El operador es total y puede evaluarse sobre representantes racionales. La comparación

$$
\mu(x,y)^2<2_{\mathbb Q}
$$

es decidible por 3.7.6 y determina qué cláusula se aplica. Su grafo se obtiene por separación dentro de

$$
(\mathbb Q\times\mathbb Q)\times(\mathbb Q\times\mathbb Q),
$$

y cada entrada determina un único valor (0.6.3 bis).

El dominio incluye también pares de extremos iguales o invertidos. La condición de que los cuadrados de los extremos queden a lados opuestos de $2$ se estudiará para los pares que se obtienen a partir de $(1,2)$.

Partamos de $(1,2)$. El primer punto medio es $3/2$ y su cuadrado es $9/4>2$. En el segundo paso, el punto medio es $5/4$ y su cuadrado es $25/16<2$. Obtenemos así

$$
(1,2)\longmapsto(1,3/2)\longmapsto(5/4,3/2).
$$

Solo uno de los dos extremos cambia en cada paso de esta bisección.

### Proposición 8.7.3 — Existencia y unicidad de las sucesiones de bisección {#ta-i-8-7-3}

Existe un único par de sucesiones racionales

$$
a=(a_n)_{n\in\mathbb N},
\qquad
b=(b_n)_{n\in\mathbb N}
$$

tales que

$$
a_0=1_{\mathbb Q},
\qquad
b_0=2_{\mathbb Q},
$$

y, si

$$
m_n:=\frac{a_n+b_n}{2_{\mathbb Q}},
$$

entonces para todo $n\in\mathbb N$,

$$
\boxed{
(a_{S(n)},b_{S(n)})
=
\begin{cases}
(m_n,b_n),
&
\text{si }m_n^2<2_{\mathbb Q},
\\[1mm]
(a_n,m_n),
&
\text{si }\neg(m_n^2<2_{\mathbb Q}).
\end{cases}
}
$$

**Demostración.**

Consideremos el conjunto de estados

$$
X:=\mathbb Q\times\mathbb Q
$$

y el estado inicial

$$
p_0:=(1_{\mathbb Q},2_{\mathbb Q})\in X.
$$

El operador $\Phi_2$ de 8.7.2 es una función $X\to X$. El teorema de recursión sobre $\mathbb N$, 1.3.7, produce una única función

$$
p:\mathbb N\longrightarrow X
$$

tal que

$$
p(0)=p_0
$$

y

$$
p(S(n))=\Phi_2(p(n))
$$

para todo $n\in\mathbb N$.

Para cada $n$, como $p(n)\in\mathbb Q\times\mathbb Q$, existen $a_n,b_n\in\mathbb Q$ con

$$
p(n)=\langle a_n,b_n\rangle.
$$

La unicidad de las coordenadas se sigue del teorema característico del par ordenado 0.3.4. Los grafos

$$
G_a
=
\{\langle n,x\rangle\in\mathbb N\times\mathbb Q:
\exists y\in\mathbb Q,\ p(n)=\langle x,y\rangle\}
$$

y

$$
G_b
=
\{\langle n,y\rangle\in\mathbb N\times\mathbb Q:
\exists x\in\mathbb Q,\ p(n)=\langle x,y\rangle\}
$$

determinan por tanto funciones únicas

$$
a,b:\mathbb N\to\mathbb Q.
$$

La ecuación recursiva de $p$ se traduce exactamente en las fórmulas afirmadas para $a$ y $b$. Si $a',b'$ satisfacen esas mismas ecuaciones, la regla $n\mapsto\langle a'_n,b'_n\rangle$ define una función de $\mathbb N$ en $X$ por 0.6.3 bis. Tiene el mismo valor inicial y cumple la misma recurrencia que $p$. Por unicidad coincide con $p$. La igualdad de coordenadas y 8.1.2 dan $a'=a$ y $b'=b$. ∎

> **Elección.** La función de estados $p$ viene dada por el teorema de recursión y cada coordenada está determinada de manera única. No se elige una sucesión de ramas ni una familia de representantes.

> **Contenido efectivo.** Como la rama de $\Phi_2$ se decide racionalmente en cada etapa, la recursión
> produce sucesiones computables $n\mapsto a_n$ y $n\mapsto b_n$.

### Lema 8.7.4 — Invariantes de la bisección racional {#ta-i-8-7-4}

Para las sucesiones $a,b$ de 8.7.3 y todo $n\in\mathbb N$ se cumplen las cuatro afirmaciones siguientes.

1.
   $$
   0_{\mathbb Q}<a_n<b_n;
   $$
2.
   $$
   a_n^2<2_{\mathbb Q}<b_n^2;
   $$
3.
   $$
   a_n\leq a_{S(n)}<b_{S(n)}\leq b_n;
   $$
4.
   $$
   b_{S(n)}-a_{S(n)}
   =
   \frac{b_n-a_n}{2_{\mathbb Q}}.
   $$

Además, si $n,r\in\mathbb N$ y $n\leq r$, entonces

$$
\boxed{
a_n\leq a_r<b_r\leq b_n.
}
$$

**Demostración.**

Procedemos por inducción sobre $n$.

Para $n=0$,

$$
a_0=1_{\mathbb Q},
\qquad
b_0=2_{\mathbb Q}.
$$

Las propiedades de la incrustación natural 3.8.2 dan

$$
0_{\mathbb Q}<1_{\mathbb Q}<2_{\mathbb Q}.
$$

Además,

$$
1_{\mathbb Q}^2=1_{\mathbb Q}<2_{\mathbb Q}.
$$

Como $0_{\mathbb Q}<2_{\mathbb Q}$, la invariancia estricta por traslación da

$$
2_{\mathbb Q}
<
2_{\mathbb Q}+2_{\mathbb Q}
=
2_{\mathbb Q}^2.
$$

Por tanto,

$$
a_0^2<2_{\mathbb Q}<b_0^2,
$$

y las dos primeras propiedades valen en el estado inicial.

Supongamos ahora que

$$
0<a_n<b_n
$$

y

$$
a_n^2<2_{\mathbb Q}<b_n^2.
$$

Sea

$$
m_n=\frac{a_n+b_n}{2_{\mathbb Q}}.
$$

Como $0<2_{\mathbb Q}$, también $0<2_{\mathbb Q}^{-1}$. De $a_n<b_n$ obtenemos

$$
0<b_n-a_n.
$$

Multiplicando por el inverso positivo de $2_{\mathbb Q}$,

$$
0<
\frac{b_n-a_n}{2_{\mathbb Q}}.
$$

Las leyes del cuerpo reducen

$$
m_n-a_n
=
\frac{b_n-a_n}{2_{\mathbb Q}}
$$

y

$$
b_n-m_n
=
\frac{b_n-a_n}{2_{\mathbb Q}},
$$

por lo que

$$
a_n<m_n<b_n.
$$

Por 3.9.5, ningún racional tiene cuadrado igual a $2_{\mathbb Q}$; en particular,

$$
m_n^2\neq2_{\mathbb Q}.
$$

La tricotomía racional de 3.7.6 deja entonces dos posibilidades.

$$
m_n^2<2_{\mathbb Q}
\qquad\text{o}\qquad
2_{\mathbb Q}<m_n^2.
$$

Si $m_n^2<2_{\mathbb Q}$, la recurrencia da

$$
a_{S(n)}=m_n,
\qquad
b_{S(n)}=b_n.
$$

Entonces

$$
a_n<a_{S(n)}<b_{S(n)}=b_n
$$

y

$$
a_{S(n)}^2<2_{\mathbb Q}<b_{S(n)}^2.
$$

Si $2_{\mathbb Q}<m_n^2$, la recurrencia da

$$
a_{S(n)}=a_n,
\qquad
b_{S(n)}=m_n,
$$

por lo que

$$
a_n=a_{S(n)}<b_{S(n)}<b_n
$$

y nuevamente

$$
a_{S(n)}^2<2_{\mathbb Q}<b_{S(n)}^2.
$$

Las dos ramas establecen las desigualdades del punto 3 en el paso actual y conservan los puntos 1 y 2 en el índice siguiente.

Para la anchura, en la primera rama,

$$
b_{S(n)}-a_{S(n)}
=
b_n-m_n
=
\frac{b_n-a_n}{2_{\mathbb Q}},
$$

mientras que en la segunda,

$$
b_{S(n)}-a_{S(n)}
=
m_n-a_n
=
\frac{b_n-a_n}{2_{\mathbb Q}}.
$$

Así vale $4$ en todos los casos.

Por inducción (1.1.10), los puntos 1 y 2 valen para todo índice. El cálculo de cada paso prueba entonces 3 y 4 para ese mismo índice.

Queda la propiedad de anidamiento para índices arbitrarios. Si $n\leq r$, por la definición aritmética del orden natural existe $k\in\mathbb N$ tal que

$$
n+k=r.
$$

Induciendo sobre $k$ y aplicando en cada paso la propiedad $3$, obtenemos

$$
a_n\leq a_r
$$

y

$$
b_r\leq b_n.
$$

Junto con $a_r<b_r$, resulta

$$
a_n\leq a_r<b_r\leq b_n.
$$

Esto completa la demostración. ∎

La decisión de qué extremo sustituir usa la tricotomía racional de 3.7.6. El teorema 3.9.5 permite pasar de la negación de $m_n^2<2$ a la desigualdad estricta $2<m_n^2$ en la segunda rama.

### Lema 8.7.5 — Las anchuras se hacen arbitrariamente pequeñas {#ta-i-8-7-5}

Para todo $\varepsilon\in\mathbb Q$ con $0<\varepsilon$, existe $N\in\mathbb N$ tal que, para todo $n\in\mathbb N$,

$$
N\leq n
\Longrightarrow
0<b_n-a_n<\varepsilon.
$$

**Demostración.**

Escribamos

$$
\delta_n:=b_n-a_n.
$$

Por 8.7.4,

$$
0<\delta_n
$$

y

$$
\delta_{S(n)}
=
\frac{\delta_n}{2_{\mathbb Q}}.
$$

Para evitar presuponer una teoría de exponentes enteros, escribiremos $2_{\mathbb Q}^{-n}$ como abreviatura del producto de $n$ factores $2_{\mathbb Q}^{-1}$. Este producto se define por recursión (1.3.7), con valor inicial $1_{\mathbb Q}$ y paso $t\mapsto t\cdot 2_{\mathbb Q}^{-1}$. Como $\delta_0=1_{\mathbb Q}$, la recurrencia de las anchuras da

$$
\boxed{
\delta_n
=
\left(2_{\mathbb Q}^{-1}\right)^n
=
2_{\mathbb Q}^{-n}.
}
$$

Estableceremos primero la estimación

$$
\boxed{
n\neq0
\Longrightarrow
\nu(n)\delta_n\leq1_{\mathbb Q}.
}
$$

La probaremos por inducción, en la forma equivalente

$$
\nu(S(k))\delta_{S(k)}
\leq
1_{\mathbb Q}
\qquad(k\in\mathbb N).
$$

Para $k=0$, tenemos

$$
\delta_0=b_0-a_0
=
2_{\mathbb Q}-1_{\mathbb Q}
=
1_{\mathbb Q},
$$

y por la fórmula de reducción de la anchura,

$$
\delta_1
=
\frac{1_{\mathbb Q}}{2_{\mathbb Q}}.
$$

Como $\nu(1)=1_{\mathbb Q}$ y $1_{\mathbb Q}<2_{\mathbb Q}$, la inversión del orden para positivos (4.1.3(7)) da

$$
0_{\mathbb Q}
<
2_{\mathbb Q}^{-1}
<
1_{\mathbb Q}^{-1}
=
1_{\mathbb Q}.
$$

Por consiguiente,

$$
\nu(1)\delta_1
=
\frac{1_{\mathbb Q}}{2_{\mathbb Q}}
\leq
1_{\mathbb Q}.
$$

Supongamos ahora

$$
\nu(S(k))\delta_{S(k)}
\leq
1_{\mathbb Q}.
$$

Pongamos $r:=S(k)$. En $\mathbb N$ se tiene $1\leq r$. La compatibilidad del orden natural con la suma implica

$$
S(r)=r+1\leq r+r.
$$

Aplicando la incrustación $\nu$ y sus propiedades,

$$
\nu(S(r))
\leq
\nu(r+r)
=
\nu(r)+\nu(r)
=
2_{\mathbb Q}\nu(r).
$$

Como $\delta_r>0$, la compatibilidad del orden con el producto da

$$
\nu(S(r))\delta_r
\leq
2_{\mathbb Q}\nu(r)\delta_r
\leq
2_{\mathbb Q}.
$$

Multiplicando por el inverso positivo de $2_{\mathbb Q}$,

$$
\nu(S(r))
\frac{\delta_r}{2_{\mathbb Q}}
\leq
1_{\mathbb Q}.
$$

Pero

$$
\delta_{S(r)}
=
\frac{\delta_r}{2_{\mathbb Q}},
$$

y por tanto

$$
\nu(S(r))\delta_{S(r)}
\leq1_{\mathbb Q}.
$$

Como 1.2.7 establece que todo natural no nulo es sucesor de algún natural, la estimación vale para todo $n\neq0$. Para $n=0$ la desigualdad también vale, pues el producto se anula.

Sea ahora $\varepsilon\in\mathbb Q$ con $0<\varepsilon$. Por la positividad del inverso,

$$
0<\varepsilon^{-1}.
$$

La propiedad arquimediana de $\mathbb Q$ (3.8.5) proporciona $N\in\mathbb N$ tal que

$$
\varepsilon^{-1}<\nu(N).
$$

Como el miembro izquierdo es positivo,

$$
0<\nu(N),
$$

de modo que $N\neq0$. Por la estimación anterior,

$$
\nu(N)\delta_N\leq1_{\mathbb Q}.
$$

Multiplicando

$$
\varepsilon^{-1}<\nu(N)
$$

por el racional positivo $\varepsilon$ obtenemos

$$
1_{\mathbb Q}<\varepsilon\nu(N).
$$

Por tanto,

$$
\nu(N)\delta_N
<
\varepsilon\nu(N).
$$

Como $\nu(N)>0$, el escalamiento estricto por un factor positivo permite cancelar $\nu(N)$ y concluir

$$
\delta_N<\varepsilon.
$$

Finalmente, si $N\leq n$, el anidamiento de 8.7.4 da

$$
a_N\leq a_n<b_n\leq b_N,
$$

y por compatibilidad del orden con la suma y la sustracción,

$$
0<\delta_n=b_n-a_n\leq b_N-a_N=\delta_N<\varepsilon.
$$

Esto prueba la afirmación. ∎

> **Elección.** Para una precisión $\varepsilon$ se usa una sola instancia de la propiedad arquimediana. No se construye una elección simultánea de índices para todas las precisiones.

**El primer índice de anchura.** Para cada $\varepsilon\in\mathbb Q_{>0}$, calculamos

$$
W(\varepsilon)=\min\{n\in\mathbb N:2_{\mathbb Q}^{-n}<\varepsilon\}.
$$

Empezamos con la anchura $1$ en el índice cero. Mientras la anchura sea mayor o igual que $\varepsilon$, la dividimos por dos y aumentamos el índice en una unidad. La comparación es decidible y el lema garantiza la terminación. La propiedad que define el conjunto de índices se decide para cada natural, de modo que aquí se aplica también el principio de buen orden de 1.6.14. En particular, $W(1)=1$, pues en el índice cero hay igualdad. Si $\varepsilon>1$, obtenemos $W(\varepsilon)=0$.

### Teorema 8.7.6 — Una sucesión de Cauchy racional sin límite racional {#ta-i-8-7-6}

Sea $a=(a_n)_{n\in\mathbb N}$ la sucesión inferior de la bisección de 8.7.3. Entonces

$$
\boxed{
a\in\mathcal C_{\mathbb Q}
}
$$

pero

$$
\boxed{
\forall \ell\in\mathbb Q,
\qquad
a_n\not\to_{\mathbb Q}\ell.
}
$$

**Demostración.**

#### 1. La sucesión $a$ es de Cauchy

Sea $\varepsilon\in\mathbb Q$ con $0<\varepsilon$. Por 8.7.5, existe $N\in\mathbb N$ tal que

$$
b_N-a_N<\varepsilon.
$$

Para cada $k\geq N$, por 8.7.4,

$$
a_N\leq a_k<b_k\leq b_N.
$$

En particular, si $m,n\geq N$, tanto $a_m$ como $a_n$ pertenecen al intervalo $[a_N,b_N]$.

La tricotomía decidible de $\mathbb Q$ permite comparar $a_m$ y $a_n$. En cualquiera de las dos orientaciones,

$$
|a_m-a_n|
\leq b_N-a_N
<\varepsilon.
$$

Luego $a$ es de Cauchy y

$$
a\in\mathcal C_{\mathbb Q}.
$$

El argumento muestra que $W$ es un módulo efectivo de Cauchy para $a$. Su minimalidad se refiere a la anchura. Por ejemplo, para $\varepsilon=1/2$ obtenemos $W(1/2)=2$. Sin embargo, $a_0=a_1=1$ y $b_1=3/2$. Por anidamiento, $1\leq a_k<3/2$ para todo $k\geq1$, y lo mismo vale para $k=0$. Dos términos cualesquiera distan menos de $1/2$. El menor índice de Cauchy para esta tolerancia es, por tanto, $0$.

#### 2. La sucesión $a$ no posee límite racional

Supongamos que existe $\ell\in\mathbb Q$ tal que

$$
a_n\to_{\mathbb Q}\ell.
$$

Por el anidamiento,

$$
1_{\mathbb Q}=a_0\leq a_n
$$

para todo $n$. Si $\ell<1_{\mathbb Q}$, tomando

$$
\eta:=\frac{1_{\mathbb Q}-\ell}{2_{\mathbb Q}}>0
$$

la convergencia daría, para $n$ suficientemente grande,

$$
a_n<\ell+\eta=\frac{\ell+1_{\mathbb Q}}{2_{\mathbb Q}}<1_{\mathbb Q},
$$

contradicción. Por la tricotomía racional,

$$
1_{\mathbb Q}\leq\ell,
$$

y en particular $0_{\mathbb Q}<\ell$.

Aplicamos ahora 3.7.6 a $\ell^2$ y $2_{\mathbb Q}$.

**Caso 1: $\ell^2=2_{\mathbb Q}$.** Esto contradice 3.9.5.

**Caso 2: $\ell^2<2_{\mathbb Q}$.** Pongamos

$$
d:=2_{\mathbb Q}-\ell^2>0,
\qquad
h:=\frac{d}{2_{\mathbb Q}(2_{\mathbb Q}\ell+1_{\mathbb Q})}>0,
\qquad
r:=\ell+h.
$$

Como $\ell\geq1_{\mathbb Q}$ y $\ell^2<2_{\mathbb Q}$, tenemos
$0<d\leq1_{\mathbb Q}$ y $2(2\ell+1)\geq6$. En particular $0<h<1_{\mathbb Q}$, luego
$h^2<h$. Así

$$
2\ell h+h^2
<
(2\ell+1)h
=
\frac d2
<
d,
$$

y por tanto

$$
r^2=(\ell+h)^2<2_{\mathbb Q}.
$$

Aplicamos la convergencia con precisión $h/2_{\mathbb Q}$ y el estrechamiento de
8.7.5 con la misma precisión. Los dos criterios proporcionan índices que pueden ser distintos. Tomemos como $N$ el mayor de ellos (1.6.5). Se cumplen a la vez

$$
|a_N-\ell|<\frac h2,
\qquad
b_N-a_N<\frac h2.
$$

Entonces

$$
b_N
=a_N+(b_N-a_N)
<\ell+\frac h2+\frac h2
=r.
$$

Pero 8.7.4 da $0<b_N$ y $2_{\mathbb Q}<b_N^2$. Como $0<b_N<r$,
3.9.6 implica

$$
b_N^2<r^2<2_{\mathbb Q},
$$

contradicción.

**Caso 3: $2_{\mathbb Q}<\ell^2$.** Pongamos

$$
d:=\ell^2-2_{\mathbb Q}>0,
\qquad
h:=\frac{d}{2_{\mathbb Q}(2_{\mathbb Q}\ell+1_{\mathbb Q})}>0.
$$

Como $d=\ell^2-2_{\mathbb Q}<\ell^2$ y $\ell\geq1_{\mathbb Q}$,

$$
0<h
<
\frac{\ell^2}{2(2\ell+1)}
<
\ell.
$$

Además,

$$
2\ell h-h^2
<
2\ell h
<
(2\ell+1)h
=
\frac d2
<
d.
$$

Por tanto

$$
(\ell-h)^2
=\ell^2-(2\ell h-h^2)
\gt 2_{\mathbb Q}.
$$

Por la convergencia, para algún $N$,

$$
|a_N-\ell|<h.
$$

La caracterización local de la distancia (8.2.3) da

$$
\ell-h<a_N.
$$

Como $0<\ell-h<a_N$, 3.9.6 implica

$$
2_{\mathbb Q}
<(\ell-h)^2
<a_N^2,
$$

contradiciendo $a_N^2<2_{\mathbb Q}$ de 8.7.4.

Las tres posibilidades de la tricotomía racional son imposibles. Por tanto no existe
$\ell\in\mathbb Q$ con $a_n\to_{\mathbb Q}\ell$. ∎

El teorema 3.9.5 excluye el caso de igualdad. Los otros dos casos de la tricotomía se excluyen mediante desigualdades entre racionales, sin recurrir a la completitud de un cuerpo mayor.

Para calcular un umbral basta detener la bisección la primera vez que la anchura sea menor que la tolerancia. Todos los extremos posteriores pertenecen al intervalo alcanzado en ese paso. Si cambiamos los pares de enteros que representan los extremos por pares equivalentes, el punto medio y la comparación de su cuadrado con $2$ dan el mismo resultado racional. Por inducción se conservan los intervalos y el primer índice de parada.

### Corolario 8.7.7 — $\mathbb Q$ no es secuencialmente completo {#ta-i-8-7-7}

El cuerpo ordenado $\mathbb Q$ no es secuencialmente completo.

**Demostración.**

Por 8.7.6 existe una sucesión

$$
a\in\mathcal C_{\mathbb Q}
$$

que no converge racionalmente a ningún elemento de $\mathbb Q$. Esto niega exactamente la condición de 8.7.1. ∎

### Cierre del capítulo

La sucesión inferior de la bisección es de Cauchy y carece de límite racional. La superior también es de Cauchy, pues para $m,n\geq N$ sus términos pertenecen al mismo intervalo $[a_N,b_N]$ y, por tanto, $|b_m-b_n|\leq b_N-a_N$. El lema 8.7.5 permite hacer esta cota menor que cualquier tolerancia racional positiva.

Las sucesiones son distintas en cada índice. Sin embargo, para todo $\varepsilon>0$ racional existe $N$ tal que

$$
n\geq N\quad\Longrightarrow\quad
|(b_n-a_n)-0|=b_n-a_n<\varepsilon.
$$

Por 8.3.3, la sucesión $b-a$ converge racionalmente a cero. Así, la bisección nos da dos sucesiones distintas cuya diferencia se hace arbitrariamente pequeña. Si tomáramos cada sucesión de Cauchy como un número, ¿qué razón tendríamos para distinguir estos dos números?

Tomaremos como equivalentes dos sucesiones racionales de Cauchy cuya diferencia tienda a cero. Habrá que demostrar que la relación es de equivalencia. Al cambiar los representantes de una suma bastará sumar dos diferencias. Para el producto aparecerán factores que dependen del índice. La acotación de 8.6.3 nos permitirá controlarlos.

**Nota de verificación.** El [cotejo del capítulo 8](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/CIERRE-C08.md) distingue la demostración de 8.7.6 de la formalizada en Lean. Esta última deduce primero que, si el extremo inferior convergiera a un racional, el superior convergería al mismo racional. Los [procedimientos sobre módulos](https://github.com/lachenmann/tratado-analisis-lean/blob/main/TratadoAnalisis/Cauchy/Chapter08EffectiveModuli.lean) y la [búsqueda del primer índice de anchura](https://github.com/lachenmann/tratado-analisis-lean/blob/main/TratadoAnalisis/Cauchy/Chapter08Width.lean) especifican qué datos permiten efectuar los cálculos.

*Consulta* · [propiedad arquimediana](../otros/tratado-de-analisis-glosario.md#gl-propiedad-arquimediana)

[Demostraciones de §8.7 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-7)
