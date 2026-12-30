## 6.7. Inversos multiplicativos {#sec-ta-6-7}

Sea $\alpha>_D0_D$. Si $a$ es un racional positivo de $\alpha$ y $s$ es un racional exterior a $\alpha$, por 6.1.1 tenemos

$$
0<a<s,\qquad 0<s^{-1}<a^{-1}.
$$

La inversión cambia el sentido de la desigualdad. Para formar el lado inferior que buscamos, tomaremos los racionales estrictamente menores que alguno de los $s^{-1}$. Cada $a^{-1}$ será una cota superior de ese conjunto.

El caso de una sección racional explica por qué la desigualdad ha de ser estricta. Si $\alpha=\delta_p$ con $p>0$, el menor racional exterior es el propio $p$. Incluir $p^{-1}$ daría un máximo al conjunto.

### Definición 6.7.1 — Candidato a recíproco de una cortadura positiva {#ta-i-6-7-1}

Para $\alpha\in\mathbb R_D^{>0}$ definimos por separación en $\mathbb Q$ el conjunto

$$
\boxed{
I_D^+(\alpha):=
\{q\in\mathbb Q:q\leq 0 \lor
\exists s\in\mathbb Q\,(0<s\land s\notin\alpha\land q<s^{-1})\}.
}
$$

La primera condición incluye de manera explícita todos los racionales no positivos. En la segunda, $s^{-1}$ es el recíproco racional de [3.6.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-reciproco-racional), que existe porque $s>0$.

### Proposición 6.7.2 — El candidato a recíproco es una cortadura positiva {#ta-i-6-7-2}

Para toda $\alpha\in\mathbb R_D^{>0}$ se cumple

$$
\boxed{I_D^+(\alpha)\in\mathbb R_D^{>0}.}
$$

**Demostración.**

Escribamos $I=I_D^+(\alpha)$. Como $0\in I$, el conjunto no es vacío.

**Cota superior.** Por 6.4.2 existe $a\in\alpha$ con $a>0$. Veamos que todo $q\in I$ satisface $q<a^{-1}$. Aplicamos [Lema 4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado) al cuerpo ordenado $\mathbb Q$ ([4.1.4](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-q-cuerpo-ordenado)). Si $q\leq0$, basta observar que $0<a^{-1}$. Si $q>0$, hay un $s>0$ exterior a $\alpha$ tal que $q<s^{-1}$. Como $a<s$ por 6.1.1, se tiene

$$
q<s^{-1}<a^{-1}.
$$

En particular, $a^{-1}\notin I$, de modo que $I\neq\mathbb Q$.

**Clausura inferior.** Sean $q\in I$ y $r\in\mathbb Q$ con $r<q$. Si $q\leq0$, también $r\leq0$. Si $q<s^{-1}$ para un exterior positivo $s$, el mismo $s$ da $r<s^{-1}$. En ambos casos $r\in I$.

**Ausencia de máximo.** Sea $q\in I$. Si $q<0$, el propio $0$ pertenece a $I$ y es mayor que $q$. Si $q=0$, de $\alpha\neq\mathbb Q$ obtenemos en lógica clásica un racional $s\notin\alpha$. Por 6.1.1 tenemos $s>a>0$, luego $q=0<s^{-1}$. Si $q>0$, la definición ya da un exterior positivo $s$ con $q<s^{-1}$. En estos dos últimos casos la densidad de $\mathbb Q$ ([3.8.3](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-densidad-orden-racional)) proporciona un racional $r$ tal que

$$
q<r<s^{-1}.
$$

De nuevo el mismo $s$ muestra que $r\in I$.

Hemos probado las cuatro condiciones de 5.1.1. Como la cortadura $I$ contiene a $0$, es estrictamente positiva por [Lema 6.4.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-2). ∎

### Definición 6.7.3 — Recíproco positivo de Dedekind {#ta-i-6-7-3}

