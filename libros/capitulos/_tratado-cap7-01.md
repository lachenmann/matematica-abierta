## 7.1. Cotas en $\mathbb R_D$ {#sec-ta-7-1}

### Proposición 7.1.1 — Caracterización conjuntista de las cotas superiores {#ta-i-7-1-1}

Sean $\mathcal A\subseteq\mathbb R_D$ y $\beta\in\mathbb R_D$. Entonces $\beta$ es una cota superior de $\mathcal A$ si y solo si

$$
\boxed{\forall\alpha\in\mathcal A,\quad \alpha\subseteq\beta.}
$$

**Demostración.**

Por las definiciones de cota superior ([0.7.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-cotas)) y del orden de Dedekind (5.4.1),

$$
\begin{aligned}
\beta\text{ es cota superior de }\mathcal A
&\iff \forall\alpha\in\mathcal A,\quad \alpha\leq_D\beta\\
&\iff \forall\alpha\in\mathcal A,\quad \alpha\subseteq\beta.
\end{aligned}
$$

∎

La equivalencia vale incluso para la familia vacía. En ese caso toda cortadura es cota superior, pues no hay ningún miembro de la familia que deba estar contenido en ella.

*Consulta* · [cota superior](../otros/tratado-de-analisis-glosario.md#gl-cota-superior)

[Demostraciones de §7.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C07.md#s7-1)
