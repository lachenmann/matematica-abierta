## 8.0. De las fronteras a los procesos de aproximación {#sec-ta-8-0}

Los racionales

$$
1,\quad \frac75,\quad \frac{41}{29},\quad \ldots
$$

se obtienen a partir de $(a_0,b_0)=(1,1)$ mediante la regla

$$
(a_{n+1},b_{n+1})=(3a_n+4b_n,\,2a_n+3b_n),
\qquad r_n=\frac{a_n}{b_n}.
$$

En el capítulo anterior empleamos estos cocientes para comparar cuadrados con $2$. Ahora queremos comparar los cocientes entre sí. ¿Qué podemos decir de la distancia entre $r_m$ y $r_n$ si ambos índices son grandes?

La respuesta se obtiene con aritmética racional. Al desarrollar los cuadrados vemos que $2b_n^2-a_n^2$ conserva su valor inicial, $1$. Además, $a_n\geq b_n\geq n+1$ por inducción. En efecto, $a_{n+1}-b_{n+1}=a_n+b_n$ y $b_{n+1}\geq b_n+1$. Por tanto, $r_n\geq1$ y

$$
2-r_n^2=\frac{1}{b_n^2}.
$$

Si $m,n\geq N$, los dos cuadrados pertenecen al intervalo racional de extremos $2-1/(N+1)^2$ y $2$. Al factorizar su diferencia obtenemos

$$
|r_m-r_n|
=\frac{|r_m^2-r_n^2|}{r_m+r_n}
\leq\frac{1}{2(N+1)^2}.
$$

Aquí y en lo sucesivo, cuando un natural intervenga en una operación racional entenderemos que se ha tomado su imagen por la incrustación $\nu$. Dada una tolerancia racional $\varepsilon>0$, basta tomar $N>1/\varepsilon$ para que la última cota sea menor que $\varepsilon$. El mismo índice sirve para **todos** los pares $m,n\geq N$.

Este cálculo anticipa la condición de Cauchy. La estimación solo menciona términos racionales y sus índices. Queda por averiguar si de ella se sigue que los términos se aproximan a un racional fijo. Resolveremos la cuestión mediante la bisección del intervalo de extremos $1$ y $2$.

En este capítulo todas las demostraciones se apoyan en los capítulos 0 a 4. La construcción de Dedekind motiva la pregunta. La segunda construcción de los reales podrá leerse independientemente de la primera.