Por separación en $\mathbb R_D^{>0}\times\mathbb R_D^{>0}$ formamos el grafo

$$
G_{\operatorname{inv}_D^+}
:=\{\langle\alpha,\gamma\rangle\in\mathbb R_D^{>0}\times\mathbb R_D^{>0}:
\gamma=I_D^+(\alpha)\}.
$$

Para cada $\alpha$ del dominio, [Proposición 6.7.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-2) garantiza que $I_D^+(\alpha)$ pertenece al codominio. La igualdad que define el grafo determina ese valor de manera única. Por la regla de 0.6.3 bis, con las convenciones de [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), obtenemos la función

$$
\operatorname{inv}_D^+
:=\langle\mathbb R_D^{>0},
\langle\mathbb R_D^{>0},G_{\operatorname{inv}_D^+}\rangle\rangle.
$$

Llamamos **recíproco positivo de Dedekind** a esta función y escribimos

$$
\boxed{
\operatorname{inv}_D^+:\mathbb R_D^{>0}\longrightarrow\mathbb R_D^{>0},
\qquad \operatorname{inv}_D^+(\alpha)=I_D^+(\alpha).
}
$$

### Teorema 6.7.4 — Ley del inverso para cortaduras positivas {#ta-i-6-7-4}

Para toda $\alpha>_D0_D$ se cumple

$$
\boxed{
\alpha\cdot_D^+\operatorname{inv}_D^+(\alpha)
=1_D
=\operatorname{inv}_D^+(\alpha)\cdot_D^+\alpha.
}
$$

**Demostración.**

Escribamos $\gamma=\operatorname{inv}_D^+(\alpha)$. Por 6.4.4 y 6.4.6, un racional $x$ pertenece a $\alpha\cdot_D^+\gamma$ si y solo si hay racionales positivos $a\in\alpha$ y $b\in\gamma$ con $x<ab$. Probaremos que esta condición equivale a $x<1$, es decir, a $x\in1_D$.

**Primera inclusión.** Sea $x\in\alpha\cdot_D^+\gamma$ y tomemos $a,b$ como antes. Como $b>0$, por 6.7.1 hay un racional $s>0$ exterior a $\alpha$ tal que $b<s^{-1}$. Por [Lema 6.1.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-1) tenemos $a<s$. Al multiplicar las dos desigualdades por $a$ y por $s^{-1}$, respectivamente, resulta

$$
x<ab<as^{-1}<ss^{-1}=1.
$$

Por tanto, $\alpha\cdot_D^+\gamma\subseteq1_D$.

**Inclusión recíproca.** Sea $x<1$. Por 6.4.2 elegimos $c\in\alpha$ con $c>0$. Si $x\leq0$, basta tomar $a=c$ y cualquier $b>0$ de $\gamma$, que es positiva por 6.7.2. Así $x\leq0<ab$.

Supongamos $0<x<1$. Para conseguir a la vez $x<ab$ y $b<s^{-1}$ buscamos $a\in\alpha$ y $s\notin\alpha$ positivos que satisfagan $xs<a$. Así podremos elegir $b$ entre $x/a$ y $1/s$.

Como $(1-x)c>0$, por densidad racional tomamos $h\in\mathbb Q$ con $0<h<(1-x)c$. Por [Lema 6.3.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-1) existe $a\in\alpha$ tal que $s:=a+h\notin\alpha$. Ahora [Lema 6.1.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-1) da $c<s$, de modo que $s>0$. Puesto que $1-x>0$, se sigue que

$$
h<(1-x)c<(1-x)s.
$$

Al restar $h$ de $s$ obtenemos precisamente

$$
a=s-h>s-(1-x)s=xs>0.
$$

Podemos, pues, dividir por $as>0$ en $\mathbb Q$ y deducir de $xs<a$ que $x/a<1/s$. Una segunda aplicación de la densidad racional proporciona $b\in\mathbb Q$ con

$$
0<\frac{x}{a}<b<\frac{1}{s}.
$$

