## 0.6. Funciones {#sec-ta-0-6}

El grafo de una función reúne los pares formados por cada argumento y su valor. ¿Basta conocer esos pares para saber cuál es el codominio? Si una función toma todos sus valores en $B$, también los toma en cualquier conjunto que contenga a $B$. El grafo permite recuperar el recorrido, pero deja abierta la elección del codominio.

En este tratado el dominio y el codominio formarán parte de la función, junto con su grafo. Esta convención permitirá precisar, en particular, qué significa que una función sea sobreyectiva.

### Definición 0.6.1 — Función como dominio, codominio y grafo {#ta-funcion}

Una función $f$ de $A$ en $B$ es un triple

$$
f=\langle A,B,G_f\rangle,
$$

donde

$$
G_f\subseteq A\times B
$$

y

$$
\forall a\in A\;\exists!b\in B
\quad
\langle a,b\rangle\in G_f.
$$

El conjunto $A$ es el dominio, $B$ el codominio y $G_f$ el grafo.

### Notación 0.6.2 — Flecha y evaluación {#ta-flecha-evaluacion}

Para una función con dominio $A$ y codominio $B$, escribiremos

$$
f:A\to B.
$$

Si $a\in A$, el único $b\in B$ tal que $\langle a,b\rangle\in G_f$ se denotará

$$
f(a).
$$

Así, para $a\in A$ y $b\in B$,

$$
f(a)=b\quad\Longleftrightarrow\quad\langle a,b\rangle\in G_f.
$$

La expresión $f(a)$ designa un elemento de $B$. Es la igualdad $f(a)=b$ la que abrevia una afirmación de pertenencia al grafo.

> **Nota fundacional.** La existencia y la unicidad del valor de $f$ en $a$ justifican la notación $f(a)$. Para calcular ese valor a partir de un código de $a$ hace falta, además, un procedimiento efectivo de evaluación.

### Proposición 0.6.3 — Criterio de igualdad de funciones {#ta-igualdad-funciones}

Sean

$$
f=\langle A,B,G_f\rangle,
\qquad
g=\langle C,D,G_g\rangle
$$

funciones. Entonces

$$
f=g
$$

si y solo si

$$
A=C,\qquad B=D,\qquad G_f=G_g.
$$

**Demostración.**

La afirmación se sigue del criterio característico del par ordenado aplicado dos veces a la codificación de triples fijada en [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas). ∎

**Escolio.** Consideremos los triples

$$
\langle\varnothing,\varnothing,\varnothing\rangle
\qquad\text{y}\qquad
\langle\varnothing,\{\varnothing\},\varnothing\rangle.
$$

Los dos triples definen funciones, pues el dominio vacío no contiene ningún elemento al que haya que asignar un valor. Las funciones tienen el mismo grafo y son distintas porque $\varnothing\ne\{\varnothing\}$.

### Proposición 0.6.3 bis — Definición de funciones por una regla unívoca {#ta-regla-univoca}

Sean $A$ y $B$ conjuntos y sea $\varphi(x,y)$ una fórmula, que puede contener parámetros, tal que

$$
\forall a\in A\;\exists!\,b\in B\;\varphi(a,b).
$$

Entonces existe una única función $f:A\to B$ tal que

$$
\boxed{\varphi(a,f(a))\qquad(a\in A).}
$$

Su grafo es

$$
G_f=\{\langle a,b\rangle\in A\times B:\varphi(a,b)\}.
$$

**Demostración.**

Por separación en $A\times B$ ([Proposición 0.3.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-7)) existe el conjunto

$$
G:=\{\langle a,b\rangle\in A\times B:\varphi(a,b)\}.
$$

Por hipótesis, para cada $a\in A$ hay un único $b\in B$ tal que $\langle a,b\rangle\in G$. Por [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion), el triple $f:=\langle A,B,G\rangle$, codificado según [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), es una función de $A$ en $B$. Como $\langle a,f(a)\rangle\in G$, se cumple $\varphi(a,f(a))$ para todo $a\in A$.

