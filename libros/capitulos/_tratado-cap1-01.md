## 1.1. Conjuntos inductivos y construcción de $\omega$ {#sec-ta-1-1}

La dificultad de comenzar por la sucesión de los naturales se advierte en cuanto preguntamos por sus índices. Si para enumerar los naturales recurriéramos a los propios naturales, habríamos dado por construido el conjunto que buscamos.

La representación de von Neumann permite dar el primer paso sin recurrir a índices. Tomamos el conjunto vacío como cero. Para formar el sucesor de un conjunto conservamos todos sus elementos y añadimos el propio conjunto como elemento.

Queda por determinar qué conjuntos han de contar como números naturales. Para ello precisaremos qué significa que un conjunto contenga al cero y sea cerrado bajo el sucesor.

### Notación 1.1.1 — Cero {#ta-cero}

Con la notación del conjunto vacío introducida en §0.2.6, escribimos

$$
\boxed{0:=\varnothing.}
$$

### Definición 1.1.2 — Sucesor {#ta-sucesor}

Para cualquier conjunto $x$ definimos su sucesor por

$$
\boxed{S(x):=x\cup\{x\}.}
$$

Por la ley de pertenencia de la unión y la definición del conjunto unitario, para todo $z$ se cumple

$$
z\in S(x)\iff (z\in x\lor z=x).
$$

En particular, $x\subseteq S(x)$ y $x\in S(x)$. La primera afirmación se refiere a los elementos de $x$. La segunda se refiere al propio $x$.

### Definición 1.1.3 — Conjunto inductivo {#ta-conjunto-inductivo}

Un conjunto $I$ es **inductivo** si cumple las dos condiciones siguientes.

1. $0\in I$.
2. Para todo $x$, si $x\in I$, entonces $S(x)\in I$.

### Proposición 1.1.4 — Existencia de un conjunto inductivo {#ta-existencia-conjunto-inductivo}

Existe al menos un conjunto inductivo.

**Demostración.**

Sea $I$ un conjunto cuya existencia garantiza el axioma de infinito, en la forma fijada en el contrato fundacional (TA-0001) y recogida en §0.1. Según la primera cláusula del axioma, $I$ contiene un conjunto $e$ sin elementos. Por la unicidad del conjunto vacío, $e=0$.

La segunda cláusula afirma que para cada $x\in I$ existe un $y\in I$ tal que, para todo $z$,

$$
z\in y\iff (z\in x\lor z=x).
$$

Por §1.1.2 y extensionalidad, $y=S(x)$. Así, $I$ contiene al cero y es cerrado bajo la operación de sucesor. ∎

El axioma deja abierta la posibilidad de que $I$ contenga elementos que podamos suprimir sin perder ninguna de las dos condiciones. Para saber cuáles son indispensables, consideremos los subconjuntos inductivos de $I$. El propio $I$ figura entre esos subconjuntos. Conservaremos los elementos comunes a todos ellos.

### Definición 1.1.5 — Núcleo inductivo {#ta-nucleo-inductivo}

Sea $I$ un conjunto inductivo. Llamamos **núcleo inductivo** de $I$ al conjunto

$$
\omega_I:=\{x\in I:\forall J\,[(J\subseteq I\text{ y }J\text{ inductivo})\Rightarrow x\in J]\}.
$$

El esquema de separación se aplica aquí a $I$. La fórmula que caracteriza a sus elementos cuantifica sobre conjuntos $J$ y solo impone una condición cuando $J$ es un subconjunto inductivo de $I$. Así podemos formar el núcleo sin reunir en un conjunto todos los conjuntos inductivos.

### Proposición 1.1.6 — $\omega_I$ es inductivo {#ta-omega-i-inductivo}

Si $I$ es inductivo, entonces $\omega_I$ es inductivo y $\omega_I\subseteq I$.

**Demostración.**

Por construcción, $\omega_I\subseteq I$. Como $0$ pertenece a $I$ y también a cada subconjunto inductivo de $I$, se cumple $0\in\omega_I$.

Sea ahora $x\in\omega_I$. En primer lugar, $x\in I$, de modo que $S(x)\in I$. En segundo lugar, si $J$ es un subconjunto inductivo cualquiera de $I$, la definición del núcleo da $x\in J$. Por la clausura de $J$ se tiene $S(x)\in J$. Así, $S(x)$ satisface las dos condiciones de pertenencia a $\omega_I$. ∎

La definición del núcleo nos permite compararlo de inmediato con los subconjuntos inductivos de $I$. Para compararlo con un conjunto inductivo arbitrario bastará intersecar este último con $I$.

