## 11.9. Conclusión {#sec-ta-11-9}

Reuniremos las propiedades de $\Phi$ en un solo enunciado. Para ello precisemos qué significa que una función sea un isomorfismo de cuerpos ordenados.

### Definición 11.9.1 — Isomorfismo de cuerpos ordenados {#ta-i-11-9-1}

Sean $F$ y $E$ cuerpos ordenados. Una función

$$
T:F\longrightarrow E
$$

es un isomorfismo de cuerpos ordenados si cumple las dos condiciones siguientes.

1. $T$ es una incrustación de cuerpos ordenados en el sentido de [Definición 4.8.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-incrustacion-cuerpos-ordenados).
2. $T$ es biyectiva.

Como una incrustación ya es inyectiva, la segunda condición puede sustituirse equivalentemente por la sobreyectividad de $T$.

Cuando las estructuras de cuerpo y orden estén fijadas sin ambigüedad, escribiremos

$$
F\cong E
$$

para afirmar que existe un isomorfismo de cuerpos ordenados entre $F$ y $E$.

La relación $F\cong E$ expresa una equivalencia entre las estructuras. De ella no se deduce que los conjuntos $F$ y $E$ sean iguales.

### Notación 11.9.2 — Inversa de la comparación canónica {#ta-i-11-9-2}

Por [Corolario 11.7.7](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-7-7),

$$
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
$$

es biyectiva. Por [Teorema 0.6.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funciones-invertibles), tiene una única inversa, que denotaremos por

$$
\boxed{
\Phi^{-1}:\mathbb R_D\longrightarrow\mathbb R_C.
}
$$

De acuerdo con [Notación 0.6.8](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion-inversa), satisface

$$
\Phi^{-1}\circ\Phi=\operatorname{id}_{\mathbb R_C},
\qquad
\Phi\circ\Phi^{-1}=\operatorname{id}_{\mathbb R_D}.
$$

El grafo de la inversa se obtiene invirtiendo los pares del grafo de $\Phi$. De este modo se prescinde de toda elección de preimágenes.

### Proposición 11.9.3 — Fórmula explícita para la inversa {#ta-i-11-9-3}

Para toda cortadura $\alpha\in\mathbb R_D$,

$$
\boxed{
\Phi^{-1}(\alpha)
=
\left[\operatorname{seq}_D(\alpha)\right]_C.
}
$$

**Demostración.**

Fijemos $\alpha\in\mathbb R_D$ y pongamos

$$
x_\alpha
:=
\left[\operatorname{seq}_D(\alpha)\right]_C.
$$

La construcción de §11.7 da, por [Teorema 11.7.6](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-7-6),

$$
\Phi(x_\alpha)=\alpha.
$$

Aplicando $\Phi^{-1}$ a ambos miembros y usando la identidad de [Notación 11.9.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-9-2)

$$
\Phi^{-1}\circ\Phi=\operatorname{id}_{\mathbb R_C},
$$

obtenemos

$$
\Phi^{-1}(\alpha)
=
\Phi^{-1}(\Phi(x_\alpha))
=
x_\alpha
=
\left[\operatorname{seq}_D(\alpha)\right]_C.
$$

Esto prueba la fórmula. ∎

También podemos expresar el resultado como una igualdad de funciones. Tanto $\Phi^{-1}$ como $\pi_{\sim_C}\circ\widehat{\operatorname{seq}}_D$ tienen dominio $\mathbb R_D$ y codominio $\mathbb R_C$. Para cada $\alpha\in\mathbb R_D$,

$$
\begin{aligned}
(\pi_{\sim_C}\circ\widehat{\operatorname{seq}}_D)(\alpha)
&=\pi_{\sim_C}\bigl(\operatorname{seq}_D(\alpha)\bigr)\\
&=\left[\operatorname{seq}_D(\alpha)\right]_C\\
&=\Phi^{-1}(\alpha).
\end{aligned}
$$

Los valores coinciden en todo el dominio y, por ello, también los grafos, como vimos tras la proposición 0.6.3 bis. La proposición 0.6.3 da entonces la igualdad de los triples

$$
\boxed{\Phi^{-1}=\pi_{\sim_C}\circ\widehat{\operatorname{seq}}_D.}
$$

> **Elección.** La fórmula no selecciona un elemento arbitrario de cada fibra de $\Phi$. La sucesión $\operatorname{seq}_D(\alpha)$ ya fue construida funcionalmente mediante mínimos naturales, y la inversa de una biyección es única. `choice-use: none`.

### Teorema 11.9.4 — Isomorfismo canónico entre las completaciones de Cauchy y Dedekind {#ta-i-11-9-4}

La aplicación canónica

$$
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
$$

es un isomorfismo de cuerpos ordenados. Además, las dos estructuras son cuerpos ordenados completos y la comparación fija la copia racional en el sentido de que

