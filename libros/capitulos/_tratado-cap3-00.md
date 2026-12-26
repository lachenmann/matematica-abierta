## 3.0. El problema de la división {#sec-ta-3-0}

En $\mathbb Z$ podemos resolver la ecuación $b+x=a$ cualesquiera que sean los enteros $a$ y $b$. ¿Qué ocurre si reemplazamos la suma por el producto? Al final del capítulo anterior vimos que la ecuación

$$
(1_{\mathbb Z}+1_{\mathbb Z})x=1_{\mathbb Z}
$$

carece de solución entera, aunque el coeficiente de $x$ es distinto de cero.

Buscamos un sistema numérico en el que la ecuación $bx=a$ tenga una única solución siempre que $b$ sea distinto de cero. Al tomar $a$ igual a la unidad obtendremos, en particular, el inverso multiplicativo de cada elemento no nulo. Queremos además que la copia de los enteros en el nuevo sistema conserve la suma, el producto y el orden.

Como en la construcción de los enteros, comenzaremos por guardar en un par los datos de la ecuación. Al escribir $(a,b)$ pondremos en primer lugar el valor que queremos alcanzar y en segundo lugar el factor que multiplica a $x$.

¿Cómo comparar los pares $(a,b)$ y $(c,d)$ cuando $b$ y $d$ son enteros no nulos? Multipliquemos ambos miembros de $bx=a$ por $d$ y ambos miembros de $dx=c$ por $b$. Obtenemos

$$
(bd)x=ad
\qquad\text{y}\qquad
(bd)x=bc.
$$

El coeficiente común $bd$ es distinto de cero porque en $\mathbb Z$ no hay divisores de cero. Las dos ecuaciones así obtenidas coinciden si y solo si $ad=bc$. Podemos comprobar esta igualdad en $\mathbb Z$ incluso cuando las ecuaciones de partida carecen de solución entera.

Tomaremos la igualdad de los productos cruzados como criterio para identificar pares. Primero probaremos que determina una relación de equivalencia. Después construiremos los racionales como clases de esa relación y definiremos las operaciones y el orden sobre las clases. La construcción prescinde del axioma de elección.