Sea $f':A\to B$ otra función que satisface $\varphi(a,f'(a))$ para todo $a\in A$. Por la unicidad supuesta, $f'(a)=f(a)$ para cada $a\in A$. Por tanto, para $\langle a,b\rangle\in A\times B$,

$$
\begin{aligned}
\langle a,b\rangle\in G_{f'}
&\iff b=f'(a)\\
&\iff b=f(a)\\
&\iff\langle a,b\rangle\in G.
\end{aligned}
$$

Ambos grafos están contenidos en $A\times B$, de modo que son iguales por extensionalidad. Por [Proposición 0.6.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-funciones), se sigue que $f=f'$. ∎

**Observación.** Como ocurre con el esquema de separación, el enunciado anterior tiene una instancia para cada fórmula $\varphi$. Cuando $\varphi(a,b)$ expresa que $b=t(a)$ y hemos demostrado que $t(a)$ designa un único elemento de $B$ para cada $a\in A$, escribiremos simplemente $f(a):=t(a)$.

La segunda parte de la demostración proporciona un criterio que usaremos a menudo. **Dos funciones con el mismo dominio y el mismo codominio son iguales si coinciden en cada punto de su dominio.**

Una operación binaria en $A$ cabe en la misma construcción. El argumento es ahora un par $(x,y)\in A\times A$. Si a cada par le corresponde un único $z\in A$, los pares $((x,y),z)$ forman el grafo de una función de $A\times A$ en $A$.

### Definición 0.6.4 — Identidad y composición de funciones {#ta-identidad-composicion-funciones}

Para un conjunto $A$, la proposición 0.6.3 bis, aplicada a la fórmula $y=x$, define la función identidad

$$
\operatorname{id}_A:A\to A,
\qquad
\operatorname{id}_A(a)=a.
$$

Si

$$
f:A\to B,
\qquad
g:B\to C,
$$

a cada $a\in A$ le corresponde un único valor $f(a)\in B$ y a este, a su vez, un único valor $g(f(a))\in C$. La misma proposición permite definir la composición

$$
g\circ f:A\to C,
\qquad
(g\circ f)(a):=g(f(a)).
$$

Su grafo es la composición relacional de los grafos de $f$ y $g$ ([Definición 0.4.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-composicion-relaciones)). En efecto, para $\langle a,c\rangle\in A\times C$,

$$
\begin{aligned}
\langle a,c\rangle\in G_{g\circ f}
&\iff c=g(f(a))\\
&\iff \exists b\in B\,\bigl(\langle a,b\rangle\in G_f
                    \land\langle b,c\rangle\in G_g\bigr)\\
&\iff \langle a,c\rangle\in G_g\circ G_f,
\end{aligned}
$$

pues el único $b$ con $\langle a,b\rangle\in G_f$ es $f(a)$.

### Proposición 0.6.5 — Asociatividad y leyes de identidad {#ta-asociatividad-identidad-funciones}

Si

$$
f:A\to B,\qquad
g:B\to C,\qquad
h:C\to D,
$$

entonces

$$
h\circ(g\circ f)=(h\circ g)\circ f,
$$

y

$$
\operatorname{id}_B\circ f=f,
\qquad
f\circ\operatorname{id}_A=f.
$$

**Demostración.**

Las funciones comparadas tienen, en cada igualdad, el mismo dominio y codominio. Para cada $a\in A$,

$$
[h\circ(g\circ f)](a)
=
h(g(f(a)))
=
[(h\circ g)\circ f](a).
$$

Asimismo,

$$
(\operatorname{id}_B\circ f)(a)=f(a)=(f\circ\operatorname{id}_A)(a).
$$

Las tres identidades se siguen del criterio de igualdad puntual que dedujimos de [Proposición 0.6.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-funciones) en la observación posterior a la proposición 0.6.3 bis. ∎

### Definición 0.6.6 — Inyectividad, sobreyectividad y biyectividad {#ta-inyectiva-sobreyectiva-biyectiva}

Sea $f:A\to B$.

- $f$ es inyectiva si, para cualesquiera $a,a'\in A$, la igualdad $f(a)=f(a')$ implica $a=a'$.
- $f$ es sobreyectiva si para todo $b\in B$ existe $a\in A$ tal que $f(a)=b$.
- $f$ es biyectiva si es inyectiva y sobreyectiva.

