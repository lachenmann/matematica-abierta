## 11.5. Preservación del orden {#sec-ta-11-5}

Para comparar los órdenes basta volver a la traza racional. Si $x<_Cy$, todo racional cuya imagen queda por debajo de $x$ queda también por debajo de $y$. La densidad proporciona, además, un racional cuya imagen está estrictamente entre ambos. Ese racional pertenece a $\Phi(y)$ y queda fuera de $\Phi(x)$.

Para el recíproco usaremos la totalidad del orden. Si $y\le_C x$, la misma descripción de la traza da $\Phi(y)\subseteq\Phi(x)$, lo que excluye la inclusión propia en sentido inverso.

### Proposición 11.5.1 — Preservación y reflexión del orden estricto {#ta-i-11-5-1}

Para cualesquiera $x,y\in\mathbb R_C$,

$$
\boxed{
x<_Cy
\iff
\Phi(x)<_D\Phi(y).
}
$$

Equivalentemente, puesto que el orden estricto de Dedekind es inclusión propia,

$$
\boxed{
x<_Cy
\iff
\Phi(x)\subsetneq\Phi(y).
}
$$

**Demostración.**

Supongamos primero

$$
x<_Cy.
$$

Demostraremos que

$$
\Phi(x)\subsetneq\Phi(y).
$$

Sea $q\in\Phi(x)$. Por [Lema 11.4.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-1),

$$
\iota_C(q)<_Cx.
$$

La transitividad del orden estricto, junto con $x<_Cy$, da

$$
\iota_C(q)<_Cy.
$$

Aplicando de nuevo [Lema 11.4.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-1), obtenemos

$$
q\in\Phi(y).
$$

Por tanto,

$$
\Phi(x)\subseteq\Phi(y).
$$

Falta probar que la inclusión es propia. Como $x<_Cy$ y la copia racional es densa en $\mathbb R_C$ por [Corolario 10.6.2](tratado-de-analisis-capitulo-10-completitud-del-cuerpo-de-cauchy.md#ta-i-10-6-2), existe $r\in\mathbb Q$ tal que

$$
x<_C\iota_C(r)<_Cy.
$$

La segunda desigualdad y [Lema 11.4.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-1) implican

$$
r\in\Phi(y).
$$

En cambio,

$$
r\notin\Phi(x).
$$

En efecto, si $r\in\Phi(x)$, el mismo lema daría

$$
\iota_C(r)<_Cx,
$$

contradiciendo $x<_C\iota_C(r)$ por asimetría del orden estricto. Luego

$$
\Phi(x)\subsetneq\Phi(y),
$$

y [Corolario 5.4.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-3) proporciona

$$
\Phi(x)<_D\Phi(y).
$$

Probemos ahora la recíproca. Supongamos

$$
\Phi(x)<_D\Phi(y)
$$

y, por contradicción,

$$
\neg(x<_Cy).
$$

Como $\le_C$ es un orden total por [Teorema 9.8.5](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-8-5), las propiedades del orden estricto asociado ([Proposición 0.7.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-propiedades-orden-estricto)) dan

$$
y\le_Cx.
$$

Mostraremos entonces

$$
\Phi(y)\subseteq\Phi(x).
$$

Sea $q\in\Phi(y)$. Por la traza racional,

$$
\iota_C(q)<_Cy.
$$

De $y\le_Cx$ se sigue

$$
\iota_C(q)<_Cx,
$$

y una nueva aplicación de [Lema 11.4.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-1) da

$$
q\in\Phi(x).
$$

Así,

$$
\Phi(y)\subseteq\Phi(x).
$$

Pero la hipótesis $\Phi(x)<_D\Phi(y)$ equivale por [Corolario 5.4.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-3) a

$$
\Phi(x)\subsetneq\Phi(y),
$$

de modo que también

$$
\Phi(x)\subseteq\Phi(y).
$$

Las dos inclusiones implican por [Teorema 0.2.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-4)

$$
\Phi(x)=\Phi(y),
$$

en contradicción con $\Phi(x)\subsetneq\Phi(y)$. Por tanto,

$$
x<_Cy.
$$

Queda demostrada la equivalencia.

∎

> **Elección.** Para $x<_Cy$ fijos, la densidad proporciona un racional intermedio. La implicación recíproca solo usa la totalidad del orden y una inclusión demostrada elemento a elemento. Ninguna de las dos requiere el axioma de elección.

En particular, una desigualdad estricta entre las imágenes permite recuperar la desigualdad estricta entre los elementos de partida.

### Corolario 11.5.2 — Preservación y reflexión del orden no estricto {#ta-i-11-5-2}

Para cualesquiera $x,y\in\mathbb R_C$,

$$
\boxed{
x\le_Cy
\iff
\Phi(x)\le_D\Phi(y).
}
$$

**Demostración.**

Supongamos primero $x\le_Cy$. Si $x=y$, entonces

$$
\Phi(x)=\Phi(y),
$$

y por reflexividad

$$
\Phi(x)\le_D\Phi(y).
$$

Si $x\neq y$, la definición del orden estricto asociado da

$$
x<_Cy.
$$

Por [Proposición 11.5.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-5-1),

$$
\Phi(x)<_D\Phi(y),
$$

y por tanto

$$
\Phi(x)\le_D\Phi(y).
$$

Recíprocamente, supongamos

$$
\Phi(x)\le_D\Phi(y)
$$

y neguemos $x\le_Cy$. Como $\le_C$ es total, se sigue

$$
y<_Cx.
$$

La proposición anterior produce entonces

$$
\Phi(y)<_D\Phi(x).
$$

En particular,

$$
\Phi(y)\le_D\Phi(x)
$$

y

$$
\Phi(y)\neq\Phi(x).
$$

Pero, junto con $\Phi(x)\le_D\Phi(y)$, la antisimetría del orden de Dedekind ([Teorema 5.4.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-2)) obliga a

$$
\Phi(x)=\Phi(y),
$$

contradicción. Luego

$$
x\le_Cy.
$$

∎

> **Elección.** El paso del orden estricto al no estricto solo usa una separación finita de casos y la totalidad de los órdenes ya construidos. No se introduce ningún testigo ni selección adicional.

La equivalencia que acabamos de probar permite recuperar también la igualdad.

[Demostraciones de §11.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-5)
