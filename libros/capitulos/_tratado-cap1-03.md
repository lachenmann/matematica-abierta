## 1.3. Teorema de recursión {#sec-ta-1-3}

Fijemos un elemento $x_0$ de un conjunto $X$ y una función $g:X\to X$. Si empezamos en $x_0$ y aplicamos $g$ una y otra vez, obtenemos

$$
x_0,\quad g(x_0),\quad g(g(x_0)),\quad \ldots
$$

Los puntos suspensivos sugieren cómo continuar. ¿Cómo demostrar que esta regla determina una única función cuyo dominio es todo $\mathbb N$?

La inducción nos permitirá demostrar que, para cada $n$, las ecuaciones determinan una única función en $S(n)$. El paso decisivo consistirá en probar que dos de estas funciones coinciden en todos los índices que tienen en común. Podremos entonces reunir sus valores en un solo grafo y obtener así el teorema de recursión.

### Definición 1.3.1 — Restricción de una función {#ta-restriccion-funcion}

Sean $f:A\to B$ y $C\subseteq A$. Llamamos **restricción de $f$ a $C$** a la función

$$
f\upharpoonright C:C\to B
$$

cuyo grafo es $G_f\cap(C\times B)$. La restricción conserva el codominio de $f$.

En el grafo, restringir el dominio a $B$ significa conservar precisamente los pares $(x,y)$ con $x\in B$. Para cada $x\in B$ sobrevive el único par que tenía primera coordenada $x$. Esta observación explica por qué el valor de la función restringida coincide con el de la original.

### Proposición 1.3.2 — Existencia y unicidad de la restricción {#ta-unicidad-restriccion}

La regla anterior determina una única función $f\upharpoonright C:C\to B$.

**Demostración.**

El conjunto $H:=G_f\cap(C\times B)$ existe por separación. Para $c\in C$ y $b\in B$,

$$
\langle c,b\rangle\in H
\iff \langle c,b\rangle\in G_f
\iff b=f(c).
$$

Como $c\in A$, existe exactamente un valor $f(c)\in B$. De ahí que $\langle C,B,H\rangle$ sea una función. El dominio, el codominio y el grafo están fijados, lo que prueba la unicidad. El argumento incluye el caso $C=\varnothing$, en el que $H=\varnothing$. ∎

### Definición 1.3.3 — Aproximación finita de una recursión {#ta-aproximacion-finita-recursion}

Sean $X$ un conjunto, $x_0\in X$, $g:X\to X$ y $n\in\mathbb N$. Una **$n$-aproximación** para $(X,x_0,g)$ es una función

$$
h:S(n)\to X
$$

que satisface

$$
h(0)=x_0
$$

y, para todo $k\in\mathbb N$ tal que $S(k)\in S(n)$,

$$
h(S(k))=g(h(k)).
$$

La proposición 1.2.2 bis garantiza que $0\in S(n)$. A su vez, si $S(k)\in S(n)$, de $k\in S(k)$ y la transitividad de $S(n)$ se sigue que $k\in S(n)$. Por tanto, todos los valores que figuran en las ecuaciones están definidos.

La palabra «aproximación» se refiere aquí a la extensión del dominio. El valor inicial y cada paso que cabe dar dentro de $S(n)$ se determinan con exactitud.

### Lema 1.3.4 — Extensión de una aproximación {#ta-extension-aproximacion}

Si $h:S(n)\to X$ es una $n$-aproximación, existe una única aproximación de índice $S(n)$

$$
h^+:S(S(n))\to X
$$

que extiende a $h$, es decir, que satisface $h^+\upharpoonright S(n)=h$. Su valor en el nuevo índice es necesariamente

$$
h^+(S(n))=g(h(n)).
$$

**Demostración.**

Tenemos $S(S(n))=S(n)\cup\{S(n)\}$. El índice $S(n)$ es nuevo, pues $S(n)\notin S(n)$ por [Proposición 1.2.2](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-transitividad-irreflexividad-naturales). En cambio, $n\in S(n)$, de modo que $h(n)$ ya está definido y $g(h(n))\in X$. Formemos el conjunto

$$
G^+:=G_h\cup\{\langle S(n),g(h(n))\rangle\}.
$$

Para cada $k\in S(n)$, el único par de $G^+$ con primera coordenada $k$ es $\langle k,h(k)\rangle$. Para el argumento nuevo $S(n)$, el único par es el que acabamos de añadir. Así, $G^+$ es el grafo de una función $h^+:S(S(n))\to X$ cuya restricción a $S(n)$ es $h$.

