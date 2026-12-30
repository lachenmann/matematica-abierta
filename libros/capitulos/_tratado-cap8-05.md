## 8.5. Toda sucesión convergente es de Cauchy {#sec-ta-8-5}

Si $q_n$ y $q_m$ distan de $\ell$ menos de $\varepsilon/2$, la desigualdad triangular da una distancia entre ellos menor que $\varepsilon$. El mismo índice de convergencia debe servir para los dos términos.

### Teorema 8.5.1 — Toda sucesión racionalmente convergente es de Cauchy {#ta-i-8-5-1}

Sea $q=(q_n)_{n\in\mathbb N}$ una sucesión racional y sea $\ell\in\mathbb Q$. Si

$$
q_n\to_{\mathbb Q}\ell,
$$

entonces $q$ es de Cauchy. Equivalentemente,

$$
\boxed{
q_n\to_{\mathbb Q}\ell
\Longrightarrow
q\in\mathcal C_{\mathbb Q}.
}
$$

**Demostración.**

Supongamos

$$
q_n\to_{\mathbb Q}\ell.
$$

Sea $\varepsilon\in\mathbb Q$ con

$$
0<\varepsilon.
$$

Debemos encontrar un índice $N\in\mathbb N$ a partir del cual cualesquiera dos términos de la sucesión estén a distancia menor que $\varepsilon$.

Trabajaremos enteramente dentro de $\mathbb Q$. Pongamos

$$
s:=1_{\mathbb Q}+1_{\mathbb Q}.
$$

Como $\mathbb Q$ es un cuerpo ordenado, 4.1.3(3) da

$$
0<1_{\mathbb Q}.
$$

Sumando $1_{\mathbb Q}$ a la desigualdad anterior mediante 4.1.3(8),

$$
1_{\mathbb Q}<s.
$$

Por transitividad,

$$
0<s.
$$

En particular $s\neq0$, de modo que está definida la división por $s$. Definamos

$$
\eta:=\frac{\varepsilon}{s}.
$$

Las reglas de signos para el inverso y el producto (4.1.3(5) y (6)) implican

$$
0<\eta.
$$

Además, por la definición de división y la ley del inverso 3.6.5,

$$
\begin{aligned}
\eta+\eta
&=\varepsilon s^{-1}+\varepsilon s^{-1}\\
&=\varepsilon(1_{\mathbb Q}+1_{\mathbb Q})s^{-1}\\
&=\varepsilon ss^{-1}\\
&=\varepsilon.
\end{aligned}
$$

Así, $\eta$ es precisamente la mitad racional de la tolerancia $\varepsilon$.

Aplicamos ahora la convergencia de $q$ a la precisión racional positiva $\eta$. Por 8.3.1, existe $N\in\mathbb N$ tal que, para todo $k\in\mathbb N$,

$$
N\leq k
\Longrightarrow
d_{\mathbb Q}(q_k,\ell)<\eta.
$$

Sean $m,n\in\mathbb N$ con

$$
N\leq m,
\qquad
N\leq n.
$$

Entonces

$$
d_{\mathbb Q}(q_m,\ell)<\eta
$$

y

$$
d_{\mathbb Q}(q_n,\ell)<\eta.
$$

Por simetría de la distancia racional,

$$
d_{\mathbb Q}(\ell,q_n)
=
d_{\mathbb Q}(q_n,\ell)
<
\eta.
$$

La desigualdad triangular de 8.2.2 da

$$
d_{\mathbb Q}(q_m,q_n)
\leq
d_{\mathbb Q}(q_m,\ell)
+
d_{\mathbb Q}(\ell,q_n).
$$

Como ambos sumandos del miembro derecho son estrictamente menores que $\eta$, la compatibilidad del orden con la suma produce

$$
d_{\mathbb Q}(q_m,\ell)
+
d_{\mathbb Q}(\ell,q_n)
<
\eta+\eta
=
\varepsilon.
$$

Por transitividad,

$$
d_{\mathbb Q}(q_m,q_n)<\varepsilon.
$$

Hemos probado que para la precisión racional positiva arbitraria $\varepsilon$ existe $N\in\mathbb N$ tal que todos los índices $m,n\geq N$ satisfacen la condición requerida. Por 8.4.1, $q$ es de Cauchy; por 8.4.2,

$$
q\in\mathcal C_{\mathbb Q}.
$$

Esto demuestra la afirmación. ∎

> **Contenido efectivo.** Si la convergencia viene acompañada de un módulo $\mu$, la prueba produce
> explícitamente un módulo de Cauchy:
> $$ \boxed{\mu_C(\varepsilon)=\mu(\varepsilon/2_{\mathbb Q}).} $$
> Por tanto un módulo computable de convergencia induce un módulo computable de Cauchy.
>
> **Elección.** Para una precisión racional positiva arbitraria $\varepsilon$ construimos canónicamente $\eta=\varepsilon/s$ y extraemos de la hipótesis de convergencia un testigo $N$ para esa precisión. No se selecciona simultáneamente una familia de índices y no interviene el axioma de elección.

Podemos leer la demostración como una regla para transformar módulos. Si $M$ es un módulo de convergencia, la función $\varepsilon\mapsto M(\varepsilon/2)$ es un módulo de Cauchy. La misma cola sirve para comparar cada uno de los dos términos con el límite.

[Demostraciones de §8.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-5)