Por la última desigualdad y $s\notin\alpha$, se cumple $b\in\gamma$. De $x/a<b$ se obtiene $x<ab$, como queríamos.

Las dos inclusiones prueban $\alpha\cdot_D^+\gamma=1_D$. Para el producto $\gamma\cdot_D^+\alpha$ basta intercambiar los testigos en ambos sentidos, pues $x<ab$ equivale a $x<ba$ por la conmutatividad de la multiplicación racional ([3.4.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-leyes-multiplicativas-distributivas-racionales)). ∎

### Proposición 6.7.5 — Compatibilidad con los recíprocos racionales positivos {#ta-i-6-7-5}

Si $p>0$ es racional, entonces

$$
\boxed{\operatorname{inv}_D^+(\iota_D(p))=\iota_D(p^{-1}).}
$$

**Demostración.**

Por 6.4.7 la sección $\delta_p=\iota_D(p)$ es positiva. Por 6.7.3 basta comprobar que $I_D^+(\delta_p)=\delta_{p^{-1}}$.

Sea $q\in I_D^+(\delta_p)$. Si $q\leq0$, tenemos $q<p^{-1}$ porque $p^{-1}>0$. Si $q>0$, existe un racional $s>0$ exterior a $\delta_p$ con $q<s^{-1}$. Por la tricotomía racional de [3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales), al quedar excluido $s<p$ solo caben $s=p$ y $p<s$. En el primer caso $s^{-1}=p^{-1}$ y en el segundo $s^{-1}<p^{-1}$. Por tanto, $q<p^{-1}$ en ambos casos.

Recíprocamente, para todo $q<p^{-1}$ podemos tomar $s=p$ en 6.7.1, pues $p>0$ y $p\notin\delta_p$. Esto prueba la inclusión inversa y, por consiguiente, la igualdad con $\delta_{p^{-1}}=\iota_D(p^{-1})$. ∎

### Definición 6.7.6 — Cortaduras no nulas {#ta-i-6-7-6}

Para extender el recíproco a las cortaduras negativas, reunimos por separación todas las **cortaduras no nulas** en el conjunto

$$
\boxed{\mathbb R_D^\times:=\{\alpha\in\mathbb R_D:\alpha\neq0_D\}.}
$$

> **Nota fundacional.** La condición $\alpha\neq0_D$ niega una igualdad. Por sí sola no proporciona constructivamente el signo de $\alpha$ ni un racional cuya sección quede estrictamente entre $\alpha$ y $0_D$. Para distinguir los dos signos en la construcción que sigue usaremos la tricotomía de [Proposición 6.5.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-2).

### Definición 6.7.7 — Candidato a inverso general {#ta-i-6-7-7}

Para $\alpha\in\mathbb R_D^\times$ definimos

$$
\boxed{
J_D(\alpha):=
\begin{cases}
\operatorname{inv}_D^+(\alpha),&0_D<_D\alpha,\\[1ex]
-_D\operatorname{inv}_D^+(-_D\alpha),&\alpha<_D0_D.
\end{cases}
}
$$

En el segundo caso, $-_D\alpha$ es positiva por 6.5.3, de modo que podemos tomar su recíproco positivo antes de aplicar de nuevo el opuesto.

**Nota lógica.** Podemos formar el conjunto de racionales $J_D(\alpha)$ sin decidir el signo de $\alpha$. Para verlo, escribamos $\Omega(A)$ e $I(A)$ para los conjuntos obtenidos al aplicar a cualquier $A\subseteq\mathbb Q$ las fórmulas de separación de 6.3.2 y 6.7.1, respectivamente. Ambas fórmulas tienen sentido aun cuando $A$ no sea una cortadura. Para $q\in\mathbb Q$ imponemos la condición

$$
\begin{aligned}
q\in J_D(\alpha)\iff{}&
\bigl(0_D<_D\alpha\ \land\ q\in I(\alpha)\bigr)\\
&{}\lor
\bigl(\alpha<_D0_D\ \land\ q\in\Omega(I(\Omega(\alpha)))\bigr).
\end{aligned}
$$

