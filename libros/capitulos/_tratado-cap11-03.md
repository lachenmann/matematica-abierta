## 11.3. Descenso al cociente y aplicación canónica {#sec-ta-11-3}

El principio de definición sobre clases permite ahora construir la aplicación buscada. Disponemos de la relación de equivalencia

$$
\sim_C
$$

sobre $\mathcal C_{\mathbb Q}$, del cociente

$$
\mathbb R_C=\mathcal C_{\mathbb Q}/{\sim_C},
$$

y de la función

$$
\Lambda_C:\mathcal C_{\mathbb Q}\longrightarrow\mathbb R_D
$$

que, por [Proposición 11.2.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-2-1), toma el mismo valor en sucesiones equivalentes. Podemos, pues, factorizarla a través de la proyección canónica del cociente sin escoger un representante distinguido en cada clase.

### Definición 11.3.1 — Aplicación canónica de Cauchy a Dedekind {#ta-i-11-3-1}

Por [Proposición 9.3.2](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-3-2), $\sim_C$ es una relación de equivalencia sobre $\mathcal C_{\mathbb Q}$, y por [Definición 9.4.2](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-4-2) su cociente es $\mathbb R_C$. La función $\Lambda_C$ está definida en [Definición 11.1.4](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-1-4), y [Proposición 11.2.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-2-1) demuestra que

$$
a\sim_C b
\Longrightarrow
\Lambda_C(a)=\Lambda_C(b).
$$

Aplicando el principio de definición sobre clases, [Teorema 0.6.15](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-definicion-sobre-clases), existe una única función

$$
\boxed{
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
}
$$

tal que

$$
\boxed{
\Phi\circ\pi_{\sim_C}=\Lambda_C,
}
$$

donde

$$
\pi_{\sim_C}:\mathcal C_{\mathbb Q}\longrightarrow\mathbb R_C
$$

es la proyección canónica del cociente.

Definimos $\Phi$ como esa única función inducida. Para todo $a\in\mathcal C_{\mathbb Q}$ se tiene entonces

$$
\pi_{\sim_C}(a)=[a]_C,
$$

y por tanto

$$
\boxed{
\Phi([a]_C)
=
\Lambda_C(a)
=
\mathcal L_C(a).
}
$$

> **Elección.** La construcción no elige un representante de cada clase. El teorema de definición sobre clases factoriza directamente la función ya existente $\Lambda_C$ a través de la proyección sobreyectiva $\pi_{\sim_C}$. La constancia demostrada en §11.2 garantiza que el valor descendido es único. `choice-use: none`.

La expresión $\mathcal L_C(a)$ se define a partir de una sucesión. La igualdad anterior permite usar cualquiera de los representantes de $[a]_C$ para describir la misma cortadura.

### Proposición 11.3.2 — Caracterización universal de $\Phi$ {#ta-i-11-3-2}

Sea

$$
\Psi:\mathbb R_C\longrightarrow\mathbb R_D
$$

una función. Entonces

$$
\boxed{
\Psi=\Phi
\iff
\forall a\in\mathcal C_{\mathbb Q},
\quad
\Psi([a]_C)=\mathcal L_C(a).
}
$$

**Demostración.**

Si $\Psi=\Phi$, entonces para todo $a\in\mathcal C_{\mathbb Q}$,

$$
\Psi([a]_C)
=
\Phi([a]_C)
=
\mathcal L_C(a)
$$

por [Definición 11.3.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-3-1).

Recíprocamente, supongamos que

$$
\forall a\in\mathcal C_{\mathbb Q},
\qquad
\Psi([a]_C)=\mathcal L_C(a).
$$

Para demostrar $\Psi=\Phi$, fijemos un elemento arbitrario

$$
x\in\mathbb R_C.
$$

Por [Proposición 9.4.4](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-4-4), existe una sucesión $a\in\mathcal C_{\mathbb Q}$ tal que

$$
x=[a]_C.
$$

Para este representante local,

$$
\Psi(x)
=
\Psi([a]_C)
=
\mathcal L_C(a),
$$

mientras que [Definición 11.3.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-3-1) da

$$
\Phi(x)
=
\Phi([a]_C)
=
\mathcal L_C(a).
$$

Por consiguiente,

$$
\Psi(x)=\Phi(x).
$$

Como $x\in\mathbb R_C$ era arbitrario, ambas funciones coinciden en todo su dominio y tienen el mismo grafo. El criterio de igualdad de funciones [Proposición 0.6.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-funciones) proporciona

$$
\Psi=\Phi.
$$

∎

> **Elección.** En la implicación recíproca se fija primero un elemento arbitrario $x$ y se usa después un representante cuya existencia local garantiza [Proposición 9.4.4](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-4-4). No se construye una función $x\mapsto a_x$ ni se seleccionan representantes simultáneamente para todas las clases. Así se prescinde del axioma de elección.

Queda así determinada $\Phi$ por sus valores sobre las clases de las sucesiones racionales de Cauchy.

[Demostraciones de §11.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-3)
