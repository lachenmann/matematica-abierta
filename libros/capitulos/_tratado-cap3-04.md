## 3.4. Producto y estructura de cuerpo {#sec-ta-3-4}

La regla para el producto es más sencilla que la de la suma. Multiplicaremos los numeradores entre sí y los denominadores entre sí. Verificaremos primero la independencia de los representantes y luego la distributividad respecto de la suma ya construida.

### Definición 3.4.1 — Producto de representantes racionales {#ta-producto-representantes-racionales}

Definimos

$$
\mu_{\mathbb Q}:D_{\mathbb Q}\times D_{\mathbb Q}\to D_{\mathbb Q}
$$

mediante la regla

$$
\boxed{\mu_{\mathbb Q}\bigl((a,b),(c,d)\bigr):=(ac,bd).}
$$

Ambas coordenadas están determinadas por la multiplicación entera. Como $b$ y $d$ son no nulos, también lo es $bd$ por la proposición [2.8.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-ausencia-divisores-cero-enteros). La regla asigna así a cada entrada un único elemento de $D_{\mathbb Q}$.

### Proposición 3.4.2 — Compatibilidad del producto con $\sim_{\mathbb Q}$ {#ta-compatibilidad-producto-racional}

Sean $(a,b),(a',b'),(c,d),(c',d')\in D_{\mathbb Q}$. Si

$$
(a,b)\sim_{\mathbb Q}(a',b')
\qquad\text{y}\qquad
(c,d)\sim_{\mathbb Q}(c',d'),
$$

entonces

$$
(ac,bd)\sim_{\mathbb Q}(a'c',b'd').
$$

**Demostración.**

Multipliquemos miembro a miembro las igualdades $ab'=ba'$ y $cd'=dc'$. Reordenando los factores enteros obtenemos

$$
(ac)(b'd')=(ab')(cd')=(ba')(dc')=(bd)(a'c').
$$

Esta es la igualdad de productos cruzados que afirma la equivalencia. ∎

### Definición 3.4.3 — Multiplicación en $\mathbb Q$ {#ta-multiplicacion-racional}

Por la proposición anterior, la composición $\pi_{\mathbb Q}\circ\mu_{\mathbb Q}$ toma el mismo valor al sustituir cada factor por un representante equivalente. Por el teorema [2.3.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-principio-definicion-binaria-clases) existe una única función

$$
\cdot_{\mathbb Q}:\mathbb Q\times\mathbb Q\to\mathbb Q
$$

tal que, para cualesquiera $(a,b),(c,d)\in D_{\mathbb Q}$,

$$
\boxed{\frac ab\cdot_{\mathbb Q}\frac cd=\frac{ac}{bd}.}
$$

Escribiremos $xy$ o $x\cdot y$ cuando el contexto determine la multiplicación.

### Notación 3.4.4 — Unidad racional {#ta-unidad-racional}

El par $(1_{\mathbb Z},1_{\mathbb Z})$ pertenece a $D_{\mathbb Q}$ porque $1_{\mathbb Z}\ne 0_{\mathbb Z}$. Denotamos su clase por

$$
\boxed{1_{\mathbb Q}:=\frac{1_{\mathbb Z}}{1_{\mathbb Z}}.}
$$

### Proposición 3.4.5 — Leyes multiplicativas y distributivas {#ta-leyes-multiplicativas-distributivas-racionales}

Para cualesquiera $x,y,z\in\mathbb Q$ se cumplen las siguientes leyes.

1. $(xy)z=x(yz)$.
2. $xy=yx$.
3. $1_{\mathbb Q}x=x=x1_{\mathbb Q}$.
4. $x(y+z)=xy+xz$.
5. $(x+y)z=xz+yz$.

**Demostración.**

Escribamos $x=a/b$, $y=c/d$ y $z=e/f$, con $b,d,f$ enteros no nulos. Las leyes del producto entero se aplican por separado a cada coordenada.

$$
\begin{aligned}
(xy)z&=\frac{(ac)e}{(bd)f}=\frac{a(ce)}{b(df)}=x(yz),\\
xy&=\frac{ac}{bd}=\frac{ca}{db}=yx,\\
1_{\mathbb Q}x&=\frac{1_{\mathbb Z}a}{1_{\mathbb Z}b}=\frac ab=x.
\end{aligned}
$$

Por conmutatividad, $x1_{\mathbb Q}=x$.

En la distributividad, los denominadores de los dos miembros pueden ser distintos. En efecto,

$$
\begin{aligned}
x(y+z)&=\frac ab\cdot\frac{cf+de}{df}
        =\frac{acf+ade}{bdf},\\
xy+xz&=\frac{ac}{bd}+\frac{ae}{bf}
        =\frac{acbf+aebd}{b^2df}
        =\frac{b(acf+ade)}{b(bdf)}.
\end{aligned}
$$

El último representante de $xy+xz$ se obtiene del de $x(y+z)$ multiplicando ambas coordenadas por $b$. Para justificar que este cambio conserva la clase, pongamos $u=acf+ade$ y $v=bdf$. Tanto $v$ como $bv$ son no nulos. Como $u(bv)=v(bu)$, por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales) se tiene

$$
\frac uv=\frac{bu}{bv}.
$$

Esto demuestra $x(y+z)=xy+xz$. Por conmutatividad del producto,

$$
(x+y)z=z(x+y)=zx+zy=xz+yz.
$$

∎

### Proposición 3.4.6 — Distinción entre cero y uno {#ta-cero-uno-racionales-distintos}

Los dos elementos distinguidos de $\mathbb Q$ satisfacen

$$
0_{\mathbb Q}\ne 1_{\mathbb Q}.
$$

**Demostración.**

Si las clases de $(0_{\mathbb Z},1_{\mathbb Z})$ y $(1_{\mathbb Z},1_{\mathbb Z})$ coincidieran, sus productos cruzados serían iguales. Tendríamos

$$
0_{\mathbb Z}\cdot 1_{\mathbb Z}
=1_{\mathbb Z}\cdot 1_{\mathbb Z}.
$$

Por [Proposición 2.6.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-leyes-multiplicativas-distributivas-enteros), la unidad multiplicativa se puede suprimir en ambos miembros. Resultaría $0_{\mathbb Z}=1_{\mathbb Z}$, en contradicción con [Proposición 2.8.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-cero-uno-enteros-distintos). ∎

*Consulta* · [multiplicación racional](../otros/tratado-de-analisis-glosario.md#gl-multiplicacion-racional) · [unidad racional](../otros/tratado-de-analisis-glosario.md#gl-unidad-racional)

[Demostraciones de §3.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-4)
