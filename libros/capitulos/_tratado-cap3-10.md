## 3.10. Qué hemos construido {#sec-ta-3-10}

Partimos de pares de enteros con segunda coordenada no nula. La relación de equivalencia que fijamos entre esos pares fue

$$
D_{\mathbb Q}=\mathbb Z\times\mathbb Z_{\neq0},
\qquad
(a,b)\sim_{\mathbb Q}(c,d)\iff ad=bc.
$$

El conjunto de los racionales y la notación para sus elementos vienen dados por

$$
\mathbb Q=D_{\mathbb Q}/{\sim_{\mathbb Q}},
\qquad
\frac ab=[(a,b)]_{\mathbb Q}.
$$

Las reglas de cálculo dan la misma clase al cambiar los representantes. Para $b,d\ne0$ tenemos

$$
\frac ab+\frac cd=\frac{ad+bc}{bd},\qquad
-\frac ab=\frac{-a}{b},\qquad
\frac ab\frac cd=\frac{ac}{bd}.
$$

Si además $a\ne0$, el recíproco de $a/b$ es $b/a$. Con estas operaciones, $\mathbb Q$ es un cuerpo.

La incrustación $\jmath_{\mathbb Z}^{\mathbb Q}(a)=a/1$ preserva el cero, la unidad, la suma, el producto y el opuesto. También preserva y refleja el orden. Construida ya la división en $\mathbb Q$, podemos leer una fracción de dos maneras. Para $b\ne0$,

$$
[(a,b)]_{\mathbb Q}
=\jmath_{\mathbb Z}^{\mathbb Q}(a)\,
 \bigl(\jmath_{\mathbb Z}^{\mathbb Q}(b)\bigr)^{-1},
$$

pues el producto de $a/1$ por $1/b$ da precisamente $a/b$. Los naturales se incorporan mediante la composición

$$
\nu_{\mathbb N}^{\mathbb Q}
=\jmath_{\mathbb Z}^{\mathbb Q}\circ\iota_{\mathbb N}^{\mathbb Z}.
$$

El orden racional es total y compatible con las operaciones. Para comparar dos fracciones podemos tomar representantes con $b,d>0$ y aplicar el criterio

$$
\frac ab\leq_{\mathbb Q}\frac cd\iff ad\leq_{\mathbb Z}bc.
$$

Este orden es denso. Dados $x<y$ en $\mathbb Q$, existe un racional $z$ con $x<z<y$. También se cumple la propiedad arquimediana. Para cada $q\in\mathbb Q$ existe un natural $n$ tal que $q<\nu(n)$.
