## 11.2. Buena definición sobre clases {#sec-ta-11-2}

Dos sucesiones equivalentes representan el mismo elemento de $\mathbb R_C$. Por [Proposición 11.1.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-2), la pertenencia de $q$ al lado inferior se expresa comparando $\iota_C(q)$ con esa clase. Así podemos probar la invariancia del lado inferior sin repetir las estimaciones con márgenes racionales de [Definición 11.1.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-1).

### Proposición 11.2.1 — Invariancia del lado inferior bajo equivalencia de Cauchy {#ta-i-11-2-1}

Sean

$$
a,b\in\mathcal C_{\mathbb Q}.
$$

Si

$$
a\sim_C b,
$$

entonces

$$
\boxed{
\mathcal L_C(a)=\mathcal L_C(b).
}
$$

En consecuencia,

$$
\boxed{
\Lambda_C(a)=\Lambda_C(b).
}
$$

**Demostración.**

Supongamos

$$
a\sim_C b.
$$

Por el criterio de igualdad de clases de Cauchy, [Proposición 9.4.4](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-4-4),

$$
[a]_C=[b]_C.
$$

Sea ahora $q\in\mathbb Q$. Aplicando [Proposición 11.1.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-2) a $a$,

$$
q\in\mathcal L_C(a)
\iff
\iota_C(q)<_C[a]_C.
$$

Como $[a]_C=[b]_C$, la sustitución de iguales da

$$
\iota_C(q)<_C[a]_C
\iff
\iota_C(q)<_C[b]_C.
$$

Aplicando nuevamente [Proposición 11.1.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-2), ahora a $b$,

$$
\iota_C(q)<_C[b]_C
\iff
q\in\mathcal L_C(b).
$$

Por tanto, para todo $q\in\mathbb Q$,

$$
q\in\mathcal L_C(a)
\iff
q\in\mathcal L_C(b).
$$

Ambos lados son subconjuntos de $\mathbb Q$. Por extensionalidad, en la forma de [Teorema 0.2.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-4),

$$
\mathcal L_C(a)=\mathcal L_C(b).
$$

Finalmente, [Definición 11.1.4](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-4) establece

$$
\Lambda_C(a)=\mathcal L_C(a),
\qquad
\Lambda_C(b)=\mathcal L_C(b),
$$

de modo que

$$
\Lambda_C(a)=\Lambda_C(b).
$$

∎

> **Elección.** La prueba no selecciona representantes ni testigos. Parte de dos representantes $a,b$ ya dados y utiliza solo la igualdad de sus clases, equivalencias lógicas y extensionalidad. `choice-use: none`.

Así, $\Lambda_C$ es constante en cada clase de $\sim_C$.

[Demostraciones de §11.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-2)
