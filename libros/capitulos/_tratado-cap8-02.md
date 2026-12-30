## 8.2. Distancia racional y valor absoluto {#sec-ta-8-2}

La diferencia $x-y$ cambia de signo si intercambiamos los dos racionales. Su valor absoluto conserva la misma magnitud en ambos órdenes. Como $\mathbb Q$ es un cuerpo ordenado (4.1.4), podemos aplicar la definición de valor absoluto de 4.2.1.

### Definición 8.2.1 — Distancia racional {#ta-i-8-2-1}

Definimos la distancia racional como la función

$$
\boxed{
d_{\mathbb Q}:\mathbb Q\times\mathbb Q\longrightarrow\mathbb Q
}
$$

dada por

$$
\boxed{
d_{\mathbb Q}(x,y):=|x-y|.
}
$$

Construyamos el grafo de la distancia mediante la regla de 0.6.3 bis.

$$
G_{d_{\mathbb Q}}
:=
\left\{
\left\langle\langle x,y\rangle,r\right\rangle
\in(\mathbb Q\times\mathbb Q)\times\mathbb Q:
r=|x-y|
\right\}.
$$

El conjunto ambiente existe por 0.3.7, y el subconjunto indicado existe por separación. Para cada $(x,y)\in\mathbb Q\times\mathbb Q$, la sustracción racional determina un único $x-y\in\mathbb Q$, y el valor absoluto determina un único $|x-y|\in\mathbb Q$. Por 0.6.1, el grafo anterior determina una función con dominio $\mathbb Q\times\mathbb Q$ y codominio $\mathbb Q$.

Aunque el codominio declarado sea $\mathbb Q$, veremos inmediatamente que sus valores son siempre no negativos.

El grafo de la distancia se reconoce sin elegir valores auxiliares. El par $((p,q),r)$ le pertenece si y solo si $r=|p-q|$. La resta racional y el valor absoluto determinan sucesivamente un único valor.

### Proposición 8.2.2 — Propiedades fundamentales de la distancia racional {#ta-i-8-2-2}

Para cualesquiera $x,y,z\in\mathbb Q$:

1. no negatividad:
   $$
   0\leq d_{\mathbb Q}(x,y);
   $$
2. separación de puntos:
   $$
   d_{\mathbb Q}(x,y)=0
   \iff
   x=y;
   $$
3. simetría:
   $$
   d_{\mathbb Q}(x,y)=d_{\mathbb Q}(y,x);
   $$
4. desigualdad triangular:
   $$
   d_{\mathbb Q}(x,z)
   \leq
   d_{\mathbb Q}(x,y)+d_{\mathbb Q}(y,z);
   $$
5. invariancia por traslación:
   $$
   d_{\mathbb Q}(x+z,y+z)
   =
   d_{\mathbb Q}(x,y).
   $$

**Demostración.**

La no negatividad se obtiene al aplicar 4.2.2(1) a $x-y$:

$$
d_{\mathbb Q}(x,y)=|x-y|\geq0.
$$

Para la separación de puntos, 4.2.2(2) da

$$
|x-y|=0
\iff
x-y=0.
$$

Por las leyes del grupo aditivo racional (3.3.8),

$$
x-y=0
\iff
x=y.
$$

Luego

$$
d_{\mathbb Q}(x,y)=0
\iff
x=y.
$$

Para la simetría, las leyes aditivas dan

$$
x-y=-(y-x),
$$

y 4.2.2(3) implica

$$
|x-y|
=
|-(y-x)|
=
|y-x|.
$$

Por tanto

$$
d_{\mathbb Q}(x,y)=d_{\mathbb Q}(y,x).
$$

Para la desigualdad triangular, observamos que

$$
x-z=(x-y)+(y-z).
$$

Aplicando 4.2.3,

$$
|x-z|
\leq
|x-y|+|y-z|,
$$

es decir,

$$
d_{\mathbb Q}(x,z)
\leq
 d_{\mathbb Q}(x,y)+d_{\mathbb Q}(y,z).
$$

Finalmente,

$$
(x+z)-(y+z)=x-y
$$

por las leyes del grupo aditivo. En consecuencia,

$$
d_{\mathbb Q}(x+z,y+z)
=
|(x+z)-(y+z)|
=
|x-y|
=
d_{\mathbb Q}(x,y).
$$

Quedan demostradas las cinco propiedades. ∎

> Las cuatro primeras propiedades son precisamente las que más adelante permitirían reconocer a $d_{\mathbb Q}$ como una métrica. No necesitamos todavía desarrollar la teoría abstracta de espacios métricos; para la construcción de Cauchy basta trabajar directamente con estas propiedades racionales.

### Proposición 8.2.3 — Caracterización $\varepsilon$-local de la distancia racional {#ta-i-8-2-3}

Sean $x,y,\varepsilon\in\mathbb Q$ con

$$
0<\varepsilon.
$$

Entonces son equivalentes las condiciones

$$
\boxed{
d_{\mathbb Q}(x,y)<\varepsilon,
}
$$

$$
\boxed{
-\varepsilon<x-y<\varepsilon,
}
$$

y

$$
\boxed{
y-\varepsilon<x<y+\varepsilon.
}
$$

**Demostración.**

Escribamos

$$
t:=x-y.
$$

Supongamos primero

$$
|t|<\varepsilon.
$$

Por 4.2.2(4),

$$
-|t|\leq t\leq|t|.
$$

De $|t|<\varepsilon$, al invertir el orden mediante opuestos, obtenemos

$$
-\varepsilon<-|t|.
$$

Por transitividad,

$$
-\varepsilon<t<\varepsilon.
$$

Recíprocamente, supongamos

$$
-\varepsilon<t<\varepsilon.
$$

Por la tricotomía racional (3.7.6), $0\leq t$ o $t<0$.

Si $0\leq t$, la definición de valor absoluto da $|t|=t$, y por hipótesis

$$
|t|=t<\varepsilon.
$$

Si $t<0$, entonces $|t|=-t$. De

$$
-\varepsilon<t
$$

sumamos $\varepsilon-t$ a ambos lados, usando la invariancia estricta por traslación de 4.1.3(8), y obtenemos

$$
-t<\varepsilon.
$$

Por tanto también en este caso

$$
|t|<\varepsilon.
$$

Hemos demostrado

$$
|x-y|<\varepsilon
\iff
-\varepsilon<x-y<\varepsilon.
$$

Finalmente, por 4.1.3(8), sumar $y$ en cada desigualdad produce

$$
-\varepsilon<x-y
\iff
y-\varepsilon<x,
$$

y

$$
x-y<\varepsilon
\iff
x<y+\varepsilon.
$$

Así

$$
-\varepsilon<x-y<\varepsilon
\iff
y-\varepsilon<x<y+\varepsilon.
$$

Las tres condiciones son equivalentes. ∎

*Consulta* · [valor absoluto](../otros/tratado-de-analisis-glosario.md#gl-valor-absoluto)

[Demostraciones de §8.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-2)
