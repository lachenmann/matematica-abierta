## 24.0. De las series de funciones a las series de potencias {#sec-ta-24-0}

Una misma serie de potencias puede converger en un punto y divergir en otro. Veamos qué podemos deducir, conociendo la convergencia en un solo punto, acerca de los que quedan más cerca del centro. Fijemos un centro real $c$ y una sucesión de coeficientes $(a_n)_{n\in\mathbb N}$. La serie que estudiaremos es

$$
\sum_{n=0}^{\infty}a_n(x-c)^n.
\tag{24.0.1}
$$

La forma algebraica de sus términos impone relaciones entre las evaluaciones en puntos distintos. En efecto, si $y\ne c$, la expresión $x-c$ puede compararse con $y-c$ mediante el cociente $(x-c)/(y-c)$; elevarlo a una potencia natural producirá un factor geométrico. Esta relación no existe para una sucesión arbitraria de funciones y será el fundamento del comportamiento espacial de la convergencia.

El primer problema no consiste en sumar (24.0.1) para todo real ni en asignarle anticipadamente una función global. Consiste en determinar en qué puntos converge la sucesión numérica de sus sumas parciales. Sólo una vez construido ese conjunto podremos hablar de su función suma con dominio exacto y, después de demostrar propiedades adicionales, de un radio de convergencia y de operaciones término a término. Ni el criterio $M$ de Weierstrass ni los teoremas de intercambio del capítulo precedente autorizan esas operaciones sin verificar sus hipótesis.

Conservaremos los índices naturales desde $0$: la suma parcial de índice $N$ contiene exactamente los términos $0,\ldots,N$. Las potencias son las construidas por recursión en [Definición 14.3.1](tratado-de-analisis-capitulo-14-series-numericas.md#ta-i-14-3-1), incluida la convención $r^0=1$ para todo $r\in\mathbb R$ y, en particular, $0^0=1$. Todas las funciones introducidas a continuación se consideran con dominio y codominio expresos.
