## 4.6. Propiedad del supremo {#sec-ta-4-6}

El capítulo anterior dejó dos hechos acerca de $\mathbb Q$. Entre dos racionales distintos siempre hay otro racional. Sin embargo, entre las cotas superiores racionales de $S_2$ ninguna es la menor. La pregunta por la existencia de esa cota puede formularse en cualquier cuerpo ordenado.

### Definición 4.6.1 — Propiedad del supremo y cuerpo ordenado completo {#ta-propiedad-supremo-cuerpo-completo}

Un cuerpo ordenado $F$ tiene la **propiedad del supremo** si todo subconjunto no vacío de $F$ acotado superiormente posee un supremo en $F$. Llamaremos **cuerpo ordenado completo** a todo cuerpo ordenado que tenga esta propiedad.

En esta parte del tratado, la palabra «completo» se refiere al orden. La definición se aplica a todo elemento de $\mathcal P(F)$ que satisfaga las dos hipótesis.

Para un conjunto $A$ en esas condiciones, la propiedad exige que exista $s\in F$ tal que

$$
\begin{aligned}
a&\leq s &&\text{para todo }a\in A,\\
s&\leq v &&\text{para toda cota superior }v\in F\text{ de }A.
\end{aligned}
$$

Si $s$ y $t$ satisfacen ambas condiciones, la segunda da $s\leq t$ y $t\leq s$. Por antisimetría, $s=t$. Queda así justificada la escritura $s=\sup A$.

> **Nota fundacional.** La existencia y la unicidad del supremo no suministran por sí solas un algoritmo que lo calcule. También conviene distinguir dos formas de dar la primera hipótesis. La no vaciedad se expresa por $A\ne\varnothing$. En la versión positiva se pide que $A$ esté habitado, es decir, que se disponga de un elemento $a_0\in A$.

### Proposición 4.6.2 — La propiedad del supremo implica la propiedad del ínfimo {#ta-supremo-implica-infimo}

Sea $F$ un cuerpo ordenado completo. Todo subconjunto no vacío $A\subseteq F$ acotado inferiormente posee ínfimo.

**Demostración.**

Al tomar opuestos se invierte el orden. Para convertir el problema del ínfimo en uno de supremo, formemos por separación en $F$ el conjunto

$$
-A:=\{y\in F:\exists a\in A\;(y=-a)\}.
$$

Puesto que $A\ne\varnothing$, la lógica clásica nos permite tomar un elemento $a_0\in A$. En efecto, si no existiera ninguno, la extensionalidad daría $A=\varnothing$. Con el testigo $a_0$ obtenemos $-a_0\in -A$, de modo que $-A$ está habitado.

Si $\ell$ es una cota inferior de $A$, para todo $a\in A$ tenemos $\ell\leq a$ y, por tanto, $-a\leq-\ell$. Así, $-\ell$ es una cota superior de $-A$. Por completitud existe $s=\sup(-A)$.

Las dos condiciones que caracterizan a $s$ se traducen ahora en las del ínfimo.

1. Para cada $a\in A$ se tiene $-a\leq s$, de donde $-s\leq a$. Luego $-s$ es cota inferior de $A$.
2. Si $c$ es cualquier cota inferior de $A$, entonces $-c$ es cota superior de $-A$. Por tanto, $s\leq-c$, y al invertir los signos obtenemos $c\leq-s$.

Hemos demostrado la identidad

$$
\inf A=-\sup(-A).
$$

∎

> **Versión positiva.** Si disponemos desde el comienzo de un testigo $a_0\in A$, el elemento $-a_0$ permite aplicar directamente la propiedad del supremo para conjuntos habitados. En esta versión de la prueba no se necesita el tercero excluido. También se puede conservar la formulación con no vaciedad sin extraer un testigo. Si $-A$ fuese vacío, cualquier $a\in A$ daría la contradicción $-a\in -A$. Se seguiría que $A=\varnothing$.

### Teorema 4.6.3 — Todo cuerpo ordenado completo es arquimediano {#ta-completo-implica-arquimediano}

Todo cuerpo ordenado completo $F$ es arquimediano.

**Demostración.**

El rasgo decisivo del conjunto de los numerales es que al sumar la unidad a cualquiera de sus elementos volvemos a obtener un numeral. Veremos que un conjunto con esta propiedad, si está habitado, no puede tener supremo.

Supongamos por contradicción que $F$ no es arquimediano. Al negar clásicamente la condición de [Definición 4.4.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado-arquimediano) obtenemos un $u\in F$ tal que

