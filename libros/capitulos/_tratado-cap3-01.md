## 3.1. Lemas enteros preparatorios {#sec-ta-3-1}

Para deshacer la multiplicación de una igualdad por un entero basta que el factor sea distinto de cero. Para hacer lo mismo con una desigualdad y conservar su sentido, usaremos un factor positivo. Veamos de dónde procede esta diferencia.

### Lema 3.1.1 — Cancelación multiplicativa en $\mathbb Z$ {#ta-cancelacion-multiplicativa-enteros}

Sean $r,x,y\in\mathbb Z$. Si $r\neq 0_{\mathbb Z}$ y $rx=ry$, entonces $x=y$.

**Demostración.**

Primero observemos que

$$
r0_{\mathbb Z}
=r(0_{\mathbb Z}+0_{\mathbb Z})
=r0_{\mathbb Z}+r0_{\mathbb Z}.
$$

Al sumar a ambos miembros el opuesto de $r0_{\mathbb Z}$ obtenemos $r0_{\mathbb Z}=0_{\mathbb Z}$. Ahora usamos la distributividad y la hipótesis $rx=ry$ para calcular

$$
\begin{aligned}
r(x-y)&=rx+r(-y)\\
      &=ry+r(-y)\\
      &=r(y+(-y))\\
      &=r0_{\mathbb Z}=0_{\mathbb Z}.
\end{aligned}
$$

El anillo $\mathbb Z$ es un dominio de integridad ([Teorema 2.8.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-dominio-integridad-enteros)). En particular, por la proposición 2.8.3, al menos uno de los dos factores debe ser cero. Como el primer factor $r$ es distinto de cero, $x-y=0_{\mathbb Z}$. Sumando $y$ a ambos miembros obtenemos $x=y$. ∎

### Lema 3.1.2 — Invariancia del orden entero por traslación {#ta-invariancia-orden-traslacion-enteros}

Para cualesquiera $x,y,z\in\mathbb Z$,

$$
\boxed{
x\leq_{\mathbb Z}y
\iff
x+z\leq_{\mathbb Z}y+z.
}
$$

**Demostración.**

Si $x\leq_{\mathbb Z}y$, por [Proposición 2.9.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-compatible) podemos sumar $z$ a ambos miembros y obtener $x+z\leq_{\mathbb Z}y+z$.

Recíprocamente, si $x+z\leq_{\mathbb Z}y+z$, la misma propiedad permite sumar $-z$ a ambos miembros. Así,

$$
(x+z)+(-z)\leq_{\mathbb Z}(y+z)+(-z).
$$

Por asociatividad, en cada miembro aparece la suma $z+(-z)=0_{\mathbb Z}$. Queda $x\leq_{\mathbb Z}y$. ∎

### Lema 3.1.3 — Escalamiento por un entero positivo {#ta-escalamiento-entero-positivo}

Sean $x,y,r\in\mathbb Z$ con $0_{\mathbb Z}<_{\mathbb Z}r$. Entonces

$$
\boxed{
x\leq_{\mathbb Z}y
\iff
xr\leq_{\mathbb Z}yr.
}
$$

**Demostración.**

La hipótesis de positividad proporciona dos datos. Tenemos $0_{\mathbb Z}\leq_{\mathbb Z}r$ y $r\neq0_{\mathbb Z}$.

Por el primero, si $x\leq_{\mathbb Z}y$, la compatibilidad del orden con el producto ([Proposición 2.9.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-compatible)) da $xr\leq_{\mathbb Z}yr$.

Supongamos ahora que $xr\leq_{\mathbb Z}yr$. Por el teorema [2.9.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-total), el orden entero es total. Por tanto, $x\leq_{\mathbb Z}y$ o $y\leq_{\mathbb Z}x$. En el primer caso ya tenemos la conclusión. En el segundo, al multiplicar por $r$ obtenemos

$$
yr\leq_{\mathbb Z}xr.
$$

Las dos desigualdades dan $xr=yr$ por antisimetría. Por conmutatividad, $rx=ry$. Aquí interviene el segundo dato. Como $r\neq0_{\mathbb Z}$, por [Lema 3.1.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-cancelacion-multiplicativa-enteros) podemos cancelar $r$. Así, $x=y$ y, en particular, $x\leq_{\mathbb Z}y$. ∎

### Lema 3.1.4 — Producto de enteros positivos {#ta-producto-enteros-positivos}

Sean $x,y\in\mathbb Z$. Si $0_{\mathbb Z}<_{\mathbb Z}x$ y $0_{\mathbb Z}<_{\mathbb Z}y$, entonces

$$
0_{\mathbb Z}<_{\mathbb Z}xy.
$$

**Demostración.**

Por distributividad,

$$
0_{\mathbb Z}y
=(0_{\mathbb Z}+0_{\mathbb Z})y
=0_{\mathbb Z}y+0_{\mathbb Z}y.
$$

Al sumar a ambos miembros el opuesto de $0_{\mathbb Z}y$ obtenemos $0_{\mathbb Z}y=0_{\mathbb Z}$.

Como $0_{\mathbb Z}\leq_{\mathbb Z}y$, por [Proposición 2.9.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-orden-entero-compatible) podemos multiplicar $0_{\mathbb Z}\leq_{\mathbb Z}x$ por $y$ y obtener

$$
0_{\mathbb Z}=0_{\mathbb Z}y\leq_{\mathbb Z}xy.
$$

Además, $x$ e $y$ son distintos de cero. Por la ausencia de divisores de cero ([Proposición 2.8.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-ausencia-divisores-cero-enteros)), $xy\neq0_{\mathbb Z}$. Esto prueba que la desigualdad es estricta. ∎

### Notación 3.1.5 — Enteros no nulos {#ta-enteros-no-nulos}

Escribiremos

$$
\mathbb Z_{\neq0}
:=
\{b\in\mathbb Z:b\neq0_{\mathbb Z}\}.
$$

Este conjunto se obtiene por separación en $\mathbb Z$.

### Definición 3.1.6 — Conjunto de representantes racionales {#ta-conjunto-representantes-racionales}

Definimos

$$
\boxed{
D_{\mathbb Q}
:=
\mathbb Z\times\mathbb Z_{\neq0}.
}
$$

Llamaremos representante fraccionario a cada elemento $(a,b)$ de $D_{\mathbb Q}$. El primer componente puede ser cualquier entero, incluido el cero. El segundo puede ser positivo o negativo, pero debe ser distinto de cero.

### Notación 3.1.7 — Cuadrado {#ta-notacion-cuadrado}

En todo sistema numérico en el que ya hayamos definido el producto, escribiremos

$$
\boxed{x^2:=x\cdot x.}
$$

Para formar el cuadrado de $x$ basta multiplicar $x$ por sí mismo. Definiremos las potencias de exponente natural más adelante.

*Consulta* · [cancelación multiplicativa](../otros/tratado-de-analisis-glosario.md#gl-cancelacion-multiplicativa) · [enteros no nulos](../otros/tratado-de-analisis-glosario.md#gl-enteros-no-nulos) · [conjunto de representantes racionales](../otros/tratado-de-analisis-glosario.md#gl-conjunto-representantes-racionales) · [representante fraccionario](../otros/tratado-de-analisis-glosario.md#gl-representante-fraccionario)

[Demostraciones de §3.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-1)
