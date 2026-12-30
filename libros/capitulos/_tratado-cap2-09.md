## 2.9. Orden de los enteros {#sec-ta-2-9}

En los naturales, la desigualdad $m\leq n$ significa que podemos llegar de $m$ a $n$ sumando un natural. ¿Qué ocurriría si, para comparar dos enteros $x$ e $y$, pidiéramos tan solo que existiera un entero $z$ tal que $x+z=y$?

Por la proposición 2.4.6, la ecuación tiene solución para **todo** par de enteros. También podríamos pasar de $y$ a $x$ sumando un entero, aun cuando $x$ e $y$ fuesen distintos. Para distinguir los dos sentidos del recorrido, conservaremos la exigencia original. El sumando ha de ser un natural, ahora considerado como elemento de $\mathbb Z$ mediante la incrustación $\iota$.

### Definición 2.9.1 — Relación de orden entera {#ta-orden-entero-def}

Para $x,y\in\mathbb Z$ definimos

$$
\boxed{
x\leq_{\mathbb Z}y
\iff
\exists n\in\mathbb N\;\bigl(y=x+\iota(n)\bigr).
}
$$

Por separación en $\mathbb Z\times\mathbb Z$ obtenemos el conjunto de los pares $(x,y)$ que satisfacen esta condición. Así queda definida una relación sobre los enteros. Antes de probar que es un orden total, veamos cómo reconocerla a partir de dos pares de naturales.

### Proposición 2.9.2 — Criterio de orden mediante representantes {#ta-orden-entero-representantes}

Para $a,b,c,d\in\mathbb N$,

$$
\boxed{
[(a,b)]\leq_{\mathbb Z}[(c,d)]
\iff
a+d\leq c+b.
}
$$

La comparación de la derecha tiene lugar en $\mathbb N$.

**Demostración.**

Fijemos $n\in\mathbb N$. Por la definición de la incrustación y la regla de la suma entera,

$$
\begin{aligned}
[(a,b)]+\iota(n)
&=[(a,b)]+[(n,0)]\\
&=[(a+n,b)].
\end{aligned}
$$

El criterio de igualdad de clases, seguido de la asociatividad y la conmutatividad de la suma natural, da las equivalencias

$$
\begin{aligned}
[(c,d)]=[(a+n,b)]
&\iff c+b=d+(a+n)\\
&\iff c+b=(a+d)+n.
\end{aligned}
$$

Para cada natural $n$, sumar $\iota(n)$ a $[(a,b)]$ da $[(c,d)]$ si y solo si sumar $n$ a $a+d$ da $c+b$. La existencia de tal $n$ expresa en el primer caso el orden entero y en el segundo el orden natural. ∎

La relación se definió entre clases. Como el criterio vale para cualquier par de representantes de esas clases, la verdad de la desigualdad $a+d\leq c+b$ se conserva al cambiar los representantes, aunque cambien ambas sumas.

> **Nota de decidibilidad.** Para comparar dos enteros dados por $(a,b)$ y $(c,d)$ basta calcular $a+d$ y $c+b$. La igualdad de las dos sumas equivale a la igualdad de las clases, pues $b+c=c+b$. Al comparar las sumas obtenemos también el orden de las clases. Si las cuatro componentes se dan mediante el cero y el sucesor, los dos cálculos son finitos y podemos aplicar [Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales).

### Teorema 2.9.3 — El orden entero es total {#ta-orden-entero-total}

La relación $\leq_{\mathbb Z}$ es un orden total sobre $\mathbb Z$.

**Demostración.**

**Reflexividad.** Para todo entero $x$ se tiene $x=x+0_{\mathbb Z}=x+\iota(0)$. El natural $0$ prueba que $x\leq_{\mathbb Z}x$.

**Transitividad.** Supongamos que $x\leq_{\mathbb Z}y$ e $y\leq_{\mathbb Z}z$. Existen $m,n\in\mathbb N$ tales que $y=x+\iota(m)$ y $z=y+\iota(n)$. Por asociatividad y por la preservación de la suma,

$$
\begin{aligned}
z&=(x+\iota(m))+\iota(n)\\
 &=x+(\iota(m)+\iota(n))\\
 &=x+\iota(m+n).
\end{aligned}
$$

