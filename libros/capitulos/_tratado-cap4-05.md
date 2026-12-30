## 4.5. Densidad de un subcuerpo {#sec-ta-4-5}

Entre dos elementos $x<y$ de un cuerpo ordenado $F$ siempre se encuentra su punto medio. Si pedimos que el elemento intermedio pertenezca a un subcuerpo $K$, la fórmula del punto medio ya no resuelve el problema. ¿Por qué habría de pertenecer a $K$ la mitad de $x+y$ si ni siquiera sabemos que $x$ e $y$ pertenezcan a $K$?

En un cuerpo arquimediano podemos construir el punto buscado a partir de numerales naturales mediante las operaciones del cuerpo. De este modo obtendremos un elemento que pertenece a todos los subcuerpos de $F$ a la vez.

### Teorema 4.5.1 — Densidad del subcuerpo primo en un cuerpo arquimediano {#ta-densidad-subcuerpo-primo-arquimediano}

Sea $F$ un cuerpo ordenado arquimediano. Si $x<y$, existe $q\in P_F$ tal que

$$
\boxed{x<q<y.}
$$

**Demostración.**

Trasladaremos el intervalo para que su extremo izquierdo sea positivo. Buscaremos entonces el primer múltiplo natural de un paso fijo que alcance o sobrepase ese extremo. Puede haber coincidencia, por lo que daremos un paso más. Esto explica por qué conviene tomar el paso menor que la mitad de la longitud del intervalo.

**Tamaño del paso.** Escribamos $\delta=y-x$. Al sumar $-x$ a $x<y$ obtenemos $0<\delta$. Como $0<1_F+1_F$, por `TA-LEM-00020(6)`, el inverso de esta suma es positivo. Por tanto,

$$
\varepsilon:=\delta(1_F+1_F)^{-1}>0.
$$

Por [Proposición 4.4.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-arquimedianidad-reciprocos) existe $n\in\mathbb N$, $n\ne0$, tal que

$$
0<\nu_F(n)^{-1}<\varepsilon.
$$

Pongamos $N=\nu_F(n)$ y $h=N^{-1}$. La igualdad $n=0+n$ da $0\leq n$ en los naturales. Puesto que $n\ne0$, se sigue que $0<n$. La preservación del orden estricto por los numerales da $0_F<N$. Multiplicando $h<\varepsilon$ por $1_F+1_F$ obtenemos

$$
h+h<\delta.
$$

**Traslación del intervalo.** El extremo $x$ puede ser negativo. Por arquimedianidad existe $p\in\mathbb N$ tal que $-x<\nu_F(p)$. Si sumamos $\nu_F(p)$ a ambos extremos del intervalo, los nuevos extremos son

$$
u:=x+\nu_F(p)>0,
\qquad y+\nu_F(p)=u+\delta.
$$

Buscaremos un múltiplo de $h$ entre $u$ y $u+\delta$. Al final desharemos la traslación.

**El primer múltiplo mayor o igual que $u$.** Como $N>0$ y $u>0$, por `TA-LEM-00020(5)`, se cumple $Nu>0$. Formemos por separación

$$
A:=\{m\in\mathbb N:Nu\leq\nu_F(m)\}.
$$

La condición que define a $A$ equivale a $u\leq\nu_F(m)h$. En efecto, una desigualdad se obtiene de la otra multiplicando por $h$ o por $N$. Ambos factores son positivos. Para la desigualdad débil basta observar que, si $a\leq b$ y $r\geq0$, entonces $0\leq(b-a)r=br-ar$ y por tanto $ar\leq br$.

Por arquimedianidad existe $m\in\mathbb N$ con $Nu<\nu_F(m)$. Este $m$ pertenece a $A$, de modo que podemos aplicar [Teorema 1.6.13](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-principio-buen-orden-naturales). Sea $k$ el mínimo de $A$.

