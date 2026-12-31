## 3.7. Orden racional {#sec-ta-3-7}

En los ejemplos de esta sección, los numerales positivos designan las imágenes de los naturales por $\iota$.

Para comparar dos racionales conviene empezar por el signo de los denominadores. Consideremos, por ejemplo, las dos escrituras

$$
\frac{-2}{3}=\frac{4}{-6}
$$

y formemos en cada caso los productos cruzados con $1/4$. Con la primera escritura obtenemos $(-2)\cdot4<3\cdot1$. Con la segunda obtenemos $4\cdot4>(-6)\cdot1$. El racional es el mismo, pero la desigualdad entre los productos se ha invertido.

Usaremos siempre denominadores positivos al comparar. Para que esta regla dé un orden sobre las clases, debemos probar que toda clase admite una escritura de ese tipo y que la comparación da el mismo resultado al cambiar ambas escrituras.

### Lema 3.7.1 — Representante con denominador positivo {#ta-representante-denominador-positivo}

Para todo $q\in\mathbb Q$ existen $a\in\mathbb Z$ y $n\in\mathbb N$ con $n\neq0$ tales que

$$
q
=
\frac{a}{\iota_{\mathbb N}^{\mathbb Z}(n)}
$$

y

$$
0_{\mathbb Z}
<
\iota_{\mathbb N}^{\mathbb Z}(n).
$$

**Demostración.**

Escribamos $q=a/b$ con $b\neq0_{\mathbb Z}$ y abreviemos $\iota_{\mathbb N}^{\mathbb Z}$ por $\iota$. Por la forma normal con signo ([Teorema 2.8.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-forma-normal-signo)), existe un único natural $n\neq0$ tal que

$$
b=\iota(n)\qquad\text{o}\qquad b=-\iota(n).
$$

En $\mathbb N$ se cumple $0\leq n$. Por [Proposición 2.9.5](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-orden) se sigue que $\iota(0)\leq_{\mathbb Z}\iota(n)$. La inyectividad de $\iota$ ([Proposición 2.7.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-aritmetica)) excluye la igualdad. Como $\iota(0)=0_{\mathbb Z}$, la definición de orden estricto ([Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto)) da

$$
0_{\mathbb Z}<\iota(n).
$$

Este argumento de positividad solo usa que el índice es un natural no nulo. Aplicado a $1$, da $0_{\mathbb Z}<1_{\mathbb Z}$.

Si $b=\iota(n)$, la escritura inicial sirve. Si $b=-\iota(n)$, tomamos los opuestos de ambos términos. Por distributividad y conmutatividad,

$$
ab+a(-b)=a(b+(-b))=0,\qquad
ab+b(-a)=b(a+(-a))=0.
$$

La unicidad del opuesto de $ab$ da $a(-b)=b(-a)$, que es precisamente la igualdad cruzada que necesitamos. Como $-b=\iota(n)$, resulta

$$
\frac ab=\frac{-a}{-b}=\frac{-a}{\iota(n)}.
$$

∎

### Lema 3.7.2 — Invariancia de la comparación cruzada {#ta-invariancia-comparacion-cruzada}

Supongamos que

$$
\frac ab=\frac{a'}{b'},\qquad
\frac cd=\frac{c'}{d'}
$$

y que los cuatro denominadores son positivos. Entonces

$$
\boxed{ad\leq bc\iff a'd'\leq b'c'.}
$$

**Demostración.**

La igualdad de las primeras fracciones da $ab'=ba'$ y la de las segundas da $cd'=dc'$. Para usar ambas identidades, multiplicamos los productos cruzados originales por $b'd'$. Al reagrupar obtenemos

$$
\begin{aligned}
(ad)(b'd')&=(ab')dd'=(ba')dd'=(bd)(a'd'),\\
(bc)(b'd')&=bb'(cd')=bb'(dc')=(bd)(b'c').
\end{aligned}
$$

Los factores $b'd'$ y $bd$ son positivos por [Lema 3.1.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-producto-enteros-positivos). El escalamiento por $b'd'$ conserva y refleja el orden por [Lema 3.1.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-escalamiento-entero-positivo). Las identidades anteriores dan entonces

$$
\begin{aligned}
ad\leq bc
&\iff (ad)(b'd')\leq(bc)(b'd')\\
&\iff (bd)(a'd')\leq(bd)(b'c').
\end{aligned}
$$

La última desigualdad equivale a $a'd'\leq b'c'$ por [Lema 3.1.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-escalamiento-entero-positivo) aplicado a $bd$. ∎

