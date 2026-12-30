## 1.5. Producto de números naturales {#sec-ta-1-5}

Para sumar $n$ a $m$ partíamos de $m$ y en cada paso tomábamos el sucesor. Cambiemos ahora tanto el punto de partida como la regla de paso. Partamos de $0$ y sumemos $m$ en cada paso. Obtenemos

$$
0,\quad 0+m,\quad (0+m)+m,\quad\ldots
$$

El término de índice $n$ será el producto de $m$ por $n$. La recursión con parámetros permite reunir estas sucesiones, una por cada $m$, en una sola función de dos argumentos.

### Definición 1.5.1 — Multiplicación {#ta-multiplicacion-naturales}

En la recursión con parámetros ([Corolario 1.3.8](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-recursion-parametros)) tomemos $P=X=\mathbb N$ y pongamos

$$
b(m)=0,
\qquad
r(m,x)=x+m.
$$

El cero pertenece a $\mathbb N$ y la suma de dos naturales es un natural. En ambos casos el valor está determinado de manera única. Por la proposición 0.6.3 bis, estas reglas definen funciones $b:\mathbb N\to\mathbb N$ y $r:\mathbb N\times\mathbb N\to\mathbb N$.

Existe así una única función

$$
\cdot : \mathbb N\times\mathbb N\longrightarrow\mathbb N
$$

cuyo valor en $\langle m,n\rangle$, escrito $m\cdot n$, satisface las ecuaciones

$$
\boxed{m\cdot 0=0},
\qquad
\boxed{m\cdot S(n)=m\cdot n+m}.
$$

Llamamos **multiplicación** a esta función y **producto** de $m$ y $n$ a su valor $m\cdot n$. Cuando no haya ambigüedad escribiremos también $mn$.

La primera ecuación determina el producto cuando el segundo factor es cero. Para tratar el primer factor volveremos a usar la inducción.

En el grafo del producto el punto de partida es $((a,0),0)$. Del par $((a,n),b)$ se pasa a $((a,S(n)),b+a)$. La suma del paso recursivo ya está definida para cualesquiera dos naturales.

### Proposición 1.5.2 — El cero absorbe por la izquierda {#ta-cero-absorbe-izquierda-producto}

Para todo $n\in\mathbb N$,

$$
0\cdot n=0.
$$

**Demostración.**

La ecuación inicial da $0\cdot 0=0$. Si $0\cdot n=0$, al dar un paso más obtenemos

$$
0\cdot S(n)=0\cdot n+0=0+0=0.
$$

La conclusión se sigue por inducción sobre $n$. ∎

### Lema 1.5.3 — Sucesor en el primer argumento del producto {#ta-sucesor-primer-argumento-producto}

Para $m,n\in\mathbb N$,

$$
S(m)\cdot n=m\cdot n+n.
$$

**Demostración.**

Fijemos $m$ y procedamos por inducción sobre $n$. Para $n=0$,

$$
S(m)\cdot0=0=0+0=m\cdot0+0.
$$

Supongamos que $S(m)\cdot n=m\cdot n+n$. La ecuación recursiva y la hipótesis de inducción dan

$$
\begin{aligned}
S(m)\cdot S(n)
&=S(m)\cdot n+S(m)\\
&=(m\cdot n+n)+S(m).
\end{aligned}
$$

Para agrupar $m\cdot n$ con $m$, reescribamos la suma de los dos últimos términos. Por la conmutatividad de la suma, el lema 1.4.3 y la definición de la adición,

$$
n+S(m)=S(m)+n=S(m+n)=m+S(n).
$$

Al aplicar dos veces la asociatividad de la suma obtenemos

$$
\begin{aligned}
S(m)\cdot S(n)
&=m\cdot n+\bigl(n+S(m)\bigr)\\
&=m\cdot n+\bigl(m+S(n)\bigr)\\
&=(m\cdot n+m)+S(n)\\
&=m\cdot S(n)+S(n).
\end{aligned}
$$

Queda probado el paso inductivo. ∎

### Proposición 1.5.4 — Leyes de la unidad {#ta-unidad-producto}

Para todo $m\in\mathbb N$,

$$
m\cdot1=m,
\qquad
1\cdot m=m.
$$

**Demostración.**

Recordemos que $1=S(0)$. Cuando la unidad es el segundo factor, la definición del producto y la neutralidad del cero por la izquierda dan

$$
m\cdot1=m\cdot S(0)=m\cdot0+m=0+m=m.
$$

Cuando la unidad es el primer factor, aplicamos [Lema 1.5.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-sucesor-primer-argumento-producto) y la proposición 1.5.2. Así,

$$
1\cdot m=S(0)\cdot m=0\cdot m+m=0+m=m.
$$

∎

### Teorema 1.5.5 — Distributividad en el segundo factor {#ta-distributividad-producto-segundo-factor}

