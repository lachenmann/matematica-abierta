## 1.6. Orden natural {#sec-ta-1-6}

¿Qué significa que un natural $m$ sea menor o igual que otro natural $n$? La suma permite dar una primera respuesta. Si a $m$ podemos sumarle un natural y obtener $n$, diremos que $m\leq n$. Al admitir el cero como sumando queda incluido el caso de igualdad.

Cada natural es también un conjunto. Podríamos, por tanto, comparar $m$ y $n$ preguntando si $m\subseteq n$. ¿Darán siempre la misma respuesta las dos comparaciones? Empezaremos por estudiar la relación definida mediante la suma. Solo después de probar que es un orden total la compararemos con la inclusión.

### Definición 1.6.1 — Orden aritmético {#ta-orden-natural}

Para $m,n\in\mathbb N$, definimos

$$
\boxed{m\leq n\iff\exists k\in\mathbb N\;(n=m+k).}
$$

Esta condición determina una relación por separación en $\mathbb N\times\mathbb N$. Para la comparación estricta adoptamos la convención de §0.7.2 y escribimos

$$
m<n\iff(m\leq n\text{ y }m\neq n).
$$

### Proposición 1.6.2 — Reflexividad y transitividad {#ta-orden-natural-reflexividad-transitividad}

La relación $\leq$ es reflexiva y transitiva.

**Demostración.**

Para cada $m\in\mathbb N$, la igualdad $m=m+0$ prueba que $m\leq m$.

Supongamos que $m\leq n$ y $n\leq p$. Existen $a,b\in\mathbb N$ tales que $n=m+a$ y $p=n+b$. Por asociatividad,

$$
p=(m+a)+b=m+(a+b).
$$

El sumando $a+b$ es un natural. Luego $m\leq p$. ∎

### Proposición 1.6.3 — Antisimetría {#ta-orden-natural-antisimetria}

Si $m\leq n$ y $n\leq m$, entonces $m=n$.

**Demostración.**

Tomemos $a,b\in\mathbb N$ tales que $n=m+a$ y $m=n+b$. Al sustituir la primera igualdad en la segunda obtenemos

$$
m+0=m=(m+a)+b=m+(a+b).
$$

Por conmutatividad, $0+m=(a+b)+m$. Ahora podemos cancelar el sumando común de la derecha y concluir que $a+b=0$. Por [Proposición 1.4.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-suma-nula), $a=b=0$. En particular, $n=m+0=m$. ∎

### Teorema 1.6.4 — Totalidad {#ta-totalidad-orden-natural}

Para cualesquiera $m,n\in\mathbb N$,

$$
m\leq n\quad\text{o}\quad n\leq m.
$$

**Demostración.**

Procedemos por inducción sobre $m$. La afirmación que probaremos en cada paso es que $m$ es comparable con *todo* natural $n$.

El caso inicial se sigue de $n=0+n$, que da $0\leq n$ para todo $n$.

Supongamos que $m$ es comparable con todo natural. Para probar lo mismo de $S(m)$ distinguimos el cero de los sucesores. El cero satisface $0\leq S(m)$. Para tratar un sucesor $S(n)$, apliquemos la hipótesis de inducción a $n$.

Si $m\leq n$, existe $k\in\mathbb N$ con $n=m+k$. Por [Lema 1.4.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-sucesor-primer-argumento-suma),

$$
S(n)=S(m+k)=S(m)+k,
$$

de donde $S(m)\leq S(n)$. Si $n\leq m$, existe $k\in\mathbb N$ con $m=n+k$. El mismo lema da

$$
S(m)=S(n+k)=S(n)+k,
$$

de donde $S(n)\leq S(m)$.

Hemos probado que $S(m)$ es comparable con el cero y con todo sucesor. La disyunción del teorema 1.2.7 agota los casos posibles para el segundo argumento. Esto completa el paso de $m$ a $S(m)$. ∎

### Teorema 1.6.5 — Orden total {#ta-orden-natural-total}

La relación $\leq$ es un orden total sobre $\mathbb N$.

**Demostración.**

Por [Proposición 1.6.2](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-natural-reflexividad-transitividad), la relación es reflexiva y transitiva. Por [Proposición 1.6.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-natural-antisimetria) es también antisimétrica. Tenemos, pues, un orden parcial. La comparabilidad de dos naturales cualesquiera, demostrada en [Teorema 1.6.4](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-totalidad-orden-natural), lo hace total en el sentido de [Definición 0.7.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-preorden-orden-parcial-total). ∎

