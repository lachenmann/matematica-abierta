## 2.5. Multiplicación de enteros {#sec-ta-2-5}

La suma de diferencias formales se calcula por coordenadas. Para el producto necesitamos combinar cada coordenada del primer par con las dos del segundo. Podemos descubrir la regla pensando en el papel que desempeña el intercambio de coordenadas.

Al multiplicar $(a,b)$ por $(c,0)$, esperamos que las dos coordenadas queden multiplicadas por $c$. Esto sugiere el par $(ac,bc)$. Como $(0,d)$ representa al opuesto de $[(d,0)]$, para el producto con $(0,d)$ ensayaremos el par $(bd,ad)$, obtenido al intercambiar las coordenadas de $(ad,bd)$.

Ahora bien, $[(c,d)]=[(c,0)]+[(0,d)]$. Si queremos que el producto distribuya respecto de la suma, la regla que conviene ensayar es sumar los pares $(ac,bc)$ y $(bd,ad)$. Esta consideración motiva la definición. La validez de la regla en el cociente y la distributividad se demostrarán por separado.

### Definición 2.5.1 — Producto de diferencias formales {#ta-producto-diferencias-formales}

Definimos la función

$$
\mu_{\mathbb Z}:
(\mathbb N\times\mathbb N)\times(\mathbb N\times\mathbb N)
\longrightarrow \mathbb N\times\mathbb N
$$

mediante la regla

$$
\boxed{
\mu_{\mathbb Z}\bigl((a,b),(c,d)\bigr)
:=(ac+bd,\;ad+bc).
}
$$

Los cuatro productos y las dos sumas son operaciones sobre naturales. Cada par de entradas determina, pues, un único par de naturales como resultado. La existencia de la función se sigue de la proposición 0.6.3 bis.

### Proposición 2.5.2 — Compatibilidad del producto con $\sim_{\mathbb Z}$ {#ta-compatibilidad-producto-enteros}

Sean $(a,b)$, $(a',b')$, $(c,d)$ y $(c',d')$ pares de naturales. Si

$$
(a,b)\sim_{\mathbb Z}(a',b')
\qquad\text{y}\qquad
(c,d)\sim_{\mathbb Z}(c',d'),
$$

entonces

$$
(ac+bd,ad+bc)
\sim_{\mathbb Z}
(a'c'+b'd',a'd'+b'c').
$$

**Demostración.**

**Cambio del primer factor.** Fijemos $(c,d)$. La primera hipótesis da $a+b'=b+a'$. Para probar que los productos de $(a,b)$ y $(a',b')$ por $(c,d)$ son equivalentes, debemos verificar la igualdad de las sumas cruzadas

$$
(ac+bd)+(a'd+b'c)=(ad+bc)+(a'c+b'd).
$$

Conviene reunir, en cada miembro, los términos que contienen $c$ y los que contienen $d$. Por las leyes asociativa y conmutativa de la suma y la distributividad en $\mathbb N$,

$$
\begin{aligned}
(ac+bd)+(a'd+b'c)
  &=(ac+b'c)+(bd+a'd)\\
  &=(a+b')c+(b+a')d,\\[4pt]
(ad+bc)+(a'c+b'd)
  &=(bc+a'c)+(ad+b'd)\\
  &=(b+a')c+(a+b')d.
\end{aligned}
$$

Como $a+b'=b+a'$, las dos expresiones son iguales.

**Cambio del segundo factor.** La regla sobre pares es simétrica. En efecto, por la conmutatividad del producto y de la suma de naturales,

$$
(ac+bd,ad+bc)=(ca+db,cb+da).
$$

Podemos, pues, intercambiar los factores, cambiar el representante que ahora ocupa el primer lugar y volver a intercambiarlos.

**Cambio de ambos factores.** Escribamos $p=(a,b)$, $p'=(a',b')$, $q=(c,d)$ y $q'=(c',d')$. En virtud de los dos pasos anteriores,

$$
\begin{aligned}
\mu_{\mathbb Z}(p,q)&\sim_{\mathbb Z}\mu_{\mathbb Z}(p',q),\\
\mu_{\mathbb Z}(p',q)&\sim_{\mathbb Z}\mu_{\mathbb Z}(p',q').
\end{aligned}
$$

La transitividad de $\sim_{\mathbb Z}$ da la equivalencia buscada. ∎

### Definición 2.5.3 — Multiplicación en $\mathbb Z$ {#ta-multiplicacion-enteros}

Consideremos la función $\pi_{\mathbb Z}\circ\mu_{\mathbb Z}$, que asigna a cada par de diferencias formales la clase de su producto. Por [Proposición 2.5.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-compatibilidad-producto-enteros), al cambiar los dos representantes por otros equivalentes obtenemos un producto equivalente al primero. Por [Lema 0.5.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-clases), los dos productos pertenecen a la misma clase.

Se cumple, por tanto, la hipótesis del principio de definición binaria sobre clases ([Teorema 2.3.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-principio-definicion-binaria-clases)). Existe una única función

$$
\cdot_{\mathbb Z}:\mathbb Z\times\mathbb Z\longrightarrow\mathbb Z
$$

tal que

$$
\boxed{
[(a,b)]\cdot_{\mathbb Z}[(c,d)]
=[(ac+bd,\;ad+bc)].
}
$$

Escribiremos $xy$ o $x\cdot y$ cuando el contexto determine el sistema numérico.

### Notación 2.5.4 — Unidad entera {#ta-unidad-entera}

Definimos

$$
\boxed{1_{\mathbb Z}:=[(1,0)].}
$$

La primera coordenada es la unidad natural. Veremos enseguida por qué la clase de $(1,0)$ es la unidad para el producto que acabamos de definir.

*Consulta* · [multiplicación entera](../otros/tratado-de-analisis-glosario.md#gl-multiplicacion-entera) · [unidad entera](../otros/tratado-de-analisis-glosario.md#gl-unidad-entera)

[Demostraciones de §2.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-5)
