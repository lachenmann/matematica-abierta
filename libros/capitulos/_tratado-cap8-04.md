## 8.4. Sucesiones de Cauchy {#sec-ta-8-4}

En la estimación de §8.0 comparamos $r_m$ con $r_n$. Pudimos fijar un solo índice a partir del cual servía cualquier par de términos. Esta condición tiene sentido incluso antes de saber si existe un límite racional.

### Definición 8.4.1 — Sucesión racional de Cauchy {#ta-i-8-4-1}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional. Diremos que $q$ es una sucesión de Cauchy si

$$
\boxed{
\forall\varepsilon\in\mathbb Q,
\quad
0_{\mathbb Q}<\varepsilon
\Longrightarrow
\exists N\in\mathbb N\;
\forall m,n\in\mathbb N,
\quad
\bigl(N\leq m\land N\leq n\bigr)
\Longrightarrow
 d_{\mathbb Q}(q_m,q_n)<\varepsilon.
}
$$

Para cada precisión racional positiva $\varepsilon$ puede elegirse una etapa $N$ dependiente de $\varepsilon$; una vez fijada esa etapa, todo par de términos con índices mayores o iguales que $N$ debe encontrarse a distancia menor que $\varepsilon$.

No se exige que exista un racional $\ell$ al cual se aproximen los términos. Tampoco se menciona $\mathbb R_D$ ni ningún otro sistema de números reales.

Un módulo de Cauchy para $q$ es una función
$$
\mu_C:\mathbb Q_{>0}\to\mathbb N
$$
tal que
$$
m,n\geq\mu_C(\varepsilon)
\Longrightarrow
d_{\mathbb Q}(q_m,q_n)<\varepsilon.
$$
Cuando tanto $n\mapsto q_n$ como $\mu_C$ son computables, diremos que $q$ está dada por un
nombre efectivo de Cauchy con módulo.

También aquí obtenemos un módulo mínimo. Para cada $\varepsilon\in\mathbb Q_{>0}$ separamos en $\mathbb N$ los índices $N$ que satisfacen la condición para todo par $m,n\geq N$. Si $q$ es de Cauchy, este conjunto tiene un elemento y, por 1.6.13, tiene mínimo. Al hacer corresponder a cada precisión su mínimo obtenemos una función por 0.6.3 bis. La unicidad se refiere al módulo mínimo. Si $\mu_C$ es un módulo, $\varepsilon\mapsto\mu_C(\varepsilon)+1$ también lo es.

Un módulo de Cauchy debe servir para los dos índices a la vez. Si su valor en $\varepsilon$ es $N$, cualesquiera $m,n\ge N$ cumplen $|a_m-a_n|<\varepsilon$. Conocido el módulo, no hay que buscar un umbral nuevo al cambiar uno de los dos índices dentro de la cola.

### Definición 8.4.2 — Conjunto de las sucesiones racionales de Cauchy {#ta-i-8-4-2}

Definimos

$$
\boxed{
\mathcal C_{\mathbb Q}
:=
\{q\in\mathbb Q^{\mathbb N}:q\text{ es de Cauchy}\}.
}
$$

La condición de 8.4.1 permite formar este subconjunto por separación. Para ello no hace falta asignar un módulo a cada sucesión.

**Alcance de la definición.** ¿Bastaría disponer de un programa que calcule cada término para decidir en todos los casos si la sucesión es de Cauchy? Consideremos un programa cualquiera con una entrada fija. Para calcular $q_n$, simulemos a lo sumo $n$ pasos de ese programa. Si aún no ha terminado, devolvemos cero. Si ha terminado, devolvemos cero cuando $n$ es par y uno cuando es impar.

Cada término se calcula en tiempo finito. Si el programa nunca termina, todos los términos son cero, de modo que cualquier par de ellos está a distancia cero. Si termina, a partir de cierto momento toda cola contiene un cero y un uno, y falla la condición de Cauchy para $\varepsilon=1/2$. Por consiguiente, la sucesión es de Cauchy si y solo si el programa nunca termina. Un procedimiento uniforme que decidiera esa condición a partir de cualquier evaluador total resolvería el problema de la parada. Esta observación sobre computabilidad es externa a la construcción conjuntista.

### Proposición 8.4.3 — Formulaciones equivalentes de la condición de Cauchy {#ta-i-8-4-3}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional. Son equivalentes:

1. $q$ es de Cauchy;
2. para todo $\varepsilon\in\mathbb Q$ con $0_{\mathbb Q}<\varepsilon$, existe $N\in\mathbb N$ tal que, para cualesquiera $m,n\in\mathbb N$ con $N\leq m$ y $N\leq n$,
   $$
   |q_m-q_n|<\varepsilon;
   $$
3. para todo $\varepsilon\in\mathbb Q$ con $0_{\mathbb Q}<\varepsilon$, existe $N\in\mathbb N$ tal que, para cualesquiera $m,n\in\mathbb N$ con $N\leq m$ y $N\leq n$,
   $$
   q_n-\varepsilon<q_m<q_n+\varepsilon.
   $$

**Demostración.**

Por 8.4.1, la primera condición exige exactamente que, para cada $\varepsilon>0$ racional, exista $N$ tal que todo par de índices $m,n\geq N$ satisfaga

$$
d_{\mathbb Q}(q_m,q_n)<\varepsilon.
$$

Para cada par fijo $(m,n)$, la definición de la distancia y 8.2.3 proporcionan las equivalencias

$$
d_{\mathbb Q}(q_m,q_n)<\varepsilon
\iff
|q_m-q_n|<\varepsilon
$$

y

$$
|q_m-q_n|<\varepsilon
\iff
q_n-\varepsilon<q_m<q_n+\varepsilon.
$$

Como estas equivalencias no alteran ninguno de los cuantificadores exteriores, las tres formulaciones son equivalentes. ∎

### Proposición 8.4.4 — Las sucesiones constantes son de Cauchy {#ta-i-8-4-4}

Para todo $c\in\mathbb Q$,

$$
\boxed{
\underline c\in\mathcal C_{\mathbb Q}.
}
$$

En particular,

$$
\mathcal C_{\mathbb Q}\neq\varnothing.
$$

**Demostración.**

Sea $\varepsilon\in\mathbb Q$ con $0_{\mathbb Q}<\varepsilon$. Tomemos $N:=0$. Si $m,n\in\mathbb N$ satisfacen $N\leq m$ y $N\leq n$, entonces

$$
\underline c_m=c=\underline c_n.
$$

Por la propiedad de separación de la distancia racional (8.2.2),

$$
d_{\mathbb Q}(\underline c_m,\underline c_n)=0_{\mathbb Q}.
$$

Como $0_{\mathbb Q}<\varepsilon$,

$$
d_{\mathbb Q}(\underline c_m,\underline c_n)<\varepsilon.
$$

Por 8.4.1, $\underline c$ es de Cauchy; por 8.4.2,

$$
\underline c\in\mathcal C_{\mathbb Q}.
$$

Así $\mathcal C_{\mathbb Q}$ contiene, por ejemplo, la sucesión constante $\underline{0_{\mathbb Q}}$, y por tanto es un conjunto no vacío. ∎

*Consulta* · [sucesión racional de Cauchy](../otros/tratado-de-analisis-glosario.md#gl-sucesion-racional-cauchy)

[Demostraciones de §8.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-4)