### Proposición 1.6.6 — Compatibilidad con la suma {#ta-orden-natural-compatible-suma}

Sean $a,b,c\in\mathbb N$. Si $a\leq b$, entonces $a+c\leq b+c$. Si $a<b$, entonces $a+c<b+c$.

**Demostración.**

Si $a\leq b$, tomemos $k\in\mathbb N$ tal que $b=a+k$. Por asociatividad y conmutatividad de la suma,

$$
b+c=(a+k)+c=a+(c+k)=(a+c)+k.
$$

El mismo $k$ que permite pasar de $a$ a $b$ permite pasar de $a+c$ a $b+c$. Así, $a+c\leq b+c$. Si además $a<b$, la igualdad $a+c=b+c$ es imposible, pues la cancelación daría $a=b$. Por tanto, $a+c<b+c$. ∎

### Proposición 1.6.7 — Tricotomía decidible de los naturales {#ta-tricotomia-decidible-naturales}

Para cualesquiera $m,n\in\mathbb N$ se cumple exactamente una de las tres relaciones

$$
m<n,
\qquad
m=n,
\qquad
n<m.
$$

Dados ambos naturales en forma de sucesores iterados de cero, un procedimiento recursivo finito determina cuál de las tres se cumple.

**Demostración.**

Las tres alternativas se excluyen entre sí. Cada desigualdad estricta excluye la igualdad, y si se dieran las dos desigualdades estrictas, la antisimetría de [Proposición 1.6.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-natural-antisimetria) impondría $m=n$.

Para determinar la alternativa que se cumple, empecemos por el caso en que uno de los dos naturales sea cero. Dos ceros son iguales. Para cualquier natural $k$, la igualdad $0+S(k)=S(k)$ da $0\leq S(k)$ y [Proposición 1.2.4](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-cero-no-sucesor) da $0\neq S(k)$. En consecuencia, $0<S(k)$. Así quedan resueltos los casos en que solo uno de los argumentos es cero, cualquiera que sea su posición.

Cuando ambos argumentos son sucesores, basta comparar sus predecesores. En efecto, $t+1=t+S(0)=S(t+0)=S(t)$ para todo natural $t$. Si $m<k$, al sumar $1$ a ambos miembros obtenemos por [Proposición 1.6.6](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-natural-compatible-suma)

$$
S(m)=m+1<k+1=S(k).
$$

Si $k<m$, el mismo argumento da $S(k)<S(m)$. Si $m=k$, los dos sucesores son iguales. Recíprocamente, la inyectividad de $S$ impide que dos predecesores distintos tengan el mismo sucesor.

Queda por justificar que el procedimiento termina. Inducimos sobre el primer argumento, dejando libre el segundo. Con el primero igual a cero, la comparación se resuelve directamente. Si sabemos comparar $m$ con cualquier natural en un número finito de pasos, podemos comparar $S(m)$ con cero de inmediato y con cada $S(k)$ mediante la comparación de $m$ con $k$. El caso del cero y el de los sucesores agotan los naturales por inducción. Esto demuestra a la vez la terminación y la corrección del procedimiento. ∎

> **Nota fundacional.** La totalidad demostrada en [Teorema 1.6.4](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-totalidad-orden-natural) garantiza que dos naturales son comparables. Aquí hemos descrito además cómo decidir la comparación cuando los dos datos se presentan mediante el cero y el sucesor. El procedimiento no presupone que podamos reconocer, a partir de una descripción conjuntista arbitraria, si un conjunto es un natural.

### Proposición 1.6.8 — Compatibilidad con el producto {#ta-orden-natural-compatible-producto}

Sean $a,b,c\in\mathbb N$. Si $a\leq b$, entonces $ac\leq bc$. Si $a<b$ y $c\neq0$, entonces $ac<bc$.

**Demostración.**

Si $a\leq b$, existe $k\in\mathbb N$ tal que $b=a+k$. La distributividad da

$$
bc=(a+k)c=ac+kc,
$$

de modo que $ac\leq bc$.

Supongamos además que $a<b$ y $c\neq0$. Debe ser $k\neq0$, pues $k=0$ daría $b=a$. Por la propiedad del producto nulo, $kc\neq0$. Si $ac=bc$, tendríamos $ac+0=ac+kc$ y, por conmutatividad y cancelación de la suma, $0=kc$. Esta contradicción prueba que $ac<bc$. ∎