En particular, $h^+(0)=h(0)=x_0$. Sea $k\in\mathbb N$ tal que $S(k)\in S(S(n))$. Si $S(k)\in S(n)$, también $k\in S(n)$ y, por tanto,

$$
h^+(S(k))=h(S(k))=g(h(k))=g(h^+(k)).
$$

Si $S(k)=S(n)$, la inyectividad del sucesor da $k=n$. En este caso la ecuación se cumple por el par que acabamos de añadir.

Finalmente, toda aproximación que extienda a $h$ coincide con ella en $S(n)$ y la ecuación recursiva le impone el valor $g(h(n))$ en el único argumento restante. Esto prueba la unicidad. ∎

### Teorema 1.3.5 — Existencia y unicidad de aproximaciones finitas {#ta-existencia-aproximaciones-finitas}

Para cada $n\in\mathbb N$ existe una única $n$-aproximación para $(X,x_0,g)$.

**Demostración.**

Inducimos sobre $n$. El dominio inicial es $S(0)=\{0\}$. La condición $h(0)=x_0$ determina el grafo $\{\langle 0,x_0\rangle\}$. Ningún sucesor pertenece a $\{0\}$, de modo que el paso recursivo no impone otra condición.

Supongamos que existe una única $n$-aproximación $h$. Por [Lema 1.3.4](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-extension-aproximacion), $h$ se extiende a una aproximación de índice $S(n)$.

Para probar que esta es la única, sea $q$ cualquier aproximación de índice $S(n)$. Su restricción a $S(n)$ conserva el valor inicial y todas las ecuaciones para las que $S(k)\in S(n)$, pues también $k\in S(n)$. Es, por tanto, una $n$-aproximación. Por la hipótesis inductiva coincide con $h$. Luego $q$ extiende a $h$ y la unicidad de la extensión concluye el paso inductivo. ∎

### Lema 1.3.6 — Coherencia de las aproximaciones {#ta-coherencia-aproximaciones}

Sean $h:S(n)\to X$ y $q:S(m)\to X$ aproximaciones para los mismos datos. Si

$$
k\in S(n)\cap S(m),
$$

entonces $h(k)=q(k)$.

**Demostración.**

Fijemos $h$ y $q$ y escribamos $D:=S(n)\cap S(m)$. Por la proposición 1.2.2 bis, $D\subseteq\mathbb N$. Basta, pues, probar por inducción sobre $k\in\mathbb N$ la implicación

$$
k\in D\quad\Longrightarrow\quad h(k)=q(k).
$$

En $0$ ambas funciones toman el valor $x_0$. Supongamos probada la implicación para $k$ y supongamos que $S(k)\in D$. Como $k\in S(k)$ y ambos dominios son transitivos, $k\in D$. Podemos aplicar la hipótesis inductiva y obtenemos

$$
h(S(k))=g(h(k))=g(q(k))=q(S(k)).
$$

Esto completa la inducción. ∎

La coherencia permite leer el valor correspondiente a un índice en cualquier aproximación que lo contenga en su dominio. Ni siquiera hemos tenido que decidir cuál de dos dominios contiene al otro.

### Teorema 1.3.7 — Teorema de recursión sobre $\mathbb N$ {#ta-teorema-recursion-naturales}

Sean $X$ un conjunto, $x_0\in X$ y $g:X\to X$. Existe una única función

$$
f:\mathbb N\to X
$$

tal que

$$
\boxed{f(0)=x_0}
$$

y

$$
\boxed{f(S(n))=g(f(n))}
\qquad(n\in\mathbb N).
$$

**Demostración.**

**Construcción del grafo.** Por separación en $\mathbb N\times X$ formamos el conjunto $G$ de los pares $\langle k,x\rangle$ para los cuales existen un $n\in\mathbb N$ y una $n$-aproximación $h:S(n)\to X$ tales que

$$
k\in S(n)\qquad\text{y}\qquad h(k)=x.
$$

Para cada $k\in\mathbb N$ hay al menos un valor, pues existe una $k$-aproximación y $k\in S(k)$. Si dos aproximaciones aportan valores para el mismo $k$, el lema de coherencia asegura que esos valores coinciden. Así, $G$ es el grafo de una función $f:\mathbb N\to X$.