El cero queda fuera de $A$ porque $\nu_F(0)=0_F<Nu$. Por [Teorema 1.2.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-predecesor-natural) existe $j\in\mathbb N$ tal que $k=S(j)$. Tenemos $j\in S(j)$ y, por tanto, $j<k$. La minimalidad de $k$ excluye que $j\in A$. Así,

$$
\neg\bigl(Nu\leq\nu_F(j)\bigr).
$$

De las dos desigualdades que ofrece la totalidad del orden solo queda $\nu_F(j)\leq Nu$. Como $\nu_F(k)=\nu_F(j)+1_F$ y $k\in A$, resulta

$$
Nu\leq\nu_F(k)\leq Nu+1_F.
$$

Multiplicando por $h$ obtenemos

$$
u\leq\nu_F(k)h\leq u+h.
$$

**Un paso más.** La primera desigualdad admite la igualdad. Avanzando un paso obtenemos

$$
\begin{aligned}
u&<\nu_F(k)h+h=\nu_F(S(k))h,\\
\nu_F(S(k))h&\leq u+h+h<u+\delta.
\end{aligned}
$$

Al restar $\nu_F(p)$ en los dos extremos y en el término intermedio, concluimos que

$$
x<q<y,\qquad
q:=\nu_F(S(k))h-\nu_F(p).
$$

Por [Corolario 4.1.10](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-numerales-subcuerpo-primo) los tres numerales $\nu_F(S(k))$, $N$ y $\nu_F(p)$ pertenecen a $P_F$. Como $P_F$ es un subcuerpo y $N\neq0_F$, contiene también $h=N^{-1}$. La clausura bajo el producto, el opuesto y la suma da $q\in P_F$. ∎

> **Nota fundacional.** El argumento recurre a la lógica clásica al aplicar el principio de buen orden a $A$. Conocemos un elemento de $A$, pero en un cuerpo ordenado abstracto no disponemos en general de un procedimiento para decidir, dado $m$, si $Nu\leq\nu_F(m)$. Por eso el argumento no da un algoritmo uniforme para localizar el primer índice. La unicidad del mínimo se sigue de la antisimetría. En ningún paso se utiliza el axioma de elección.

Otra forma de usar la malla consiste en buscar el primer punto que supere estrictamente el extremo izquierdo. Para $a<b$ en $F$, tomemos un punto $p\in P_F$ con $p<a$ y un paso $h=\nu_F(n)^{-1}$ con $n\neq0$ y $0<h<b-a$. Podemos tomar como $p$ el opuesto de un numeral mayor que $-a$. Por arquimedianidad, algún numeral supera $(a-p)h^{-1}$. Por buen orden existe entonces un primer índice $k$ tal que $x=p+\nu_F(k)h>a$. Como $p<a$, el índice tiene predecesor. El punto anterior satisface $x-h\leq a$, de donde $a<x\leq a+h<b$. La clausura de $P_F$ garantiza que todos los puntos de esta malla pertenecen al subcuerpo.

### Corolario 4.5.2 — Todo subcuerpo de un cuerpo arquimediano es denso {#ta-todo-subcuerpo-denso-arquimediano}

Sea $K$ un subcuerpo de un cuerpo ordenado arquimediano $F$. Para cualesquiera $x<y$ en $F$ existe $q\in K$ con

$$
x<q<y.
$$

**Demostración.**

Por [Proposición 4.1.9](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-minimalidad-subcuerpo-primo) se tiene $P_F\subseteq K$. Dados $x<y$, el elemento $q\in P_F$ que proporciona [Teorema 4.5.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-densidad-subcuerpo-primo-arquimediano) pertenece, pues, a $K$ y satisface $x<q<y$. ∎

Una vez que se haya construido una copia de $\mathbb Q$ como subcuerpo de un cuerpo ordenado arquimediano, su densidad será una consecuencia de este corolario.

[Demostraciones de §4.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-5)