Volvamos a la pregunta inicial. Si podemos llegar de $m$ a $n$ sumando un natural, ¿por qué ha de estar contenido $m$ en $n$? La respuesta está en la definición del sucesor. Cada paso conserva todos los elementos del conjunto anterior.

### Proposición 1.6.9 — El orden coincide con la inclusión {#ta-orden-natural-inclusion}

Para $m,n\in\mathbb N$,

$$
\boxed{m\leq n\iff m\subseteq n.}
$$

**Demostración.**

Fijemos $m$ y probemos por inducción sobre $k$ que $m\subseteq m+k$. Para $k=0$ basta la igualdad $m+0=m$. Si $m\subseteq m+k$, la definición del sucesor y la ecuación recursiva de la suma dan

$$
m\subseteq m+k\subseteq S(m+k)=m+S(k).
$$

Por ello, si $m\leq n$, al escribir $n=m+k$ obtenemos $m\subseteq n$.

Recíprocamente, supongamos que $m\subseteq n$. Por totalidad, $m\leq n$ o $n\leq m$. En el primer caso ya tenemos lo que buscábamos. En el segundo, la implicación que acabamos de probar da $n\subseteq m$. Por doble inclusión, $m=n$, de modo que $n=m+0$ y también en este caso $m\leq n$. ∎

### Corolario 1.6.10 — Inclusión propia y orden estricto {#ta-orden-estricto-inclusion-propia}

Para $m,n\in\mathbb N$,

$$
m<n\iff m\subsetneq n.
$$

**Demostración.**

Por [Proposición 1.6.9](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-natural-inclusion), las condiciones $m\leq n$ y $m\subseteq n$ son equivalentes. Al añadir a cada una la condición $m\neq n$ obtenemos, respectivamente, $m<n$ y $m\subsetneq n$. ∎

### Lema 1.6.11 — Incremento positivo {#ta-incremento-positivo}

Para $m,k\in\mathbb N$,

$$
m\in m+S(k).
$$

**Demostración.**

Fijemos $m$ e induzcamos sobre $k$. Para $k=0$, tenemos $m+S(0)=S(m)=m\cup\{m\}$, conjunto al que pertenece $m$.

Supongamos que $m\in m+S(k)$. Todo elemento de un conjunto pertenece también a su sucesor. Por tanto,

$$
m\in S(m+S(k))=m+S(S(k)).
$$

Con esto queda probado el paso inductivo. ∎

La inclusión propia ya caracteriza el orden estricto. El lema permite ahora reemplazar, en el caso de los naturales, la inclusión propia por la pertenencia.

### Teorema 1.6.12 — Orden estricto y pertenencia {#ta-orden-estricto-pertenencia}

Para $m,n\in\mathbb N$,

$$
\boxed{m<n\iff m\in n.}
$$

**Demostración.**

Supongamos que $m\in n$. Como $n$ es transitivo, $m\subseteq n$. La igualdad $m=n$ implicaría $n\in n$, lo cual es imposible por la irreflexividad de la pertenencia en los naturales. Tenemos, pues, $m\subsetneq n$ y por [Corolario 1.6.10](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-inclusion-propia) se sigue $m<n$.

Supongamos ahora que $m<n$. Existe $k\in\mathbb N$ tal que $n=m+k$. Como $m\neq n$, el sumando $k$ no puede ser cero. Por el teorema del predecesor, $k=S(r)$ para algún $r\in\mathbb N$. Así,

$$
n=m+S(r),
$$

y por [Lema 1.6.11](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-incremento-positivo) tenemos $m\in n$. ∎

**Interpretación estructural.** La construcción de von Neumann da, para cualesquiera naturales $m$ y $n$,

$$
m<n\iff m\in n,
\qquad
m\leq n\iff m\subseteq n.
$$

Por la proposición 1.2.2 bis, todo elemento de $n$ es un natural. Podemos afirmar, por tanto, que $n$ es precisamente el conjunto de los naturales estrictamente menores que él. Al pasar de $n$ a $S(n)$ se agrega el propio $n$. Esta descripción permitirá buscar el mínimo de un conjunto de naturales dentro de un segmento inicial.

### Teorema 1.6.13 — Principio de buen orden {#ta-principio-buen-orden-naturales}

Todo subconjunto no vacío $A\subseteq\mathbb N$ tiene un elemento mínimo.

**Demostración.**

