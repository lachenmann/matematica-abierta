## 8.3. Convergencia racional {#sec-ta-8-3}

Volvamos a $u=(1,0,0,\ldots)$ y $v=(0,1,0,1,\ldots)$. Ambas toman el valor cero en índices arbitrariamente grandes. Solo en la primera podemos fijar un índice a partir del cual todos los términos disten de cero menos de $1/2$. Para hablar de convergencia a cero exigiremos lo mismo para cada tolerancia racional positiva.

### Definición 8.3.1 — Convergencia racional {#ta-i-8-3-1}

Sea

$$
q=(q_n)_{n\in\mathbb N}\in\mathbb Q^{\mathbb N}
$$

y sea $\ell\in\mathbb Q$.

Diremos que $q$ converge racionalmente a $\ell$ si

$$
\boxed{
\forall\varepsilon\in\mathbb Q\;
\Bigl(
0<\varepsilon
\Longrightarrow
\exists N\in\mathbb N\;
\forall n\in\mathbb N\;
\bigl(
N\leq n
\Longrightarrow
d_{\mathbb Q}(q_n,\ell)<\varepsilon
\bigr)
\Bigr).
}
$$

El racional $\ell$ se llama entonces un límite racional de la sucesión $q$.

Diremos que $q$ es convergente en $\mathbb Q$ si existe algún $\ell\in\mathbb Q$ al cual converge racionalmente.

El índice $N$ puede depender de $\varepsilon$. La condición rige para toda la *cola* de la sucesión a partir de $N$, incluido el término $q_N$.

Escribimos $\mathbb Q_{>0}=\{\varepsilon\in\mathbb Q:0<\varepsilon\}$. Un *módulo de convergencia* de $q$ a $\ell$ es una función $\mu:\mathbb Q_{>0}\to\mathbb N$ tal que

$$
n\geq\mu(\varepsilon)
\quad\Longrightarrow\quad
d_{\mathbb Q}(q_n,\ell)<\varepsilon
\qquad(\varepsilon\in\mathbb Q_{>0}).
$$

Si $q$ converge a $\ell$, la definición proporciona, para cada $\varepsilon$, la existencia de al menos un índice admisible. Para reunirlos en una función, formamos por separación

$$
A_\varepsilon=\{N\in\mathbb N:
\forall n\in\mathbb N\, (n\geq N\Rightarrow
d_{\mathbb Q}(q_n,\ell)<\varepsilon)\}.
$$

Por el principio de buen orden (1.6.13), $A_\varepsilon$ tiene un menor elemento. Su unicidad permite definir $\mu_{\min}(\varepsilon)=\min A_\varepsilon$ por 0.6.3 bis, sin usar el axioma de elección. Para cualquier otro módulo $\mu$ se cumple $\mu_{\min}(\varepsilon)\leq\mu(\varepsilon)$.

En este argumento usamos el buen orden clásico. Aun cuando sepamos calcular cada $q_n$, comprobar un número finito de términos no basta, en general, para certificar la condición sobre toda la cola. Llamaremos *efectivo* a un módulo si disponemos de un algoritmo que, dado un representante de cualquier racional positivo, calcule su valor con independencia del representante. En el caso de una sucesión constante y su propio valor, el módulo mínimo es efectivo, como veremos en 8.3.4.

Supongamos que, además de la sucesión y el candidato a límite, se nos da una función que para cada precisión racional positiva proporciona un umbral válido. A esa función la llamamos módulo de convergencia. Evaluarla en la precisión solicitada da el testigo que pide la definición.

### Notación 8.3.2 — Flecha de convergencia racional {#ta-i-8-3-2}

Cuando $q=(q_n)_{n\in\mathbb N}$ converge racionalmente a $\ell$, escribiremos

$$
\boxed{
q_n\to_{\mathbb Q}\ell.
}
$$

Equivalentemente puede escribirse

$$
(q_n)_{n\in\mathbb N}\to_{\mathbb Q}\ell.
$$

