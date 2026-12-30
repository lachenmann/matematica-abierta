## 11.6. Inyectividad {#sec-ta-11-6}

Si dos imágenes coinciden, cada una es menor o igual que la otra. Al trasladar ambas desigualdades al dominio, la antisimetría permite concluir.

### Proposición 11.6.1 — Igualdad de imágenes e inyectividad de $\Phi$ {#ta-i-11-6-1}

Para cualesquiera $x,y\in\mathbb R_C$,

$$
\boxed{
\Phi(x)=\Phi(y)
\iff
x=y.
}
$$

En particular,

$$
\boxed{
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
\text{ es inyectiva.}
}
$$

**Demostración.**

La implicación

$$
x=y\Longrightarrow \Phi(x)=\Phi(y)
$$

se sigue inmediatamente de la sustitución de iguales.

Para la implicación recíproca, supongamos

$$
\Phi(x)=\Phi(y).
$$

Como $\le_D$ es reflexivo por la estructura de orden total de $\mathbb R_D$ ([Teorema 5.4.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-2)), la igualdad anterior implica simultáneamente

$$
\Phi(x)\le_D\Phi(y)
$$

y

$$
\Phi(y)\le_D\Phi(x).
$$

La reflexión del orden no estricto demostrada en [Corolario 11.5.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-5-2) proporciona entonces

$$
x\le_C y
$$

y

$$
y\le_C x.
$$

Puesto que $\le_C$ es un orden total por [Teorema 9.8.5](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-8-5), en particular es antisimétrico. Por tanto,

$$
x=y.
$$

Hemos probado

$$
\Phi(x)=\Phi(y)
\iff
x=y.
$$

Por la definición de inyectividad [Definición 0.6.6](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-inyectiva-sobreyectiva-biyectiva), $\Phi$ es inyectiva. ∎

> **Elección.** La prueba solo usa la igualdad, la reflexividad, la reflexión del orden y la antisimetría. No requiere el axioma de elección.
>
> **Nota de decidibilidad.** La equivalencia
> $$ \Phi(x)=\Phi(y)\iff x=y $$
> es un criterio extensional de igualdad y una prueba de inyectividad. No proporciona un algoritmo que decida igualdad ni en $\mathbb R_C$ ni en $\mathbb R_D$.

Queda por averiguar si toda cortadura pertenece a la imagen de $\Phi$.

[Demostraciones de §11.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-6)
