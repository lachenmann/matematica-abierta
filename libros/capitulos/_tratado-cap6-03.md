## 6.3. Opuestos de Dedekind {#sec-ta-6-3}

Al final del capítulo 5 vimos qué ocurre si cambiamos de signo los elementos de $\delta_0$ o los de su complemento. Para cualquier $p\in\mathbb Q$, cambiar de signo los elementos de $\delta_p$ da el conjunto de los racionales mayores que $-p$. Si cambiamos de signo los del complemento, obtenemos los racionales menores o iguales que $-p$. Este último conjunto tiene máximo, pues $p$ es el menor racional exterior a $\delta_p$.

En una cortadura arbitraria $\alpha$ no podemos dar por supuesto que haya un menor racional exterior. Podemos, en cambio, pasar de un elemento de $\alpha$ a un racional exterior con un paso positivo tan pequeño como queramos. Este hecho nos permitirá demostrar la ley del opuesto.

### Lema 6.3.1 — Aproximación racional de la frontera {#ta-i-6-3-1}

Sean $\alpha\in\mathbb R_D$ y $h\in\mathbb Q$ con $0<h$. Entonces existe $a\in\alpha$ tal que

$$
\boxed{a+h\notin\alpha.}
$$

**Demostración.**

Supongamos que no existe tal $a$. Para cada $a\in\alpha$, la posibilidad $a+h\notin\alpha$ queda excluida por nuestra suposición. Por tercero excluido, aplicado a la pertenencia de $a+h$ a $\alpha$, obtenemos

$$
\forall a\in\alpha\quad a+h\in\alpha.
$$

Como $\alpha\ne\varnothing$ y $\alpha\ne\mathbb Q$, obtenemos también por lógica clásica racionales $a_0\in\alpha$ y $u\notin\alpha$ (5.1.1).

Sea $\nu:\mathbb N\to\mathbb Q$ la incrustación de [3.8.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-incrustacion-natural-nq), de modo que $\nu(n)$ es la imagen canónica $\widehat n$ del natural $n$. Por inducción probaremos que

$$
a_0+\nu(n)h\in\alpha\qquad(n\in\mathbb N).
$$

Para $n=0$ tenemos $a_0+\nu(0)h=a_0$. Si $a_0+\nu(n)h\in\alpha$, podemos sumar $h$ sin salir de $\alpha$. Como $\nu(n+1)=\nu(n)+1$ por [3.8.2](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-propiedades-incrustacion-natural-nq), la distributividad racional da

$$
(a_0+\nu(n)h)+h=a_0+(\nu(n)+1)h=a_0+\nu(n+1)h.
$$

Esto completa la inducción. Ahora aplicamos la propiedad arquimediana de $\mathbb Q$ ([3.8.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-q-arquimediano)) al racional $(u-a_0)/h$. Existe $n\in\mathbb N$ tal que

$$
\frac{u-a_0}{h}<\nu(n).
$$

Multiplicamos por $h>0$, lo que conserva la desigualdad estricta por [3.7.10](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-positividad-escalamiento-estricto-q), y sumamos $a_0$. Resulta $u<a_0+\nu(n)h$. Como el segundo miembro pertenece a $\alpha$, la clausura inferior implica $u\in\alpha$, en contradicción con la elección de $u$. Por reducción al absurdo concluimos que existe $a\in\alpha$ con $a+h\notin\alpha$. ∎

Dada una tolerancia racional $\varepsilon>0$, basta tomar por densidad un racional $h$ con $0<h<\varepsilon$ para obtener dos racionales $a\in\alpha$ y $s=a+h\notin\alpha$ con $0<s-a<\varepsilon$. El lema no exige que $s$ sea el menor de los racionales exteriores.

### Definición 6.3.2 — Candidato a opuesto de una cortadura {#ta-i-6-3-2}

Para $\alpha\in\mathbb R_D$ definimos

$$
\boxed{\Omega_D(\alpha):=
\{q\in\mathbb Q:\exists s\in\mathbb Q\;(s\notin\alpha\land q<-s)\}.}
$$