El subíndice $\mathbb Q$ recuerda que tanto la sucesión como el límite pertenecen al sistema racional. No se omitirá mientras la construcción de Cauchy siga siendo independiente de $\mathbb R_D$.

### Proposición 8.3.3 — Formulaciones equivalentes de la convergencia racional {#ta-i-8-3-3}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional y sea $\ell\in\mathbb Q$. Son equivalentes:

1. $q_n\to_{\mathbb Q}\ell$;
2. para todo $\varepsilon\in\mathbb Q$ con $0<\varepsilon$, existe $N\in\mathbb N$ tal que, para todo $n\in\mathbb N$,
   $$
   N\leq n
   \Longrightarrow
   |q_n-\ell|<\varepsilon;
   $$
3. para todo $\varepsilon\in\mathbb Q$ con $0<\varepsilon$, existe $N\in\mathbb N$ tal que, para todo $n\in\mathbb N$,
   $$
   N\leq n
   \Longrightarrow
   \ell-\varepsilon<q_n<\ell+\varepsilon.
   $$

**Demostración.**

Según 8.3.1, la primera condición significa que, para cada $\varepsilon>0$ racional, existe un índice $N$ a partir del cual

$$
d_{\mathbb Q}(q_n,\ell)<\varepsilon.
$$

La definición de distancia y la proposición 8.2.3, con $x=q_n$ e $y=\ell$, dan término a término las equivalencias

$$
d_{\mathbb Q}(q_n,\ell)<\varepsilon
\iff
|q_n-\ell|<\varepsilon
$$

y

$$
|q_n-\ell|<\varepsilon
\iff
\ell-\varepsilon<q_n<\ell+\varepsilon.
$$

Por tanto, para cada $\varepsilon>0$, cualquiera de las tres condiciones vale a partir de un índice $N$ si y solo si valen las otras dos a partir del mismo índice. Los cuantificadores exteriores son idénticos, de modo que las tres formulaciones son equivalentes. ∎

La tercera condición expresa que, desde cierto índice, todos los términos pertenecen al intervalo abierto de centro $\ell$ y radio $\varepsilon$.

### Proposición 8.3.4 — Las sucesiones constantes convergen a su valor {#ta-i-8-3-4}

Para todo $c\in\mathbb Q$,

$$
\boxed{
\underline c_n\to_{\mathbb Q}c.
}
$$

**Demostración.**

Sea $\varepsilon\in\mathbb Q$ con $0<\varepsilon$. Tomemos

$$
N:=0\in\mathbb N.
$$

Si $n\in\mathbb N$ y $N\leq n$, entonces, por definición de sucesión constante,

$$
\underline c_n=c.
$$

Por la propiedad de separación de la distancia racional (8.2.2),

$$
d_{\mathbb Q}(\underline c_n,c)
=
d_{\mathbb Q}(c,c)
=
0.
$$

Como $0<\varepsilon$,

$$
d_{\mathbb Q}(\underline c_n,c)<\varepsilon.
$$

El mismo índice $N=0$ sirve para la precisión racional positiva arbitraria $\varepsilon$. Por 8.3.1,

$$
\underline c_n\to_{\mathbb Q}c.
$$

∎

Como $0$ es el menor natural, el módulo mínimo es $\mu_{\min}(\varepsilon)=0$ para toda precisión positiva.

### Teorema 8.3.5 — Unicidad del límite racional {#ta-i-8-3-5}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional. Si

$$
q_n\to_{\mathbb Q}\ell
$$

y

$$
q_n\to_{\mathbb Q}m,
$$

con $\ell,m\in\mathbb Q$, entonces

$$
\boxed{\ell=m.}
$$

**Demostración.**

Por la tricotomía decidible de los racionales (3.7.6), podemos decidir si
$\ell=m$. En ese caso la conclusión ya está demostrada. Supongamos, pues, que
$\ell\neq m$ y definamos

$$
\delta:=d_{\mathbb Q}(\ell,m).
$$

Por 8.2.2,

