## 8.6. Una sucesión de Cauchy es acotada {#sec-ta-8-6}

Fijemos una tolerancia de una unidad. A partir del índice $N$ que da la condición de Cauchy, todos los términos distan menos de una unidad de $q_N$. Para acotar la sucesión completa falta controlar los términos de índice menor que $N$. El argumento por inducción incluirá el caso $N=0$, en el que ese segmento inicial es vacío.

### Definición 8.6.1 — Sucesión racional acotada {#ta-i-8-6-1}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional. Diremos que $q$ es acotada si existe $M\in\mathbb Q$ tal que

$$
0_{\mathbb Q}\leq M
$$

y

$$
\forall n\in\mathbb N,\qquad
|q_n|\leq M.
$$

Equivalentemente, todos los términos de la sucesión quedan contenidos en el intervalo racional simétrico determinado por $M$.

De hecho, al evaluar la cota en $n=0$ se obtiene $0\leq |q_0|\leq M$.

### Lema 8.6.2 — Acotación de todo segmento inicial {#ta-i-8-6-2}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional. Para todo $N\in\mathbb N$ existe $M\in\mathbb Q$ tal que

$$
0_{\mathbb Q}\leq M
$$

y

$$
\forall n\in\mathbb N,\qquad
n<N\Longrightarrow |q_n|\leq M.
$$

**Demostración.**

Demostraremos la afirmación por inducción sobre $N$.

**Caso base.** Sea $N=0$. Tomamos

$$
M:=0_{\mathbb Q}.
$$

Se cumple $0_{\mathbb Q}\leq M$. Además no existe $n\in\mathbb N$ con $n<0$: por 1.6.12, $n<0$ equivaldría a $n\in0$, pero $0=\varnothing$. Por tanto

$$
n<0\Longrightarrow |q_n|\leq M
$$

es vacuamente verdadera para todo $n\in\mathbb N$.

**Paso inductivo.** Supongamos que para cierto $N\in\mathbb N$ existe $M\in\mathbb Q$ tal que

$$
0_{\mathbb Q}\leq M
$$

y

$$
n<N\Longrightarrow |q_n|\leq M.
$$

Definimos

$$
M':=M+|q_N|.
$$

Por 4.2.2, $0_{\mathbb Q}\leq |q_N|$. La compatibilidad del orden racional con la suma y las leyes del grupo aditivo implican

$$
0_{\mathbb Q}\leq M',
\qquad
M\leq M',
\qquad
|q_N|\leq M'.
$$

Sea ahora $n\in\mathbb N$ con

$$
n<S(N).
$$

Por 1.6.12,

$$
n\in S(N).
$$

Como

$$
S(N)=N\cup\{N\},
$$

las leyes de pertenencia de la unión dan dos posibilidades:

1. $n\in N$;
2. $n=N$.

En el primer caso, 1.6.12 da $n<N$, y por la hipótesis inductiva

$$
|q_n|\leq M\leq M'.
$$

En el segundo caso,

$$
|q_n|=|q_N|\leq M'.
$$

Así, en ambos casos,

$$
n<S(N)\Longrightarrow |q_n|\leq M'.
$$

Hemos construido una cota racional no negativa para el segmento inicial de longitud $S(N)$. El principio de inducción 1.1.10 concluye el resultado para todo $N\in\mathbb N$. ∎

> **Elección.** La prueba es inductiva y cada nueva cota se obtiene canónicamente mediante $M'=M+|q_N|$. No se selecciona una familia arbitraria de cotas y no interviene el axioma de elección.

### Teorema 8.6.3 — Toda sucesión racional de Cauchy es acotada {#ta-i-8-6-3}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional de Cauchy. Entonces $q$ es acotada.

**Demostración.**

Como $\mathbb Q$ es un cuerpo ordenado, 4.1.3(3) da

$$
0_{\mathbb Q}<1_{\mathbb Q}.
$$

Aplicamos la condición de Cauchy con la tolerancia racional positiva