### Definición 3.7.3 — Orden racional {#ta-orden-racional}

Dados $q,r\in\mathbb Q$, escribimos $q\leq_{\mathbb Q}r$ si existen enteros $a,b,c,d$ tales que

$$
q=\frac ab,\qquad r=\frac cd,\qquad
b>0,\qquad d>0,\qquad ad\leq_{\mathbb Z}bc.
$$

Los pares $\langle q,r\rangle$ que cumplen esta condición forman, por separación en $\mathbb Q\times\mathbb Q$, la relación $\leq_{\mathbb Q}$. El lema 3.7.1 garantiza que siempre disponemos de escrituras con denominador positivo. El lema 3.7.2 permite comprobar la condición en cualquiera de ellas.

### Proposición 3.7.4 — Criterio práctico de orden {#ta-criterio-practico-orden-racional}

Sean $q=a/b$ y $r=c/d$, con $b,d>0$. Entonces

$$
\boxed{q\leq_{\mathbb Q}r\iff ad\leq_{\mathbb Z}bc.}
$$

**Demostración.**

Si $ad\leq bc$, las fracciones dadas satisfacen la definición. Recíprocamente, si $q\leq_{\mathbb Q}r$, existen escrituras con denominadores positivos para las que vale la desigualdad cruzada. Por [Lema 3.7.2](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-invariancia-comparacion-cruzada) también vale para las fracciones dadas. ∎

### Teorema 3.7.5 — El orden racional es total {#ta-orden-racional-total}

La relación $\leq_{\mathbb Q}$ es un orden total sobre $\mathbb Q$.

**Demostración.**

Por [Lema 3.7.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-representante-denominador-positivo) podemos escribir

$$
q=\frac ab,\qquad r=\frac cd,\qquad s=\frac ef,\qquad b,d,f>0.
$$

**Reflexividad.** La igualdad $ab=ba$ da $ab\leq ba$, de donde $q\leq q$.

**Antisimetría.** Si $q\leq r$ y $r\leq q$, el criterio [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional) da $ad\leq bc$ y $bc\leq ad$. Por antisimetría en $\mathbb Z$ se sigue que $ad=bc$, y por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales) tenemos $q=r$.

**Transitividad.** Si $q\leq r$ y $r\leq s$, tenemos $ad\leq bc$ y $cf\leq de$. Para que aparezca el mismo término en ambas desigualdades, multiplicamos la primera por $f$ y la segunda por $b$. Como ambos factores son positivos, [Lema 3.1.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-escalamiento-entero-positivo) da

$$
adf\leq bcf\leq bde.
$$

Los extremos satisfacen $d(af)\leq d(be)$. Como $d>0$, podemos cancelar $d$ por [Lema 3.1.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-escalamiento-entero-positivo) y obtenemos $af\leq be$. Por [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional) concluimos que $q\leq s$.

**Totalidad.** En $\mathbb Z$ se cumple $ad\leq bc$ o $bc\leq ad$. Por [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional), en el primer caso $q\leq r$ y en el segundo $r\leq q$. ∎

En adelante, $<_{\mathbb Q}$ denota el orden estricto asociado en el sentido de [Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto). Así, $q<r$ significa que $q\leq r$ y $q\neq r$.

### Proposición 3.7.6 — Tricotomía decidible de los racionales {#ta-tricotomia-decidible-racionales}

Dados $q,r\in\mathbb Q$, se cumple exactamente una de las tres relaciones

$$
q<_{\mathbb Q}r,\qquad q=r,\qquad r<_{\mathbb Q}q.
$$

A partir de nombres fraccionarios finitos de $q$ y $r$ se puede decidir cuál de las tres se cumple. La respuesta permanece invariable al sustituir ambos nombres por otros equivalentes.

**Demostración.**

Por [Lema 3.7.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-representante-denominador-positivo) podemos escribir $q=a/b$ y $r=c/d$ con $b,d>0$. La tricotomía decidible de los enteros ([Corolario 2.9.6](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-tricotomia-enteros)) da exactamente una de las alternativas

$$
ad<bc,\qquad ad=bc,\qquad bc<ad.
$$

Por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales) la igualdad central equivale a $q=r$. Si $ad<bc$, tenemos $ad\leq bc$, de modo que [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional) da $q\leq r$. Además, $ad\neq bc$ excluye que $q=r$ por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales). Así, $q<r$ por [Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto). Al intercambiar las fracciones obtenemos $r<q$ cuando $bc<ad$. Las tres respuestas se excluyen entre sí por la definición de orden estricto y la antisimetría. Como los nombres equivalentes designan las mismas clases, el resultado es independiente de los dos nombres elegidos.