### Teorema 0.6.7 — Caracterización de las funciones invertibles {#ta-funciones-invertibles}

Una función $f:A\to B$ es biyectiva si y solo si existe una función $g:B\to A$ tal que

$$
g\circ f=\operatorname{id}_A
\qquad\text{y}\qquad
f\circ g=\operatorname{id}_B.
$$

En tal caso, $g$ es única.

**Demostración.**

Supongamos primero que $f$ es biyectiva. Para cada $b\in B$, la sobreyectividad garantiza la existencia de algún $a\in A$ con $f(a)=b$, y la inyectividad garantiza su unicidad. Definimos por separación

$$
G_g
:=
\{\langle b,a\rangle\in B\times A:f(a)=b\}.
$$

Este grafo es la relación inversa $(G_f)^{-1}$ ([Definición 0.4.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-relacion-inversa)). La existencia y la unicidad que acabamos de comprobar hacen de $g=\langle B,A,G_g\rangle$ una función de $B$ en $A$. Por construcción,

$$
g(f(a))=a
$$

para todo $a\in A$, y

$$
f(g(b))=b
$$

para todo $b\in B$. Como en cada caso coinciden los dominios, los codominios y los valores, las dos composiciones son las identidades correspondientes.

Recíprocamente, supongamos que existe $g$ con ambas identidades. Si $f(a)=f(a')$, aplicando $g$ obtenemos

$$
a=g(f(a))=g(f(a'))=a',
$$

por lo que $f$ es inyectiva. Para cada $b\in B$, tomando $a=g(b)$ obtenemos

$$
f(a)=f(g(b))=b,
$$

de modo que $f$ es sobreyectiva.

Finalmente, si $g$ y $g'$ satisfacen las dos identidades, entonces

$$
g
=
g\circ\operatorname{id}_B
=
g\circ(f\circ g')
=
(g\circ f)\circ g'
=
\operatorname{id}_A\circ g'
=
g',
$$

usando [Proposición 0.6.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-asociatividad-identidad-funciones). ∎

### Notación 0.6.8 — Función inversa {#ta-funcion-inversa}

Si $f:A\to B$ es biyectiva, denotaremos por

$$
f^{-1}:B\to A
$$

la única función cuya existencia garantiza [Teorema 0.6.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funciones-invertibles).

El símbolo $f^{-1}$ designará una función solo una vez probada la biyectividad de $f$. Para relaciones, $R^{-1}$ conserva el significado de [Definición 0.4.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-relacion-inversa).

### Definición 0.6.9 — Imagen y preimagen {#ta-imagen-preimagen}

Sea $f:A\to B$.

Para $X\subseteq A$, definimos la imagen directa

$$
f[X]
:=
\{b\in B:\exists x\in X\;(f(x)=b)\}.
$$

Para $Y\subseteq B$, definimos la preimagen

$$
f^{-1}[Y]
:=
\{a\in A:f(a)\in Y\}.
$$

Ambos conjuntos existen por separación. Escribimos $f[X]$ para la imagen del subconjunto $X$ y $f(a)$ para el valor en el punto $a$. La preimagen $f^{-1}[Y]$ está definida para **toda** función $f:A\to B$, incluso cuando $f$ carece de inversa. Si $f$ es biyectiva, la preimagen de $Y$ coincide con la imagen directa de $Y$ por la función inversa, pues $f(a)=b$ equivale entonces a $a=f^{-1}(b)$.

Sea $G$ el grafo de $f$. Para hallar $f[S]$ nos quedamos con los pares de $G$ cuya primera coordenada pertenece a $S$ y reunimos las segundas coordenadas. Para hallar $f^{-1}[T]$ imponemos la condición sobre la segunda coordenada y reunimos las primeras. En este último cálculo un mismo valor puede tener varias preimágenes.

### Proposición 0.6.10 — Leyes elementales de preimagen {#ta-leyes-preimagen}

Si $f:A\to B$ y $Y,Z\subseteq B$, entonces

$$
f^{-1}[Y\cup Z]
=
f^{-1}[Y]\cup f^{-1}[Z],
$$

$$
f^{-1}[Y\cap Z]
=
f^{-1}[Y]\cap f^{-1}[Z],
$$

y

$$
f^{-1}[B\setminus Y]
=
A\setminus f^{-1}[Y].
$$

**Demostración.**

Para la primera igualdad, sea $a\in A$. Entonces

$$
\begin{aligned}
a\in f^{-1}[Y\cup Z]
&\iff f(a)\in Y\cup Z\\
&\iff (f(a)\in Y\lor f(a)\in Z)\\
&\iff (a\in f^{-1}[Y]\lor a\in f^{-1}[Z])\\
&\iff a\in f^{-1}[Y]\cup f^{-1}[Z].
\end{aligned}
$$

Para la intersección basta sustituir en la cadena anterior la unión por la intersección y la disyunción por la conjunción. Para el complemento usamos que $f(a)\in B$ siempre que $a\in A$. Así,

$$
\begin{aligned}
a\in f^{-1}[B\setminus Y]
&\iff f(a)\in B\setminus Y\\
&\iff f(a)\notin Y\\
&\iff a\notin f^{-1}[Y]\\
&\iff a\in A\setminus f^{-1}[Y].
\end{aligned}
$$

En cada igualdad los dos conjuntos son subconjuntos de $A$ y tienen los mismos elementos. La conclusión se sigue por extensionalidad. ∎

### Definición 0.6.11 — Conjunto de funciones {#ta-conjunto-funciones}

Para conjuntos $A,B$, denotaremos por

$$
B^A
$$

el conjunto de todas las funciones $f:A\to B$.

El dominio aparece en el exponente. La proposición siguiente justifica que esta notación designa un conjunto.

### Proposición 0.6.12 — Existencia de $B^A$ {#ta-existencia-conjunto-funciones}

Para cualesquiera conjuntos $A$ y $B$, existe el conjunto $B^A$.

**Demostración.**

Por [Proposición 0.3.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-7), $A\times B$ es un conjunto y, por conjunto potencia,

$$
\mathcal P(A\times B)
$$

es un conjunto. Formemos

$$
U:=\{A,B\}\cup\mathcal P(A\times B)
$$

y después

$$
V:=U\cup\mathcal P(\mathcal P(U)).
$$

Ambos existen usando únicamente par, unión y conjunto potencia.

Sea ahora $G\in\mathcal P(A\times B)$. Entonces $A,B,G\in U$. Por la codificación de pares de Kuratowski, $\langle B,G\rangle\in\mathcal P(\mathcal P(U))$, y por tanto $A,\langle B,G\rangle\in V$. Aplicando una vez más la misma codificación,

$$
\langle A,B,G\rangle
=
\langle A,\langle B,G\rangle\rangle
\in
\mathcal P(\mathcal P(V)).
$$

Tenemos así un conjunto ambiente fijo que contiene todos los triples candidatos. Por separación existe

$$
T
:=
\left\{
 t\in\mathcal P(\mathcal P(V)):
 \exists G\in\mathcal P(A\times B)
 \;t=\langle A,B,G\rangle
\right\}.
$$

Dentro de $T$ separamos los triples $\langle A,B,G\rangle$ cuyo tercer componente satisface

$$
\forall a\in A\;\exists!b\in B\;
\langle a,b\rangle\in G.
$$

El subconjunto resultante existe por separación y, por [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion), es exactamente $B^A$. ∎

> **Nota fundacional.** La cota $\mathcal P(\mathcal P(V))$ permite reunir todos los triples que representan funciones de $A$ en $B$ sin recurrir al esquema de reemplazo. La construcción tampoco requiere el axioma de elección. La existencia de $B^A$ como conjunto es compatible con que sea vacío.

Por ejemplo, $B^\varnothing$ tiene exactamente un elemento, el triple $\langle\varnothing,B,\varnothing\rangle$, pues el único subconjunto de $\varnothing\times B$ es el vacío. En cambio, si $A$ tiene algún elemento, $\varnothing^A=\varnothing$, ya que ese elemento tendría que recibir un valor en el conjunto vacío.

### Definición 0.6.13 — Proyección canónica de un cociente {#ta-proyeccion-canonica}

Sea $\sim$ una relación de equivalencia sobre $A$. Para cada $a\in A$, la clase $[a]$ pertenece a $A/{\sim}$ ([Proposición 0.5.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-representante-clase) y [Definición 0.5.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-conjunto-cociente)). La proposición 0.6.3 bis, aplicada a la fórmula $C=[x]$, define

$$
\pi_{\sim}:A\to A/{\sim},
\qquad
\pi_{\sim}(a):=[a].
$$

Cuando la relación sea inequívoca, escribiremos simplemente $\pi$.

### Proposición 0.6.14 — Sobreyectividad de la proyección canónica {#ta-sobreyectividad-proyeccion}

La proyección canónica

$$
\pi_{\sim}:A\to A/{\sim}
$$

es sobreyectiva.

**Demostración.**

Sea $C\in A/{\sim}$. Por la definición del cociente existe $a\in A$ tal que $C=[a]$. Entonces

$$
\pi_{\sim}(a)=[a]=C.
$$

Por [Definición 0.6.6](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-inyectiva-sobreyectiva-biyectiva), $\pi_{\sim}$ es sobreyectiva. ∎

Cada clase tiene algún representante. ¿Cuándo podemos definir el valor de una función en la clase $[a]$ mediante una expresión que depende de $a$?

Es necesario que los representantes equivalentes den el mismo valor, pues representan la misma clase. El teorema siguiente muestra que esta condición también basta. La prueba forma el grafo directamente, sin fijar un representante de cada clase.

### Teorema 0.6.15 — Principio de definición sobre clases {#ta-definicion-sobre-clases}

Sea $\sim$ una relación de equivalencia sobre $A$, sea $B$ un conjunto y sea

$$
\varphi:A\to B
$$

una función que satisface

$$
a\sim a'
\quad\Longrightarrow\quad
\varphi(a)=\varphi(a').
$$

Entonces existe una única función

$$
\overline{\varphi}:A/{\sim}\to B
$$

tal que

$$
\overline{\varphi}\circ\pi_{\sim}=\varphi.
$$

Por la definición de la composición y el criterio de igualdad puntual, esta identidad equivale a

$$
\overline{\varphi}([a])=\varphi(a)
\qquad(a\in A).
$$

**Demostración.**

**Existencia.** Por separación en $(A/{\sim})\times B$ formamos una relación $G$ de $A/{\sim}$ en $B$. Para $C\in A/{\sim}$ y $b\in B$, ponemos

$$
\langle C,b\rangle\in G
\quad\Longleftrightarrow\quad
\exists a\in A\;\bigl(C=[a]\land b=\varphi(a)\bigr).
$$

Sea $C\in A/{\sim}$. Por definición del cociente existe $a\in A$ con $C=[a]$. Entonces $\langle C,\varphi(a)\rangle\in G$, de modo que a cada clase le corresponde al menos un valor.

Supongamos ahora que

$$
C=[a]=[a']
$$

y que los valores propuestos son $\varphi(a)$ y $\varphi(a')$. Por [Lema 0.5.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-clases), $a\sim a'$. La hipótesis de constancia sobre clases da

$$
\varphi(a)=\varphi(a').
$$

El valor es, pues, único y $G$ es el grafo de una función $\overline{\varphi}:A/{\sim}\to B$.

Para todo $a\in A$,

$$
(\overline{\varphi}\circ\pi_{\sim})(a)
=
\overline{\varphi}([a])
=
\varphi(a),
$$

de modo que las dos funciones de $A$ en $B$ son iguales.

**Unicidad.** Si $\psi:A/{\sim}\to B$ satisface $\psi\circ\pi_{\sim}=\varphi$, sea $C\in A/{\sim}$. Por sobreyectividad de $\pi_{\sim}$ ([Proposición 0.6.14](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-sobreyectividad-proyeccion)), existe $a\in A$ con $C=\pi_{\sim}(a)$. Entonces

$$
\psi(C)
=
\psi(\pi_{\sim}(a))
=
\varphi(a)
=
\overline{\varphi}(\pi_{\sim}(a))
=
\overline{\varphi}(C).
$$

Por el criterio de igualdad de funciones, $\psi=\overline{\varphi}$. ∎

> **Regla operativa.** Para definir una función sobre clases mediante representantes, comprobaremos que el resultado permanece invariable al sustituir un representante por otro equivalente. Si el valor es a su vez una clase, bastará demostrar que los dos resultados representan la misma clase, es decir, que son equivalentes.

### Definición 0.6.16 — Familia indexada {#ta-familia-indexada}

Una familia indexada de elementos de un conjunto $X$, con conjunto de índices $I$, es una función

$$
x:I\to X.
$$

Escribiremos

$$
(x_i)_{i\in I}
$$

en lugar de la función $x$, con $x_i:=x(i)$.

Sea ahora $A:I\to\mathcal P(U)$ una familia de subconjuntos de un conjunto $U$. Escribimos $A_i=A(i)$ y denotamos por $G_A$ el grafo de $A$. Definimos

$$
\bigcup_{i\in I}A_i
:=
\bigcup \operatorname{ran}(G_A),
$$

y

$$
\bigcap_{i\in I}A_i
:=
\{x\in U:\forall i\in I\;(x\in A_i)\}.
$$

Si $I=\varnothing$, el recorrido de $G_A$ es vacío y la condición universal de la segunda definición se cumple para todo $x\in U$. En consecuencia,

$$
\bigcup_{i\in\varnothing}A_i=\varnothing,
\qquad
\bigcap_{i\in\varnothing}A_i=U.
$$

Por esta razón, al hablar de la intersección de una familia vacía de conjuntos especificaremos siempre el conjunto ambiente.

El recorrido de la familia se obtiene olvidando el índice en cada par de su grafo. Cada índice aporta un único valor, pero dos índices pueden aportar el mismo. Así, una familia constante sobre un conjunto de índices no vacío tiene recorrido unitario.

*Consulta* · [función](../otros/tratado-de-analisis-glosario.md#gl-funcion) · [dominio de una función](../otros/tratado-de-analisis-glosario.md#gl-dominio-funcion) · [codominio](../otros/tratado-de-analisis-glosario.md#gl-codominio) · [grafo de una función](../otros/tratado-de-analisis-glosario.md#gl-grafo-funcion) · [función identidad](../otros/tratado-de-analisis-glosario.md#gl-funcion-identidad) · [composición de funciones](../otros/tratado-de-analisis-glosario.md#gl-composicion-funciones) · [inyectividad](../otros/tratado-de-analisis-glosario.md#gl-inyectividad) · [sobreyectividad](../otros/tratado-de-analisis-glosario.md#gl-sobreyectividad) · [biyectividad](../otros/tratado-de-analisis-glosario.md#gl-biyectividad) · [función inversa](../otros/tratado-de-analisis-glosario.md#gl-funcion-inversa) · [imagen directa](../otros/tratado-de-analisis-glosario.md#gl-imagen-directa) · [preimagen](../otros/tratado-de-analisis-glosario.md#gl-preimagen) · [conjunto de funciones](../otros/tratado-de-analisis-glosario.md#gl-conjunto-funciones) · [proyección canónica](../otros/tratado-de-analisis-glosario.md#gl-proyeccion-canonica) · [principio de definición sobre clases](../otros/tratado-de-analisis-glosario.md#gl-definicion-sobre-clases) · [familia indexada](../otros/tratado-de-analisis-glosario.md#gl-familia-indexada)

[Demostraciones de §0.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C00.md#s0-6)