$$
\varepsilon:=1_{\mathbb Q}.
$$

Por 8.4.1, existe $N\in\mathbb N$ tal que, para cualesquiera $m,n\in\mathbb N$,

$$
N\leq m
\quad\text{y}\quad
N\leq n
$$

implican

$$
d_{\mathbb Q}(q_m,q_n)<1_{\mathbb Q}.
$$

En particular, como $N\leq N$, para todo $n\in\mathbb N$ con $N\leq n$ tenemos

$$
d_{\mathbb Q}(q_n,q_N)<1_{\mathbb Q}.
$$

Por el lema anterior aplicado al mismo $N$, existe $M\in\mathbb Q$ tal que

$$
0_{\mathbb Q}\leq M
$$

y

$$
n<N\Longrightarrow |q_n|\leq M.
$$

Definamos ahora

$$
T:=1_{\mathbb Q}+|q_N|
$$

y

$$
B:=M+T.
$$

Por la no negatividad del valor absoluto y la positividad de $1_{\mathbb Q}$,

$$
0_{\mathbb Q}\leq T.
$$

Como también $0_{\mathbb Q}\leq M$, la compatibilidad del orden con la suma da

$$
0_{\mathbb Q}\leq B,
\qquad
M\leq B,
\qquad
T\leq B.
$$

Mostremos que $B$ acota todos los términos de $q$.

Sea $n\in\mathbb N$. La tricotomía decidible de los naturales permite distinguir $n<N$ y $N\leq n$.

Si $N\leq n$, la desigualdad triangular para $d_{\mathbb Q}$ produce

$$
d_{\mathbb Q}(q_n,0_{\mathbb Q})
\leq
d_{\mathbb Q}(q_n,q_N)
+
d_{\mathbb Q}(q_N,0_{\mathbb Q}).
$$

Por la definición de la distancia racional,

$$
d_{\mathbb Q}(q_n,0_{\mathbb Q})=|q_n|
$$

y

$$
d_{\mathbb Q}(q_N,0_{\mathbb Q})=|q_N|.
$$

Por tanto,

$$
|q_n|
<
1_{\mathbb Q}+|q_N|
=
T
\leq B.
$$

En particular,

$$
|q_n|\leq B.
$$

Supongamos ahora $n<N$.

El lema de acotación del segmento inicial da entonces

$$
|q_n|\leq M\leq B.
$$

Hemos probado

$$
\forall n\in\mathbb N,\qquad |q_n|\leq B,
$$

con $B\in\mathbb Q$ y $0_{\mathbb Q}\leq B$. Por 8.6.1, la sucesión $q$ es acotada. ∎

> **Elección.** De la condición de Cauchy se extrae un índice $N$ para la tolerancia fija $1_{\mathbb Q}$. La cota del segmento inicial se obtiene por inducción y la cota global se construye explícitamente como $B=M+(1_{\mathbb Q}+|q_N|)$. No interviene el axioma de elección.

**Cálculo de una cota.** Supongamos que disponemos de un evaluador de los términos de $q$ y de un módulo efectivo de Cauchy $\mu_C$. Calculamos $N=\mu_C(1)$ y evaluamos los términos desde $q_0$ hasta $q_N$. Iniciamos la cota del segmento anterior a $N$ en $M_0=0$ y usamos la regla del lema 8.6.2,

$$
M_{k+1}=M_k+|q_k|\qquad(0\leq k<N).
$$

La demostración da entonces la cota computable

$$
B=M_N+1+|q_N|.
$$

Cuando $N=0$, la fórmula da $1+|q_0|$. Esto explica por qué necesitamos conocer los términos. Todas las sucesiones constantes admiten el mismo módulo $\mu_C(\varepsilon)=0$. Si a partir de ese único dato se obtuviera una cota común $B\geq0$, la sucesión constante de valor $B+1$ la excedería en cada índice.

*Consulta* · [principio de inducción](../otros/tratado-de-analisis-glosario.md#gl-principio-induccion)

[Demostraciones de §8.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-6)