La separación en $\mathbb Q$ determina un único conjunto. Si conocemos el signo, la exclusión mutua de los dos signos reduce la fórmula a la condición correspondiente, sin recurrir al tercero excluido. Para probar que el resultado es una cortadura no nula para *toda* $\alpha\in\mathbb R_D^\times$, usaremos la tricotomía clásica de [Proposición 6.5.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-2) y las propiedades de los dos candidatos ya estudiados.

### Proposición 6.7.8 — El candidato general es no nulo {#ta-i-6-7-8}

Para toda $\alpha\in\mathbb R_D^\times$ se cumple

$$
\boxed{J_D(\alpha)\in\mathbb R_D^\times.}
$$

Además, $J_D(\alpha)$ tiene el mismo signo que $\alpha$.

**Demostración.**

Como $\alpha\neq0_D$, la tricotomía de 6.5.2 deja dos casos.

Si $0_D<_D\alpha$, por [Proposición 6.7.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-2) el conjunto $J_D(\alpha)=I_D^+(\alpha)$ es una cortadura positiva.

Si $\alpha<_D0_D$, por [Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3) la cortadura $-_D\alpha$ es positiva. Su recíproco positivo también lo es, y al aplicar de nuevo el mismo lema obtenemos

$$
J_D(\alpha)=-_D\operatorname{inv}_D^+(-_D\alpha)<_D0_D.
$$

Así, en ambos casos obtenemos una cortadura del signo de $\alpha$ y, en particular, distinta de $0_D$. ∎

### Definición 6.7.9 — Inverso multiplicativo de Dedekind {#ta-i-6-7-9}

Por separación formamos el conjunto

$$
G_{\operatorname{inv}_D}
:=\{\langle\alpha,\gamma\rangle\in\mathbb R_D^\times\times\mathbb R_D^\times:
\gamma=J_D(\alpha)\}.
$$

Por [Proposición 6.7.8](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-8), para cada $\alpha\in\mathbb R_D^\times$ el par $\langle\alpha,J_D(\alpha)\rangle$ pertenece al grafo. La condición $\gamma=J_D(\alpha)$ excluye cualquier otro valor para el mismo argumento. Aplicando 0.6.3 bis, de acuerdo con [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), definimos la función

$$
\operatorname{inv}_D
:=\langle\mathbb R_D^\times,\langle\mathbb R_D^\times,G_{\operatorname{inv}_D}\rangle\rangle.
$$

Usaremos la notación

$$
\boxed{
\operatorname{inv}_D:\mathbb R_D^\times\longrightarrow\mathbb R_D^\times,
\qquad
\alpha^{-1_D}:=\operatorname{inv}_D(\alpha)=J_D(\alpha).
}
$$

Ningún par del grafo tiene primera coordenada $0_D$. El teorema siguiente justifica el nombre de **inverso multiplicativo** para el valor que acabamos de definir en cada cortadura no nula.

Al construir el grafo del inverso solo admitimos como primera coordenada una cortadura distinta de cero. Para una cortadura negativa invertimos su opuesta positiva y volvemos a cambiar el signo. En ambos casos el valor es un subconjunto de $\mathbb Q$.

### Teorema 6.7.10 — Ley del inverso multiplicativo {#ta-i-6-7-10}

Para toda $\alpha\in\mathbb R_D^\times$ se cumple

$$
\boxed{\alpha\cdot_D\alpha^{-1_D}=1_D=\alpha^{-1_D}\cdot_D\alpha.}
$$

**Demostración.**

Por 6.5.2 y 6.7.8, $\alpha$ y $\alpha^{-1_D}$ son ambas positivas o ambas negativas. En el primer caso $\alpha^{-1_D}=\operatorname{inv}_D^+(\alpha)$ y los dos productos coinciden con los productos positivos por 6.5.4 y 6.5.6. Las dos igualdades se siguen de [Teorema 6.7.4](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-4).

