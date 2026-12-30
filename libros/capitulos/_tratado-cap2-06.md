## 2.6. Estructura algebraica {#sec-ta-2-6}

Al demostrar que el producto está bien definido, comparamos pares que podían ser distintos y probamos que eran equivalentes. Para las cinco leyes que siguen bastará comprobar algo más sencillo. Al efectuar los cálculos en ambos miembros llegaremos al mismo par de naturales.

### Proposición 2.6.1 — Leyes multiplicativas y distributivas {#ta-leyes-multiplicativas-distributivas-enteros}

Para cualesquiera $x,y,z\in\mathbb Z$ se cumplen las siguientes igualdades.

1. $(xy)z=x(yz)$.
2. $xy=yx$.
3. $1_{\mathbb Z}x=x=x1_{\mathbb Z}$.
4. $x(y+z)=xy+xz$.
5. $(x+y)z=xz+yz$.

**Demostración.**

Escribamos de nuevo

$$
x=[(a,b)],\qquad y=[(c,d)],\qquad z=[(e,f)].
$$

**Conmutatividad.** La simetría de la regla sobre pares, comprobada en §2.5.2, da

$$
xy=[(ac+bd,ad+bc)]=[(ca+db,cb+da)]=yx.
$$

**Unidad.** En $\mathbb N$, el producto por $1$ conserva cada natural y el producto por $0$ da $0$. Así,

$$
\begin{aligned}
1_{\mathbb Z}x
 &= [(1,0)][(a,b)]\\
 &= [(1\cdot a+0\cdot b,1\cdot b+0\cdot a)]\\
 &= [(a+0,b+0)]=[(a,b)]=x.
\end{aligned}
$$

Por conmutatividad, $x1_{\mathbb Z}=x$.

**Asociatividad.** Calculemos los pares que representan a $(xy)z$ y a $x(yz)$. Para comparar sus primeras coordenadas distribuimos los productos en $\mathbb N$ y usamos su asociatividad. Obtenemos, respectivamente,

$$
\begin{aligned}
(ac+bd)e+(ad+bc)f
 &=ace+bde+adf+bcf,\\
a(ce+df)+b(cf+de)
 &=ace+adf+bcf+bde.
\end{aligned}
$$

Las sumas coinciden por asociatividad y conmutatividad de la suma natural. Para las segundas coordenadas obtenemos

$$
\begin{aligned}
(ac+bd)f+(ad+bc)e
 &=acf+bdf+ade+bce,\\
a(cf+de)+b(ce+df)
 &=acf+ade+bce+bdf.
\end{aligned}
$$

También aquí aparecen los mismos cuatro sumandos. Coinciden, pues, los dos pares y, en consecuencia, $(xy)z=x(yz)$.

**Distributividad.** Como $y+z=[(c+e,d+f)]$, al formar $x(y+z)$ obtenemos un par cuya primera coordenada es

$$
\begin{aligned}
a(c+e)+b(d+f)
 &=ac+ae+bd+bf\\
 &=(ac+bd)+(ae+bf)
\end{aligned}
$$

y cuya segunda coordenada es

$$
\begin{aligned}
a(d+f)+b(c+e)
 &=ad+af+bc+be\\
 &=(ad+bc)+(af+be).
\end{aligned}
$$

En cada cálculo hemos aplicado primero la distributividad en $\mathbb N$ y después la asociatividad y la conmutatividad de la suma natural. Las expresiones finales son las coordenadas del par que representa a

$$
xy+xz=[(ac+bd,ad+bc)]+[(ae+bf,af+be)].
$$

Esto prueba que $x(y+z)=xy+xz$. Para distribuir por el otro lado usamos la conmutatividad del producto entero, ya demostrada. Así,

$$
(x+y)z=z(x+y)=zx+zy=xz+yz.
$$

∎

### Convención 2.6.2 — Terminología algebraica {#ta-terminologia-algebraica}

Un **grupo abeliano** es un conjunto $G$ provisto de una operación binaria $+$ y de un elemento $0_G$ que satisfacen las siguientes condiciones. La suma es asociativa y conmutativa, $0_G$ es neutro y para cada $x\in G$ existe un $y\in G$ tal que $x+y=0_G$. Por conmutatividad se tiene también $y+x=0_G$. Este elemento $y$ es único. En efecto, si $x+z=0_G$, entonces

$$
y=y+0_G=y+(x+z)=(y+x)+z=0_G+z=z.
$$

Lo llamamos **opuesto** de $x$ y lo denotamos por $-x$.

Un **anillo** es un conjunto $R$ provisto de dos operaciones binarias $+$ y $\cdot$ y de dos elementos distinguidos $0_R$ y $1_R$. Exigimos que $(R,+,0_R)$ sea un grupo abeliano, que la multiplicación sea asociativa y tenga por unidad a $1_R$ y que se cumplan las dos leyes distributivas. Con esta convención, todo anillo tiene unidad. La conmutatividad del producto se indicará cuando corresponda.

Un **anillo conmutativo** es un anillo en el que la multiplicación es conmutativa.

Un **dominio de integridad** es un anillo conmutativo en el que $0_R\neq1_R$ y, para cualesquiera $x,y\in R$,

$$
xy=0_R\Longrightarrow x=0_R\ \text{o}\ y=0_R.
$$

### Teorema 2.6.3 — Primera estructura de anillo de $\mathbb Z$ {#ta-anillo-conmutativo-enteros}

Con las operaciones definidas en [Definición 2.3.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-suma-enteros) y [Definición 2.5.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-multiplicacion-enteros), y con $0_{\mathbb Z}$ y $1_{\mathbb Z}$, el sistema

$$
(\mathbb Z,+,\cdot,0_{\mathbb Z},1_{\mathbb Z})
$$

es un anillo conmutativo con identidad.

**Demostración.**

Por [Proposición 2.4.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-grupo-aditivo-enteros), la suma es asociativa y conmutativa, tiene por neutro a $0_{\mathbb Z}$ y cada entero $x$ posee un opuesto $-x$. Luego $(\mathbb Z,+,0_{\mathbb Z})$ es un grupo abeliano.

Por [Proposición 2.6.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-leyes-multiplicativas-distributivas-enteros), la multiplicación es asociativa y conmutativa, tiene por unidad a $1_{\mathbb Z}$ y distribuye respecto de la suma por ambos lados. Se cumplen así todas las condiciones de la convención anterior. ∎

Queda por precisar en qué sentido la aritmética de los naturales se conserva al pasar a los enteros. Para ello construiremos una función que asigne a cada natural una clase entera y examinaremos su comportamiento respecto de la suma y el producto.

*Consulta* · [grupo abeliano](../otros/tratado-de-analisis-glosario.md#gl-grupo-abeliano) · [anillo](../otros/tratado-de-analisis-glosario.md#gl-anillo) · [anillo conmutativo](../otros/tratado-de-analisis-glosario.md#gl-anillo-conmutativo) · [dominio de integridad](../otros/tratado-de-analisis-glosario.md#gl-dominio-integridad)

[Demostraciones de §2.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-6)