Para que un par pertenezca a $G$ basta que figure en el grafo de alguna aproximación. Esta condición existencial nos permite formar $G$ sin tener que elegir simultáneamente una aproximación para cada índice.

**Ecuaciones.** Toda aproximación toma el valor $x_0$ en $0$, luego $f(0)=x_0$. Fijemos ahora $n\in\mathbb N$ y tomemos la aproximación $h$ de índice $S(n)$. Su dominio $S(S(n))$ contiene tanto a $n$ como a $S(n)$. Por la definición del grafo y la ecuación de $h$,

$$
f(S(n))=h(S(n))=g(h(n))=g(f(n)).
$$

**Unicidad.** Si $q:\mathbb N\to X$ satisface las mismas ecuaciones, el conjunto

$$
A:=\{n\in\mathbb N:f(n)=q(n)\}
$$

contiene a $0$. Si $n\in A$, entonces

$$
f(S(n))=g(f(n))=g(q(n))=q(S(n)).
$$

Así, $S(n)\in A$. Por inducción, $A=\mathbb N$. Como $f$ y $q$ tienen el mismo dominio y codominio y coinciden en cada argumento, $f=q$. ∎

En la suma y el producto mantendremos fijo un argumento mientras hacemos variar el otro. Necesitamos, por tanto, reunir en una sola función las soluciones que corresponden a los distintos valores de un parámetro.

Para una función $H:A\times B\to C$ escribiremos $H(a,b)$ en lugar de $H(\langle a,b\rangle)$.

### Corolario 1.3.8 — Recursión con parámetros {#ta-recursion-parametros}

Sean $P$ y $X$ conjuntos, $b:P\to X$ y $r:P\times X\to X$. Existe una única función

$$
F:P\times\mathbb N\to X
$$

tal que, para todo $p\in P$ y todo $n\in\mathbb N$,

$$
F(p,0)=b(p)
$$

y

$$
F(p,S(n))=r(p,F(p,n)).
$$

**Demostración.**

Fijemos $p\in P$. La regla $g_p(x):=r(p,x)$ define una función $g_p:X\to X$ por la proposición 0.6.3 bis. Aplicando [Teorema 1.3.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-teorema-recursion-naturales) con valor inicial $b(p)$ y paso $g_p$, obtenemos una única función $f_p:\mathbb N\to X$ que satisface

$$
f_p(0)=b(p),\qquad f_p(S(n))=r(p,f_p(n)).
$$

Para reunir estas soluciones, separamos en $(P\times\mathbb N)\times X$ los pares $\langle\langle p,n\rangle,x\rangle$ para los que existe una función $u:\mathbb N\to X$ tal que

$$
\begin{aligned}
u(0)&=b(p),\\
u(S(j))&=r(p,u(j))\qquad (j\in\mathbb N),\\
u(n)&=x.
\end{aligned}
$$

Aquí $n$ es el índice del valor que buscamos y $j$ recorre todos los naturales. La existencia y la unicidad ya probadas para cada $p$ garantizan que a cada par $\langle p,n\rangle$ le corresponde exactamente un valor, $f_p(n)$. Este grafo define una función $F$ sin recurrir al axioma de elección. De $F(p,n)=f_p(n)$ se siguen las dos ecuaciones del enunciado.

Si $F'$ también las cumple, para cada $p\in P$ la regla $n\mapsto F'(p,n)$ define, por la proposición 0.6.3 bis, una función de $\mathbb N$ en $X$. Por la unicidad en [Teorema 1.3.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-teorema-recursion-naturales), esta función es $f_p$. En consecuencia, $F'(p,n)=F(p,n)$ para cada par del dominio y $F'=F$.

El argumento incluye el caso $P=\varnothing$. Entonces el dominio es vacío y la única función con el codominio indicado tiene grafo vacío. Esto cubre también el caso $X=\varnothing$, pues en tal caso la existencia de $b:P\to X$ obliga a que $P=\varnothing$. ∎

En el corolario anterior, $p$ permanece fijo durante toda la recursión. ¿Qué ocurre si para obtener el valor siguiente necesitamos conocer el índice actual? Podemos registrar en cada paso el par formado por el índice y el valor.

### Corolario 1.3.9 — Recursión con dependencia del índice {#ta-recursion-con-indice}

Sean $X$ un conjunto, $x_0\in X$ y $h:\mathbb N\times X\to X$. Existe una única función

$$
f:\mathbb N\to X
$$

tal que

