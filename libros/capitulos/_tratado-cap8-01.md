## 8.1. Sucesiones en $\mathbb Q$ {#sec-ta-8-1}

### Definición 8.1.1 — Sucesión racional {#ta-i-8-1-1}

Una sucesión racional es una función

$$
q:\mathbb N\longrightarrow\mathbb Q.
$$

El conjunto de todas las sucesiones racionales es, por tanto,

$$
\boxed{\mathbb Q^{\mathbb N}}.
$$

Su existencia como conjunto es una instancia de 0.6.12.

Como una sucesión es en particular una familia indexada, la notación general ya establecida en 0.6.16 se especializa a

$$
q=(q_n)_{n\in\mathbb N},
\qquad
q_n:=q(n).
$$

Conviene distinguir la función $q$, su valor $q_n$ y su imagen $q[\mathbb N]$. Consideremos, por ejemplo,

$$
u=(1,0,0,0,\ldots),\qquad v=(0,1,0,1,\ldots).
$$

La imagen de ambas es $\{0,1\}$. Sin embargo, desde el índice $1$ todos los términos de $u$ valen cero, mientras que en $v$ aparece un uno después de cualquier índice dado. La imagen por sí sola no permite recuperar este dato.

Una sucesión queda determinada por su grafo y por los dos conjuntos fijados como dominio y codominio. Cuando además dispongamos de un procedimiento que, dado $n$, calcule un representante racional de $q_n$, diremos que contamos con un evaluador de sus términos.

### Proposición 8.1.2 — Criterio término a término para la igualdad de sucesiones {#ta-i-8-1-2}

Sean

$$
a=(a_n)_{n\in\mathbb N},
\qquad
b=(b_n)_{n\in\mathbb N}
$$

sucesiones racionales. Entonces

$$
\boxed{
a=b
\iff
\forall n\in\mathbb N,\;a_n=b_n.
}
$$

**Demostración.**

Si $a=b$, la sustitución de iguales da $a(n)=b(n)$ para cada $n\in\mathbb N$. Recíprocamente, supongamos que los términos coinciden en todo índice. Para $n\in\mathbb N$ y $r\in\mathbb Q$ se tiene

$$
\langle n,r\rangle\in G_a
\iff r=a_n
\iff r=b_n
\iff \langle n,r\rangle\in G_b.
$$

Como los dos grafos están contenidos en $\mathbb N\times\mathbb Q$, son iguales por extensionalidad (0.2.4). También coinciden los dominios y los codominios. El criterio 0.6.3 da $a=b$. ∎

### Definición 8.1.3 — Operaciones puntuales sobre sucesiones racionales {#ta-i-8-1-3}

Sean

$$
a=(a_n)_{n\in\mathbb N},
\qquad
b=(b_n)_{n\in\mathbb N}
$$

sucesiones racionales.

Definiremos su suma término a término mediante

$$
\boxed{
(a+b)_n:=a_n+b_n
}
\qquad(n\in\mathbb N).
$$

Para justificar esta definición construiremos primero el grafo de la sucesión suma y luego el de la operación de sumar sucesiones.

Para $a,b\in\mathbb Q^{\mathbb N}$, consideremos

$$
G_{a+b}
:=
\left\{
\langle n,r\rangle\in\mathbb N\times\mathbb Q:
r=a_n+b_n
\right\}.
$$

El conjunto $G_{a+b}$ existe por separación. Para cada $n\in\mathbb N$, los términos $a_n,b_n$ pertenecen a $\mathbb Q$, y como la suma racional ya es una función

$$
+_{\mathbb Q}:
\mathbb Q\times\mathbb Q
\longrightarrow
\mathbb Q,
$$

existe un único $r\in\mathbb Q$ tal que

$$
r=a_n+b_n.
$$

Por 0.6.1, $G_{a+b}$ es por tanto el grafo de una función

$$
a+b:\mathbb N\longrightarrow\mathbb Q.
$$

Así $a+b\in\mathbb Q^{\mathbb N}$.

Definimos del mismo modo el opuesto y el producto.

$$
\boxed{
(-a)_n:=-a_n,
}
$$

$$
\boxed{
(ab)_n:=a_nb_n.
}
$$

Definimos la sustracción mediante

$$
\boxed{
a-b:=a+(-b),
}
$$

y satisface

$$
\boxed{
(a-b)_n=a_n-b_n.
}
$$

Pasemos al segundo grafo. Sus argumentos son pares de sucesiones y sus valores son sucesiones.

En efecto, para la suma consideremos

