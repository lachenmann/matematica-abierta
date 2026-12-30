## 4.4. Propiedad arquimediana {#sec-ta-4-4}

El capítulo anterior mostró que, dado cualquier racional, hay un natural cuya imagen lo supera. La aplicación canónica de numerales naturales $\nu_F$ permite plantear la misma pregunta en cualquier cuerpo ordenado. ¿Hasta dónde se llega sumando la unidad del cuerpo a partir de cero?

### Definición 4.4.1 — Cuerpo ordenado arquimediano {#ta-cuerpo-ordenado-arquimediano}

Un cuerpo ordenado $F$ es **arquimediano** si para todo $x\in F$ existe $n\in\mathbb N$ tal que

$$
\boxed{x<\nu_F(n).}
$$

Si se cumple esta condición, ningún $x\in F$ puede ser cota superior de $\nu_F[\mathbb N]$, pues algún numeral lo supera.

Recíprocamente, supongamos que la imagen carece de cota superior. Fijado $x\in F$, es falso que $\nu_F(n)\leq x$ para todo $n\in\mathbb N$. Por negación clásica del cuantificador universal, existe $n$ para el cual $\nu_F(n)\leq x$ es falso. La totalidad del orden da $x\leq\nu_F(n)$ y la igualdad queda excluida. Así, $x<\nu_F(n)$.

La equivalencia con la falta de cota superior utiliza, en esta segunda dirección, la lógica clásica. Tomaremos como definición la formulación que da directamente la existencia de $n$.

### Proposición 4.4.2 — Caracterización por recíprocos pequeños {#ta-arquimedianidad-reciprocos}

Un cuerpo ordenado $F$ es arquimediano si y solo si para todo $\varepsilon\in F$ con $\varepsilon>0$ existe $n\in\mathbb N$, $n\neq0$, tal que

$$
\boxed{0<\nu_F(n)^{-1}<\varepsilon.}
$$

**Demostración.**

Observemos primero que $n\neq0$ basta para que el recíproco de $\nu_F(n)$ esté definido. En efecto, $\nu_F$ es inyectiva y $\nu_F(0)=0_F$, luego $\nu_F(n)\neq0_F$.

Supongamos que $F$ es arquimediano. Dado $\varepsilon>0$, por [Lema 4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado) tenemos $\varepsilon^{-1}>0$. Tomemos un natural $n$ cuyo numeral supere ese recíproco. Entonces

$$
0<\varepsilon^{-1}<\nu_F(n).
$$

Como $\nu_F(0)=0_F$, necesariamente $n\neq0$. Al tomar recíprocos entre elementos positivos se invierte el orden y obtenemos

$$
0<\nu_F(n)^{-1}<(\varepsilon^{-1})^{-1}=\varepsilon.
$$

Recíprocamente, supongamos que existen recíprocos de numerales positivos tan pequeños como se quiera. Sea $x\in F$. Antes de tomar recíprocos, comparemos $x$ con la unidad. Por totalidad,

$$
x\leq1_F
\qquad\text{o}\qquad
1_F\leq x.
$$

Si $x\leq1_F$, basta el numeral de $2=S(1)$. Como $1\in S(1)$, por [1.6.12](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-orden-estricto-pertenencia) se tiene $1<2$ en los naturales. Luego, por [Proposición 4.1.6](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-aritmetica-orden-numerales),

$$
x\leq1_F=\nu_F(1)<\nu_F(2).
$$

Si $1_F\leq x$, de $0_F<1_F$ se sigue $0_F<x$. Por `TA-LEM-00020(6)` tenemos $x^{-1}>0$. Aplicando la hipótesis a $\varepsilon=x^{-1}$, obtenemos un natural $n\neq0$ tal que

$$
0<\nu_F(n)^{-1}<x^{-1}.
$$

Ambos términos son positivos. Al invertirlos por `TA-LEM-00020(7)`, resulta

$$
x=(x^{-1})^{-1}
<
(\nu_F(n)^{-1})^{-1}
=\nu_F(n).
$$

En ambos casos hemos encontrado un numeral estrictamente mayor que $x$. ∎

### Proposición 4.4.3 — La formulación abstracta coincide con la arquimedianidad ya probada en $\mathbb Q$ {#ta-arquimedianidad-q-coincide}

Para $F=\mathbb Q$, la aplicación $\nu_F$ de [Definición 4.1.5](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-numerales-naturales-cuerpo-ordenado) coincide con la incrustación canónica $\nu_{\mathbb N}^{\mathbb Q}$ construida en [Definición 3.8.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-incrustacion-natural-nq). En consecuencia, $\mathbb Q$ es arquimediano en el sentido de [Definición 4.4.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado-arquimediano).

**Demostración.**

Las dos funciones tienen dominio $\mathbb N$ y codominio $\mathbb Q$. Para probar su igualdad basta comprobar que la incrustación del capítulo anterior satisface las ecuaciones que definen por recursión a $\nu_F$.

Por definición de la suma natural y de la unidad, para cada $n\in\mathbb N$ se tiene

$$
n+1=n+S(0)=S(n+0)=S(n).
$$

Por [Corolario 3.8.2](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-propiedades-incrustacion-natural-nq) la incrustación preserva el cero, la suma y la unidad. En particular, $\nu_{\mathbb N}^{\mathbb Q}(0)=0_{\mathbb Q}$ y

$$
\begin{aligned}
\nu_{\mathbb N}^{\mathbb Q}(S(n))
&=\nu_{\mathbb N}^{\mathbb Q}(n+1)\\
&=\nu_{\mathbb N}^{\mathbb Q}(n)+\nu_{\mathbb N}^{\mathbb Q}(1)\\
&=\nu_{\mathbb N}^{\mathbb Q}(n)+1_{\mathbb Q}.
\end{aligned}
$$

Por la unicidad que garantiza [Teorema 1.3.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-teorema-recursion-naturales), ambas funciones coinciden.

Finalmente, por [Teorema 3.8.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-q-arquimediano), dado $q\in\mathbb Q$ existe $n\in\mathbb N$ tal que

$$
q<\nu_{\mathbb N}^{\mathbb Q}(n)=\nu_F(n).
$$

Esta es precisamente la condición de [Definición 4.4.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado-arquimediano). ∎

La imagen de los numerales está contenida en el cuerpo, contiene el cero y, con cada elemento $u$, contiene $u+1$. Adelantemos el argumento de §4.6.3. Si esa imagen tuviera supremo $s$, algún numeral superaría $s-1$ y el siguiente superaría $s$. En un cuerpo con la propiedad del supremo este argumento descarta toda cota superior de los numerales.

*Consulta* · [propiedad arquimediana](../otros/tratado-de-analisis-glosario.md#gl-propiedad-arquimediana)

[Demostraciones de §4.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-4)