Luego $x\leq_{\mathbb Z}z$.

**Antisimetría.** Si $x\leq_{\mathbb Z}y$ e $y\leq_{\mathbb Z}x$, existen $m,n\in\mathbb N$ tales que $y=x+\iota(m)$ y $x=y+\iota(n)$. El cálculo anterior, con $z=x$, da

$$
x=x+\iota(m+n).
$$

Sumando $-x$ a la izquierda en ambos miembros, obtenemos $\iota(0)=0_{\mathbb Z}=\iota(m+n)$. Como $\iota$ es inyectiva, $m+n=0$. La propiedad de la suma nula en $\mathbb N$ implica $m=n=0$. Por tanto, $y=x+\iota(0)=x$.

**Totalidad.** Sean $x=[(a,b)]$ e $y=[(c,d)]$. Por [Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales), los naturales $a+d$ y $c+b$ son comparables. Por [Proposición 2.9.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-representantes),

$$
\begin{aligned}
a+d\leq c+b&\iff x\leq_{\mathbb Z}y,\\
c+b\leq a+d&\iff y\leq_{\mathbb Z}x.
\end{aligned}
$$

En la segunda línea hemos intercambiado los dos representantes. Se cumple, pues, $x\leq_{\mathbb Z}y$ o $y\leq_{\mathbb Z}x$. Con ello quedan demostradas las cuatro propiedades del orden total. ∎

Usaremos el orden estricto asociado en el sentido de [Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto). Para $x,y\in\mathbb Z$,

$$
x<_{\mathbb Z}y
\iff
x\leq_{\mathbb Z}y\ \text{y}\ x\neq y.
$$

### Proposición 2.9.4 — Compatibilidad del orden con suma y producto {#ta-orden-entero-compatible}

Sean $x,y,z\in\mathbb Z$. Si $x\leq_{\mathbb Z}y$, entonces

$$
x+z\leq_{\mathbb Z}y+z.
$$

Si además $0_{\mathbb Z}\leq_{\mathbb Z}z$, entonces

$$
xz\leq_{\mathbb Z}yz.
$$

**Demostración.**

Tomemos $n\in\mathbb N$ tal que $y=x+\iota(n)$. Por asociatividad y conmutatividad,

$$
y+z=(x+\iota(n))+z=(x+z)+\iota(n).
$$

El mismo $n$ sirve para comparar $x+z$ con $y+z$.

Supongamos ahora que $0_{\mathbb Z}\leq_{\mathbb Z}z$. Esto significa que existe $m\in\mathbb N$ tal que $z=0_{\mathbb Z}+\iota(m)=\iota(m)$. Por la distributividad y la preservación del producto por $\iota$,

$$
\begin{aligned}
yz&=(x+\iota(n))z\\
  &=xz+\iota(n)z\\
  &=xz+\iota(n)\iota(m)\\
  &=xz+\iota(nm).
\end{aligned}
$$

Como $nm$ es un natural, $xz\leq_{\mathbb Z}yz$. ∎

### Proposición 2.9.5 — La incrustación preserva y refleja el orden {#ta-incrustacion-preserva-orden}

Para $m,n\in\mathbb N$,

$$
\boxed{
m\leq n
\iff
\iota(m)\leq_{\mathbb Z}\iota(n).
}
$$

**Demostración.**

Si $m\leq n$, existe $k\in\mathbb N$ tal que $n=m+k$. Aplicamos $\iota$ y obtenemos

$$
\iota(n)=\iota(m+k)=\iota(m)+\iota(k).
$$

Por tanto, $\iota(m)\leq_{\mathbb Z}\iota(n)$.

Recíprocamente, si $\iota(m)\leq_{\mathbb Z}\iota(n)$, existe $k\in\mathbb N$ tal que

$$
\iota(n)=\iota(m)+\iota(k)=\iota(m+k).
$$

La inyectividad de $\iota$ da $n=m+k$, es decir, $m\leq n$. ∎

Así, tanto si comparamos dos naturales antes de aplicar $\iota$ como si comparamos sus imágenes en $\mathbb Z$, obtenemos la misma respuesta. Falta precisar cómo se distinguen los tres resultados posibles de la comparación de dos enteros cualesquiera.

