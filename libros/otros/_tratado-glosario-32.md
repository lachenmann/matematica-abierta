---

## Límite de una función {#gl-limite-funcion}

**Idea.** Describe los valores de una función cuando la variable se aproxima a un punto.

**En este tratado.** Para $f:D\to\mathbb R$, $a\in\operatorname{Acc}(D)$ y $L\in\mathbb R$, el límite de $f$ en $a$, relativo a $D$, es $L$ si

$$
\forall\varepsilon>0\ \exists\delta>0\ \forall x\in D:\quad
0<|x-a|<\delta\ \Longrightarrow\ |f(x)-L|<\varepsilon.
$$

El punto debe ser de acumulación del dominio; no se exige que pertenezca a $D$.

**En el Tratado:** [Definición 16.1.2](../capitulos/tratado-de-analisis-capitulo-16-limites-de-funciones.md#sec-ta-16-1).

---

## Continuidad {#gl-continuidad}

**Idea.** Para cada tolerancia en los valores existe una proximidad suficiente al punto, relativa al dominio, que asegura esa tolerancia. En un punto aislado del dominio la condición se satisface automáticamente; en un punto de acumulación del dominio equivale a que el límite coincida con el valor de la función.

**En el Tratado:** [Definición 17.1.1](../capitulos/tratado-de-analisis-capitulo-17-continuidad.md#sec-ta-17-1).

---

## Compacidad {#gl-compacidad}

**Idea.** Reduce ciertos controles abiertos a información finita.

**En este tratado.** Un conjunto $K\subseteq\mathbb R$ es compacto si toda cubierta de $K$ por una familia indexada de abiertos de la recta admite una subfamilia finita que todavía cubre $K$. Es la definición por cubiertas; no se sustituye por una caracterización secuencial sin comprobar las hipótesis fundacionales correspondientes.

**En el Tratado:** [Definición 18.1.4](../capitulos/tratado-de-analisis-capitulo-18-compacidad-y-conexidad-en-la-recta.md#sec-ta-18-1).

---

## Derivada {#gl-derivada}

**Idea.** Mide la variación lineal local de una función.

**En este tratado.** Para $f:D\to\mathbb R$ y $a\in D\cap\operatorname{Acc}(D)$, la derivada es el límite real finito, cuando existe,

$$
f'(a)=\lim_{\substack{x\to a\\x\in D\setminus\{a\}}}\frac{f(x)-f(a)}{x-a}.
$$

El acercamiento se efectúa dentro del dominio. Esta definición no asigna una derivada a un punto aislado de $D$.

**En el Tratado:** [Definición 19.1.3](../capitulos/tratado-de-analisis-capitulo-19-diferenciacion.md#sec-ta-19-1).

---

## Integral de Riemann {#gl-integral-riemann}

**Idea.** Asigna un valor límite a aproximaciones finitas mediante particiones.

**En este tratado.** Para una función acotada $f:[a,b]\to\mathbb R$ con $a<b$, se forman las sumas inferiores $L(f,P)$ y superiores $U(f,P)$ de las particiones. La integral inferior es $\sup_P L(f,P)$ y la superior es $\inf_P U(f,P)$. La función es integrable de Riemann–Darboux cuando ambas coinciden; su valor común es $\int_a^b f$. La extensión a intervalos degenerados y la orientación se tratan posteriormente, en el capítulo 22.

**En el Tratado:** [Definiciones 21.4.1 y 21.4.3](../capitulos/tratado-de-analisis-capitulo-21-integral-de-riemann.md#sec-ta-21-4).

---

## Convergencia uniforme {#gl-convergencia-uniforme}

**Idea.** Usa un mismo índice de control para todos los puntos del dominio.

**En este tratado.** Para funciones $f_n:E\to\mathbb R$ y $f:E\to\mathbb R$,

$$
\begin{gathered}
f_n\longrightarrow f\text{ uniformemente en }E\\
\iff
\forall\varepsilon>0\ \exists N\in\mathbb N\ \forall n\ge N\ \forall x\in E:
|f_n(x)-f(x)|<\varepsilon.
\end{gathered}
$$

El índice $N$ puede depender de $\varepsilon$, pero no de $x$. No se presupone que $E$ sea acotado ni que exista un supremo real finito del error.

**En el Tratado:** [Definición 23.1.5](../capitulos/tratado-de-analisis-capitulo-23-sucesiones-y-series-de-funciones.md#sec-ta-23-1).

---

## Serie de potencias {#gl-serie-potencias}

Una serie de la forma $\sum_{n=0}^{\infty}a_n(x-c)^n$, determinada por un centro real $c$ y una sucesión de coeficientes reales. Su función suma sólo está definida donde la serie converge.

**En el Tratado:** [capítulo 24](../capitulos/tratado-de-analisis-capitulo-24-series-de-potencias.md), Definiciones 24.1.1 y 24.1.3.

---

## Radio de convergencia {#gl-radio-convergencia}

Distingue el interior de convergencia absoluta de la zona exterior de divergencia de una serie de potencias. Puede ser cero, positivo y finito, o infinito. Cuando es finito y positivo, la convergencia en cada extremo requiere un estudio separado.

**En el Tratado:** [capítulo 24](../capitulos/tratado-de-analisis-capitulo-24-series-de-potencias.md), Definición 24.2.3 y Teorema 24.2.4.

---

## Función real analítica en un centro {#gl-funcion-real-analitica}

Función que coincide, en un entorno del centro, con la suma de una serie de potencias centrada allí. Ser infinitamente derivable no basta para ser analítica: también debe anularse el resto de Taylor en el límite correspondiente.

**En el Tratado:** [capítulo 24](../capitulos/tratado-de-analisis-capitulo-24-series-de-potencias.md), Definición 24.9.3 y Teoremas 24.9.4 y 24.9.7.