Para $m,n,p\in\mathbb N$,

$$
m(n+p)=mn+mp.
$$

**Demostración.**

Fijemos $m$ y $n$. La inducción sobre $p$ permite aplicar las ecuaciones recursivas tanto a la suma como al producto.

Para $p=0$ tenemos

$$
m(n+0)=mn=mn+0=mn+m\cdot0.
$$

Supongamos ahora que $m(n+p)=mn+mp$. Entonces

$$
\begin{aligned}
m\bigl(n+S(p)\bigr)
&=m\cdot S(n+p)\\
&=m(n+p)+m\\
&=(mn+mp)+m\\
&=mn+(mp+m)\\
&=mn+m\cdot S(p).
\end{aligned}
$$

El paso de $(mn+mp)+m$ a $mn+(mp+m)$ usa únicamente la asociatividad de la suma. Con ello queda probada la distributividad en el segundo factor. ∎

### Teorema 1.5.6 — Asociatividad del producto {#ta-asociatividad-producto}

Para $a,b,c\in\mathbb N$,

$$
(ab)c=a(bc).
$$

**Demostración.**

Fijemos $a$ y $b$. Para $c=0$, la ecuación inicial del producto da

$$
(ab)\cdot0=0=a\cdot0=a(b\cdot0).
$$

Supongamos que $(ab)c=a(bc)$. Al pasar al sucesor de $c$, obtenemos

$$
\begin{aligned}
(ab)\cdot S(c)
&=(ab)c+ab\\
&=a(bc)+ab\\
&=a(bc+b)\\
&=a\bigl(b\cdot S(c)\bigr).
\end{aligned}
$$

La tercera igualdad se obtiene al aplicar [Teorema 1.5.5](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-distributividad-producto-segundo-factor) de derecha a izquierda, con primer factor $a$ y sumandos $bc$ y $b$. Así se completa la inducción. ∎

### Teorema 1.5.7 — Conmutatividad del producto {#ta-conmutatividad-producto}

Para $a,b\in\mathbb N$,

$$
ab=ba.
$$

**Demostración.**

Fijemos $a$ y procedamos por inducción sobre $b$. Para $b=0$, de la ecuación inicial y la proposición 1.5.2 obtenemos

$$
a\cdot0=0=0\cdot a.
$$

Si $ab=ba$, entonces

$$
a\cdot S(b)=ab+a=ba+a=S(b)\cdot a.
$$

En la primera igualdad el sucesor aparece en el segundo factor y se aplica la definición. En la última aparece en el primero y se aplica [Lema 1.5.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-sucesor-primer-argumento-producto). ∎

### Corolario 1.5.8 — Distributividad en ambos lados {#ta-distributividad-ambos-lados}

Para $a,b,c\in\mathbb N$,

$$
a(b+c)=ab+ac,
\qquad
(a+b)c=ac+bc.
$$

**Demostración.**

La primera igualdad se demostró en [Teorema 1.5.5](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-distributividad-producto-segundo-factor). Para obtener la segunda, usamos la conmutatividad antes y después de distribuir. Así,

$$
(a+b)c=c(a+b)=ca+cb=ac+bc.
$$

∎

### Proposición 1.5.9 — Producto nulo {#ta-producto-nulo}

Para $a,b\in\mathbb N$,

$$
ab=0\iff a=0\text{ o }b=0.
$$

**Demostración.**

Supongamos que $ab=0$. Por el teorema 1.2.7, o bien $b=0$, en cuyo caso ya tenemos la conclusión, o bien $b=S(k)$ para algún natural $k$. En este último caso,

$$
0=ab=a\cdot S(k)=ak+a.
$$

Por [Proposición 1.4.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-suma-nula), los dos sumandos son cero. En particular, $a=0$.

Recíprocamente, si $a=0$, la proposición 1.5.2 da $ab=0\cdot b=0$. Si $b=0$, la ecuación inicial da $ab=a\cdot0=0$. ∎

En esta prueba basta distinguir entre el cero y los sucesores. Así hemos obtenido el criterio del producto nulo antes de introducir el orden natural.

*Consulta* · [multiplicación natural](../otros/tratado-de-analisis-glosario.md#gl-multiplicacion-natural) · [unidad multiplicativa](../otros/tratado-de-analisis-glosario.md#gl-unidad-multiplicativa) · [distributividad](../otros/tratado-de-analisis-glosario.md#gl-distributividad-producto) · [asociatividad del producto](../otros/tratado-de-analisis-glosario.md#gl-asociatividad-producto) · [conmutatividad del producto](../otros/tratado-de-analisis-glosario.md#gl-conmutatividad-producto) · [producto nulo](../otros/tratado-de-analisis-glosario.md#gl-producto-nulo)

[Demostraciones de §1.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C01.md#s1-5)