### Corolario 2.9.6 — Tricotomía decidible en $\mathbb Z$ {#ta-tricotomia-enteros}

Para cualesquiera $x,y\in\mathbb Z$ se cumple exactamente una de las tres relaciones

$$
x<_{\mathbb Z}y,
\qquad x=y,
\qquad y<_{\mathbb Z}x.
$$

Dados representantes finitos de $x$ e $y$, se puede decidir cuál de las tres se cumple.

**Demostración.**

Sean $x=[(a,b)]$ e $y=[(c,d)]$. Escribamos

$$
u:=a+d,\qquad v:=c+b.
$$

Por [Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales) se cumple exactamente una de las relaciones $u<v$, $u=v$ o $v<u$.

Por [Proposición 2.2.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-igualdad-clases-enteras) y la conmutatividad de la suma natural, tenemos $x=y\iff u=v$. Por [Proposición 2.9.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-representantes), $x\leq_{\mathbb Z}y\iff u\leq v$ y, al intercambiar los representantes, $y\leq_{\mathbb Z}x\iff v\leq u$.

Para el orden estricto combinamos cada una de estas dos equivalencias con $x\neq y\iff u\neq v$, que se sigue de [Proposición 2.2.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-igualdad-clases-enteras). Aplicando [Definición 0.7.2](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-orden-estricto), obtenemos

$$
\begin{aligned}
x<_{\mathbb Z}y&\iff u<v,\\
x=y&\iff u=v,\\
y<_{\mathbb Z}x&\iff v<u.
\end{aligned}
$$

La tricotomía natural prueba a la vez que una de las tres relaciones entre enteros se cumple y que las otras dos quedan excluidas.

**Independencia de los representantes.** Supongamos que $(a',b')\sim_{\mathbb Z}(a,b)$ y $(c',d')\sim_{\mathbb Z}(c,d)$. Los pares nuevos representan los mismos enteros $x$ e $y$. Al aplicar las tres equivalencias a los nuevos representantes, la comparación de $u'=a'+d'$ con $v'=c'+b'$ vuelve a determinar cuál de las tres relaciones se cumple entre $x$ e $y$. Si las dos comparaciones dieran respuestas distintas, se cumplirían dos relaciones mutuamente excluyentes para los mismos enteros. Por tanto, la respuesta es independiente de ambos representantes.

**Procedimiento.** A partir de los cuatro naturales dados mediante el cero y el sucesor, calculamos las dos sumas por recursión y aplicamos el procedimiento finito de comparación de naturales. Las tres equivalencias justifican la respuesta en cada caso. ∎

**Ejemplo.** En este cálculo los numerales habituales abrevian los sucesores iterados de $0$. Así, $2=S(1)$, $3=S(2)$ y así sucesivamente.

Comparemos los enteros $x=[(0,5)]$ e $y=[(1,3)]$. Las sumas que debemos comparar son $0+3=3$ y $1+5=6$. Como $3<6$, obtenemos $x<_{\mathbb Z}y$.

Cambiemos a la vez los dos representantes. Tenemos

$$
\begin{aligned}
(0,5)&\sim_{\mathbb Z}(3,8)
  &&\text{porque }0+8=5+3,\\
(1,3)&\sim_{\mathbb Z}(7,9)
  &&\text{porque }1+9=3+7.
\end{aligned}
$$

Las sumas son ahora $3+9=12$ y $7+8=15$. Como $12<15$, volvemos a obtener $x<_{\mathbb Z}y$.

La distinción entre existencia y cálculo es importante aquí. En la demostración de la tricotomía usamos la existencia de representantes de las dos clases dadas. Para ejecutar la comparación debemos disponer de los dos pares de naturales en forma efectiva. La prueba no proporciona un algoritmo que extraiga un representante de una descripción conjuntista arbitraria de una clase.

*Consulta* · [orden entero](../otros/tratado-de-analisis-glosario.md#gl-orden-entero) · [orden total](../otros/tratado-de-analisis-glosario.md#gl-orden-total) · [orden estricto asociado](../otros/tratado-de-analisis-glosario.md#gl-orden-estricto) · [tricotomía](../otros/tratado-de-analisis-glosario.md#gl-tricotomia)

[Demostraciones de §2.9 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-9)
