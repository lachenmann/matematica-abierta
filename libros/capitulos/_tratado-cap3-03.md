## 3.3. Suma, cero, opuesto y sustracción {#sec-ta-3-3}

> **Nota de decidibilidad.** Dados dos nombres fraccionarios finitos $(a,b)$ y $(c,d)$, basta calcular los productos enteros $ad$ y $bc$ y compararlos por el corolario [2.9.6](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-tricotomia-enteros). Por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales), el resultado decide si los dos nombres representan el mismo racional. Cambiar cualquiera de ellos por otro nombre de su clase conserva la respuesta.

Para sumar dos fracciones, busquemos primero un denominador común. Si $b$ y $d$ son enteros no nulos, también lo es $bd$. El criterio de igualdad nos permite escribir

$$
\frac ab=\frac{ad}{bd},
\qquad
\frac cd=\frac{bc}{bd}.
$$

En efecto, $a(bd)=b(ad)$ y $c(bd)=d(bc)$. Esto sugiere sumar los numeradores $ad$ y $bc$ y conservar el denominador $bd$. Debemos comprobar que la clase obtenida es la misma para todas las representaciones de los dos sumandos.

### Definición 3.3.1 — Suma de representantes racionales {#ta-suma-representantes-racionales}

Sean $(a,b),(c,d)\in D_{\mathbb Q}$. Definimos

$$
\sigma_{\mathbb Q}:D_{\mathbb Q}\times D_{\mathbb Q}\to D_{\mathbb Q}
$$

mediante la regla

$$
\boxed{
\sigma_{\mathbb Q}\bigl((a,b),(c,d)\bigr)
:=(ad+bc,bd).
}
$$

Las operaciones enteras determinan ambas coordenadas de manera unívoca. Si $bd$ fuese cero, la proposición 2.8.3 daría $b=0_{\mathbb Z}$ o $d=0_{\mathbb Z}$. Así, el par resultante pertenece a $D_{\mathbb Q}$ y la regla define una función por la proposición 0.6.3 bis.

### Proposición 3.3.2 — Compatibilidad de la suma con $\sim_{\mathbb Q}$ {#ta-compatibilidad-suma-racional}

Sean $(a,b),(a',b'),(c,d),(c',d')\in D_{\mathbb Q}$. Si

$$
(a,b)\sim_{\mathbb Q}(a',b')
\qquad\text{y}\qquad
(c,d)\sim_{\mathbb Q}(c',d'),
$$

entonces

$$
(ad+bc,bd)\sim_{\mathbb Q}(a'd'+b'c',b'd').
$$

**Demostración.**

Las hipótesis dan $ab'=ba'$ y $cd'=dc'$. Para aprovechar las dos igualdades, desarrollemos el primer producto cruzado y agrupemos en cada sumando los factores que podemos sustituir.

$$
\begin{aligned}
(ad+bc)(b'd')
&=(ab')dd'+bb'(cd')\\
&=(ba')dd'+bb'(dc')\\
&=bd(a'd')+bd(b'c')\\
&=(bd)(a'd'+b'c').
\end{aligned}
$$

Hemos obtenido el segundo producto cruzado. Esto prueba la equivalencia de los dos pares. ∎

### Definición 3.3.3 — Suma en $\mathbb Q$ {#ta-suma-racional}

Sea $\pi_{\mathbb Q}:D_{\mathbb Q}\to\mathbb Q$ la proyección que envía $(a,b)$ a su clase $a/b$. Al cambiar los representantes puede cambiar el par que entrega $\sigma_{\mathbb Q}$. La proposición anterior y el criterio de igualdad de clases aseguran que su imagen por $\pi_{\mathbb Q}$ permanece fija.

Aplicamos [Teorema 2.3.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-principio-definicion-binaria-clases) a la composición $\pi_{\mathbb Q}\circ\sigma_{\mathbb Q}$. Obtenemos una única función

$$
+_{\mathbb Q}:\mathbb Q\times\mathbb Q\to\mathbb Q
$$

tal que, para cualesquiera $(a,b),(c,d)\in D_{\mathbb Q}$,

$$
\boxed{\frac ab+_{\mathbb Q}\frac cd=\frac{ad+bc}{bd}.}
$$

Escribiremos $x+y$ cuando se entienda que los sumandos son racionales.

### Notación 3.3.4 — Cero racional {#ta-cero-racional}

Como $1_{\mathbb Z}\ne 0_{\mathbb Z}$, el par $(0_{\mathbb Z},1_{\mathbb Z})$ pertenece a $D_{\mathbb Q}$. Denotamos su clase por

$$
\boxed{0_{\mathbb Q}:=\frac{0_{\mathbb Z}}{1_{\mathbb Z}}.}
$$

### Definición 3.3.5 — Opuesto sobre representantes {#ta-opuesto-representantes-racionales}

Para construir el opuesto de una fracción, ensayemos cambiar el signo de su numerador. Definimos la función

$$
\eta_{\mathbb Q}:D_{\mathbb Q}\to D_{\mathbb Q},
\qquad
\eta_{\mathbb Q}(a,b):=(-a,b).
$$