### Teorema 1.1.7 — Minimalidad {#ta-minimalidad-omega}

Si $I$ y $J$ son conjuntos inductivos, entonces

$$
\omega_I\subseteq J.
$$

**Demostración.**

El cero pertenece a $I$ y a $J$, luego pertenece a $I\cap J$. Si $x\in I\cap J$, entonces $S(x)\in I$ y $S(x)\in J$, de modo que $S(x)\in I\cap J$. Por tanto, $I\cap J$ es un subconjunto inductivo de $I$. Aplicando la definición de $\omega_I$ a ese subconjunto, obtenemos

$$
\omega_I\subseteq I\cap J\subseteq J.
$$

La conclusión vale aunque $J$ no esté contenido en $I$. ∎

### Teorema 1.1.8 — Independencia del conjunto inductivo inicial {#ta-independencia-omega}

Si $I$ y $J$ son inductivos, entonces

$$
\omega_I=\omega_J.
$$

**Demostración.**

Por la proposición 1.1.6, $\omega_J$ es inductivo. Podemos, pues, aplicar el teorema 1.1.7 a $I$ y $\omega_J$ para obtener $\omega_I\subseteq\omega_J$. Intercambiando los papeles de $I$ y $J$ obtenemos $\omega_J\subseteq\omega_I$. La doble inclusión prueba la igualdad. ∎

El papel de $I$ ha sido proporcionar un conjunto en el cual efectuar la separación. Puesto que cualquier conjunto inductivo conduce al mismo núcleo, podemos suprimir el subíndice.

### Notación 1.1.9 — $\omega$ y $\mathbb N$ {#ta-omega-naturales}

Denotamos por $\omega$ el núcleo común a todos los conjuntos inductivos. Definimos el conjunto de los **números naturales** por

$$
\boxed{\mathbb N:=\omega.}
$$

Así, $\mathbb N$ contiene al cero, es cerrado bajo el sucesor y está contenido en todo conjunto inductivo. Esta última propiedad da un método para probar que una afirmación vale para todos los naturales.

Para comprobar que la intersección conserva la condición inductiva basta hacer dos comprobaciones. El cero pertenece a cada conjunto de la familia. Si $n$ pertenece a todos, su sucesor también pertenece a todos. Aplicado al núcleo inductivo, este argumento da las dos propiedades de $\omega$ que usaremos al definir operaciones.

### Teorema 1.1.10 — Principio de inducción {#ta-principio-induccion}

Sea $A\subseteq\mathbb N$. Si $0\in A$ y para todo $n\in A$ se cumple $S(n)\in A$, entonces

$$
A=\mathbb N.
$$

Equivalentemente, sea $P(n)$ una fórmula del lenguaje conjuntista que puede contener parámetros. Si se cumple $P(0)$ y para cada $n\in\mathbb N$ se tiene $P(n)\Rightarrow P(S(n))$, entonces $P(n)$ vale para todo $n\in\mathbb N$.

**Demostración.**

Por hipótesis, $A$ es inductivo. La minimalidad de $\mathbb N$ da $\mathbb N\subseteq A$. Junto con la inclusión inicial $A\subseteq\mathbb N$, esto prueba que $A=\mathbb N$.

Para deducir la segunda formulación, separamos en $\mathbb N$ el conjunto

$$
A_P:=\{n\in\mathbb N:P(n)\}.
$$

Por el caso inicial, $0\in A_P$. Si $n\in A_P$, entonces $n\in\mathbb N$ y se cumple $P(n)$. Por la clausura de $\mathbb N$ tenemos $S(n)\in\mathbb N$ y, por la hipótesis del paso inductivo, se cumple $P(S(n))$. Luego $S(n)\in A_P$. La primera formulación da $A_P=\mathbb N$.

Recíprocamente, basta aplicar la segunda formulación a la condición $n\in A$ para recuperar la primera. ∎

*Consulta* · [cero](../otros/tratado-de-analisis-glosario.md#gl-cero) · [sucesor](../otros/tratado-de-analisis-glosario.md#gl-sucesor) · [conjunto inductivo](../otros/tratado-de-analisis-glosario.md#gl-conjunto-inductivo) · [axioma de infinito](../otros/tratado-de-analisis-glosario.md#gl-axioma-infinito) · [inventario axiomático del capítulo 0](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-zf) · [núcleo inductivo](../otros/tratado-de-analisis-glosario.md#gl-nucleo-inductivo) · [números naturales](../otros/tratado-de-analisis-glosario.md#gl-numeros-naturales) · [principio de inducción](../otros/tratado-de-analisis-glosario.md#gl-principio-induccion)

[Demostraciones de §1.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C01.md#s1-1)