$$
0\leq\delta,
\qquad
\delta=0
\iff
\ell=m.
$$

La rama $\ell\neq m$ implica $\delta\neq0$. Aplicando nuevamente la tricotomía decidible en
$\mathbb Q$ a $0$ y $\delta$, y usando $0\leq\delta$, obtenemos

$$
0<\delta.
$$

Para obtener una precisión suficientemente pequeña sin introducir ningún real, trabajamos solo dentro de $\mathbb Q$. Pongamos

$$
s:=1_{\mathbb Q}+1_{\mathbb Q}.
$$

Como $\mathbb Q$ es un cuerpo ordenado, 4.1.3(3) da

$$
0<1_{\mathbb Q}.
$$

Sumando $1_{\mathbb Q}$ mediante 4.1.3(8),

$$
1_{\mathbb Q}<s,
$$

y por transitividad

$$
0<s.
$$

En particular $s\neq0$, por lo que está definida la división por $s$. Sea

$$
\varepsilon:=\frac{\delta}{s}.
$$

Las reglas de signos para el inverso y el producto (4.1.3(5) y (6)) dan

$$
0<\varepsilon.
$$

Además, usando la definición de división y la ley del inverso 3.6.5,

$$
\begin{aligned}
\varepsilon+\varepsilon
&=\delta s^{-1}+\delta s^{-1}\\
&=\delta(1_{\mathbb Q}+1_{\mathbb Q})s^{-1}\\
&=\delta ss^{-1}\\
&=\delta.
\end{aligned}
$$

Aplicamos ahora las dos hipótesis de convergencia a esta misma precisión $\varepsilon$. Existen $N_\ell,N_m\in\mathbb N$ tales que

$$
N_\ell\leq n
\Longrightarrow
d_{\mathbb Q}(q_n,\ell)<\varepsilon
$$

para todo $n\in\mathbb N$, y

$$
N_m\leq n
\Longrightarrow
d_{\mathbb Q}(q_n,m)<\varepsilon
$$

para todo $n\in\mathbb N$.

El orden de $\mathbb N$ es total por 1.6.5. Por tanto ocurre uno de los dos casos

$$
N_\ell\leq N_m
$$

o

$$
N_m\leq N_\ell.
$$

Supongamos primero $N_\ell\leq N_m$ y tomemos $n:=N_m$. Entonces

$$
d_{\mathbb Q}(q_n,\ell)<\varepsilon,
\qquad
d_{\mathbb Q}(q_n,m)<\varepsilon.
$$

Por simetría y desigualdad triangular de 8.2.2,

$$
\begin{aligned}
\delta
&=d_{\mathbb Q}(\ell,m)\\
&\leq d_{\mathbb Q}(\ell,q_n)+d_{\mathbb Q}(q_n,m)\\
&=d_{\mathbb Q}(q_n,\ell)+d_{\mathbb Q}(q_n,m).
\end{aligned}
$$

De las dos desigualdades estrictas anteriores y la invariancia estricta por traslación (4.1.3(8)) se obtiene

$$
d_{\mathbb Q}(q_n,\ell)+d_{\mathbb Q}(q_n,m)
<
\varepsilon+\varepsilon
=
\delta.
$$

Así tendríamos

$$
\delta<\delta,
$$

contradicción con la irreflexividad del orden estricto.

El caso $N_m\leq N_\ell$ es idéntico, tomando $n:=N_\ell$.

Por tanto, la desigualdad $\ell\neq m$ es imposible. La única alternativa restante de la
tricotomía racional es

$$
\ell=m.
$$

∎

> **Elección.** Para la precisión fija $\varepsilon$, las dos hipótesis de convergencia proporcionan sendos testigos $N_\ell$ y $N_m$. El orden total permite tomar el mayor de ambos. El argumento prescinde del axioma de elección.

La unicidad justifica que hablemos del límite racional de una sucesión convergente.

*Consulta* · [buen orden](../otros/tratado-de-analisis-glosario.md#gl-buen-orden)

[Demostraciones de §8.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-3)