Para ejecutar la comparación partimos de dos fracciones dadas, cada una con su numerador y su denominador representados por pares de naturales. Comparamos cada denominador con cero. Si es negativo, cambiamos el signo de ambos términos de esa fracción, intercambiando las coordenadas de cada par como en [2.4.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-opuesto-enteros). La igualdad con cero queda excluida por la condición de denominador no nulo. Con los denominadores ya positivos calculamos los productos cruzados mediante [2.5.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-producto-diferencias-formales) y los comparamos mediante 2.9.6. Todo el cálculo se hace sobre pares de naturales. ∎

**Ejemplo.** Para $(-2)/3$ y $1/4$ obtenemos $-8<3$. Cambiemos simultáneamente las escrituras por $4/(-6)$ y $(-3)/(-12)$. Al pasar a denominadores positivos obtenemos $(-4)/6$ y $3/12$. Los productos cruzados son ahora $-48$ y $18$. Ha cambiado el cálculo, pero la primera clase sigue siendo menor que la segunda.

La existencia de representantes basta para demostrar la tricotomía de las clases. El procedimiento descrito necesita que se proporcionen los nombres finitos de entrada.

### Corolario 3.7.7 — Criterio estricto de comparación cruzada {#ta-criterio-estricto-orden-racional}

Si $b,d>0$ en $\mathbb Z$, entonces

$$
\boxed{
\frac ab<_{\mathbb Q}\frac cd
\iff
ad<_{\mathbb Z}bc.
}
$$

**Demostración.**

Por definición del orden estricto,

$$
\frac ab<\frac cd
\iff
\left(\frac ab\leq\frac cd\ \land\ \frac ab\neq\frac cd\right).
$$

Por [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional), la primera condición equivale a $ad\leq bc$. Por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales), la segunda equivale a $ad\neq bc$. Su conjunción significa precisamente $ad<bc$. ∎

### Proposición 3.7.8 — Compatibilidad del orden con las operaciones {#ta-orden-racional-compatible-operaciones}

Para $x,y,z\in\mathbb Q$ se cumplen las dos implicaciones siguientes.

1. Si $x\leq y$, entonces $x+z\leq y+z$.
2. Si $x\leq y$ y $0_{\mathbb Q}\leq z$, entonces $xz\leq yz$.

**Demostración.**

Sean

$$
x=\frac ab,\qquad y=\frac cd,\qquad z=\frac ef,\qquad b,d,f>0.
$$

La hipótesis $x\leq y$ equivale a $ad\leq bc$. En las dos comparaciones que siguen, los denominadores serán $bf$ y $df$, ambos positivos.

**Traslación.** Las sumas tienen las escrituras

$$
x+z=\frac{af+be}{bf},\qquad y+z=\frac{cf+de}{df}.
$$

Al desarrollar los productos cruzados aparece el mismo sumando $bdef$ en ambos miembros. Como $f^2>0$, podemos multiplicar $ad\leq bc$ por $f^2$ y sumar $bdef$ para obtener

$$
\begin{aligned}
(af+be)(df)&=adf^2+bdef\\
            &\leq bcf^2+bdef\\
            &=(bf)(cf+de).
\end{aligned}
$$

Por [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional) concluimos que $x+z\leq y+z$.

**Multiplicación.** Supongamos ahora que $0_{\mathbb Q}\leq z$. Al comparar $0/1$ con $e/f$ podemos usar el criterio de orden, pues $1_{\mathbb Z}>0$ por la prueba del lema 3.7.1 y $f>0$. Obtenemos $0_{\mathbb Z}f\leq e$. Por distributividad y cancelación aditiva, $0_{\mathbb Z}f=0_{\mathbb Z}$, como en [Lema 3.1.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-producto-enteros-positivos). Por tanto, $0\leq e$ y, al multiplicar por $f$ mediante [Proposición 2.9.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-compatible), resulta $0\leq ef$.

Las fracciones que debemos comparar son

$$
xz=\frac{ae}{bf},\qquad yz=\frac{ce}{df}.
$$

Multiplicamos $ad\leq bc$ por el factor no negativo $ef$ mediante [Proposición 2.9.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-compatible) y reordenamos los factores. Así obtenemos

$$
(ae)(df)=(ad)(ef)\leq(bc)(ef)=(bf)(ce),
$$

lo que prueba $xz\leq yz$, también cuando $z=0$. ∎

