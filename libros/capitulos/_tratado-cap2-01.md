## 2.1. Diferencias formales {#sec-ta-2-1}

Llamaremos diferencia formal a cada elemento de $\mathbb N\times\mathbb N$. Escribiremos $(a,b)$ como abreviatura del par ordenado $\langle a,b\rangle$ del capítulo 0.

Veamos qué ocurre al sumar un mismo natural $t$ a las dos coordenadas. Para cualquier $x\in\mathbb N$,

$$
b+x=a
\quad\Longleftrightarrow\quad
(b+t)+x=a+t.
$$

En efecto, por asociatividad y conmutatividad, $(b+t)+x=(b+x)+t$. En un sentido basta sumar $t$ a ambos lados de la ecuación y en el otro se cancela $t$. Por ello queremos que $(a,b)$ y $(a+t,b+t)$ representen el mismo número.

Para comparar $(a,b)$ con $(c,d)$, sumemos $d$ a las dos coordenadas del primer par y $b$ a las del segundo. Resultan los pares

$$
(a+d,b+d)
\qquad\text{y}\qquad
(c+b,d+b).
$$

Las segundas coordenadas ya coinciden. Las primeras coinciden si y solo si $a+d=b+c$. Esta condición puede comprobarse aun cuando ninguna de las ecuaciones de partida tenga solución natural.

### Definición 2.1.1 — Relación de equivalencia entera {#ta-relacion-equivalencia-entera}

Definimos la relación de equivalencia entera $\sim_{\mathbb Z}$ sobre $\mathbb N\times\mathbb N$ por la condición

$$
\boxed{
(a,b)\sim_{\mathbb Z}(c,d)
\iff
a+d=b+c.
}
$$

Si $P=\mathbb N\times\mathbb N$, esta condición separa en $P\times P$ los pares ordenados de diferencias formales que constituyen la relación.

En particular, $(a,b)\sim_{\mathbb Z}(a+t,b+t)$, pues $a+(b+t)=b+(a+t)$. La igualdad de las sumas cruzadas permite también distinguir diferencias formales cuyas ecuaciones carecen ambas de solución en $\mathbb N$. Por ejemplo, ni $1+x=0$ ni $S(1)+x=0$ tienen solución natural, pues una suma de naturales solo es cero cuando los dos sumandos son cero. Sin embargo, $(0,1)$ y $(0,S(1))$ no son equivalentes. La igualdad de las sumas cruzadas exigiría $S(1)=1$, lo cual es imposible porque $1\in S(1)$ y $1\notin 1$.

### Proposición 2.1.2 — $\sim_{\mathbb Z}$ es una relación de equivalencia {#ta-equivalencia-entera}

La relación $\sim_{\mathbb Z}$ es reflexiva, simétrica y transitiva sobre $\mathbb N\times\mathbb N$.

**Demostración.**

**Reflexividad.** Para todo $(a,b)\in\mathbb N\times\mathbb N$, la conmutatividad de la suma da $a+b=b+a$. Luego $(a,b)\sim_{\mathbb Z}(a,b)$.

**Simetría.** Si $(a,b)\sim_{\mathbb Z}(c,d)$, entonces $a+d=b+c$. Por tanto,

$$
c+b=b+c=a+d=d+a,
$$

lo que significa que $(c,d)\sim_{\mathbb Z}(a,b)$.

**Transitividad.** Supongamos que

$$
(a,b)\sim_{\mathbb Z}(c,d)
\qquad\text{y}\qquad
(c,d)\sim_{\mathbb Z}(e,f).
$$

Las dos hipótesis dan $a+d=b+c$ y $c+f=d+e$. Queremos obtener $a+f=b+e$. Al sumar las dos igualdades aparecen en ambos miembros las dos coordenadas del par intermedio. La asociatividad y la conmutatividad permiten agruparlas del modo siguiente.

$$
\begin{aligned}
(a+f)+(c+d)
  &=(a+d)+(c+f)\\
  &=(b+c)+(d+e)\\
  &=(b+e)+(c+d).
\end{aligned}
$$

Cancelando $c+d$ por la proposición 1.4.6, obtenemos $a+f=b+e$. Por tanto, $(a,b)\sim_{\mathbb Z}(e,f)$. ∎

La cancelación permite eliminar el término común sin efectuar ninguna resta.

*Consulta* · [diferencia formal](../otros/tratado-de-analisis-glosario.md#gl-diferencia-formal) · [relación de equivalencia entera](../otros/tratado-de-analisis-glosario.md#gl-relacion-equivalencia-entera)

[Demostraciones de §2.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-1)
