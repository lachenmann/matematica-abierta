## 7.6. Qué hemos alcanzado {#sec-ta-7-6}

La operación que da el supremo ya estaba disponible antes de que definiéramos la suma o el producto de cortaduras. Es la unión de conjuntos. El trabajo de este capítulo ha consistido en averiguar cuándo esa unión sigue siendo un elemento del cuerpo y en reconocer en ella la menor de las cotas superiores. Si $\mathcal A\subseteq\mathbb R_D$ es no vacía y está acotada superiormente, tenemos

$$
\boxed{\sup_D\mathcal A=\bigcup\mathcal A.}
$$

Con las operaciones del capítulo 6 y el orden por inclusión, la estructura

$$
(\mathbb R_D,+_D,\cdot_D,0_D,1_D,\leq_D)
$$

es un cuerpo ordenado completo. Es, por ello, arquimediano. La aplicación $\iota_D$ conserva las operaciones y el orden, y entre dos cortaduras distintas, tomadas en orden creciente, hay siempre una sección racional. El par $(\mathbb R_D,\iota_D)$ es una completación ordenada de $\mathbb Q$.

**El supremo que faltaba en los racionales.** Volvamos a la pregunta de la primera sección. Cada $r\in S_2$ pertenece a $\alpha_2$. Por la clausura inferior, $\delta_r\subseteq\alpha_2$. En la otra dirección, sea $q\in\alpha_2$. Si $q<0$, entonces $q\in\delta_0$ y $0\in S_2$. Si $q\geq0$, como $\alpha_2$ carece de máximo, existe $r\in\alpha_2$ con $q<r$. Ese $r$ es positivo y satisface $r^2<2$, de modo que $r\in S_2$ y $q\in\delta_r$.

Hemos probado que la unión de las secciones de los elementos de $S_2$ es $\alpha_2$. Por [7.4.1](#sec-ta-7-4) y [7.5.7](#sec-ta-7-5),

$$
\boxed{\sup_D\iota_D[S_2]=\bigcup\iota_D[S_2]=\alpha_2=\sup_D E_2.}
$$

La familia de secciones racionales y el conjunto de todas las cortaduras no negativas cuyo cuadrado es menor que la imagen de dos tienen, pues, el mismo supremo.

**Dos demostraciones para una misma cortadura.** En el capítulo 5 describimos $\alpha_2$ mediante una condición sobre los racionales. En este capítulo tomamos el supremo de un conjunto de cortaduras y demostramos que ese supremo es precisamente $\alpha_2$. Cabe preguntarse si es posible comprobar la igualdad

$$
\boxed{\alpha_2^2=\iota_D(2_{\mathbb Q})}
$$

directamente a partir de la definición del producto. La demostración mediante la recurrencia de Pell sigue este camino. Veamos cómo se obtiene la igualdad sin recurrir a la propiedad del supremo.

Como $1\in\alpha_2$, la cortadura es positiva. Si $q\in\alpha_2^2$, existen racionales positivos $a,b\in\alpha_2$ tales que $q<ab$. El mayor de los dos, digamos $m$, pertenece a $\alpha_2$. Luego $q<ab\leq m^2<2$. Esto prueba una de las inclusiones.

Para la otra, dado un racional $q<2$, bastará encontrar un racional positivo $r$ tal que

$$
q<r^2<2.
$$

En efecto, $r$ pertenecerá a $\alpha_2$ y podrá usarse en ambos factores del producto. La dificultad está en conseguirlo por pequeña que sea la diferencia $2-q$.

Partamos de $(a_0,b_0)=(1,1)$ y formemos pares de naturales positivos mediante la recurrencia de Pell. Aplicamos el teorema de recursión [1.3.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-teorema-recursion-naturales) a $\mathbb N\times\mathbb N$ con la regla

$$
\begin{aligned}
a_{n+1}&=3a_n+4b_n,\\
b_{n+1}&=2a_n+3b_n.
\end{aligned}
$$

Los primeros cocientes son $1$, $7/5$ y $41/29$. ¿Qué tienen en común? Para efectuar las restas, tomemos las imágenes de los naturales en $\mathbb Q$ y conservemos las mismas letras. Al desarrollar los cuadrados obtenemos

$$
(3a+4b)^2-2(2a+3b)^2=a^2-2b^2.
$$

Como $a_0^2-2b_0^2=-1$, la inducción da $a_n^2+1=2b_n^2$. Por tanto, para $r_n=a_n/b_n$ conocemos exactamente la diferencia

$$
2-r_n^2=\frac{1}{b_n^2}.
$$

La recurrencia da $b_{n+1}\geq b_n+1$, de modo que $b_n\geq n+1$. Por la propiedad arquimediana de $\mathbb Q$ ([3.8.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-q-arquimediano)) podemos tomar $n>1/(2-q)$. Entonces $b_n^2\geq b_n>1/(2-q)$ y, en consecuencia,

$$
0<2-r_n^2<2-q.
$$

El racional $r_n$ cumple las dos desigualdades buscadas. Hemos demostrado así que todo $q<2$ pertenece a $\alpha_2^2$. La igualdad de las cortaduras queda probada por extensionalidad.

La primera demostración obtiene la raíz como la menor de las cotas superiores de $E_2$. La segunda exhibe los testigos racionales que exige la definición del producto. Por la unicidad de la raíz positiva, las dos vías conducen al mismo elemento de $\mathbb R_D$.

**De las cortaduras a las sucesiones.** La fórmula para $2-r_n^2$ permite plantear una pregunta nueva. Si trabajáramos únicamente en $\mathbb Q$, ¿cómo reconoceríamos que los términos de una sucesión se aproximan entre sí, aun cuando ningún racional sea su límite?

En el capítulo 8 estudiaremos ese problema. Después identificaremos dos sucesiones racionales de Cauchy cuando su diferencia tienda a cero y construiremos sobre las clases resultantes un segundo cuerpo ordenado completo, $\mathbb R_C$. La comparación final entre $\mathbb R_C$ y $\mathbb R_D$ deberá explicar por qué las dos construcciones concuerdan sobre cada racional y cómo se corresponden sus operaciones y sus órdenes.

**Nota de verificación.** El [cotejo de las declaraciones de Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/CIERRE-C07.md) distingue las dos justificaciones de la no vaciedad de la unión y detalla la [demostración mediante la recurrencia de Pell](https://github.com/lachenmann/tratado-analisis-lean/blob/main/TratadoAnalisis/Chapter7_0010/N05PositiveSquareUniqueness.lean). En [7.5.6](#sec-ta-7-5) la unicidad se demuestra en el cuerpo ordenado. La prueba formal la obtiene comparando las cortaduras positivas a partir de sus cuadrados. Ambas demostraciones establecen el mismo enunciado de existencia y unicidad.

[Continuar con el capítulo 8 · Sucesiones racionales y aproximación](tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md)