En esta demostración usaremos la siguiente consecuencia de la lógica clásica. Si $E\neq\varnothing$, existe un $x\in E$. En efecto, si no hubiera tal elemento, por extensionalidad tendríamos $E=\varnothing$. La conclusión se sigue por reducción clásica al absurdo.

Para $x,n\in\mathbb N$, la definición de sucesor y [Teorema 1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia) dan

$$
x\in S(n)
\iff (x\in n\ \text{o}\ x=n)
\iff (x<n\ \text{o}\ x=n)
\iff x\leq n.
$$

En la última equivalencia, si $x\leq n$, la tricotomía de la proposición 1.6.7 permite distinguir los casos $x=n$ y $x<n$. Cada elemento de $S(n)$ es natural por la proposición 1.2.2 bis. Así, $S(n)$ es el segmento inicial que termina en $n$ y lo incluye.

Probemos por inducción sobre $n$ que todo subconjunto no vacío de $S(n)$ tiene mínimo. Si $B$ es un subconjunto no vacío de $S(0)=\{0\}$, tiene algún elemento por la observación inicial. Este solo puede ser $0$. Por tanto, $B=\{0\}$ y su mínimo es $0$.

Supongamos demostrado el resultado para $S(n)$ y tomemos un subconjunto no vacío $B$ de

$$
S(S(n))=S(n)\cup\{S(n)\}.
$$

Por el tercero excluido, $B\cap S(n)$ es vacío o no lo es. Si es vacío, el único elemento posible de $B$ es $S(n)$. La observación inicial garantiza que $B$ tiene algún elemento. Luego $B=\{S(n)\}$ y su mínimo es $S(n)$.

Si $B\cap S(n)$ no es vacío, por la hipótesis de inducción tiene un mínimo $b$. En particular, $b\in B$. Para cualquier $x\in B$ hay dos posibilidades. Si $x\in S(n)$, entonces $x\in B\cap S(n)$ y $b\leq x$. Si $x=S(n)$, de $b\in S(n)$ se sigue $b<S(n)=x$. Así, $b$ es mínimo de $B$. Queda completa la inducción.

Consideremos por fin $A\subseteq\mathbb N$ con $A\neq\varnothing$. Por la misma observación inicial, podemos fijar un $n\in A$. El conjunto $A\cap S(n)$ contiene a $n$ y, por lo que acabamos de probar, tiene un mínimo $b$.

Se tiene $b\in A$ y $b\leq n$. Sea $x\in A$. Por totalidad, $x\leq n$ o $n\leq x$. En el primer caso, $x\in A\cap S(n)$ y $b\leq x$ por la minimalidad de $b$ en ese conjunto. En el segundo, $b\leq n\leq x$. Por tanto, $b$ es mínimo de $A$. ∎

> **Nota fundacional.** La prueba usa la lógica clásica tanto para pasar de $E\neq\varnothing$ a la existencia de un elemento de $E$ como para distinguir los dos casos relativos a $B\cap S(n)$. Fijar un testigo para un solo conjunto en el curso de la demostración no requiere el axioma de elección. La finitud de un segmento inicial tampoco proporciona por sí sola una prueba efectiva de pertenencia a un subconjunto arbitrario.

### Proposición 1.6.14 — Buen orden constructivo bajo membresía decidible {#ta-buen-orden-constructivo-decidible}

Sea $A\subseteq\mathbb N$. Supongamos que se dispone de un testigo $a\in A$ y que, para cada natural, se puede decidir su pertenencia a $A$. La hipótesis lógica es

$$
\forall n\in\mathbb N,\qquad n\in A\;\lor\;n\notin A.
$$

Entonces $A$ posee un elemento mínimo. Si se suministran una representación de $a$ mediante el cero y el sucesor y un procedimiento efectivo de decisión de pertenencia, el mínimo se obtiene mediante una búsqueda finita en $S(a)$.

**Demostración.**

Por la proposición 1.2.2 bis, todo elemento de $S(n)$ es un natural. Podemos, pues, aplicarle la hipótesis de pertenencia decidible. Mostraremos por inducción sobre $n$ que, al examinar los elementos de $S(n)$ en orden creciente, podemos establecer una de estas dos conclusiones.

1. Ningún elemento de $S(n)$ pertenece a $A$.
2. Hemos encontrado un $b\in S(n)$ tal que $b\in A$ y ningún elemento de $b$ pertenece a $A$.

Para $n=0$ solo hay que examinar $0$. Si $0\notin A$, se cumple la primera conclusión. Si $0\in A$, se cumple la segunda con $b=0$, pues $0$ es el conjunto vacío.