En el segundo caso, pongamos $\beta=-_D\alpha$ y $\gamma=\operatorname{inv}_D^+(\beta)$. Ambas cortaduras son positivas por 6.5.3 y 6.7.2. Por definición $\alpha^{-1_D}=-_D\gamma$, luego $-_D(\alpha^{-1_D})=\gamma$ por la involutividad del opuesto (6.6.3). La regla del producto de dos cortaduras negativas y la ley del inverso positivo dan, en cada orden,

$$
\begin{aligned}
\alpha\cdot_D\alpha^{-1_D}
&=(-_D\alpha)\cdot_D^+\bigl(-_D(\alpha^{-1_D})\bigr)
=\beta\cdot_D^+\gamma=1_D,\\
\alpha^{-1_D}\cdot_D\alpha
&=\bigl(-_D(\alpha^{-1_D})\bigr)\cdot_D^+(-_D\alpha)
=\gamma\cdot_D^+\beta=1_D.
\end{aligned}
$$

Esto demuestra las dos igualdades. ∎

### Definición 6.7.11 — División de Dedekind (operación derivada) {#ta-i-6-7-11}

Sean $\alpha\in\mathbb R_D$ y $\beta\in\mathbb R_D^\times$. Definimos el **cociente de Dedekind** por

$$
\boxed{\alpha\div_D\beta:=\alpha\cdot_D\beta^{-1_D}.}
$$

Para cada $\beta\neq0_D$, la función de [Definición 6.7.9](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-9) da un único valor $\beta^{-1_D}\in\mathbb R_D^\times$. A su vez, la multiplicación de [Definición 6.5.6](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-6) asigna al par $\langle\alpha,\beta^{-1_D}\rangle$ un único producto, que pertenece a $\mathbb R_D$ por [Proposición 6.5.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-5). Para definir el cociente basta esta unicidad de los valores de ambas funciones.

Por separación en $(\mathbb R_D\times\mathbb R_D^\times)\times\mathbb R_D$ obtenemos el grafo

$$
G_{\div_D}:=
\{\langle\langle\alpha,\beta\rangle,\gamma\rangle
\in(\mathbb R_D\times\mathbb R_D^\times)\times\mathbb R_D:
\gamma=\alpha\cdot_D\beta^{-1_D}\}.
$$

La regla de 0.6.3 bis, con las convenciones de [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), determina así la función

$$
\div_D:=\langle\mathbb R_D\times\mathbb R_D^\times,
\langle\mathbb R_D,G_{\div_D}\rangle\rangle,
$$

con dominio y codominio dados por

$$
\boxed{\div_D:\mathbb R_D\times\mathbb R_D^\times\longrightarrow\mathbb R_D.}
$$

La restricción afecta solo al divisor. El cociente $\alpha\div_D0_D$ no está definido porque $0_D$ está fuera del dominio del inverso de [Definición 6.7.9](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-9). En cambio, para $\beta\neq0_D$, la definición del producto de [Definición 6.5.6](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-6) y la regla del cero de [Proposición 6.5.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-5) dan

$$
0_D\div_D\beta=0_D\cdot_D\beta^{-1_D}=0_D.
$$

La misma regla impide que $0_D$ tenga inverso multiplicativo. Para toda cortadura $\gamma$ se tiene $0_D\cdot_D\gamma=0_D\neq1_D$ por 6.6.2.

Cuando esté claro que los operandos son cortaduras, escribiremos también $\alpha/\beta$. Esta operación se obtiene de las funciones ya construidas, sin axiomas adicionales. La definición clásica no proporciona un algoritmo uniforme para dividir cortaduras arbitrarias.

*Consulta* · [recíproco racional](../otros/tratado-de-analisis-glosario.md#gl-reciproco-racional)

[Demostraciones de §6.7 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-7)
