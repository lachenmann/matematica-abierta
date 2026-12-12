## 11.4. Preservación de suma y producto {#sec-ta-11-4}

Para comparar las operaciones de ambos cuerpos conviene describir $\Phi(x)$ sin recurrir a un representante de $x$. Bastará conocer la posición de $x$ respecto de los racionales incrustados en $\mathbb R_C$.

Esta descripción permitirá traducir la pertenencia a una suma de cortaduras en una desigualdad y, mediante la densidad racional, recorrer el camino inverso. Para el producto seguiremos el orden del capítulo 6. Primero trataremos las cortaduras estrictamente positivas y luego distinguiremos los signos de los factores.

### Lema 11.4.1 — Traza racional de $\Phi(x)$

Para todo $x\in\mathbb R_C$ y todo $q\in\mathbb Q$,

$$
\boxed{
q\in\Phi(x)
\iff
\iota_C(q)<_C x.
}
$$

**Demostración.**

Fijemos $x\in\mathbb R_C$. Por la proposición 9.4.4 existe una sucesión $a\in\mathcal C_{\mathbb Q}$ tal que

$$
x=[a]_C.
$$

Para este representante local, la definición 11.3.1 da

$$
\Phi(x)=\Phi([a]_C)=\mathcal L_C(a).
$$

Por la proposición 11.1.2, para todo $q\in\mathbb Q$,

$$
q\in\mathcal L_C(a)
\iff
\iota_C(q)<_C[a]_C.
$$

Sustituyendo las dos igualdades anteriores obtenemos

$$
q\in\Phi(x)
\iff
\iota_C(q)<_C x.
$$

∎

El lado izquierdo de la equivalencia expresa la pertenencia a una cortadura y el derecho, una desigualdad en $\mathbb R_C$. Llamaremos a $\Phi(x)$ la traza racional inferior de $x$.

### Proposición 11.4.2 — Preservación de la suma

Para todos $x,y\in\mathbb R_C$,

$$
\boxed{
\Phi(x+y)=\Phi(x)+_D\Phi(y).
}
$$

**Demostración.**

Demostraremos la igualdad de las cortaduras por extensionalidad. Fijemos $r\in\mathbb Q$.

Supongamos primero

$$
r\in\Phi(x)+_D\Phi(y).
$$

Por la definición 6.1.4 y la definición 6.1.2, existen $p,q\in\mathbb Q$ tales que

$$
p\in\Phi(x),
\qquad
q\in\Phi(y),
\qquad
r=p+q.
$$

El lema anterior da

$$
\iota_C(p)<_C x,
\qquad
\iota_C(q)<_C y.
$$

Como $\mathbb R_C$ es un cuerpo ordenado (teorema 9.10.3), la invariancia estricta por traslación permite sumar las desigualdades y obtener

$$
\iota_C(p)+\iota_C(q)<_C x+y.
$$

Por la proposición 9.9.3, $\iota_C$ preserva la suma racional, de modo que

$$
\iota_C(r)
=
\iota_C(p+q)
=
\iota_C(p)+\iota_C(q)
<_C x+y.
$$

Aplicando el lema 11.4.1 a $x+y$,

$$
r\in\Phi(x+y).
$$

Así

$$
\Phi(x)+_D\Phi(y)\subseteq\Phi(x+y).
$$

Recíprocamente, supongamos

$$
r\in\Phi(x+y).
$$

Entonces

$$
\iota_C(r)<_C x+y.
$$

Trasladando por $-y$ en el cuerpo ordenado $\mathbb R_C$,

$$
\iota_C(r)-y<_C x.
$$

La densidad de la copia racional (corolario 10.6.2) proporciona un racional $p\in\mathbb Q$ tal que

$$
\iota_C(r)-y
<_C
\iota_C(p)
<_C
x.
$$

Definimos en $\mathbb Q$

$$
q:=r-p.
$$

De la primera desigualdad, trasladando términos en $\mathbb R_C$ y usando la preservación de la aritmética racional por $\iota_C$, se obtiene

$$
\iota_C(q)
=
\iota_C(r-p)
=
\iota_C(r)-\iota_C(p)
<_C y.
$$