Supongamos resuelto el examen de $S(n)$. El segmento siguiente es $S(S(n))=S(n)\cup\{S(n)\}$. Si ya encontramos un $b$ como en la segunda conclusión, el mismo $b$ sigue sirviendo. En caso contrario, ningún elemento de $S(n)$ pertenece a $A$ y solo queda por examinar el nuevo candidato $S(n)$. Si $S(n)\notin A$, se mantiene la primera conclusión. Si $S(n)\in A$, ponemos $b=S(n)$. Sabemos que ningún elemento de $b$ pertenece a $A$, precisamente porque todos fueron examinados en el paso anterior. Esto completa la inducción.

Apliquemos el resultado a $n=a$. Como $a\in S(a)$ y $a\in A$, queda excluida la primera conclusión. Obtenemos, pues, un $b\in A$ tal que ningún elemento de $b$ pertenece a $A$. Si $x\in A$, no puede ocurrir que $x<b$, pues entonces $x\in b$ por [Teorema 1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia). La tricotomía de [Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales) da $x=b$ o $b<x$. En ambos casos $b\leq x$, de modo que $b$ es mínimo de $A$.

Con los datos efectivos indicados, el procedimiento examina

$$
0,1,\ldots,a
$$

y se detiene en el primer acierto. El testigo $a$ garantiza que habrá un acierto, a más tardar en el último paso. ∎

Para la demostración de existencia basta la disyunción de pertenencia en cada paso. Para ejecutar la búsqueda se necesita además un procedimiento que dé la respuesta a cada consulta. La mera validez de la disyunción en lógica clásica no proporciona ese procedimiento.

### Corolario 1.6.15 — Inducción fuerte {#ta-induccion-fuerte}

Sea $P$ una propiedad de los naturales. Supongamos que para cada $n\in\mathbb N$ se cumple

$$
[\forall m<n,\ P(m)]\Rightarrow P(n),
$$

donde $m$ recorre los naturales. Entonces $P(n)$ vale para todo $n\in\mathbb N$.

**Demostración.**

Queremos aplicar la inducción ordinaria de [Teorema 1.1.10](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-principio-induccion). Para ello, reunimos en una sola afirmación todas las premisas que necesitamos en el paso $n$. Escribimos

$$
Q(n)
\quad\Longleftrightarrow\quad
\forall m<n,\ P(m).
$$

Como $0=\varnothing$, por [Teorema 1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia) no hay ningún natural $m<0$. Por tanto, $Q(0)$ se cumple.

Supongamos que vale $Q(n)$. La hipótesis del enunciado da $P(n)$. Para probar $Q(S(n))$, sea $m<S(n)$. Por [Teorema 1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia),

$$
m\in S(n)=n\cup\{n\}.
$$

Si $m\in n$, entonces $m<n$ y de $Q(n)$ obtenemos $P(m)$. Si $m=n$, basta la afirmación $P(n)$ que acabamos de deducir. Así, $P(m)$ vale para todo $m<S(n)$, es decir, se cumple $Q(S(n))$.

La inducción ordinaria prueba $Q(n)$ para todo $n$. Aplicando a cada $n$ la implicación del enunciado, concluimos que $P(n)$ vale para todo natural. ∎

> **Nota fundacional.** La prueba se apoya directamente en la inducción ordinaria. Prescinde del principio de buen orden de [Teorema 1.6.13](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-principio-buen-orden-naturales) y del argumento clásico que consistiría en buscar un contraejemplo mínimo.

*Consulta* · [orden natural](../otros/tratado-de-analisis-glosario.md#gl-orden-natural) · [alcanzabilidad aditiva](../otros/tratado-de-analisis-glosario.md#gl-alcanzabilidad-aditiva) · [totalidad (conexidad)](../otros/tratado-de-analisis-glosario.md#gl-totalidad) · [orden total](../otros/tratado-de-analisis-glosario.md#gl-orden-total) · [tricotomía](../otros/tratado-de-analisis-glosario.md#gl-tricotomia) · [orden estricto](../otros/tratado-de-analisis-glosario.md#gl-orden-estricto) · [buen orden](../otros/tratado-de-analisis-glosario.md#gl-buen-orden) · [inducción fuerte](../otros/tratado-de-analisis-glosario.md#gl-induccion-fuerte)

[Demostraciones de §1.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C01.md#s1-6)
