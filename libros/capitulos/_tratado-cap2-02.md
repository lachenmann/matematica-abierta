## 2.2. Construcción del conjunto $\mathbb Z$ {#sec-ta-2-2}

Reunamos en una sola clase todas las diferencias formales equivalentes a un par dado. La colección de estas clases será el conjunto de los enteros.

### Proposición 2.2.1 — Existencia del cociente entero {#ta-existencia-cociente-entero}

Existe el conjunto cociente

$$
(\mathbb N\times\mathbb N)/{\sim_{\mathbb Z}}.
$$

**Demostración.**

Por [Proposición 0.3.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-7), existe el conjunto $P=\mathbb N\times\mathbb N$. Por [Proposición 2.1.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-equivalencia-entera), la relación $\sim_{\mathbb Z}$ es una equivalencia sobre $P$. Cada clase es un subconjunto de $P$, por lo que podemos formar el cociente por separación en $\mathcal P(P)$, como en [Proposición 0.5.8](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-5-8). En efecto,

$$
P/{\sim_{\mathbb Z}}
=
\{C\in\mathcal P(P):\exists p\in P\;(C=[p]_{\sim_{\mathbb Z}})\}.
$$

∎

### Definición 2.2.2 — Conjunto de los números enteros {#ta-conjunto-enteros}

Definimos

$$
\boxed{
\mathbb Z:=
(\mathbb N\times\mathbb N)/{\sim_{\mathbb Z}}.
}
$$

Un número entero es un elemento de $\mathbb Z$.

### Notación 2.2.3 — Clases enteras {#ta-clases-enteras}

Para $(a,b)\in\mathbb N\times\mathbb N$, escribiremos $[(a,b)]_{\mathbb Z}$ para designar su clase entera, es decir,

$$
[(a,b)]_{\mathbb Z}
=
\{(u,v)\in\mathbb N\times\mathbb N:u+b=v+a\}.
$$

Cuando la relación sea inequívoca, abreviaremos $[(a,b)]_{\mathbb Z}$ a $[(a,b)]$.

El par $(a,b)$ es un representante de la clase. El entero $[(a,b)]$ es el conjunto de todos esos representantes.

### Proposición 2.2.4 — Criterio de igualdad de clases enteras {#ta-igualdad-clases-enteras}

Para $a,b,c,d\in\mathbb N$,

$$
\boxed{
[(a,b)]=[(c,d)]
\iff
a+d=b+c.
}
$$

**Demostración.**

Por [Lema 0.5.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-clases), las clases son iguales si y solo si sus representantes son equivalentes. Al aplicar la definición de $\sim_{\mathbb Z}$ obtenemos

$$
\begin{aligned}
[(a,b)]=[(c,d)]
&\iff (a,b)\sim_{\mathbb Z}(c,d)\\
&\iff a+d=b+c.
\end{aligned}
$$

∎

En particular, $[(a,b)]=[(a+t,b+t)]$ para todo natural $t$. Una misma clase admite, pues, distintas descripciones. Al definir la suma tendremos que comprobar que el resultado es el mismo cualquiera que sea la descripción de cada sumando.

*Consulta* · [número entero](../otros/tratado-de-analisis-glosario.md#gl-numero-entero) · [clase entera](../otros/tratado-de-analisis-glosario.md#gl-clase-entera)

[Demostraciones de §2.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-2)