Cada entero $a$ tiene un único opuesto y el denominador $b$ sigue siendo no nulo. La proposición 0.6.3 bis justifica, pues, la definición.

### Proposición 3.3.6 — Compatibilidad del opuesto {#ta-compatibilidad-opuesto-racional}

Si $(a,b)\sim_{\mathbb Q}(c,d)$, entonces

$$
(-a,b)\sim_{\mathbb Q}(-c,d).
$$

**Demostración.**

Recordemos por qué el signo puede pasar de un factor al producto. En $\mathbb Z$, la igualdad $0d=(0+0)d=0d+0d$ da $0d=0$ por cancelación aditiva. Por tanto,

$$
ad+(-a)d=(a+(-a))d=0.
$$

Por unicidad del opuesto, $(-a)d=-(ad)$. De igual modo, $b(-c)=-(bc)$. La hipótesis $ad=bc$ da ahora

$$
(-a)d=-(ad)=-(bc)=b(-c),
$$

como se quería. ∎

### Definición 3.3.7 — Opuesto en $\mathbb Q$ {#ta-opuesto-racional}

Por [Proposición 3.3.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-compatibilidad-opuesto-racional), dos representantes equivalentes tienen imágenes equivalentes por $\eta_{\mathbb Q}$. Sus imágenes por la composición

$$
\pi_{\mathbb Q}\circ\eta_{\mathbb Q}:D_{\mathbb Q}\to\mathbb Q
$$

son, por tanto, iguales. Aplicando [Teorema 0.6.15](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-definicion-sobre-clases) a esta composición obtenemos una única función de $\mathbb Q$ en $\mathbb Q$, que denotamos por $x\mapsto -x$, con la propiedad

$$
\boxed{-\frac ab=\frac{-a}{b}.}
$$

### Proposición 3.3.8 — Leyes del grupo aditivo racional {#ta-grupo-aditivo-racional}

Para cualesquiera $x,y,z\in\mathbb Q$ se cumplen las siguientes leyes.

1. $(x+y)+z=x+(y+z)$.
2. $x+y=y+x$.
3. $x+0_{\mathbb Q}=x=0_{\mathbb Q}+x$.
4. $x+(-x)=0_{\mathbb Q}=(-x)+x$.

En consecuencia, $(\mathbb Q,+,0_{\mathbb Q})$ es un grupo abeliano.

**Demostración.**

Escribamos $x=a/b$, $y=c/d$ y $z=e/f$, con $b,d,f$ enteros no nulos. Para la asociatividad, las dos maneras de agrupar los sumandos dan el mismo denominador $bdf$. Desarrollemos los numeradores en $\mathbb Z$.

$$
\begin{aligned}
(x+y)+z
&=\frac{(ad+bc)f+(bd)e}{(bd)f}
 =\frac{adf+bcf+bde}{bdf},\\
x+(y+z)
&=\frac{a(df)+b(cf+de)}{b(df)}
 =\frac{adf+bcf+bde}{bdf}.
\end{aligned}
$$

Al permutar los dos sumandos en una suma, la conmutatividad de las operaciones enteras da

$$
\frac ab+\frac cd
=\frac{ad+bc}{bd}
=\frac{cb+da}{db}
=\frac cd+\frac ab.
$$

Para el neutro, escribiendo $0$ y $1$ por los enteros correspondientes, tenemos

$$
\frac ab+0_{\mathbb Q}
=\frac{a\cdot 1+b\cdot 0}{b\cdot 1}
=\frac ab.
$$

Finalmente, $b(-a)=-(ba)=-(ab)$ por las leyes del opuesto en $\mathbb Z$. Así,

$$
\frac ab+\left(-\frac ab\right)
=\frac{ab+b(-a)}{b^2}
=\frac{0_{\mathbb Z}}{b^2}.
$$

Como $b\ne 0_{\mathbb Z}$, por [Proposición 2.8.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-ausencia-divisores-cero-enteros) tenemos $b^2\ne 0_{\mathbb Z}$. Los productos cruzados $0\cdot 1$ y $b^2\cdot 0$ son ambos cero. Por [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales), la última fracción es $0_{\mathbb Q}$. La conmutatividad de la suma da las igualdades con el neutro y el opuesto a la izquierda. ∎

### Definición 3.3.9 — Sustracción racional {#ta-sustraccion-racional}

Definimos la sustracción en $\mathbb Q$ mediante la regla

$$
\boxed{x-y:=x+(-y).}
$$

Para cada $(x,y)\in\mathbb Q\times\mathbb Q$ quedan determinados primero $-y$ y luego la suma de $x$ con $-y$. La sustracción es, pues, una función de $\mathbb Q\times\mathbb Q$ en $\mathbb Q$.

*Consulta* · [suma racional](../otros/tratado-de-analisis-glosario.md#gl-suma-racional) · [cero racional](../otros/tratado-de-analisis-glosario.md#gl-cero-racional) · [opuesto racional](../otros/tratado-de-analisis-glosario.md#gl-opuesto-racional) · [sustracción racional](../otros/tratado-de-analisis-glosario.md#gl-sustraccion-racional)

[Demostraciones de §3.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-3)