$$
\mathcal G_+
:=
\left\{
\left\langle
\langle a,b\rangle,c
\right\rangle
\in
\bigl(
\mathbb Q^{\mathbb N}\times\mathbb Q^{\mathbb N}
\bigr)
\times
\mathbb Q^{\mathbb N}
:
\forall n\in\mathbb N,\;
c_n=a_n+b_n
\right\}.
$$

Este conjunto existe por separación. La construcción anterior garantiza la existencia de $c$ para cada par $(a,b)$, y 8.1.2 garantiza su unicidad. Por consiguiente, $\mathcal G_+$ es el grafo de una función

$$
+_{\mathrm{seq}}:
\mathbb Q^{\mathbb N}\times\mathbb Q^{\mathbb N}
\longrightarrow
\mathbb Q^{\mathbb N}.
$$

De manera idéntica obtenemos

$$
-_{\mathrm{seq}}:
\mathbb Q^{\mathbb N}
\longrightarrow
\mathbb Q^{\mathbb N}
$$

y

$$
\cdot_{\mathrm{seq}}:
\mathbb Q^{\mathbb N}\times\mathbb Q^{\mathbb N}
\longrightarrow
\mathbb Q^{\mathbb N}.
$$

Para la resta, la regla $(a,b)\mapsto a+(-b)$ determina un único valor en $\mathbb Q^{\mathbb N}$ para cada par. Su grafo se obtiene por la misma separación (0.6.3 bis).

Cuando los argumentos indiquen la operación omitiremos los subíndices `seq` y escribiremos simplemente

$$
a+b,
\qquad
-a,
\qquad
a-b,
\qquad
ab.
$$

> **Nota fundacional.** Ninguna de estas construcciones utiliza el axioma de elección. Para cada índice, el valor correspondiente está determinado de manera única por una operación racional ya construida; los grafos se obtienen por separación dentro de conjuntos ambientes previamente existentes.

### Definición 8.1.4 — Sucesiones constantes {#ta-i-8-1-4}

Sea $c\in\mathbb Q$. Definimos la sucesión constante de valor $c$ por

$$
\boxed{
\underline c:\mathbb N\longrightarrow\mathbb Q,
\qquad
\underline c_n:=c
\quad
\text{para todo }n\in\mathbb N.
}
$$

Concretamente, su grafo es

$$
G_{\underline c}
:=
\{
\langle n,r\rangle\in
\mathbb N\times\mathbb Q:
r=c
\}.
$$

Este conjunto existe por separación y contiene para cada $n\in\mathbb N$ exactamente un par cuyo primer componente es $n$. Por tanto determina una función $\mathbb N\to\mathbb Q$.

La asignación

$$
\kappa:\mathbb Q\longrightarrow\mathbb Q^{\mathbb N},
\qquad
\kappa(c):=\underline c,
$$

también es una función por 0.6.3 bis. Su grafo se obtiene por separación dentro de

$$
\mathbb Q\times\mathbb Q^{\mathbb N},
$$

y la unicidad de la sucesión cuyos términos son todos iguales a $c$ se sigue de 8.1.2.

En particular, $c\in\mathbb Q$ y $\kappa(c)\in\mathbb Q^{\mathbb N}$. Conservaremos la notación $\underline c$ para indicar en qué conjunto efectuamos las operaciones.

### Proposición 8.1.5 — Compatibilidad de las sucesiones constantes con las operaciones puntuales {#ta-i-8-1-5}

Para cualesquiera $c,d\in\mathbb Q$,

$$
\boxed{
\underline c+\underline d
=
\underline{c+d},
}
$$

$$
\boxed{
-\underline c
=
\underline{-c},
}
$$

$$
\boxed{
\underline c-\underline d
=
\underline{c-d},
}
$$

y

$$
\boxed{
\underline c\,\underline d
=
\underline{cd}.
}
$$

**Demostración.**

Por 8.1.2 basta comparar las evaluaciones en un índice arbitrario $n$. Las definiciones 8.1.3 y 8.1.4 dan

$$
\begin{aligned}
(\underline c+\underline d)_n&=c+d=(\underline{c+d})_n,\\
(-\underline c)_n&=-c=(\underline{-c})_n,\\
(\underline c-\underline d)_n&=c-d=(\underline{c-d})_n,\\
(\underline c\,\underline d)_n&=cd=(\underline{cd})_n.
\end{aligned}
$$

Así quedan probadas las cuatro identidades. ∎

*Consulta* · [función](../otros/tratado-de-analisis-glosario.md#gl-funcion)

[Demostraciones de §8.1 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C08.md#s8-1)
