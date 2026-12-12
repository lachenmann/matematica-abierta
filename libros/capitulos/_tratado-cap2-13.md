## 2.13. Hacia los números racionales {#sec-ta-2-13}

Hemos resuelto la ecuación aditiva $x+y=z$ para cualquier par de enteros dados $x$ y $z$. ¿Qué ocurre si reemplazamos la suma por el producto y exigimos que el factor conocido sea distinto de cero?

Consideremos la ecuación

$$
(1_{\mathbb Z}+1_{\mathbb Z})x=1_{\mathbb Z}.
$$

El factor conocido es distinto de cero. En efecto, $1_{\mathbb Z}+1_{\mathbb Z}=\iota(1+1)$ y $1+1\neq0$ por la propiedad de la suma nula. La inyectividad de $\iota$ y la igualdad $\iota(0)=0_{\mathbb Z}$ dan la afirmación.

Por distributividad, el miembro izquierdo es $x+x$. Veamos por qué ningún entero sumado consigo mismo puede dar la unidad.

Si $x=0_{\mathbb Z}$, la suma es cero y, por tanto, distinta de la unidad. Si $x=-\iota(n)$, entonces $x+x=[(0,n+n)]=-\iota(n+n)$. Esta clase tampoco puede ser $\iota(1)$, pues la igualdad exigiría $1+(n+n)=0$ en los naturales.

Queda el caso $x=\iota(n)$ con $n\neq0$. Por la preservación de la suma y la inyectividad de $\iota$, tendríamos $n+n=1$. Escribamos $n=S(k)$. La ecuación recursiva de la suma daría

$$
S(n+k)=n+S(k)=n+n=1=S(0).
$$

Por la inyectividad del sucesor, $n+k=0$. La propiedad de la suma nula implicaría $n=0$, contradicción. La forma normal agota los casos.

En el capítulo siguiente buscaremos un sistema en el que la ecuación $bx=a$ tenga solución para todo $b\neq0_{\mathbb Z}$. Un par de enteros $(a,b)$ con $b\neq0_{\mathbb Z}$ representará la solución buscada. Si otro par $(c,d)$ representa la misma solución, las igualdades $bx=a$ y $dx=c$ sugieren la condición

$$
ad=bc.
$$

Podemos comparar estos dos productos en $\mathbb Z$ antes de disponer de la división. A partir de esta condición construiremos el conjunto $\mathbb Q$ de los números racionales.

[Continuar con el capítulo 3 · Los números racionales](tratado-de-analisis-capitulo-3-los-numeros-racionales.md)