$$
\boxed{
\Phi\circ\iota_C=\iota_D.
}
$$

En consecuencia, las dos construcciones son isomorfas como completaciones ordenadas de $\mathbb Q$, lo que escribimos abreviadamente

$$
\boxed{
\mathbb R_C\cong\mathbb R_D.
}
$$

**Demostración.**

Por [Proposición 10.6.1](tratado-de-analisis-capitulo-10-completitud-del-cuerpo-de-cauchy.md#ta-i-10-6-1), $(\mathbb R_C,\iota_C)$ es una completación ordenada de $\mathbb Q$. Por [Proposición 7.5.3](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-5-3), también lo es $(\mathbb R_D,\iota_D)$. En particular, ambos cuerpos ordenados son completos y las dos aplicaciones racionales son incrustaciones de cuerpos ordenados.

Verifiquemos ahora las condiciones de [Definición 4.8.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-incrustacion-cuerpos-ordenados) para $\Phi$.

**Inyectividad.** [Corolario 11.7.7](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-7-7) afirma incluso que $\Phi$ es biyectiva.

**Cero.** Por [Corolario 11.4.3](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-3),

$$
\Phi(0_C)=0_D.
$$

**Unidad.** La compatibilidad de $\iota_C$ con la aritmética racional, [Proposición 9.9.3](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-9-3), da

$$
\iota_C(1_{\mathbb Q})=1_C,
$$

mientras que [Definición 6.6.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-1) fija

$$
\iota_D(1_{\mathbb Q})=1_D.
$$

Aplicando [Proposición 11.8.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-8-1) al racional $1_{\mathbb Q}$,

$$
\Phi(1_C)
=
\Phi(\iota_C(1_{\mathbb Q}))
=
\iota_D(1_{\mathbb Q})
=
1_D.
$$

**Suma y producto.** Para todos $x,y\in\mathbb R_C$, [Proposición 11.4.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-2) y [Proposición 11.4.5](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-5) dan

$$
\Phi(x+y)=\Phi(x)+_D\Phi(y),
$$

$$
\Phi(xy)=\Phi(x)\cdot_D\Phi(y).
$$

**Orden.** Por [Corolario 11.5.2](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-5-2), para todos $x,y\in\mathbb R_C$,

$$
x\le_Cy
\iff
\Phi(x)\le_D\Phi(y).
$$

Así, $\Phi$ es una incrustación de cuerpos ordenados. Como además es biyectiva, [Definición 11.9.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-9-1) implica que $\Phi$ es un isomorfismo de cuerpos ordenados.

Finalmente, [Proposición 11.8.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-8-1) ya estableció

$$
\Phi\circ\iota_C=\iota_D.
$$

Así, $\Phi$ lleva la copia de cada racional en el cuerpo de Cauchy a la copia del mismo racional en el cuerpo de Dedekind. ∎

> **Sobre la palabra «canónico».** Hemos construido $\Phi$ explícitamente a partir de los dos modelos y hemos probado que conmuta con las incrustaciones racionales. La cuestión de la unicidad para dos completaciones ordenadas cualesquiera de $\mathbb Q$ será el objeto del capítulo siguiente.
>
> La existencia de este isomorfismo tampoco proporciona por sí sola un algoritmo de conversión entre presentaciones arbitrarias. Una traducción efectiva entre nombres de Cauchy y cortaduras localizadas requiere datos adicionales sobre esas presentaciones. Su estudio corresponde a la capa P1.

> **Elección.** La construcción simultánea de aproximantes racionales de una cortadura se resolvió en §11.7 mediante la enumeración de $\mathbb Q$ y el buen orden de $\mathbb N$. La inversa se obtiene de una biyección y admite la fórmula explícita de [Proposición 11.9.3](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-9-3). El argumento completo prescinde del axioma de elección.

## Cierre del capítulo

Al comienzo del capítulo preguntamos qué cortadura corresponde a una sucesión de Cauchy. La respuesta se puede leer ahora en los dos sentidos. Al pasar de Cauchy a Dedekind, la cortadura reúne los racionales cuya imagen queda estrictamente por debajo de la clase dada. Al volver de Dedekind a Cauchy, el selector de frontera determina una sucesión cuya clase tiene por imagen la cortadura de partida.

Estas dos operaciones, entendidas sobre las clases y las cortaduras, son inversas entre sí. Conservan la aritmética, el orden y la copia de $\mathbb Q$. Cuando necesitemos distinguir las construcciones, mantendremos los subíndices $C$ y $D$.

¿Hasta qué punto dependía la comparación de la manera particular en que construimos ambos cuerpos? En el capítulo 12 estudiaremos esta cuestión para dos completaciones ordenadas cualesquiera de $\mathbb Q$ y demostraremos la unicidad del isomorfismo compatible con sus incrustaciones racionales.

[Demostraciones de §11.9 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-9)