### Proposición 3.7.9 — La incrustación $\mathbb Z\to\mathbb Q$ preserva y refleja el orden {#ta-incrustacion-zq-preserva-refleja-orden}

Para cualesquiera $a,c\in\mathbb Z$ se tiene

$$
\boxed{a\leq_{\mathbb Z}c\iff\jmath(a)\leq_{\mathbb Q}\jmath(c).}
$$

**Demostración.**

Recordemos por qué el denominador común de $\jmath(a)$ y $\jmath(c)$ es positivo. De $0<1$ en $\mathbb N$ y [Proposición 2.9.5](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-orden) se sigue que $\iota(0)\leq_{\mathbb Z}\iota(1)$. La inyectividad de $\iota$ ([Proposición 2.7.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-aritmetica)) excluye la igualdad. Como $\iota(0)=0_{\mathbb Z}$ e $\iota(1)=1_{\mathbb Z}$, por [Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto) tenemos $0_{\mathbb Z}<1_{\mathbb Z}$.

Podemos, por tanto, aplicar [Proposición 3.7.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-practico-orden-racional) a las fracciones de denominador uno. Así,

$$
\jmath(a)\leq\jmath(c)
\iff\frac a1\leq\frac c1
\iff a\cdot1\leq1\cdot c
\iff a\leq c.
$$

∎

### Lema 3.7.10 — Positividad y escalamiento estricto en $\mathbb Q$ {#ta-positividad-escalamiento-estricto-q}

En $\mathbb Q$ se cumplen las tres propiedades siguientes.

1. Si $0<x$ y $0<y$, entonces $0<xy$.
2. Si $0<x$, entonces $0<x^{-1}$.
3. Si $x<y$ y $0<z$, entonces $xz<yz$.

**Demostración.**

Recordemos que $0t=0$ para todo racional $t$. En efecto, de $(0+0)t=0t+0t$ se obtiene $0t=0$ por cancelación aditiva.

**Producto.** Si $0<x$ y $0<y$, por [Proposición 3.7.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-orden-racional-compatible-operaciones) tenemos $0=0y\leq xy$. Si $xy=0$, por [Corolario 3.6.9](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-sin-divisores-cero-racionales) tendríamos $x=0$ o $y=0$. Ambas posibilidades están excluidas, luego $0<xy$.

**Inverso.** Sea $0<x$. Si $x^{-1}\leq0$, al multiplicar por $x$ tendríamos

$$
1_{\mathbb Q}=x^{-1}x\leq0_{\mathbb Q}x=0_{\mathbb Q}.
$$

Pero $0<1$ en $\mathbb N$ y, por [Proposición 2.9.5](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-orden) y la inyectividad de $\iota$ ([Proposición 2.7.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-incrustacion-preserva-aritmetica)), también $0_{\mathbb Z}<1_{\mathbb Z}$. Como $\jmath$ preserva el cero y la unidad por 3.5.2, la reflexión del orden en [Proposición 3.7.9](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-incrustacion-zq-preserva-refleja-orden) convertiría $1_{\mathbb Q}\leq0_{\mathbb Q}$ en $1_{\mathbb Z}\leq0_{\mathbb Z}$, una contradicción.

Queda excluido, pues, $x^{-1}\leq0$. Por totalidad, $0\leq x^{-1}$ y la igualdad es imposible. Así, $0<x^{-1}$.

**Escalamiento estricto.** Si $x<y$ y $0<z$, por [Proposición 3.7.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-orden-racional-compatible-operaciones) tenemos $xz\leq yz$. La igualdad daría $(y-x)z=0$. Por [Corolario 3.6.9](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-sin-divisores-cero-racionales) y $z\neq0$ se seguiría que $y-x=0$, de donde $x=y$, en contradicción con $x<y$. Por tanto, $xz<yz$. ∎

Por ejemplo, si $c>0$, entonces $a/c\le b$ equivale a $a\le bc$ y $a\le b/c$ equivale a $ac\le b$. Ambas equivalencias valen con desigualdades estrictas. La traslación da además $a-b<c$ si y solo si $a<b+c$. Para obtener las reglas de signo, escribamos cada factor negativo como opuesto de uno positivo. Un solo signo menos da un producto negativo cuando el otro factor es positivo. Dos signos menos se cancelan.

*Consulta* · [orden racional](../otros/tratado-de-analisis-glosario.md#gl-orden-racional) · [tricotomía](../otros/tratado-de-analisis-glosario.md#gl-tricotomia)

[Demostraciones de §3.7 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-7)