Por el lema 11.4.1,

$$
p\in\Phi(x),
\qquad
q\in\Phi(y).
$$

Además, por construcción,

$$
r=p+q.
$$

Por la definición de la suma de Dedekind,

$$
r\in\Phi(x)+_D\Phi(y).
$$

Hemos probado ambas inclusiones. La igualdad de las cortaduras se sigue del teorema 0.2.4.

∎

### Corolario 11.4.3 — Preservación del cero y del opuesto

Para todo $x\in\mathbb R_C$,

$$
\boxed{
\Phi(0_C)=0_D
}
$$

y

$$
\boxed{
\Phi(-x)=-_D\Phi(x).
}
$$

**Demostración.**

Para la primera igualdad, sea $q\in\mathbb Q$. Por el lema 11.4.1,

$$
q\in\Phi(0_C)
\iff
\iota_C(q)<_C0_C.
$$

Como $\iota_C(0_{\mathbb Q})=0_C$ por la proposición 9.9.3 y $\iota_C$ refleja el orden estricto por la proposición 9.9.5,

$$
\iota_C(q)<_C0_C
\iff
q<0_{\mathbb Q}.
$$

La última condición equivale a $q\in0_D$ por la definición 6.2.1. Por extensionalidad,

$$
\Phi(0_C)=0_D.
$$

Para el opuesto, la preservación de la suma da

$$
\Phi(x)+_D\Phi(-x)
=
\Phi(x+(-x))
=
\Phi(0_C)
=
0_D.
$$

Por otra parte, la definición del opuesto de Dedekind y su ley aditiva dan

$$
\Phi(x)+_D(-_D\Phi(x))=0_D.
$$

La cancelación aditiva en $\mathbb R_D$ (proposición 6.3.11) implica

$$
\Phi(-x)=-_D\Phi(x).
$$

∎

Usaremos estas dos identidades al extender la ley del producto a los factores nulos y negativos.

### Lema 11.4.4 — Preservación del producto en el cono positivo

Sean $x,y\in\mathbb R_C$ tales que

$$
0_C<_C x,
\qquad
0_C<_C y.
$$

Entonces

$$
\Phi(x),\Phi(y)\in\mathbb R_D^{>0}
$$

y

$$
\boxed{
\Phi(xy)=\Phi(x)\cdot_D^+\Phi(y).
}
$$

**Demostración.**

Como $\iota_C(0_{\mathbb Q})=0_C<_Cx$, el lema 11.4.1 da

$$
0_{\mathbb Q}\in\Phi(x).
$$

Por el lema 6.4.2, esto equivale a

$$
0_D<_D\Phi(x).
$$

Análogamente,

$$
0_D<_D\Phi(y).
$$

Por tanto, ambos factores pertenecen a $\mathbb R_D^{>0}$ y podemos aplicarles la operación $\cdot_D^+$.

Probemos ahora la igualdad por extensionalidad. Fijemos $r\in\mathbb Q$.

Supongamos primero

$$
r\in\Phi(x)\cdot_D^+\Phi(y).
$$

Por la definición 6.4.4, existen racionales $p,q$ tales que

$$
0<p,
\qquad
0<q,
\qquad
p\in\Phi(x),
\qquad
q\in\Phi(y),
\qquad
r<pq.
$$

Por el lema 11.4.1,

$$
\iota_C(p)<_Cx,
\qquad
\iota_C(q)<_Cy.
$$

Como $p,q>0$ y $\iota_C$ preserva el orden, tanto $\iota_C(p)$ como $\iota_C(q)$ son positivos. Al multiplicar sucesivamente por factores positivos en el cuerpo ordenado $\mathbb R_C$, obtenemos

$$
\iota_C(p)\iota_C(q)
<_C
x\iota_C(q)
<_C
xy.
$$

Además, de $r<pq$, por las proposiciones 9.9.3 y 9.9.5, se obtiene

$$
\iota_C(r)
<_C
\iota_C(pq)
=
\iota_C(p)\iota_C(q).
$$

Por transitividad,

$$
\iota_C(r)<_Cxy,
$$

y el lema 11.4.1 da

