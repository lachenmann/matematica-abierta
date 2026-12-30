## 3.2. Equivalencia y cociente racional {#sec-ta-3-2}

### Definición 3.2.1 — Relación de equivalencia racional {#ta-relacion-equivalencia-racional}

Para $(a,b),(c,d)\in D_{\mathbb Q}$ definimos

$$
\boxed{
(a,b)\sim_{\mathbb Q}(c,d)
\iff
ad=bc.
}
$$

La igualdad de los productos enteros $ad$ y $bc$ permite construir la relación por separación en $D_{\mathbb Q}\times D_{\mathbb Q}$.

¿Qué fallaría si admitiéramos el cero en la segunda coordenada? Llamemos $R$ a la relación que se obtiene al aplicar la misma regla a todos los pares de enteros. En este ejemplo abreviaremos $0_{\mathbb Z}$ y $1_{\mathbb Z}$ por $0$ y $1$. Como todo producto por cero es cero, tenemos

$$
(0,1)\mathrel{R}(0,0)
\qquad\text{y}\qquad
(0,0)\mathrel{R}(1,1).
$$

Sin embargo, $(0,1)\mathrel{R}(1,1)$ exigiría $0\cdot1=1\cdot1$, es decir, $0=1$. Por tanto, $R$ carece de la propiedad transitiva.

### Proposición 3.2.2 — $\sim_{\mathbb Q}$ es una relación de equivalencia {#ta-equivalencia-racional-es-equivalencia}

La relación $\sim_{\mathbb Q}$ es reflexiva, simétrica y transitiva sobre $D_{\mathbb Q}$.

**Demostración.**

**Reflexividad.** Para todo $(a,b)\in D_{\mathbb Q}$ se cumple $ab=ba$ por conmutatividad. Luego $(a,b)\sim_{\mathbb Q}(a,b)$.

**Simetría.** Si $(a,b)\sim_{\mathbb Q}(c,d)$, entonces $ad=bc$. Por tanto,

$$
cb=bc=ad=da,
$$

lo que significa que $(c,d)\sim_{\mathbb Q}(a,b)$.

**Transitividad.** Supongamos que

$$
(a,b)\sim_{\mathbb Q}(c,d)
\qquad\text{y}\qquad
(c,d)\sim_{\mathbb Q}(e,f).
$$

Sabemos que $ad=bc$ y $cf=de$. Queremos probar que $af=be$. Para hacer aparecer el producto $bcf$ en ambas igualdades, multiplicamos la primera por $f$ y la segunda por $b$. Por asociatividad y conmutatividad,

$$
\begin{aligned}
d(af)&=(ad)f=(bc)f\\
     &=b(cf)=b(de)=d(be).
\end{aligned}
$$

Como $(c,d)\in D_{\mathbb Q}$, el factor común $d$ es distinto de cero. Por [Lema 3.1.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-cancelacion-multiplicativa-enteros) podemos cancelarlo y obtenemos $af=be$. Así, $(a,b)\sim_{\mathbb Q}(e,f)$. ∎

### Proposición 3.2.3 — Existencia del cociente racional {#ta-existencia-cociente-racional}

Existe el conjunto

$$
D_{\mathbb Q}/{\sim_{\mathbb Q}}.
$$

**Demostración.**

Por [Definición 3.1.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-conjunto-representantes-racionales), $D_{\mathbb Q}$ es un conjunto. Por [Proposición 3.2.2](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-equivalencia-racional-es-equivalencia), $\sim_{\mathbb Q}$ es una relación de equivalencia sobre él. Se cumplen así las hipótesis de [Proposición 0.5.8](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-5-8).

En este caso, cada clase es un subconjunto de $D_{\mathbb Q}$. Podemos reunir todas las clases por separación en el conjunto potencia de $D_{\mathbb Q}$, pues

$$
D_{\mathbb Q}/{\sim_{\mathbb Q}}
=
\{C\in\mathcal P(D_{\mathbb Q}):
  \exists p\in D_{\mathbb Q}\ (C=[p]_{\sim_{\mathbb Q}})\}.
$$

Esta construcción permite formar el cociente sin elegir un representante de cada clase. ∎

### Definición 3.2.4 — Conjunto de los números racionales {#ta-conjunto-numeros-racionales}

Definimos

$$
\boxed{
\mathbb Q
:=
D_{\mathbb Q}/{\sim_{\mathbb Q}}.
}
$$

Llamaremos número racional a cada elemento de $\mathbb Q$. Así, cada racional es la clase completa de algún representante fraccionario.

### Notación 3.2.5 — Clases racionales y notación fraccionaria {#ta-clases-racionales-notacion-fraccionaria}

Para $(a,b)\in D_{\mathbb Q}$ denotaremos por $[(a,b)]_{\mathbb Q}$ la clase de equivalencia de $(a,b)$. Introducimos la notación fraccionaria

$$
\boxed{
\frac ab:=[(a,b)]_{\mathbb Q}.
}
$$

Podemos describir esta clase en términos de sus elementos. Por la definición de la relación,

$$
\frac ab
=
\{(u,v)\in D_{\mathbb Q}:ub=va\}.
$$

La barra fraccionaria designa la clase completa mediante uno de sus representantes. Para escribir $\frac ab$ se exige $b\neq0_{\mathbb Z}$. Todavía no hemos definido ninguna operación de división.

Reservamos la escritura $[a,b]$ para los intervalos.

### Proposición 3.2.6 — Criterio de igualdad de racionales {#ta-criterio-igualdad-racionales}

Para $(a,b),(c,d)\in D_{\mathbb Q}$,

$$
\boxed{
\frac ab=\frac cd
\iff
ad=bc.
}
$$

**Demostración.**

Por [Lema 0.5.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-clases), dos clases de equivalencia coinciden si y solo si sus representantes son equivalentes. En nuestro caso,

$$
[(a,b)]_{\mathbb Q}=[(c,d)]_{\mathbb Q}
\iff (a,b)\sim_{\mathbb Q}(c,d)
\iff ad=bc.
$$

La primera igualdad es precisamente la igualdad de las dos fracciones. ∎

Volvamos a la operación con la que comparamos ecuaciones al comienzo del capítulo. Si $(a,b)\in D_{\mathbb Q}$ y $t$ es un entero no nulo, entonces $bt\neq0_{\mathbb Z}$ y

$$
\frac ab=\frac{at}{bt},
$$

pues $a(bt)=b(at)$. Multiplicar las dos coordenadas por el mismo entero no nulo conserva, por tanto, el racional representado.

En la igualdad $ad=bc$ podemos sustituir cualquiera de los cuatro enteros por otro igual. Esta sustitución usa la compatibilidad del producto entero con la igualdad. Cambiar una fracción por otra equivalente exige algo más, pues sus numeradores y sus denominadores pueden ser distintos.

*Consulta* · [relación de equivalencia racional](../otros/tratado-de-analisis-glosario.md#gl-relacion-equivalencia-racional) · [todas las clases](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#sec-ta-0-5) · [número racional](../otros/tratado-de-analisis-glosario.md#gl-numero-racional) · [clase racional](../otros/tratado-de-analisis-glosario.md#gl-clase-racional) · [notación fraccionaria](../otros/tratado-de-analisis-glosario.md#gl-notacion-fraccionaria)

[Demostraciones de §3.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-2)
