## 5.8. Hacia la aritmética de las cortaduras {#sec-ta-5-8}

¿Qué debería ser la suma de dos cortaduras $\alpha$ y $\beta$? Si ambas son secciones racionales, conocemos de antemano el resultado que buscamos. La suma de $\delta_p$ y $\delta_q$ tendrá que ser $\delta_{p+q}$. Pero esta regla deja sin definir, por ejemplo, la suma de $\alpha_2$ consigo misma.

Hay una operación que podemos ensayar con cualquier par de cortaduras. Formemos todas las sumas de un racional de la primera y uno de la segunda. Obtenemos el conjunto

$$
\{a+b:a\in\alpha,\ b\in\beta\}.
$$

Habrá que demostrar que este conjunto vuelve a ser una cortadura y que para dos secciones racionales da precisamente el resultado previsto.

El problema del opuesto muestra por qué hace falta comprobar las cuatro condiciones. Tomemos la sección $\delta_0$, formada por los racionales negativos. Al cambiar el signo de todos sus elementos obtenemos los racionales positivos. Ese conjunto contiene a $1$ y deja fuera a $0$, de modo que falla la clausura inferior. Si reflejamos respecto de cero los racionales del complemento de $\delta_0$, obtenemos todos los racionales menores o iguales que cero. Ahora la clausura inferior se cumple, pero el conjunto tiene un máximo. ¿Cómo excluir el máximo cuando lo haya sin suponer que la frontera sea racional?

Comencemos por la suma. Al elegir el cero y los opuestos tendremos que entender qué ocurre en el borde de cada cortadura. El producto nos obligará a considerar también los signos, y al construir los inversos excluiremos el cero. Para que la nueva aritmética prolongue la que ya conocemos, junto con las leyes de cuerpo ordenado tendremos que verificar las identidades

$$
\begin{aligned}
\iota_D(p+q)&=\iota_D(p)+_D\iota_D(q),\\
\iota_D(pq)&=\iota_D(p)\cdot_D\iota_D(q),\\
\iota_D(0_{\mathbb Q})&=0_D,\\
\iota_D(1_{\mathbb Q})&=1_D.
\end{aligned}
$$

Entonces sabremos que $\iota_D$ es una incrustación de cuerpos ordenados. Quedará para el capítulo 7 la pregunta que motivó la construcción. ¿Tiene supremo en $\mathbb R_D$ todo conjunto no vacío de cortaduras que esté acotado superiormente?
