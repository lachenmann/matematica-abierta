## 1.2. Estructura de los naturales y Peano {#sec-ta-1-2}

El principio de inducción se sigue de la minimalidad de $\mathbb N$. Para entender las demás propiedades de Peano tendremos que examinar con más detalle qué sucede al pasar de un natural a su sucesor. En particular, ¿podrían dos naturales distintos tener el mismo sucesor?

Probaremos primero que todo elemento de un natural es a su vez un subconjunto de ese natural y que ningún natural se pertenece a sí mismo.

### Definición 1.2.1 — Conjunto transitivo {#ta-conjunto-transitivo}

Decimos que un conjunto $T$ es **transitivo** si para todo conjunto $x$ se cumple

$$
x\in T\Rightarrow x\subseteq T.
$$

### Proposición 1.2.2 — Transitividad e irreflexividad {#ta-transitividad-irreflexividad-naturales}

Todo $n\in\mathbb N$ es transitivo y satisface $n\notin n$.

**Demostración.**

Procedemos por inducción sobre $n$. Como $0$ carece de elementos, cumple la condición de transitividad y $0\notin 0$.

Supongamos que $n$ es transitivo y $n\notin n$. Para probar que $S(n)$ es transitivo, sea $x\in S(n)$. Si $x\in n$, la transitividad de $n$ da $x\subseteq n\subseteq S(n)$. Si $x=n$, basta la inclusión $n\subseteq S(n)$.

Probemos ahora que $S(n)\notin S(n)$. Si $S(n)$ se perteneciera a sí mismo, por §1.1.2 tendríamos $S(n)\in n$ o $S(n)=n$.

- Si $S(n)\in n$, la transitividad de $n$ daría $S(n)\subseteq n$. Como $n\in S(n)$, resultaría $n\in n$.
- Si $S(n)=n$, de $n\in S(n)$ se seguiría también $n\in n$.

Las dos posibilidades contradicen la hipótesis de inducción. ∎

Hemos probado la transitividad de cada natural. La transitividad del conjunto de **todos** los naturales es otra afirmación, que necesitaremos al construir las primeras funciones por recursión.

### Proposición 1.2.2 bis — Los elementos de un natural son naturales {#ta-elementos-de-un-natural}

Para cada $n\in\mathbb N$ se cumplen las dos afirmaciones siguientes.

1. $n\subseteq\mathbb N$. En otros términos, $\mathbb N$ es transitivo en el sentido de [Definición 1.2.1](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-conjunto-transitivo).
2. $0\in S(n)$.

**Demostración.**

Aplicamos el principio de inducción ([Teorema 1.1.10](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-principio-induccion)) a cada afirmación por separado.

*1.* Para $n=0$ basta observar que $\varnothing\subseteq\mathbb N$ ([Proposición 0.2.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-7)). Sea $n\in\mathbb N$ y supongamos que $n\subseteq\mathbb N$. Si $x\in S(n)=n\cup\{n\}$, por [Proposición 0.2.13](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-13) se tiene $x\in n$ o $x=n$. En el primer caso, $x\in\mathbb N$ por la hipótesis de inducción. En el segundo, $x\in\mathbb N$ porque $n$ es natural. Queda probado que $S(n)\subseteq\mathbb N$.

*2.* El caso inicial es $0\in S(0)$, pues todo conjunto pertenece a su sucesor. Si $0\in S(n)$, la inclusión $S(n)\subseteq S(S(n))$ da $0\in S(S(n))$. ∎

Como $S(n)$ es natural por la inductividad de $\mathbb N$, la primera afirmación se aplica también a $S(n)$. En consecuencia, $S(n)$ es un subconjunto de $\mathbb N$ que contiene al cero. Por eso, cuando en la definición 1.3.3 tomemos $S(n)$ como dominio de una aproximación finita, podremos evaluar esa aproximación en $0$.

### Proposición 1.2.3 — Clausura por sucesor {#ta-clausura-sucesor}

Si $n\in\mathbb N$, entonces $S(n)\in\mathbb N$.

**Demostración.**

Por §1.1.9, $\mathbb N$ es inductivo. La segunda condición de §1.1.3 da la conclusión. ∎

