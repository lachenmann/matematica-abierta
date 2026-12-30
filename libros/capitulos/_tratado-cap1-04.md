## 1.4. Suma de números naturales {#sec-ta-1-4}

Fijemos un natural $m$. Si partimos de él y aplicamos sucesivamente la operación de sucesor, obtenemos

$$
m,\quad S(m),\quad S(S(m)),\quad\ldots
$$

Queremos llamar suma de $m$ y $n$ al término de índice $n$ de esta sucesión, cuyo término inicial tiene índice $0$. Los dos argumentos desempeñan papeles distintos. El primero indica el punto de partida y el segundo, el número de pasos. ¿Por qué habríamos de llegar al mismo resultado al intercambiarlos? La respuesta exigirá una demostración.

### Definición 1.4.1 — Adición {#ta-adicion-naturales}

Apliquemos la recursión con parámetros ([Corolario 1.3.8](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-recursion-parametros)) con $P=X=\mathbb N$. Tomamos como función inicial la identidad $b=\operatorname{id}_{\mathbb N}$ de [Definición 0.6.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-identidad-composicion-funciones) y como función de paso

$$
r:\mathbb N\times\mathbb N\longrightarrow\mathbb N,
\qquad r(m,x)=S(x).
$$

En efecto, $S(x)$ es un natural por [Proposición 1.2.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-clausura-sucesor) y queda determinado por $x$. La proposición 0.6.3 bis garantiza, pues, que esta regla define una función sobre el producto.

Existe así una única función

$$
+ : \mathbb N\times\mathbb N\longrightarrow\mathbb N
$$

cuyo valor en el par $\langle m,n\rangle$, escrito $m+n$, satisface las ecuaciones

$$
\boxed{m+0=m},
\qquad
\boxed{m+S(n)=S(m+n)}.
$$

Llamamos **adición** a esta función y **suma** de $m$ y $n$ a su valor $m+n$.

La primera ecuación dice que sumar cero por la derecha deja fijo cualquier natural. Veamos qué sucede cuando el cero ocupa el primer lugar.

Leamos la recursión en el grafo de la suma. El par $((a,0),a)$ da el punto de partida. Si aparece $((a,n),b)$, el paso recursivo añade $((a,S(n)),S(b))$, donde $S$ denota el sucesor.

### Proposición 1.4.2 — Cero neutro por la izquierda {#ta-cero-neutro-izquierda-suma}

Para todo $n\in\mathbb N$,

$$
0+n=n.
$$

**Demostración.**

Procedemos por inducción sobre $n$. La ecuación inicial de la suma, aplicada a $m=0$, da $0+0=0$. Supongamos que $0+n=n$. Por la segunda ecuación obtenemos

$$
0+S(n)=S(0+n)=S(n).
$$

Por inducción, la igualdad vale para todo natural. ∎

### Lema 1.4.3 — Sucesor en el primer argumento {#ta-sucesor-primer-argumento-suma}

Para $m,n\in\mathbb N$,

$$
S(m)+n=S(m+n).
$$

**Demostración.**

Fijemos $m$. Aunque el sucesor aparece en el primer sumando, haremos la inducción sobre $n$, pues en ese argumento se aplica la recursión.

Para $n=0$ tenemos

$$
S(m)+0=S(m)=S(m+0).
$$

Supongamos que $S(m)+n=S(m+n)$. Entonces

$$
\begin{aligned}
S(m)+S(n)
&=S\bigl(S(m)+n\bigr)\\
&=S\bigl(S(m+n)\bigr)\\
&=S\bigl(m+S(n)\bigr).
\end{aligned}
$$

La primera y la última igualdad se siguen de la definición de la suma. En la intermedia hemos aplicado la hipótesis de inducción. ∎

### Teorema 1.4.4 — Asociatividad de la suma {#ta-asociatividad-suma}

Para $a,b,c\in\mathbb N$,

$$
(a+b)+c=a+(b+c).
$$

**Demostración.**

Fijemos $a$ y $b$ y procedamos por inducción sobre $c$. Para $c=0$,

$$
(a+b)+0=a+b=a+(b+0).
$$

Supongamos que $(a+b)+c=a+(b+c)$. Por la ecuación recursiva y la hipótesis de inducción,

$$
\begin{aligned}
(a+b)+S(c)
&=S\bigl((a+b)+c\bigr)\\
&=S\bigl(a+(b+c)\bigr)\\
&=a+S(b+c)\\
&=a+\bigl(b+S(c)\bigr).
\end{aligned}
$$

En las dos últimas igualdades hemos leído la ecuación recursiva de derecha a izquierda. ∎

### Teorema 1.4.5 — Conmutatividad de la suma {#ta-conmutatividad-suma}

Para $a,b\in\mathbb N$,

$$
a+b=b+a.
$$

**Demostración.**

Fijemos $a$ y procedamos por inducción sobre $b$. La ecuación inicial y la proposición 1.4.2 dan

$$
a+0=a=0+a.
$$

Supongamos ahora que $a+b=b+a$. Al aplicar primero la ecuación recursiva y luego la hipótesis de inducción, obtenemos

$$
a+S(b)=S(a+b)=S(b+a).
$$

Por [Lema 1.4.3](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-sucesor-primer-argumento-suma), el último término es $S(b)+a$. Esto prueba la igualdad para $S(b)$ y completa la inducción. ∎

### Proposición 1.4.6 — Cancelación aditiva {#ta-cancelacion-aditiva}

Sean $a,b,c\in\mathbb N$. Si $a+c=b+c$, entonces $a=b$.

**Demostración.**

Fijemos $a$ y $b$. Demostraremos por inducción sobre $c$ la implicación del enunciado.

Si $c=0$, la igualdad $a+0=b+0$ se reduce a $a=b$. Supongamos que ya sabemos cancelar $c$ y que

$$
a+S(c)=b+S(c).
$$

La ecuación recursiva da $S(a+c)=S(b+c)$. Por la inyectividad del sucesor se sigue $a+c=b+c$, de donde $a=b$ por la hipótesis de inducción. ∎

La conmutatividad permite también cancelar un sumando común por la izquierda. En efecto, $c+a=c+b$ implica $a+c=b+c$.

### Proposición 1.4.7 — Suma nula {#ta-suma-nula}

Para $a,b\in\mathbb N$,

$$
a+b=0\iff a=0\text{ y }b=0.
$$

**Demostración.**

Supongamos que $a+b=0$. Por el teorema 1.2.7, o bien $b=0$, o bien $b=S(k)$ para algún natural $k$. En el segundo caso tendríamos

$$
0=a+S(k)=S(a+k),
$$

lo que contradice la proposición 1.2.4. Luego $b=0$ y, por la ecuación inicial, $a=a+0=a+b=0$.

Recíprocamente, si $a=b=0$, entonces $a+b=0+0=0$. ∎

*Consulta* · [adición natural](../otros/tratado-de-analisis-glosario.md#gl-adicion-natural) · [asociatividad de la suma](../otros/tratado-de-analisis-glosario.md#gl-asociatividad-suma) · [conmutatividad de la suma](../otros/tratado-de-analisis-glosario.md#gl-conmutatividad-suma) · [cancelación aditiva](../otros/tratado-de-analisis-glosario.md#gl-cancelacion-aditiva) · [suma nula](../otros/tratado-de-analisis-glosario.md#gl-suma-nula)

[Demostraciones de §1.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C01.md#s1-4)
