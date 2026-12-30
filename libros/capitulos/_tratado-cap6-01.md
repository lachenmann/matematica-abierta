## 6.1. Suma de cortaduras {#sec-ta-6-1}

### Lema 6.1.1 — Todo punto exterior domina una cortadura {#ta-i-6-1-1}

Sean $\alpha\in\mathbb R_D$ y $u\in\mathbb Q$ tales que $u\notin\alpha$. Entonces, para todo $a\in\alpha$,

$$
\boxed{a<u.}
$$

**Demostración.**

Sea $a\in\alpha$. Por la tricotomía decidible de los racionales ([Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales)) se da exactamente uno de los casos $a<u$, $a=u$ o $u<a$. Si $a=u$, tendríamos $u\in\alpha$. Si $u<a$, la clausura inferior de $\alpha$ también daría $u\in\alpha$. Queda, pues, $a<u$. ∎

Aquí se nos da un racional exterior. Cuando partamos solo de $\alpha\ne\mathbb Q$, tendremos que justificar la existencia de uno. La diferencia entre ambos puntos de partida será importante en la prueba de la clausura de la suma.

### Definición 6.1.2 — Conjunto suma de dos cortaduras {#ta-i-6-1-2}

Para $\alpha,\beta\in\mathbb R_D$ definimos

$$
\boxed{\Sigma_D(\alpha,\beta):=
\{q\in\mathbb Q:\exists a\in\alpha\;\exists b\in\beta\;(q=a+b)\}.}
$$

Este conjunto existe por separación en $\mathbb Q$. Abreviaremos la fórmula anterior escribiendo $\Sigma_D(\alpha,\beta)=\{a+b:a\in\alpha,\ b\in\beta\}$. El signo $+$ entre $a$ y $b$ denota la suma racional.

### Proposición 6.1.3 — La suma de dos cortaduras es una cortadura {#ta-i-6-1-3}

Para cualesquiera $\alpha,\beta\in\mathbb R_D$,

$$
\boxed{\Sigma_D(\alpha,\beta)\in\mathbb R_D.}
$$

**Demostración.**

Como vimos en 5.1.1, de $\alpha\ne\varnothing$ y $\alpha\ne\mathbb Q$ obtenemos por lógica clásica un racional que pertenece a $\alpha$ y otro que queda fuera. Aplicamos el mismo razonamiento a $\beta$.

**No vaciedad.** Tomemos $a_0\in\alpha$ y $b_0\in\beta$. La suma $a_0+b_0$ pertenece a $\Sigma_D(\alpha,\beta)$.

**Existencia de un racional exterior.** Sean $u,v\in\mathbb Q$ con $u\notin\alpha$ y $v\notin\beta$. Para cualesquiera $a\in\alpha$ y $b\in\beta$, por [Lema 6.1.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-1) tenemos $a<u$ y $b<v$. Las traslaciones en $\mathbb Q$ conservan las desigualdades estrictas ([4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado) y [4.1.4](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-q-cuerpo-ordenado)). Por tanto,

$$
a+b<u+b<u+v.
$$

Así, $u+v$ queda fuera de $\Sigma_D(\alpha,\beta)$.

**Clausura inferior.** Sea $x=a+b$ con $a\in\alpha$ y $b\in\beta$. Si $r\in\mathbb Q$ y $r<x$, al restar $b$ obtenemos $r-b<a$. Por clausura inferior, $r-b\in\alpha$. Como $r=(r-b)+b$, se cumple $r\in\Sigma_D(\alpha,\beta)$.

**Ausencia de máximo.** Dada la misma representación $x=a+b$, tomemos $a'\in\alpha$ con $a<a'$. Entonces $a'+b$ pertenece a $\Sigma_D(\alpha,\beta)$ y supera a $x$.

Por [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1) y [Definición 5.1.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-3), concluimos que $\Sigma_D(\alpha,\beta)\in\mathbb R_D$. ∎

Bastó obtener los testigos para las dos cortaduras dadas. En ningún paso necesitamos una función que asigne un racional exterior a cada cortadura.

### Definición 6.1.4 — Adición de Dedekind {#ta-i-6-1-4}

Por separación en $(\mathbb R_D\times\mathbb R_D)\times\mathbb R_D$ formamos el grafo

$$
\begin{aligned}
G_{+_D}:=\{&\langle\langle\alpha,\beta\rangle,\gamma\rangle
\in(\mathbb R_D\times\mathbb R_D)\times\mathbb R_D:\\
&\gamma=\Sigma_D(\alpha,\beta)\}.
\end{aligned}
$$

Para cada par $\langle\alpha,\beta\rangle$ del dominio, [Proposición 6.1.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-3) asegura que $\Sigma_D(\alpha,\beta)$ pertenece al codominio. La igualdad que define el grafo determina este valor de manera única. De acuerdo con [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), la **adición de Dedekind** es el triple

$$
+_D:=\langle\mathbb R_D\times\mathbb R_D,\langle\mathbb R_D,G_{+_D}\rangle\rangle.
$$

Escribimos su valor en el par $\langle\alpha,\beta\rangle$ en la forma habitual

$$
\boxed{\begin{aligned}
+_D&:\mathbb R_D\times\mathbb R_D\longrightarrow\mathbb R_D,\\
\alpha+_D\beta&=\Sigma_D(\alpha,\beta).
\end{aligned}}
$$

### Proposición 6.1.5 — La adición de Dedekind prolonga la suma racional {#ta-i-6-1-5}

Para $p,q\in\mathbb Q$,

$$
\boxed{\iota_D(p+q)=\iota_D(p)+_D\iota_D(q).}
$$

Equivalentemente, $\delta_{p+q}=\delta_p+_D\delta_q$.

**Demostración.**

Si $x\in\delta_p+_D\delta_q$, hay racionales $a<p$ y $b<q$ tales que $x=a+b$. Entonces

$$
x=a+b<p+b<p+q,
$$

de modo que $x\in\delta_{p+q}$.

Recíprocamente, sea $x\in\delta_{p+q}$. Buscamos un racional $a<p$ para el cual $x-a<q$. Esta segunda desigualdad equivale a $x-q<a$. Como $x<p+q$, tenemos $x-q<p$ y la densidad de $\mathbb Q$ proporciona un racional $a$ con

$$
x-q<a<p.
$$

Para $b=x-a$ se cumple $b<q$. Hemos escrito $x=a+b$ con $a\in\delta_p$ y $b\in\delta_q$, por lo que $x\in\delta_p+_D\delta_q$. Las dos inclusiones dan la igualdad. ∎

*Consulta* · [cortadura de Dedekind](../otros/tratado-de-analisis-glosario.md#gl-cortadura-dedekind)

[Demostraciones de §6.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-1)
