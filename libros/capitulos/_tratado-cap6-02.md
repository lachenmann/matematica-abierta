## 6.2. El cero de Dedekind {#sec-ta-6-2}

### Definición 6.2.1 — Cero de Dedekind {#ta-i-6-2-1}

Definimos

$$
\boxed{0_D:=\iota_D(0_{\mathbb Q})=\delta_{0_{\mathbb Q}}
=\{q\in\mathbb Q:q<0_{\mathbb Q}\}.}
$$

Por 5.2.2, $0_D$ es una cortadura y es distinta del racional $0_{\mathbb Q}$. Cada elemento de $0_D$ es estrictamente negativo. Si al sumar uno de estos elementos a un racional obtenemos siempre un racional menor, ¿cómo puede la suma de una cortadura con $0_D$ devolver la misma cortadura?

### Proposición 6.2.2 — El cero de Dedekind es neutro para la suma {#ta-i-6-2-2}

Para toda $\alpha\in\mathbb R_D$,

$$
\boxed{\alpha+_D0_D=\alpha=0_D+_D\alpha.}
$$

**Demostración.**

Dados $a\in\alpha$ y $b\in0_D$, tenemos $b<0$. Por las leyes de la suma racional,

$$
a+b=b+a<a.
$$

La clausura inferior de $\alpha$ da las dos inclusiones $\alpha+_D0_D\subseteq\alpha$ y $0_D+_D\alpha\subseteq\alpha$.

Para las inclusiones inversas fijemos $x\in\alpha$. Como $\alpha$ carece de máximo, hay un $a\in\alpha$ mayor que $x$. La diferencia $b=x-a$ es negativa y, por tanto, pertenece a $0_D$. Las dos representaciones

$$
x=a+b=b+a
$$

muestran que $x$ pertenece a ambas sumas. ∎

### Corolario 6.2.3 — Compatibilidad del cero con la copia racional {#ta-i-6-2-3}

Se tiene

$$
\boxed{\iota_D(0_{\mathbb Q})=0_D.}
$$

**Demostración.**

Por definición, ambos miembros son la sección inferior de $0_{\mathbb Q}$. ∎

[Demostraciones de §6.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-2)
