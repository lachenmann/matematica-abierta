## 1.7. Balance estructural {#sec-ta-1-7}

Partimos de un conjunto inductivo y aislamos en él el menor conjunto inductivo. La independencia respecto del conjunto de partida nos permitió definir

$$
\mathbb N=\omega.
$$

En este conjunto, el cero y el sucesor satisfacen las propiedades de Peano. La inducción permite demostrar una propiedad de todos los naturales. La recursión permite definir una función en todos ellos a partir de un valor inicial y de una regla de paso. Por recursión en el segundo argumento definimos la suma y el producto. Por inducción demostramos sus leyes.

La suma tiene por elemento neutro al $0$ y el producto al $1=S(0)$. Ambas operaciones son asociativas y conmutativas. Para cualesquiera $a,b,c\in\mathbb N$ se cumple

$$
(a+b)+c=a+(b+c),\qquad a+b=b+a,
$$

$$
(ab)c=a(bc),\qquad ab=ba.
$$

La distributividad enlaza ambas operaciones mediante la igualdad

$$
a(b+c)=ab+ac.
$$

La suma nos dio también un orden total en el que todo subconjunto no vacío tiene mínimo. Para $m,n\in\mathbb N$,

$$
m\leq n\iff\bigl(\exists k\in\mathbb N\;(n=m+k)\bigr)\iff m\subseteq n,
$$

mientras que

$$
m<n\iff m\in n.
$$

Las leyes de la suma y del producto permiten calcular sin volver a la definición conjuntista de cada número. La representación de von Neumann deja ver, en cambio, por qué el segmento de los naturales estrictamente menores que $n$ es el propio $n$.
