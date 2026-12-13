# Valor absoluto · Resoluciones y plan de animación

### Ejercicio 1

Encontrar los números reales que satisfacen

$$
\left|\frac{x^2-4x+3}{x^2+4x}\right|<1.
$$

La solución es $x\in(3/8,+\infty)$. El denominador se anula en $-4$ y en $0$. El punto $3/8$ queda fuera porque allí el cociente vale uno.

### Dos soluciones para la inecuación

Sean $A=x^2-4x+3$, $B=x^2+4x$ y $R=A/B$, con $x\ne-4,0$.

**Por cuadrados.** Como $|B|>0$, la desigualdad equivale a $|A|<|B|$. Ambos miembros son no negativos, así que podemos comparar sus cuadrados.

$$
B^2-A^2=(B-A)(B+A)=(8x-3)(2x^2+3)>0.
$$

El factor $2x^2+3$ es siempre positivo. Queda $8x-3>0$, es decir, $x>3/8$.

**Por dos desigualdades.** La condición $|R|<1$ equivale a $-1<R<1$. En la cota inferior, restar $-1$ da $R+1>0$. En la superior, restar $1$ da $R-1<0$. Al multiplicar esta última por $-1$ se invierte el sentido y se obtiene $1-R>0$.

$$
R+1=\frac{2x^2+3}{x(x+4)}>0
\quad\Longleftrightarrow\quad
x\in(-\infty,-4)\cup(0,+\infty).
$$

En esos dos intervalos el denominador es positivo. Podemos resolver la otra condición dentro de ellos.

$$
R-1=\frac{3-8x}{x(x+4)}<0
\quad\Longleftrightarrow\quad
3-8x<0
\quad\Longleftrightarrow\quad
x>\frac38.
$$

Al tomar la intersección queda $(3/8,+\infty)$. Para comprobar el signo, basta ensayar $x=1$. En ese punto $R=0$ y $R-1=-1<0$.

### Ejercicio 2

Demostrar que, para todo $x\in\mathbb R$,

$$
|x-1|+|x-2|+|x-3|\ge 2.
$$

Los términos extremos suman al menos dos por la desigualdad triangular. La igualdad en la expresión completa se alcanza únicamente en $x=2$.

## Recorrido

Duración de 09:57. Vídeo en 1920 × 1080, con 15 capítulos y 184 subtítulos activables en español.

| Inicio | Escena | Contenido |
|---|---|---|
| 00:00 | IntroMA | Matemática Abierta |
| 00:07 | P01 | Introducción sobre el álgebra escolar y los dos enunciados |
| 00:39 | P02 | Ejercicio 1 · Dominio y signo del denominador |
| 01:29 | P03 | Reducción a una comparación de cuadrados |
| 02:16 | P04 | Diferencia de cuadrados |
| 02:43 | P05 | Cálculo de los dos factores |
| 03:25 | P06 | Positividad del segundo factor y despeje |
| 03:56 | P07 | Representación del intervalo solución y comprobación |
| 04:41 | P08 | Ejercicio 1 · Las dos desigualdades y el cambio de signo |
| 05:27 | P09 | Suma de uno y tabla de signos del denominador |
| 06:14 | P10 | Resta de uno e intersección de las dos condiciones |
| 07:09 | P11 | Ejercicio 2 · Distancias variables en la recta |
| 08:02 | P12 | Aplicación de la desigualdad triangular |
| 08:48 | P13 | El término central y el caso de igualdad |
| 09:34 | P14 | Recapitulación |