Formamos este conjunto por separación en $\mathbb Q$. Para cada racional exterior $s$ incluimos todos los elementos de la sección $\delta_{-s}$. Si hay un menor exterior $p$, entonces $-s\leq-p$ para todo exterior $s$. La desigualdad estricta de la definición deja fuera a $-p$, y el propio $p$ sirve de testigo para cada $q<-p$.

### Proposición 6.3.3 — El candidato a opuesto es una cortadura {#ta-i-6-3-3}

Para toda $\alpha\in\mathbb R_D$,

$$
\boxed{\Omega_D(\alpha)\in\mathbb R_D.}
$$

**Demostración.**

Por las dos primeras condiciones de 5.1.1 y la lógica clásica, disponemos de racionales $a\in\alpha$ y $s\notin\alpha$.

**No vaciedad.** Como $-s-1<-s$, el racional $-s-1$ pertenece a $\Omega_D(\alpha)$.

**Existencia de un racional exterior.** Si $-a$ perteneciera a $\Omega_D(\alpha)$, habría un racional $t\notin\alpha$ tal que $-a<-t$. Se seguiría $t<a$ y, por clausura inferior, $t\in\alpha$. Por tanto, $-a$ queda fuera de $\Omega_D(\alpha)$.

**Clausura inferior.** Sea $q\in\Omega_D(\alpha)$ y fijemos un racional $t\notin\alpha$ con $q<-t$. Si $r\in\mathbb Q$ y $r<q$, entonces $r<-t$. El mismo $t$ prueba que $r\in\Omega_D(\alpha)$.

**Ausencia de máximo.** Con $q$ y $t$ como en el paso anterior, la densidad racional proporciona $r$ tal que

$$
q<r<-t.
$$

También aquí $t$ atestigua que $r\in\Omega_D(\alpha)$. Así hemos encontrado en el conjunto un elemento mayor que $q$. ∎

### Definición 6.3.4 — Opuesto de Dedekind {#ta-i-6-3-4}

Por separación formamos

$$
G_{-_D}:=\{\langle\alpha,\gamma\rangle\in\mathbb R_D\times\mathbb R_D:
\gamma=\Omega_D(\alpha)\}.
$$

Para cada $\alpha\in\mathbb R_D$, el conjunto $\Omega_D(\alpha)$ es una cortadura por [Proposición 6.3.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-3) y es el único valor que satisface la igualdad del grafo. Conforme a [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), definimos el **opuesto de Dedekind** mediante el triple

$$
-_D:=\langle\mathbb R_D,\langle\mathbb R_D,G_{-_D}\rangle\rangle.
$$

Así obtenemos la función

$$
\boxed{-_D:\mathbb R_D\longrightarrow\mathbb R_D,\qquad
-_D\alpha=\Omega_D(\alpha).}
$$

Para cada $q\in\mathbb Q$ se cumple

$$
q\in-_D\alpha\iff
\exists s\in\mathbb Q\;(s\notin\alpha\land q<-s).
$$

### Proposición 6.3.5 — Ley del opuesto aditivo {#ta-i-6-3-5}

Para toda $\alpha\in\mathbb R_D$,

$$
\boxed{\alpha+_D(-_D\alpha)=0_D.}
$$

**Demostración.**

Sea $x=a+b$ con $a\in\alpha$ y $b\in-_D\alpha$. Existe un racional $s\notin\alpha$ con $b<-s$. Por [Lema 6.1.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-1), $a<s$. Por tanto,

$$
x=a+b<a-s<0.
$$

Esto prueba $\alpha+_D(-_D\alpha)\subseteq0_D$.

Recíprocamente, sea $x\in0_D$, de modo que $x<0$. Si tomamos $a\in\alpha$, el segundo sumando ha de ser $b=x-a$. Para que un racional exterior $s$ atestigüe que $b\in-_D\alpha$ necesitamos

$$
x-a<-s\iff s-a<-x.
$$

