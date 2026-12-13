# Tres inecuaciones con valor absoluto

En cada ejercicio buscamos todos los valores reales de $x$. Para conservar las soluciones en ambos sentidos, anotaremos junto a cada transformación las condiciones que la hacen reversible.

## 1. Un factor que desaparece

$$
\left|\frac{x^2-x-6}{x^2-4}\right|\le 2.
$$

El denominador se anula en $-2$ y en $2$. En el dominio $D=\mathbb R\setminus\{-2,2\}$ podemos cancelar $x+2$ y multiplicar por $|x-2|>0$. Obtenemos

$$
\left|\frac{(x-3)(x+2)}{(x-2)(x+2)}\right|\le 2
\quad\Longleftrightarrow\quad
|x-3|\le 2|x-2|.
$$

Ambos miembros son no negativos. Al comparar sus cuadrados y factorizar la diferencia resulta

$$
4(x-2)^2-(x-3)^2
=\bigl[2(x-2)-(x-3)\bigr]\bigl[2(x-2)+(x-3)\bigr]
=(x-1)(3x-7)\ge 0.
$$

El producto es negativo entre $1$ y $7/3$ y positivo fuera del intervalo cerrado que determinan esas raíces. El valor $2$ ya ha quedado descartado. En cambio, $-2$ satisface la desigualdad polinómica y hay que retirarlo al volver al dominio original. Por tanto,

$$
\boxed{S_1=(-\infty,-2)\cup(-2,1]\cup[7/3,+\infty).}
$$

En $1$ y en $7/3$, el cociente original vale $2$ y $-2$, respectivamente. En $-2$, la fracción simplificada valdría $5/4$, pero la original adopta la forma $0/0$.

## 2. Dos sumandos recíprocos

$$
\left|\frac{x-1}{x+1}\right|+
\left|\frac{x+1}{x-1}\right|\le\frac52.
$$

Excluidos $-1$ y $1$, el primer sumando $t$ es positivo y el segundo vale $1/t$. Como $2t>0$,

$$
t+\frac1t\le\frac52
\quad\Longleftrightarrow\quad
(2t-1)(t-2)\le 0
\quad\Longleftrightarrow\quad
\frac12\le t\le 2.
$$

Al cambiar $x$ por $-x$ los sumandos intercambian sus lugares. Basta, pues, estudiar $x\ge 0$. En esta semirrecta $|x-1|\le x+1$, de modo que $t\le 1$. Solo queda imponer la cota inferior,

$$
2|x-1|\ge x+1
\quad\Longleftrightarrow\quad
2(x-1)\ge x+1\quad\text{o}\quad 2(x-1)\le -(x+1).
$$

La primera posibilidad da $x\ge 3$ y la segunda, $0\le x\le 1/3$. Al reflejar estos conjuntos respecto del origen obtenemos

$$
\boxed{S_2=(-\infty,-3]\cup[-1/3,1/3]\cup[3,+\infty).}
$$

Tanto en $1/3$ como en $3$, el primer sumando vale $1/2$ y el segundo vale $2$. En los extremos negativos se invierte el orden. Una comprobación independiente consiste en reducir la suma a $2(x^2+1)/|x^2-1|$. La condición $4(x^2+1)\le 5|x^2-1|$ conduce a $9x^2\le 1$ si $x^2<1$ y a $x^2\ge 9$ si $x^2>1$.

## 3. La condición previa al segundo cuadrado

$$
\sqrt{x+1}+\sqrt{5-x}\le |x-2|.
$$

Los radicandos exigen $-1\le x\le 5$. Tomemos $u=x-2$, con $|u|\le 3$. Puesto que ambos miembros son no negativos,

$$
\sqrt{3+u}+\sqrt{3-u}\le |u|
\quad\Longleftrightarrow\quad
2\sqrt{9-u^2}\le u^2-6.
$$

Para que esta última desigualdad se cumpla es necesario que $u^2\ge 6$. Con esa condición podemos volver a elevar al cuadrado y conservar la equivalencia,

$$
4(9-u^2)\le (u^2-6)^2
\quad\Longleftrightarrow\quad
u^2(u^2-8)\ge 0.
$$

Si olvidáramos la condición de signo, aceptaríamos $u=0$, es decir, $x=2$. La inecuación inicial daría entonces $2\sqrt3\le 0$. Como $6\le u^2\le 9$, podemos dividir por $u^2$ y obtenemos $8\le u^2\le 9$. Por tanto, $2\sqrt2\le |x-2|\le 3$ y

$$
\boxed{S_3=[-1,2-2\sqrt2]\cup[2+2\sqrt2,5].}
$$

En $-1$ y en $5$ queda $\sqrt6<3$. En los dos extremos interiores los radicandos son, en un orden u otro,

$$
3+2\sqrt2=(\sqrt2+1)^2,\qquad
3-2\sqrt2=(\sqrt2-1)^2.
$$

Como $\sqrt2>1$, las raíces suman $(\sqrt2+1)+(\sqrt2-1)=2\sqrt2$, exactamente la distancia de cada extremo interior a $2$.
