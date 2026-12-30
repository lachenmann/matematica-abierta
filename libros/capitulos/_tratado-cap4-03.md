## 4.3. Intervalos {#sec-ta-4-3}

Una doble desigualdad delimita un conjunto de puntos de $F$. La notación de intervalos indica en cada extremo si se admite la igualdad.

### Definición 4.3.1 — Intervalos acotados {#ta-intervalos-acotados}

Sean $a,b\in F$. Por separación en $F$ definimos

$$
\begin{aligned}
[a,b]&:=\{x\in F:a\leq x\leq b\},\\
(a,b)&:=\{x\in F:a<x<b\},\\
{}[a,b)&:=\{x\in F:a\leq x<b\},\\
(a,b]&:=\{x\in F:a<x\leq b\}.
\end{aligned}
$$

Un corchete indica que la desigualdad correspondiente es débil y un paréntesis que es estricta. Llamamos **cerrado** al primer intervalo, **abierto** al segundo y **semiabiertos** a los dos últimos.

Las cuatro definiciones tienen sentido para cualesquiera extremos. Si $b<a$, los cuatro intervalos son vacíos, pues la existencia de un punto en cualquiera de ellos implicaría $a\leq b$ por transitividad. Si $a=b$, la antisimetría da $[a,a]=\{a\}$ y una desigualdad estricta en cualquiera de los extremos excluye ese único punto.

Si $a=b$, los intervalos $[a,b)$ y $(a,b]$ son vacíos. En el primero haría falta $a\le x<a$ y en el segundo $a<x\le a$. Permitir la igualdad en un solo extremo no basta para que sobreviva un punto.

### Proposición 4.3.2 — Habitabilidad y no vaciedad de intervalos {#ta-habitabilidad-intervalos}

Decimos que un intervalo está **habitado** si existe un punto que le pertenece. Para $a,b\in F$ se cumplen las equivalencias

$$
\boxed{
a\leq b
\iff
\exists x\in F\;(x\in[a,b])
}
$$

y

$$
\boxed{
a<b
\iff
\exists x\in F\;(x\in(a,b)).
}
$$

En la lógica clásica del tratado podemos expresarlas también en términos de no vaciedad,

$$
[a,b]\neq\varnothing\iff a\leq b,
$$

$$
(a,b)\neq\varnothing\iff a<b.
$$

**Demostración.**

Si $a\leq b$, el propio extremo $a$ satisface $a\leq a\leq b$, luego $a\in[a,b]$. Recíprocamente, todo $x\in[a,b]$ satisface $a\leq x\leq b$, de donde $a\leq b$.

En el intervalo abierto ninguno de los dos extremos sirve como testigo. Si $a<b$, por [Teorema 4.1.11](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado-denso) el punto medio

$$
m=(a+b)(1_F+1_F)^{-1}
$$

satisface $a<m<b$. Así, $m\in(a,b)$. Recíprocamente, dado $x\in(a,b)$, de $a<x<b$ se sigue $a<b$ por transitividad del orden estricto. ∎

> **Nota fundacional.** Si $S$ es un conjunto, un punto de $S$ basta para concluir que $S\neq\varnothing$. En sentido inverso, si no existiera ningún punto de $S$, la extensionalidad daría $S=\varnothing$. De $S\neq\varnothing$ obtenemos así la doble negación de la existencia de un punto. El paso de esa doble negación a la existencia usa la lógica clásica. Las dos pruebas de habitabilidad anteriores exhiben directamente los puntos a partir de las desigualdades entre los extremos.

### Proposición 4.3.3 — Intervalos centrados y valor absoluto {#ta-intervalos-centrados-valor-absoluto}

Para $a,x,r\in F$ con $r\geq0$ se cumple

$$
\boxed{
x\in[a-r,a+r]
\iff
|x-a|\leq r.
}
$$

**Demostración.**

Por definición, $x\in[a-r,a+r]$ equivale a

$$
a-r\leq x\leq a+r.
$$

Al sumar $-a$ en los tres miembros resulta

$$
-r\leq x-a\leq r.
$$

La traslación se deshace sumando $a$, de modo que ambas condiciones son equivalentes. Como $r\geq0$, por `TA-PRO-00071(6)` la última equivale a $|x-a|\leq r$. ∎

Si $r=0$, el intervalo se reduce a $\{a\}$. En efecto, la condición $|x-a|\leq0$ exige $|x-a|=0$, es decir, $x=a$.

*Consulta* · [intervalos acotados](../otros/tratado-de-analisis-glosario.md#gl-intervalos-acotados) · [intervalos centrados](../otros/tratado-de-analisis-glosario.md#gl-intervalos-centrados)

[Demostraciones de §4.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-3)