Por densidad racional tomemos $h$ con $0<h<-x$. Por [Lema 6.3.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-1) hay un $a\in\alpha$ tal que $s=a+h\notin\alpha$. Entonces $s-a=h<-x$ y, en efecto,

$$
b=x-a<-a-h=-s.
$$

Así $b\in-_D\alpha$ y $x=a+b$ pertenece a $\alpha+_D(-_D\alpha)$. La doble inclusión da la igualdad. ∎

### Corolario 6.3.6 — El opuesto prolonga el opuesto racional {#ta-i-6-3-6}

Para todo $p\in\mathbb Q$,

$$
\boxed{-_D\iota_D(p)=\iota_D(-p).}
$$

Equivalentemente, $-_D\delta_p=\delta_{-p}$.

**Demostración.**

Sea $q\in-_D\delta_p$. Hay un racional $s\notin\delta_p$ con $q<-s$. Por la tricotomía decidible de los racionales ([3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales)), $s\notin\delta_p$ equivale a $p\leq s$. Así $q<-s\leq-p$ y $q\in\delta_{-p}$.

Recíprocamente, para cada $q\in\delta_{-p}$ tenemos $q<-p$. Como $p\notin\delta_p$, podemos tomar $s=p$ en la definición del opuesto. Luego $q\in-_D\delta_p$, lo que completa la prueba por doble inclusión. ∎

### Teorema 6.3.7 — Asociatividad de la suma de Dedekind {#ta-i-6-3-7}

Para $\alpha,\beta,\gamma\in\mathbb R_D$,

$$
\boxed{(\alpha+_D\beta)+_D\gamma=\alpha+_D(\beta+_D\gamma).}
$$

**Demostración.**

Un racional $x$ pertenece al primer miembro si y solo si admite una representación $x=(a+b)+c$ con $a\in\alpha$, $b\in\beta$ y $c\in\gamma$. Para el segundo miembro la condición es $x=a+(b+c)$ con las mismas restricciones. La asociatividad racional permite pasar de una representación a la otra en ambos sentidos, conservando los tres sumandos. Por extensionalidad las cortaduras son iguales. ∎

### Teorema 6.3.8 — Conmutatividad de la suma de Dedekind {#ta-i-6-3-8}

Para $\alpha,\beta\in\mathbb R_D$,

$$
\boxed{\alpha+_D\beta=\beta+_D\alpha.}
$$

**Demostración.**

Si $x=a+b$ con $a\in\alpha$ y $b\in\beta$, la igualdad racional $a+b=b+a$ da $x\in\beta+_D\alpha$. Intercambiando $\alpha$ y $\beta$ obtenemos la otra inclusión. ∎

En estas dos demostraciones solo hemos reagrupado o permutado sumandos racionales. Las mismas identidades entre conjuntos de sumas valen para subconjuntos cualesquiera de $\mathbb Q$.

### Corolario 6.3.9 — Ley bilateral del opuesto {#ta-i-6-3-9}

Para toda $\alpha\in\mathbb R_D$,

$$
\boxed{\alpha+_D(-_D\alpha)=0_D=(-_D\alpha)+_D\alpha.}
$$

**Demostración.**

La primera igualdad es [Proposición 6.3.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-5). La segunda se sigue de la conmutatividad que acabamos de demostrar. ∎

### Teorema 6.3.10 — Estructura de grupo abeliano aditivo {#ta-i-6-3-10}

La estructura

$$
\boxed{(\mathbb R_D,+_D,0_D)}
$$

es un grupo abeliano y el inverso aditivo de $\alpha$ es $-_D\alpha$.

**Demostración.**

La suma de dos cortaduras vuelve a ser una cortadura por [Proposición 6.1.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-3). La operación es asociativa por [Teorema 6.3.7](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-7) y tiene neutro bilateral $0_D$ por [Proposición 6.2.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-2-2). Para cada $\alpha$, la cortadura $-_D\alpha$ es un inverso bilateral por [Corolario 6.3.9](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-9). Estas leyes dan la estructura de grupo. La conmutatividad de [Teorema 6.3.8](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-8) muestra que el grupo es abeliano. ∎