$$
\boxed{f(0)=x_0}
\qquad\text{y}\qquad
\boxed{f(S(n))=h(n,f(n))}
\qquad(n\in\mathbb N).
$$

**Demostración.**

**Recursión sobre pares.** La hipótesis $x_0\in X$ excluye el caso $X=\varnothing$. Formemos $Y:=\mathbb N\times X$, cuya existencia garantiza [Proposición 0.3.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-7). Definimos $G:Y\to Y$ mediante la regla

$$
G(\langle n,x\rangle):=\langle S(n),h(n,x)\rangle.
$$

Cada elemento de $Y$ tiene una única descomposición como par $\langle n,x\rangle$ con $n\in\mathbb N$ y $x\in X$. Como $S(n)\in\mathbb N$ y $h(n,x)\in X$, la regla determina un único elemento de $Y$. Su grafo se obtiene por separación en $Y\times Y$.

Aplicamos [Teorema 1.3.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-teorema-recursion-naturales) con valor inicial $\langle0,x_0\rangle$ y paso $G$. Obtenemos una única función $u:\mathbb N\to Y$ tal que

$$
u(0)=\langle0,x_0\rangle,
\qquad
u(S(n))=G(u(n)).
$$

**El índice y el valor.** Probemos por inducción ([Teorema 1.1.10](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-principio-induccion)) que, para cada $n\in\mathbb N$, existe $x\in X$ tal que $u(n)=\langle n,x\rangle$. Para $n=0$ sirve $x_0$. Si $u(n)=\langle n,x\rangle$, entonces

$$
u(S(n))=G(\langle n,x\rangle)=\langle S(n),h(n,x)\rangle,
$$

y $h(n,x)\in X$. Queda probada la afirmación.

Por la definición del par ordenado ([Definición 0.3.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-par-ordenado-kuratowski)) y su criterio de igualdad ([Teorema 0.3.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-4)), el valor de la segunda coordenada es único. Aplicamos [Proposición 0.6.3 bis](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-regla-univoca) con dominio $\mathbb N$, codominio $X$ y regla $u(n)=\langle n,x\rangle$. Obtenemos así una función $f:\mathbb N\to X$ cuyo grafo es

$$
\{\langle n,x\rangle\in\mathbb N\times X:u(n)=\langle n,x\rangle\}.
$$

En particular, $u(n)=\langle n,f(n)\rangle$ para todo $n$. Al comparar las segundas coordenadas en las igualdades

$$
\begin{aligned}
\langle0,f(0)\rangle
  &=u(0)=\langle0,x_0\rangle,\\
\langle S(n),f(S(n))\rangle
  &=u(S(n))\\
  &=G(\langle n,f(n)\rangle)\\
  &=\langle S(n),h(n,f(n))\rangle,
\end{aligned}
$$

obtenemos las dos ecuaciones requeridas.

**Unicidad.** Sea $f':\mathbb N\to X$ otra solución. Tenemos $f(0)=x_0=f'(0)$. Si $f(n)=f'(n)$, entonces

$$
f(S(n))=h(n,f(n))=h(n,f'(n))=f'(S(n)).
$$

Por inducción, ambas funciones coinciden en cada argumento. Sus grafos son, pues, iguales y [Proposición 0.6.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-funciones) da $f=f'$. ∎

**Ejemplo.** Tomemos $X=\mathbb N$, $x_0=0$ y $h(n,x)=n$. El paso devuelve el índice y prescinde del valor anterior. Las dos primeras aplicaciones de la regla dan

$$
f(0)=0,\qquad f(1)=h(0,0)=0,\qquad f(S(1))=h(1,0)=1.
$$

En ambos pasos el valor anterior es $0$. Una función del valor anterior por sí solo tendría que asignar a $0$ dos imágenes distintas. Al incorporar el índice distinguimos los pares $\langle 0,0\rangle$ y $\langle 1,0\rangle$.

Volveremos a usar la recursión con dependencia del índice en §§13.10.3, 13.11.5 y 14.1.1.

*Consulta* · [restricción de una función](../otros/tratado-de-analisis-glosario.md#gl-restriccion-funcion) · [aproximación finita de una recursión](../otros/tratado-de-analisis-glosario.md#gl-aproximacion-finita-recursion) · [recursión](../otros/tratado-de-analisis-glosario.md#gl-recursion) · [recursión con parámetros](../otros/tratado-de-analisis-glosario.md#gl-recursion-parametros)

[Demostraciones de §1.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C01.md#s1-3)
