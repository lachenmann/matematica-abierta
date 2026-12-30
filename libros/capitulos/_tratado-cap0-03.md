## 0.3. Pares ordenados y productos cartesianos {#sec-ta-0-3}

La igualdad $\{a,b\}=\{b,a\}$ se sigue de la extensionalidad. El par no ordenado deja así sin respuesta una pregunta que será decisiva al estudiar las funciones. Si conocemos un argumento y el valor que le corresponde, ¿cómo distinguir en el par cuál es el argumento y cuál el valor?

La construcción de Kuratowski permite recuperar el orden de los dos componentes a partir de un conjunto. Probaremos que dos pares así construidos son iguales si y solo si coinciden sus primeras coordenadas y también sus segundas.

### Definición 0.3.1 — Par ordenado de Kuratowski {#ta-par-ordenado-kuratowski}

Para conjuntos $a,b$, definimos

$$
\boxed{
\langle a,b\rangle
:=
\bigl\{\{a\},\{a,b\}\bigr\}.
}
$$

### Lema 0.3.2 — Igualdad de singletons {#ta-i-0-3-2}

Para cualesquiera conjuntos $a,c$,

$$
\{a\}=\{c\}
\quad\Longleftrightarrow\quad
a=c.
$$

**Demostración.**

Si $a=c$, los singletons son iguales por sustitución.

Recíprocamente, si $\{a\}=\{c\}$, entonces $a\in\{c\}$ y, por tanto, $a=c$. ∎

### Lema 0.3.3 — Igualdad de pares no ordenados {#ta-i-0-3-3}

Para cualesquiera conjuntos $a,b,c,d$,

$$
\{a,b\}=\{c,d\}
$$

si y solo si

$$
(a=c\land b=d)
\quad\text{o}\quad
(a=d\land b=c).
$$

**Demostración.**

Supongamos $\{a,b\}=\{c,d\}$. Como $a$ pertenece al miembro izquierdo, $a=c$ o $a=d$.

Si $a=c$, de $b\in\{c,d\}$ se sigue que $b=c$ o $b=d$. Cuando $b=d$ obtenemos la primera alternativa. Si $b=c$, tenemos $a=b=c$. Entonces $d\in\{a,b\}=\{a\}$ y los cuatro conjuntos coinciden.

Si $a=d$, el mismo argumento, con $c$ y $d$ intercambiados, da la segunda alternativa.

La recíproca se obtiene por sustitución y extensionalidad. ∎

### Teorema 0.3.4 — Teorema característico del par ordenado {#ta-i-0-3-4}

Para cualesquiera conjuntos $a,b,c,d$,

$$
\langle a,b\rangle=\langle c,d\rangle
\quad\Longleftrightarrow\quad
(a=c\ \text{y}\ b=d).
$$

**Demostración.**

La implicación de derecha a izquierda es inmediata por sustitución en [Definición 0.3.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-par-ordenado-kuratowski).

Para la recíproca, supongamos

$$
\bigl\{\{a\},\{a,b\}\bigr\}
=
\bigl\{\{c\},\{c,d\}\bigr\}.
$$

Al aplicar [Lema 0.3.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-3) obtenemos dos casos que pueden coincidir.

**Caso 1.**

$$
\{a\}=\{c\},
\qquad
\{a,b\}=\{c,d\}.
$$

Por [Lema 0.3.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-2), $a=c$. La segunda igualdad se reduce a $\{a,b\}=\{a,d\}$. Otra aplicación de [Lema 0.3.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-3-3) da $b=d$ o bien $a=d$ y $b=a$. En cualquier caso, $b=d$.

**Caso 2.**

$$
\{a\}=\{c,d\},
\qquad
\{a,b\}=\{c\}.
$$

Como $c,d\in\{a\}$, tenemos $c=d=a$. La segunda igualdad da $a=b=c$.

En ambos casos, $a=c$ y $b=d$. ∎

Para reconocer la igualdad de dos pares bastará en adelante comparar sus coordenadas. La codificación de Kuratowski volverá a intervenir en las pruebas de existencia de §0.3.7 y §0.6.12. Su forma concreta nos permitirá hallar conjuntos que contengan, en un caso, todos los pares de un producto cartesiano y, en el otro, todos los triples que representan funciones entre dos conjuntos dados.

### Convención 0.3.5 — Tuplas finitas {#ta-tuplas-finitas}

Para cada longitud fija mayor que dos, codificaremos las tuplas mediante pares ordenados anidados a la derecha. En particular,

$$
\langle a,b,c\rangle
:=
\langle a,\langle b,c\rangle\rangle.
$$

Al aplicar dos veces el teorema anterior, vemos que dos triples son iguales si y solo si coinciden sus tres coordenadas. Para cualquier otra longitud fija se procede del mismo modo, descomponiendo un par cada vez.

### Definición 0.3.6 — Producto cartesiano {#ta-producto-cartesiano}

Sean $A,B$ conjuntos. Definimos

$$
A\times B
:=
\{\langle a,b\rangle:a\in A,\ b\in B\}.
$$

Por ahora, esta expresión describe los objetos que queremos reunir. Falta demostrar que forman un conjunto.

### Proposición 0.3.7 — Existencia del producto cartesiano {#ta-i-0-3-7}

Para cualesquiera conjuntos $A$ y $B$, $A\times B$ existe como conjunto.

**Demostración.**

Sea

$$
U:=A\cup B.
$$

Si $a\in A$ y $b\in B$, la ley de pertenencia de la unión da $a,b\in U$. Por tanto,

$$
\{a\}\subseteq U,
\qquad
\{a,b\}\subseteq U,
$$

de modo que

$$
\{a\},\{a,b\}\in\mathcal P(U).
$$

Así,

$$
\langle a,b\rangle
=
\bigl\{\{a\},\{a,b\}\bigr\}
\subseteq
\mathcal P(U),
$$

y por consiguiente

$$
\langle a,b\rangle\in\mathcal P(\mathcal P(U)).
$$

Luego

$$
A\times B
=
\left\{
p\in\mathcal P(\mathcal P(U)):
\exists a\in A\,\exists b\in B\,
p=\langle a,b\rangle
\right\},
$$

que existe por separación. ∎

*Consulta* · [par ordenado](../otros/tratado-de-analisis-glosario.md#gl-par-ordenado) · [par de Kuratowski](../otros/tratado-de-analisis-glosario.md#gl-par-kuratowski) · [tupla finita](../otros/tratado-de-analisis-glosario.md#gl-tupla-finita) · [producto cartesiano](../otros/tratado-de-analisis-glosario.md#gl-producto-cartesiano)

[Demostraciones de §0.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C00.md#s0-3)