### Proposición 6.3.11 — Cancelación aditiva en $\mathbb R_D$ {#ta-i-6-3-11}

Sean $\alpha,\beta,\gamma\in\mathbb R_D$. Si

$$
\alpha+_D\gamma=\beta+_D\gamma,
$$

entonces $\alpha=\beta$. La misma conclusión vale si $\gamma+_D\alpha=\gamma+_D\beta$.

**Demostración.**

Sumamos $-_D\gamma$ a la derecha de ambos miembros. Por asociatividad, la ley del opuesto y la del neutro obtenemos

$$
\begin{aligned}
\alpha
&=\alpha+_D(\gamma+_D(-_D\gamma))\\
&=(\alpha+_D\gamma)+_D(-_D\gamma)\\
&=(\beta+_D\gamma)+_D(-_D\gamma)\\
&=\beta+_D(\gamma+_D(-_D\gamma))=\beta.
\end{aligned}
$$

Si el sumando común está a la izquierda, la conmutatividad lo lleva a la derecha y podemos aplicar la cancelación ya probada. ∎

### Corolario 6.3.11 bis — Unicidad del inverso aditivo {#ta-i-6-3-11-bis}

Si $\alpha,\beta\in\mathbb R_D$ y $\alpha+_D\beta=0_D$, entonces $\beta=-_D\alpha$.

**Demostración.**

Por [Corolario 6.3.9](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-9) y la hipótesis,

$$
\alpha+_D(-_D\alpha)=0_D=\alpha+_D\beta.
$$

La cancelación por la izquierda de [Proposición 6.3.11](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-11) da $-_D\alpha=\beta$. ∎

### Definición 6.3.12 — Sustracción de Dedekind {#ta-i-6-3-12}

Para $\alpha,\beta\in\mathbb R_D$ definimos

$$
\boxed{\alpha-_D\beta:=\alpha+_D(-_D\beta).}
$$

La operación binaria de sustracción y la operación unaria de tomar el opuesto tienen dominios distintos. Para precisar esta diferencia, formamos por separación el grafo de la sustracción

$$
\begin{aligned}
G_{\mathrm{resta},D}:=\{&\langle\langle\alpha,\beta\rangle,\gamma\rangle
\in(\mathbb R_D\times\mathbb R_D)\times\mathbb R_D:\\
&\gamma=\alpha+_D(-_D\beta)\}.
\end{aligned}
$$

El opuesto de $\beta$ es una cortadura y su suma con $\alpha$ también lo es. Ambas operaciones tienen valor único. Por la regla de 0.6.3 bis, la sustracción es, pues, la función

$$
\langle\mathbb R_D\times\mathbb R_D,\langle\mathbb R_D,G_{\mathrm{resta},D}\rangle\rangle.
$$

Para formar el grafo de la resta tomamos los pares $((\alpha,\beta),\gamma)$ que cumplen $\gamma=\alpha+(-\beta)$. La unicidad del opuesto y la de la suma fijan una sola salida. La clausura de ambas operaciones asegura que esa salida es una cortadura.

### Corolario 6.3.13 — La sustracción prolonga la sustracción racional {#ta-i-6-3-13}

Para $p,q\in\mathbb Q$,

$$
\boxed{\iota_D(p-q)=\iota_D(p)-_D\iota_D(q).}
$$

**Demostración.**

Escribimos la diferencia racional como una suma y aplicamos sucesivamente 6.1.5 y 6.3.6. Por la definición de sustracción resulta

$$
\begin{aligned}
\iota_D(p-q)&=\iota_D(p+(-q))\\
&=\iota_D(p)+_D\iota_D(-q)\\
&=\iota_D(p)+_D(-_D\iota_D(q))\\
&=\iota_D(p)-_D\iota_D(q).
\end{aligned}
$$

∎

[Demostraciones de §6.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-3)