$$
r\in\Phi(xy).
$$

Así

$$
\Phi(x)\cdot_D^+\Phi(y)
\subseteq
\Phi(xy).
$$

Para la inclusión recíproca, sea

$$
r\in\Phi(xy).
$$

Entonces

$$
\iota_C(r)<_Cxy.
$$

Distinguimos dos casos racionales.

**Caso 1: $r\leq0$.** Por densidad de $\iota_C[\mathbb Q]$ entre $0_C$ y $x$, existe $p\in\mathbb Q$ tal que

$$
0_C<_C\iota_C(p)<_Cx.
$$

De modo análogo existe $q\in\mathbb Q$ con

$$
0_C<_C\iota_C(q)<_Cy.
$$

La reflexión del orden por $\iota_C$ da $p,q>0$. Entonces $pq>0$, y de $r\leq0<pq$ se sigue

$$
r<pq.
$$

El lema de traza racional da $p\in\Phi(x)$ y $q\in\Phi(y)$; por la definición 6.4.4,

$$
r\in\Phi(x)\cdot_D^+\Phi(y).
$$

**Caso 2: $0<r$.** Como $y>0_C$, su inverso es positivo por el lema 4.1.3. Multiplicando

$$
\iota_C(r)<_Cxy
$$

por $y^{-1}>0_C$, obtenemos

$$
\iota_C(r)y^{-1}<_Cx.
$$

El miembro izquierdo es positivo. Por densidad racional existe $p\in\mathbb Q$ tal que

$$
\iota_C(r)y^{-1}
<_C
\iota_C(p)
<_C
x.
$$

En particular $0_C<_C\iota_C(p)$, luego $p>0$ por reflexión del orden. Multiplicando la primera desigualdad por $y>0_C$ y reordenando,

$$
\iota_C(r)<_C\iota_C(p)y.
$$

Como $\iota_C(p)>0_C$, su inverso es positivo, y por tanto

$$
\iota_C(r)\,\iota_C(p)^{-1}<_Cy.
$$

El miembro izquierdo vuelve a ser positivo. Una segunda aplicación de la densidad racional proporciona $q\in\mathbb Q$ con

$$
\iota_C(r)\,\iota_C(p)^{-1}
<_C
\iota_C(q)
<_C
y.
$$

Así $q>0$. Multiplicando la primera desigualdad por $\iota_C(p)>0_C$ obtenemos

$$
\iota_C(r)
<_C
\iota_C(p)\iota_C(q)
=
\iota_C(pq).
$$

Como $\iota_C$ refleja el orden,

$$
r<pq.
$$

Además, las desigualdades $\iota_C(p)<_Cx$ y $\iota_C(q)<_Cy$ implican, por el lema 11.4.1,

$$
p\in\Phi(x),
\qquad
q\in\Phi(y).
$$

Por la definición 6.4.4, nuevamente

$$
r\in\Phi(x)\cdot_D^+\Phi(y).
$$

Ambos casos establecen la inclusión recíproca. Por extensionalidad,

$$
\Phi(xy)=\Phi(x)\cdot_D^+\Phi(y).
$$

∎

El paso decisivo de la inclusión recíproca ha sido encontrar racionales positivos $p,q$ que satisfagan simultáneamente $\iota_C(p)<_Cx$, $\iota_C(q)<_Cy$ y $r<pq$.

### Proposición 11.4.5 — Preservación del producto

Para todos $x,y\in\mathbb R_C$,

$$
\boxed{
\Phi(xy)=\Phi(x)\cdot_D\Phi(y).
}
$$

**Demostración.**

Como $\mathbb R_C$ es un cuerpo ordenado, cada factor es negativo, nulo o positivo. Sigamos la definición del producto de Dedekind según los signos de los factores.

**1. Algún factor es nulo.** Si, por ejemplo, $x=0_C$, entonces $xy=0_C$ y, por el corolario 11.4.3,

$$
\Phi(xy)=0_D=\Phi(x).
$$

Como $\Phi(x)=0_D$, por las definiciones 6.5.4 y 6.5.6 el producto vale cero, de modo que

$$
\Phi(x)\cdot_D\Phi(y)=0_D.
$$

