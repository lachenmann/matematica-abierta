## 6.6. La unidad multiplicativa {#sec-ta-6-6}

Por 6.5.7, la imagen del uno racional actúa como unidad al multiplicarla por cualquier sección racional. Para extender esta propiedad a todas las cortaduras necesitamos examinar qué productos se obtienen cuando uno de los factores racionales varía entre cero y uno.

### Definición 6.6.1 — Unidad de Dedekind {#ta-i-6-6-1}

Llamamos **unidad de Dedekind** a la cortadura

$$
\boxed{1_D:=\iota_D(1_{\mathbb Q})=\delta_{1_{\mathbb Q}}.}
$$

Sus elementos son los racionales estrictamente menores que $1_{\mathbb Q}$. En particular, $1_{\mathbb Q}\notin1_D$.

### Proposición 6.6.2 — La unidad de Dedekind es estrictamente positiva {#ta-i-6-6-2}

Se cumple

$$
\boxed{0_D<_D1_D.}
$$

En particular, $0_D\neq1_D$ y $1_D\in\mathbb R_D^{>0}$.

**Demostración.**

En el cuerpo ordenado $\mathbb Q$ se tiene $0<1$ por [4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado). Como $\iota_D$ preserva el orden estricto por [Corolario 5.5.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-3), resulta

$$
0_D=\iota_D(0)<_D\iota_D(1)=1_D.
$$

La desigualdad estricta excluye la igualdad y expresa precisamente la pertenencia de $1_D$ a $\mathbb R_D^{>0}$. ∎

Al multiplicar una cortadura negativa por la unidad, la definición del producto pide tomar un opuesto antes de multiplicar y otro después. La ley que permite simplificarlos se deduce de la suma.

### Lema 6.6.3 — Involutividad del opuesto {#ta-i-6-6-3}

Para toda $\alpha\in\mathbb R_D$ se tiene

$$
\boxed{-_D(-_D\alpha)=\alpha.}
$$

**Demostración.**

Por la ley bilateral del opuesto de 6.3.9,

$$
(-_D\alpha)+_D\alpha=0_D.
$$

Así, $\alpha$ es un inverso aditivo de $-_D\alpha$. Por la unicidad que establece [Corolario 6.3.11 bis](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-11-bis), se tiene $\alpha=-_D(-_D\alpha)$. ∎

### Proposición 6.6.4 — La unidad actúa como neutro sobre cortaduras positivas {#ta-i-6-6-4}

Si $\alpha\in\mathbb R_D$ y $\alpha>_D0_D$, entonces

$$
\boxed{\alpha\cdot_D^+1_D=\alpha=1_D\cdot_D^+\alpha.}
$$

**Demostración.**

Por 6.6.2, $1_D$ es positiva, de modo que ambos productos están definidos. Para un racional $x$, la pertenencia a cada uno de esos productos equivale a la condición

$$
\exists a\in\alpha_{>0}\ \exists b\in\mathbb Q
\quad (0<b<1\ \land\ x<ab).
$$

En efecto, la condición escrita expresa la pertenencia al primero. Como $ab=ba$ en $\mathbb Q$, los mismos factores, en el orden $b,a$, sirven para el segundo y recíprocamente.

Si se cumple esta condición, de $a>0$ y $b<1$ se deduce $x<ab<a$. Como $a\in\alpha$, la clausura inferior da $x\in\alpha$.

Para la inclusión inversa, sea $x\in\alpha$. Si $x\leq0$, por 6.4.2 hay un $a\in\alpha$ positivo. Por densidad tomamos un racional $b$ con $0<b<1$. Entonces $x\leq0<ab$.

Si $x>0$, no podemos tomar $a=x$, pues al multiplicarlo por un racional entre cero y uno el producto sería menor que $x$. La ausencia de máximo proporciona un $a\in\alpha$ con $x<a$. Ahora $0<x/a<1$ y, por densidad, existe un racional $b$ tal que

$$
\frac{x}{a}<b<1.
$$

Al multiplicar por $a>0$ resulta $x<ab$. Así, en ambos casos se cumple la condición de pertenencia a los dos productos. Por doble inclusión, ambos son iguales a $\alpha$. ∎

### Teorema 6.6.5 — Leyes de la unidad multiplicativa {#ta-i-6-6-5}

Para toda $\alpha\in\mathbb R_D$ se cumple

$$
\boxed{\alpha\cdot_D1_D=\alpha=1_D\cdot_D\alpha.}
$$

**Demostración.**

Distinguimos los tres casos de 6.5.2. Si $\alpha=0_D$, la primera fila de 6.5.4 da $0_D$ en ambos órdenes. Si $\alpha>_D0_D$, como también $1_D>_D0_D$, los dos productos se reducen a los de [Proposición 6.6.4](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-4).

Supongamos que $\alpha<_D0_D$. Por 6.5.3, $-_D\alpha$ es positiva. Aplicando las dos filas de signos opuestos de 6.5.4 y la neutralidad de $1_D$ para el producto positivo obtenemos

$$
\begin{aligned}
\alpha\cdot_D1_D
&=-_D\bigl((-_D\alpha)\cdot_D^+1_D\bigr)
=-_D(-_D\alpha),\\
1_D\cdot_D\alpha
&=-_D\bigl(1_D\cdot_D^+(-_D\alpha)\bigr)
=-_D(-_D\alpha).
\end{aligned}
$$

Por 6.6.3, el valor común es $\alpha$. ∎

[Demostraciones de §6.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-6)
