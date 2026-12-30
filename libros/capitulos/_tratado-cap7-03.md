## 7.3. Verificación de que la unión es una cortadura {#sec-ta-7-3}

### Proposición 7.3.1 — Unión de una familia no vacía y acotada {#ta-i-7-3-1}

Sea $\mathcal A\subseteq\mathbb R_D$ una familia no vacía y acotada superiormente. Entonces

$$
\boxed{U_D(\mathcal A)=\bigcup\mathcal A\in\mathbb R_D.}
$$

**Demostración.**

Escribamos $U=U_D(\mathcal A)$. Ya sabemos que $U\subseteq\mathbb Q$ y que cada $\alpha\in\mathcal A$ satisface $\alpha\subseteq U$.

**No vaciedad.** Supongamos que $U=\varnothing$. Para cada $\alpha\in\mathcal A$ tendríamos $\alpha\subseteq\varnothing$ y, como $\varnothing\subseteq\alpha$, resultaría $\alpha=\varnothing$. Esto es imposible para una cortadura. En consecuencia, $\mathcal A$ no tendría elementos y por extensionalidad sería igual a $\varnothing$, en contradicción con la hipótesis. Hemos probado que $U\neq\varnothing$.

**Subconjunto propio.** Por la hipótesis de acotación existe una cota superior $\beta\in\mathbb R_D$ de $\mathcal A$. Por [Proposición 7.1.1](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-1-1), cada $\alpha\in\mathcal A$ está contenida en $\beta$. Si $q\in U$, entonces $q\in\alpha$ para alguna de esas cortaduras, de modo que $q\in\beta$. Así,

$$
U\subseteq\beta\subseteq\mathbb Q.
$$

Si $U=\mathbb Q$, la doble inclusión daría $\beta=\mathbb Q$, lo cual contradice que $\beta$ sea una cortadura. Luego $U\neq\mathbb Q$.

**Clausura inferior.** Sean $q\in U$ y $r\in\mathbb Q$ con $r<q$. Existe $\alpha\in\mathcal A$ tal que $q\in\alpha$. Por clausura inferior, $r\in\alpha$, luego $r\in U$.

**Ausencia de máximo.** Dado $q\in U$, tomemos $\alpha\in\mathcal A$ tal que $q\in\alpha$. La cuarta condición de cortadura proporciona un $r\in\alpha$ con $q<r$. Como $\alpha\subseteq U$, este mismo $r$ pertenece a $U$.

Se cumplen las cuatro condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1). Por tanto,

$$
\boxed{\bigcup\mathcal A\in\mathbb R_D.}
$$

∎

Usamos la no vaciedad de la familia para descartar la unión vacía y la cota superior para descartar que la unión sea todo $\mathbb Q$. Para las otras dos condiciones basta trabajar en una cortadura que contenga al racional dado.

> **Nota fundacional.** Para demostrar $U\neq\varnothing$ hemos deducido de $U=\varnothing$ que $\mathcal A=\varnothing$. Este argumento conserva la forma negativa de la hipótesis. Otra prueba, clásica, obtiene de $\mathcal A\neq\varnothing$ un miembro $\alpha_0\in\mathcal A$ y de $\alpha_0\neq\varnothing$ un racional $q\in\alpha_0$. De este modo se prueba que $U$ está habitado, pues $q\in U$. Si se dan desde el principio ambos testigos, basta aplicar la definición de unión.
>
> La acotación superior ya afirma la existencia de una cota. Una vez probada la inclusión $U\subseteq\beta$, basta saber que $\beta$ es un subconjunto propio de $\mathbb Q$. No necesitamos exhibir un racional exterior a $\beta$. La demostración directa prescinde del tercero excluido. Ninguna de las dos pruebas requiere el axioma de elección.

**Una condición adicional.** Se dice que una cortadura $\alpha$ está *localizada* si para cualesquiera racionales $p<q$ se cumple

$$
p\in\alpha\quad\text{o bien}\quad q\notin\alpha.
$$

En lógica clásica basta distinguir si $q\in\alpha$ y aplicar la clausura inferior en el caso afirmativo. ¿Qué ocurre si prescindimos del tercero excluido y suponemos que cada miembro de la familia está localizado?

Fijemos tres racionales $a<b<c$ y una proposición $P$. Formemos por separación la familia

$$
\mathcal A_P=\{\alpha\in\{\delta_a,\delta_c\}:
\alpha=\delta_a\ \lor\ (P\land\alpha=\delta_c)\}.
$$

La familia contiene a $\delta_a$ y, como $\delta_a\subseteq\delta_c$, tiene a $\delta_c$ como cota superior. Cada sección racional $\delta_t$ está localizada. Dados $p<q$, la tricotomía racional permite distinguir dos casos. Si $p<t$, tenemos $p\in\delta_t$. Si $t\leq p$, tenemos $t<q$ y, por tanto, $q\notin\delta_t$.

Si la unión $U_P=\bigcup\mathcal A_P$ estuviera localizada, para $a<b$ obtendríamos

$$
a\in U_P\quad\text{o bien}\quad b\notin U_P.
$$

En el primer caso, el miembro de la familia que contiene a $a$ no puede ser $\delta_a$, de modo que se cumple $P$. En el segundo caso se cumple $\neg P$, pues de $P$ se seguiría $\delta_c\in\mathcal A_P$ y, por tanto, $b\in U_P$. Así, la localización de todas estas uniones implicaría $P\lor\neg P$ para toda proposición $P$. La definición 5.1.1 no exige esta condición adicional.

[Demostraciones de §7.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C07.md#s7-3)
