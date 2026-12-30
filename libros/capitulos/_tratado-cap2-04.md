## 2.4. Cero, opuesto y sustracción {#sec-ta-2-4}

¿Qué par conviene sumar a $(a,b)$ para que las dos coordenadas de la suma sean iguales? El par $(b,a)$ cumple esa condición, pues $a+b=b+a$. Esta observación sugiere cómo construir el opuesto de un entero.

### Notación 2.4.1 — Cero entero {#ta-cero-entero}

Definimos el **cero entero** por

$$
\boxed{0_{\mathbb Z}:=[(0,0)].}
$$

El símbolo $0$ que figura en cada coordenada designa el cero natural. El cero entero es una clase de pares. La proposición 2.2.4 permite describir todos sus representantes. En efecto,

$$
[(a,b)]=0_{\mathbb Z}
\iff a+0=b+0
\iff a=b.
$$

Así, representan al cero entero exactamente los pares de la forma $(a,a)$.

### Definición 2.4.2 — Opuesto {#ta-opuesto-enteros}

Consideremos la función que intercambia las coordenadas de cada diferencia formal,

$$
\tau:\mathbb N\times\mathbb N\longrightarrow\mathbb N\times\mathbb N,
\qquad \tau(a,b):=(b,a).
$$

La regla da un único par de naturales para cada par de entrada, de modo que la proposición 0.6.3 bis garantiza la existencia de $\tau$. Llamaremos **opuesto** de $[(a,b)]$ a la clase de $\tau(a,b)$. Para que esta definición tenga sentido debemos comprobar que cualquier otro representante conduce a la misma clase.

### Proposición 2.4.3 — Buena definición del opuesto {#ta-buena-definicion-opuesto}

Para $a,b,c,d\in\mathbb N$ se cumple

$$
(a,b)\sim_{\mathbb Z}(c,d)
\quad\Longrightarrow\quad
(b,a)\sim_{\mathbb Z}(d,c).
$$

En consecuencia, existe una única función $-:\mathbb Z\to\mathbb Z$ tal que

$$
\boxed{-[(a,b)]=[(b,a)].}
$$

**Demostración.**

La hipótesis equivale a $a+d=b+c$. Escrita en el otro sentido, esta igualdad da $b+c=a+d$, que es precisamente la condición para que $(b,a)\sim_{\mathbb Z}(d,c)$.

La función $\tau$ toma valores en el conjunto de pares. Para obtener una función con valores en $\mathbb Z$, compongámosla con la proyección canónica $\pi_{\mathbb Z}$ de §2.3.4. Resulta la función

$$
\begin{aligned}
\varphi&:=\pi_{\mathbb Z}\circ\tau,\\
\varphi(a,b)&=[(b,a)].
\end{aligned}
$$

Acabamos de probar que, si dos pares son equivalentes, también lo son sus imágenes por $\tau$. Por el criterio de igualdad de clases, $\varphi$ toma el mismo valor en ambos pares. Por [Teorema 0.6.15](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-definicion-sobre-clases), existe una única función de $\mathbb Z$ en $\mathbb Z$ cuyo valor en $[(a,b)]$ es $\varphi(a,b)$. Esta es la función que denotamos por $x\mapsto -x$. ∎

### Proposición 2.4.4 — Leyes de la suma entera {#ta-grupo-aditivo-enteros}

Para cualesquiera $x,y,z\in\mathbb Z$ se cumplen las siguientes igualdades.

1. $(x+y)+z=x+(y+z)$.
2. $x+y=y+x$.
3. $x+0_{\mathbb Z}=x=0_{\mathbb Z}+x$.
4. $x+(-x)=0_{\mathbb Z}=(-x)+x$.

**Demostración.**

Escribamos

$$
x=[(a,b)],\qquad y=[(c,d)],\qquad z=[(e,f)].
$$

**Asociatividad.** Aplicando dos veces la definición de la suma entera obtenemos

$$
\begin{aligned}
(x+y)+z&=[((a+c)+e,(b+d)+f)],\\
x+(y+z)&=[(a+(c+e),b+(d+f))].
\end{aligned}
$$

Por asociatividad de la suma natural coinciden las primeras coordenadas de los dos pares y también las segundas. Los pares son iguales y, por tanto, representan la misma clase.

**Conmutatividad.** La conmutatividad de la suma natural en cada coordenada da

$$
x+y=[(a+c,b+d)]=[(c+a,d+b)]=y+x.
$$

**Neutro.** Como $a+0=a$ y $b+0=b$, tenemos

$$
x+0_{\mathbb Z}=[(a+0,b+0)]=[(a,b)]=x.
$$

Por la conmutatividad recién demostrada, $0_{\mathbb Z}+x=x$.

**Opuesto.** Al sumar un entero con su opuesto obtenemos

$$
x+(-x)=[(a,b)]+[(b,a)]=[(a+b,b+a)].
$$

Aquí importa la distinción entre un par y su clase. Las dos coordenadas del par obtenido son iguales por conmutatividad de la suma natural. Por [Proposición 2.2.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-igualdad-clases-enteras), todo par con coordenadas iguales representa a $0_{\mathbb Z}$, como vimos en §2.4.1. Luego $x+(-x)=0_{\mathbb Z}$ y, por conmutatividad, $(-x)+x=0_{\mathbb Z}$. ∎

Ya podemos resolver la ecuación que motivó la construcción. Para deshacer la suma de un entero bastará sumar su opuesto.

### Definición 2.4.5 — Sustracción en $\mathbb Z$ {#ta-sustraccion-enteros}

Para $x,y\in\mathbb Z$ definimos la **diferencia** entre $x$ e $y$ por

$$
\boxed{x-y:=x+(-y).}
$$

A cada par $(x,y)$ le corresponde un único entero, pues tanto el opuesto como la suma son funciones. Por la proposición 0.6.3 bis obtenemos así una función $\mathbb Z\times\mathbb Z\to\mathbb Z$, la **sustracción**.

### Proposición 2.4.6 — Resolución universal de ecuaciones aditivas {#ta-resolucion-ecuaciones-aditivas-enteros}

Para cualesquiera $x,z\in\mathbb Z$ existe un único $y\in\mathbb Z$ tal que

$$
x+y=z.
$$

La solución es

$$
\boxed{y=z-x.}
$$

**Demostración.**

**Existencia.** Por la definición de sustracción y las leyes de la suma,

$$
\begin{aligned}
x+(z-x)
&=x+(z+(-x))\\
&=(x+z)+(-x)\\
&=(z+x)+(-x)\\
&=z+(x+(-x))\\
&=z+0_{\mathbb Z}=z.
\end{aligned}
$$

**Unicidad.** Sea $y$ cualquier solución. Sumemos el opuesto de $x$ por la izquierda a los dos miembros de $x+y=z$. Entonces

$$
\begin{aligned}
y&=0_{\mathbb Z}+y\\
 &=((-x)+x)+y\\
 &=(-x)+(x+y)\\
 &=(-x)+z=z+(-x)=z-x.
\end{aligned}
$$

Toda solución coincide, pues, con la que hemos encontrado. ∎

*Consulta* · [cero entero](../otros/tratado-de-analisis-glosario.md#gl-cero-entero) · [opuesto entero](../otros/tratado-de-analisis-glosario.md#gl-opuesto-entero) · [grupo abeliano](../otros/tratado-de-analisis-glosario.md#gl-grupo-abeliano) · [sustracción entera](../otros/tratado-de-analisis-glosario.md#gl-sustraccion-entera)

[Demostraciones de §2.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-4)