$$
\forall n\in\mathbb N,\qquad
\neg\bigl(u<\nu_F(n)\bigr).
$$

Para cada $n$ se sigue que $\nu_F(n)\leq u$. En efecto, si se negara esta desigualdad, por totalidad tendríamos $u\leq\nu_F(n)$ y la igualdad sería imposible. Resultaría $u<\nu_F(n)$, en contradicción con lo anterior. La eliminación clásica de la doble negación da la desigualdad buscada.

Formemos la imagen de los naturales por separación en $F$,

$$
N_F:=\nu_F[\mathbb N]
=\{z\in F:\exists n\in\mathbb N\;(z=\nu_F(n))\}.
$$

Esta imagen contiene a $\nu_F(0)=0_F$ y tiene a $u$ como cota superior. Por completitud existe $s=\sup N_F$.

Por [Lema 4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado) tenemos $0_F<1_F$. Sumando $s-1_F$ obtenemos $s-1_F<s$. Si $s-1_F$ fuera cota superior de $N_F$, la minimalidad de $s$ daría $s\leq s-1_F$. Por consiguiente, es falso que todos los numerales sean menores o iguales que $s-1_F$.

Por negación clásica del cuantificador universal existe $n\in\mathbb N$ tal que

$$
\neg\bigl(\nu_F(n)\leq s-1_F\bigr).
$$

La totalidad del orden da $s-1_F\leq\nu_F(n)$ y la negación anterior excluye la igualdad. Sumemos $1_F$ a la desigualdad estricta resultante. La regla de recursión de los numerales da

$$
s<\nu_F(n)+1_F=\nu_F(S(n)).
$$

Así hemos encontrado un elemento de $N_F$ mayor que su cota superior $s$. La contradicción prueba, por reducción clásica al absurdo, que $F$ es arquimediano. ∎

> **Nota fundacional.** En esta demostración se usa la lógica clásica al deducir una cota de la negación de la arquimedianidad, al obtener un numeral que supera $s-1_F$ y al concluir la afirmación positiva. El uso intermedio puede evitarse. En efecto, para cada $n$ se tiene $\nu_F(n)+1_F=\nu_F(S(n))\leq s$. Restando $1_F$ resulta $\nu_F(n)\leq s-1_F$ para todo $n$, contra la minimalidad de $s$. Esta segunda vía descarta directamente la existencia de una cota superior de los numerales en un cuerpo completo. El paso a la formulación positiva de la arquimedianidad sigue requiriendo aquí un argumento clásico. Ninguna de las dos vías requiere el axioma de elección.

### Corolario 4.6.4 — El subcuerpo primo es denso en todo cuerpo ordenado completo {#ta-subcuerpo-primo-denso-completo}

Si $F$ es un cuerpo ordenado completo y $x<y$, existe $q\in P_F$ tal que

$$
x<q<y.
$$

**Demostración.**

Por [Teorema 4.6.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-completo-implica-arquimediano), $F$ es arquimediano. Podemos aplicar [Teorema 4.5.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-densidad-subcuerpo-primo-arquimediano) a $x$ e $y$ y obtenemos el elemento buscado. ∎

### Proposición 4.6.5 — $\mathbb Q$ no es un cuerpo ordenado completo {#ta-q-no-completo}

El cuerpo ordenado $\mathbb Q$ no tiene la propiedad del supremo.

**Demostración.**

Volvamos al conjunto del capítulo anterior. Según [Proposición 3.9.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-s2-no-vacio-acotado), el conjunto

$$
S_2=\{q\in\mathbb Q:0\leq q,\ q^2<2\}
$$

contiene a $1$ y admite a $2$ como cota superior. Sin embargo, [Teorema 3.9.9](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-s2-sin-supremo-racional) demuestra que $S_2$ carece de supremo en $\mathbb Q$. Este conjunto satisface ambas hipótesis de [Definición 4.6.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-propiedad-supremo-cuerpo-completo) y contradice su conclusión. ∎

La proposición 4.4.3 y el contraejemplo anterior muestran que la recíproca del teorema 4.6.3 es falsa. El cuerpo ordenado $\mathbb Q$ es arquimediano y carece de la propiedad del supremo.

*Consulta* · [propiedad del supremo](../otros/tratado-de-analisis-glosario.md#gl-propiedad-supremo) · [cuerpo ordenado completo](../otros/tratado-de-analisis-glosario.md#gl-cuerpo-ordenado-completo) · [ínfimo](../otros/tratado-de-analisis-glosario.md#gl-infimo)

[Demostraciones de §4.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-6)