Hasta aquí $S(x)$ ha designado una operación definida para cualquier conjunto $x$. Ahora, para cada $n\in\mathbb N$, la ecuación $y=n\cup\{n\}$ determina un único $y\in\mathbb N$. Por la proposición 0.6.3 bis, esta regla define una función $S:\mathbb N\to\mathbb N$. Conservaremos la letra $S$ para la función así obtenida.

### Proposición 1.2.4 — El cero no es sucesor {#ta-cero-no-sucesor}

Para todo $n\in\mathbb N$, $S(n)\neq0$.

**Demostración.**

El conjunto $S(n)$ contiene a $n$ y $0=\varnothing$ carece de elementos. Por tanto, $S(n)\ne 0$. ∎

### Teorema 1.2.5 — Inyectividad del sucesor {#ta-inyectividad-sucesor}

Para $m,n\in\mathbb N$,

$$
S(m)=S(n)\Rightarrow m=n.
$$

**Demostración.**

Supongamos $S(m)=S(n)$. Como $m\in S(m)$, también $m\in S(n)$, de donde $m=n$ o $m\in n$. En el primer caso ya tenemos la conclusión.

En el segundo caso, la transitividad de $n$ da $m\subseteq n$. Ahora bien, $n\in S(n)=S(m)$, así que $n=m$ o $n\in m$. Esta última alternativa daría $n\in n$, en contradicción con la proposición 1.2.2. Queda, pues, $n=m$. ∎

Podemos ahora reunir las propiedades del cero y de la función sucesor con el principio de inducción.

### Teorema 1.2.6 — Propiedades de Peano {#ta-propiedades-peano}

El sistema $\langle\mathbb N,0,S\rangle$ satisface las siguientes propiedades de Peano.

1. $0\in\mathbb N$.
2. Si $n\in\mathbb N$, entonces $S(n)\in\mathbb N$.
3. Para todo $n\in\mathbb N$, $S(n)\ne 0$.
4. Si $m,n\in\mathbb N$ y $S(m)=S(n)$, entonces $m=n$.
5. Todo subconjunto de $\mathbb N$ que contiene al cero y es cerrado bajo el sucesor coincide con $\mathbb N$.

**Demostración.**

La primera afirmación se sigue de §1.1.9. Las dos siguientes son las proposiciones 1.2.3 y 1.2.4. La cuarta es el teorema 1.2.5 y la última es el principio de inducción demostrado en el teorema 1.1.10. ∎

### Teorema 1.2.7 — Predecesor de todo natural no nulo {#ta-predecesor-natural}

Para cada $n\in\mathbb N$, o bien $n=0$, o bien existe un único $m\in\mathbb N$ tal que $n=S(m)$. En este último caso llamamos a $m$ el **predecesor** de $n$.

**Demostración.**

Probemos por inducción que cada natural es cero o es sucesor de algún natural. El caso inicial se cumple porque $0=0$. En el paso inductivo, dado $n\in\mathbb N$, el propio $n$ atestigua que $S(n)$ es sucesor de un natural. Por tanto, la disyunción vale para todo natural.

Si $n=S(m)$ y $n=S(k)$ con $m,k\in\mathbb N$, la inyectividad de $S$ da $m=k$. Las dos alternativas se excluyen porque el cero no es sucesor. ∎

### Notación 1.2.8 — Unidad natural {#ta-unidad-natural}

Definimos

$$
\boxed{1:=S(0).}
$$

Como $0$ carece de elementos, $1=0\cup\{0\}=\{0\}$. El predecesor de $1$ es $0$.

*Consulta* · [conjunto transitivo](../otros/tratado-de-analisis-glosario.md#gl-conjunto-transitivo) · [inyectividad](../otros/tratado-de-analisis-glosario.md#gl-inyectividad) · [propiedades de Peano](../otros/tratado-de-analisis-glosario.md#gl-propiedades-peano) · [predecesor](../otros/tratado-de-analisis-glosario.md#gl-predecesor) · [uno](../otros/tratado-de-analisis-glosario.md#gl-uno)

[Demostraciones de §1.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C01.md#s1-2)