El caso $y=0_C$ es idéntico.

**2. Ambos factores son positivos.** Si $0_C<_Cx$ y $0_C<_Cy$, el lema 11.4.4 da

$$
\Phi(xy)=\Phi(x)\cdot_D^+\Phi(y),
$$

con $\Phi(x),\Phi(y)>_D0_D$. En esta rama, la definición 6.5.6 coincide con el producto positivo, por lo que

$$
\Phi(xy)=\Phi(x)\cdot_D\Phi(y).
$$

**3. Ambos factores son negativos.** Supongamos

$$
x<_C0_C,
\qquad
y<_C0_C.
$$

Por el lema 4.1.3, $-x$ y $-y$ son positivos, y el lema 4.1.2 da

$$
xy=(-x)(-y).
$$

Aplicando el caso positivo y después el corolario 11.4.3,

$$
\begin{aligned}
\Phi(xy)
&=\Phi((-x)(-y))\\
&=\Phi(-x)\cdot_D^+\Phi(-y)\\
&=(-_D\Phi(x))\cdot_D^+(-_D\Phi(y)).
\end{aligned}
$$

Además, $\Phi(-x)$ y $\Phi(-y)$ son positivas por el lema 11.4.4; como

$$
\Phi(-x)=-_D\Phi(x),
\qquad
\Phi(-y)=-_D\Phi(y),
$$

El lema 6.5.3 implica que $\Phi(x)$ y $\Phi(y)$ son negativas. La rama «negativo por negativo» de la definición 6.5.4 es precisamente

$$
\Phi(x)\cdot_D\Phi(y)
=
(-_D\Phi(x))\cdot_D^+(-_D\Phi(y)),
$$

por lo que se obtiene la igualdad buscada.

**4. Signos opuestos.** Supongamos primero

$$
0_C<_Cx,
\qquad
y<_C0_C.
$$

Entonces $-y>_C0_C$ y

$$
xy=-\bigl(x(-y)\bigr)
$$

por el lema 4.1.2. Utilizando sucesivamente la preservación del opuesto y el caso positivo,

$$
\begin{aligned}
\Phi(xy)
&=\Phi\bigl(-(x(-y))\bigr)\\
&=-_D\Phi\bigl(x(-y)\bigr)\\
&=-_D\bigl(\Phi(x)\cdot_D^+\Phi(-y)\bigr)\\
&=-_D\bigl(\Phi(x)\cdot_D^+(-_D\Phi(y))\bigr).
\end{aligned}
$$

Aquí $\Phi(x)>_D0_D$ y $\Phi(-y)=-_D\Phi(y)>_D0_D$, de donde el lema 6.5.3 da $\Phi(y)<_D0_D$. La expresión final es exactamente la rama «positivo por negativo» de la definición 6.5.4, y por tanto

$$
\Phi(xy)=\Phi(x)\cdot_D\Phi(y).
$$

Supongamos finalmente

$$
x<_C0_C,
\qquad
0_C<_Cy.
$$

Entonces $-x>_C0_C$ y

$$
xy=-\bigl((-x)y\bigr).
$$

Por el corolario 11.4.3 y el caso positivo,

$$
\begin{aligned}
\Phi(xy)
&=\Phi\bigl(-((-x)y)\bigr)\\
&=-_D\Phi\bigl((-x)y\bigr)\\
&=-_D\bigl(\Phi(-x)\cdot_D^+\Phi(y)\bigr)\\
&=-_D\bigl((-_D\Phi(x))\cdot_D^+\Phi(y)\bigr).
\end{aligned}
$$

Aquí $-_D\Phi(x)=\Phi(-x)>_D0_D$ y $\Phi(y)>_D0_D$. Por el lema 6.5.3, $\Phi(x)<_D0_D$. La última expresión es exactamente la rama «negativo por positivo» de la definición 6.5.4. Por consiguiente,

$$
\Phi(xy)=\Phi(x)\cdot_D\Phi(y).
$$

Los casos son exhaustivos por la totalidad del orden de $\mathbb R_C$. Queda demostrada la preservación del producto para todos $x,y$.

∎
