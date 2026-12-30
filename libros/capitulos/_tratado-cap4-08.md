## 4.8. Programa de completación de $\mathbb Q$ {#sec-ta-4-8}

En el capítulo anterior asignamos a cada entero $a$ la fracción $a/1$. Al ampliar ahora el sistema, habrá que precisar, para cada racional, qué elemento del nuevo cuerpo ocupa su lugar. La función que establece esta correspondencia forma parte de los datos de una completación.

### Definición 4.8.1 — Incrustación de cuerpos ordenados {#ta-incrustacion-cuerpos-ordenados}

Sean $F$ y $E$ cuerpos ordenados. Una **incrustación de cuerpos ordenados** de $F$ en $E$ es una función inyectiva $\iota:F\to E$ que satisface las identidades

$$
\iota(0_F)=0_E,\qquad
\iota(1_F)=1_E
$$

y, para cualesquiera $x,y\in F$,

$$
\begin{aligned}
\iota(x+y)&=\iota(x)+\iota(y),\\
\iota(xy)&=\iota(x)\iota(y).
\end{aligned}
$$

Exigimos además que preserve y refleje el orden. Para esos mismos $x,y$ ha de cumplirse

$$
x\leq_F y
\iff
\iota(x)\leq_E\iota(y).
$$

La equivalencia permite leer una comparación en cualquiera de los dos cuerpos. Por la inyectividad, también se conserva en ambos sentidos la desigualdad estricta.

### Definición 4.8.2 — Completación ordenada de $\mathbb Q$ {#ta-completacion-ordenada-q}

Una **completación ordenada de $\mathbb Q$** es un par $(E,\iota)$ en el que $E$ es un cuerpo ordenado completo e $\iota:\mathbb Q\to E$ es una incrustación de cuerpos ordenados.

Al fijar esta definición queda abierta una pregunta. Dados dos elementos distintos de $E$, ¿habrá siempre entre ellos una imagen de un racional? La respuesta se deduce de las dos condiciones que acabamos de imponer.

### Proposición 4.8.3 — La imagen racional de una completación es densa {#ta-imagen-racional-densa-completacion}

Sea $(E,\iota)$ una completación ordenada de $\mathbb Q$. Entonces, para cualesquiera $x<y$ en $E$, existe $q\in\mathbb Q$ tal que

$$
\boxed{
x<\iota(q)<y.}
$$

**Demostración.**

Como $E$ es completo, por [Teorema 4.6.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-completo-implica-arquimediano) es arquimediano. Para aplicar el resultado de densidad de §4.5, probaremos que la imagen

$$
K:=\iota[\mathbb Q]
$$

es un subcuerpo de $E$ en el sentido de 4.1.7.

Por la definición 4.8.1, $K$ contiene a $0_E$ y a $1_E$. Dados dos de sus elementos, escribámoslos como $\iota(p)$ e $\iota(q)$, con $p,q\in\mathbb Q$. Su suma es $\iota(p+q)$ y su producto es $\iota(pq)$. Ambos pertenecen a $K$.

Para el opuesto basta observar que

$$
\iota(q)+\iota(-q)
=\iota(q+(-q))
=\iota(0_{\mathbb Q})=0_E.
$$

Por unicidad del opuesto, $-\iota(q)=\iota(-q)\in K$.

Supongamos ahora que $\iota(q)\neq0_E$. Entonces $q\neq0_{\mathbb Q}$, pues $\iota(0_{\mathbb Q})=0_E$. Podemos formar $q^{-1}$ y obtenemos

$$
\iota(q)\iota(q^{-1})
=\iota(qq^{-1})
=\iota(1_{\mathbb Q})=1_E.
$$

La unicidad del inverso da $\iota(q)^{-1}=\iota(q^{-1})\in K$. Con esto se cumplen todas las condiciones de subcuerpo.

Por [Corolario 4.5.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-todo-subcuerpo-denso-arquimediano), que se deduce de [Teorema 4.5.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-densidad-subcuerpo-primo-arquimediano), todo subcuerpo de un cuerpo ordenado arquimediano es denso en él. Si $x<y$ en $E$, existe, pues, un $z\in K$ con $x<z<y$. Por la definición de imagen existe $q\in\mathbb Q$ tal que $z=\iota(q)$, como queríamos demostrar. ∎

> **Nota fundacional.** En esta demostración el tercero excluido interviene al pasar de la completitud a la propiedad arquimediana y, en la prueba de densidad de §4.5, al buscar el menor natural que satisface cierta desigualdad. La demostración establece la existencia del racional intermedio. Queda fuera de su alcance un procedimiento uniforme para calcularlo a partir de presentaciones arbitrarias de $x$ e $y$.

Construiremos dos completaciones. En la primera, $(\mathbb R_D,\iota_D)$, representaremos cada número por un conjunto de racionales situado por debajo de él. En la segunda, $(\mathbb R_C,\iota_C)$, lo representaremos por una clase de sucesiones racionales de Cauchy.

Cada construcción partirá de los racionales y se desarrollará independientemente de la otra. En cada caso habrá que formar el conjunto de los nuevos números, definir sus operaciones y su orden, verificar las leyes de cuerpo ordenado, demostrar la propiedad del supremo y construir la incrustación de $\mathbb Q$.

Una vez cumplidas esas tareas, compararemos los dos cuerpos. Buscaremos un isomorfismo de cuerpos ordenados $\Phi:\mathbb R_C\to\mathbb R_D$ que haga corresponder las dos copias de cada racional, es decir, que satisfaga

$$
\Phi(\iota_C(q))=\iota_D(q)
\qquad(q\in\mathbb Q).
$$

*Consulta* · [cuerpo ordenado completo](../otros/tratado-de-analisis-glosario.md#gl-cuerpo-ordenado-completo)

[Demostraciones de §4.8 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-8)
