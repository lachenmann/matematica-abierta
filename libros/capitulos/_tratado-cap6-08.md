## 6.8. Leyes de cuerpo {#sec-ta-6-8}

El orden de las cortaduras se definió por inclusión. ¿Qué ocurre al sumar una misma cortadura a los dos miembros de una desigualdad? La respuesta nos permitirá reconocer cuándo una diferencia es positiva, paso que necesitaremos al distribuir un producto sobre una suma de términos de signos opuestos.

Probaremos primero las leyes del producto de cortaduras positivas. Allí podemos razonar con los racionales que intervienen en la definición del producto. Para extender esas leyes a todas las cortaduras usaremos la definición del producto por signos y las propiedades del grupo aditivo.

### Proposición 6.8.1 — Invariancia del orden por traslación {#ta-i-6-8-1}

Para $\alpha,\beta,\gamma\in\mathbb R_D$,

$$
\boxed{
\alpha\leq_D\beta
\iff
\alpha+_D\gamma\leq_D\beta+_D\gamma,
}
$$

y

$$
\boxed{
\alpha<_D\beta
\iff
\alpha+_D\gamma<_D\beta+_D\gamma.
}
$$

**Demostración.**

Supongamos que $\alpha\leq_D\beta$, es decir, que $\alpha\subseteq\beta$. Si $x\in\alpha+_D\gamma$, podemos escribir $x=a+c$ con $a\in\alpha$ y $c\in\gamma$. Como $a\in\beta$, la misma suma muestra que $x\in\beta+_D\gamma$. Por tanto,

$$
\alpha+_D\gamma\leq_D\beta+_D\gamma.
$$

Recíprocamente, partamos de esta última desigualdad. La implicación ya demostrada nos permite sumar $-_D\gamma$ a ambos miembros. Para toda cortadura $\xi$ se tiene

$$
\begin{aligned}
(\xi+_D\gamma)+_D(-_D\gamma)
&=\xi+_D\bigl(\gamma+_D(-_D\gamma)\bigr)\\
&=\xi+_D0_D=\xi.
\end{aligned}
$$

Aplicando esta identidad a $\alpha$ y a $\beta$ recuperamos $\alpha\leq_D\beta$.

Para pasar al orden estricto basta observar que

$$
\alpha+_D\gamma=\beta+_D\gamma
\iff \alpha=\beta.
$$

La implicación de izquierda a derecha es la cancelación aditiva, y la otra resulta de sustituir iguales. La traslación preserva y refleja así tanto la desigualdad débil como la condición $\alpha\ne\beta$. Juntas equivalen a $\alpha<_D\beta$ por 5.4.3. ∎

### Corolario 6.8.2 — Signo de una diferencia {#ta-i-6-8-2}

Para $\alpha,\beta\in\mathbb R_D$,

$$
\boxed{
\alpha<_D\beta
\iff
0_D<_D\beta-_D\alpha.
}
$$

**Demostración.**

En la equivalencia para el orden estricto tomamos como sumando común $-_D\alpha$. Por la ley del opuesto y la definición de la resta,

$$
\begin{aligned}
\alpha<_D\beta
&\iff \alpha+_D(-_D\alpha)<_D\beta+_D(-_D\alpha)\\
&\iff 0_D<_D\beta-_D\alpha.
\end{aligned}
$$

∎

### Teorema 6.8.3 — Conmutatividad del producto positivo {#ta-i-6-8-3}

Si $\alpha,\beta\in\mathbb R_D^{>0}$, entonces

$$
\boxed{\alpha\cdot_D^+\beta=\beta\cdot_D^+\alpha.}
$$

**Demostración.**

Sea $x\in\alpha\cdot_D^+\beta$. Existen $a\in\alpha_{>0}$ y $b\in\beta_{>0}$ tales que $x<ab$. Como $ab=ba$ en $\mathbb Q$, el par $b,a$ muestra que $x\in\beta\cdot_D^+\alpha$. Al intercambiar de nuevo los factores obtenemos la inclusión inversa. ∎

Conviene observar que la permutación de los dos racionales solo usa la fórmula de pertenencia de 6.4.4. Si en esa fórmula sustituimos las cortaduras por dos subconjuntos cualesquiera de $\mathbb Q$, los conjuntos de racionales obtenidos en ambos órdenes siguen siendo iguales. Esta observación nos servirá al estudiar la conmutatividad del producto general.

### Teorema 6.8.4 — Asociatividad del producto positivo {#ta-i-6-8-4}

Para $\alpha,\beta,\gamma\in\mathbb R_D^{>0}$,

$$
\boxed{
(\alpha\cdot_D^+\beta)\cdot_D^+\gamma
=
\alpha\cdot_D^+(\beta\cdot_D^+\gamma).
}
$$

**Demostración.**

En cualquiera de las dos agrupaciones, el producto interior debe aportar un racional **positivo**. Para cambiar de agrupación habrá que encontrar otro racional positivo que conserve la desigualdad estricta de la definición. Todas las comparaciones y divisiones de la prueba se hacen en $\mathbb Q$. Al desarrollar las dos fórmulas de pertenencia, el argumento se aplica incluso a los conjuntos de 6.4.4 antes de probar que son cortaduras positivas.

**Primera inclusión.** Sea $x\in(\alpha\cdot_D^+\beta)\cdot_D^+\gamma$. Hay un racional $u>0$ en $\alpha\cdot_D^+\beta$ y un $c\in\gamma_{>0}$ tales que $x<uc$. A su vez, existen $a\in\alpha_{>0}$ y $b\in\beta_{>0}$ con $u<ab$. Como $c>0$, el lema [3.7.10](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-positividad-escalamiento-estricto-q) y la asociatividad racional dan

$$
x<uc<(ab)c=a(bc).
$$

Buscamos $v>0$ tal que $v<bc$ y $x<av$. La primera desigualdad situará a $v$ en $\beta\cdot_D^+\gamma$.

Si $x\leq0$, como $bc>0$, por densidad elegimos $0<v<bc$. Se cumple $x\leq0<av$.

Si $x>0$, multiplicamos $x<a(bc)$ por $a^{-1}>0$. Obtenemos $0<x/a<bc$, de modo que la densidad nos permite elegir

$$
\frac{x}{a}<v<bc.
$$

Entonces $v>0$ y, al multiplicar por $a$, resulta $x<av$. En ambos casos $a$ y $v$ prueban que $x\in\alpha\cdot_D^+(\beta\cdot_D^+\gamma)$.

**Inclusión inversa.** Sea $x\in\alpha\cdot_D^+(\beta\cdot_D^+\gamma)$. Hay un $a\in\alpha_{>0}$ y un racional $v>0$ en $\beta\cdot_D^+\gamma$ tales que $x<av$. Elegimos $b\in\beta_{>0}$ y $c\in\gamma_{>0}$ con $v<bc$. Como $a>0$,

$$
x<av<a(bc)=(ab)c.
$$

Ahora buscamos $u>0$ tal que $u<ab$ y $x<uc$.

Si $x\leq0$, elegimos por densidad $0<u<ab$, lo que da $x\leq0<uc$. Si $x>0$, multiplicamos por $c^{-1}>0$ y obtenemos $0<x/c<ab$. Elegimos entonces

$$
\frac{x}{c}<u<ab.
$$

También en este caso $u>0$ y $x<uc$. Por tanto, $u$ es un racional positivo de $\alpha\cdot_D^+\beta$ y, junto con $c$, prueba que $x\in(\alpha\cdot_D^+\beta)\cdot_D^+\gamma$. Las dos inclusiones dan la igualdad. ∎

### Teorema 6.8.5 — Distributividad positiva {#ta-i-6-8-5}

Si $\alpha,\beta,\gamma\in\mathbb R_D^{>0}$, entonces

$$
\boxed{
\alpha\cdot_D^+(\beta+_D\gamma)
=
(\alpha\cdot_D^+\beta)+_D(\alpha\cdot_D^+\gamma).
}
$$

**Demostración.**

Por [Lema 6.4.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-2), las cortaduras $\beta$ y $\gamma$ contienen a $0_{\mathbb Q}$. En consecuencia, $0=0+0\in\beta+_D\gamma$. El mismo lema muestra que $\beta+_D\gamma$ es positiva, de modo que el producto del primer miembro está definido.

**Del producto a la suma.** Sea $x\in\alpha\cdot_D^+(\beta+_D\gamma)$. Existen $a\in\alpha_{>0}$ y $u\in(\beta+_D\gamma)_{>0}$ tales que $x<au$. La definición de suma nos da una representación

$$
u=b_0+c_0,\qquad b_0\in\beta,\quad c_0\in\gamma.
$$

Para usar $a$ como factor en los dos productos del segundo miembro necesitamos que **ambos sumandos sean positivos**. Aunque $u>0$, la representación dada podría no cumplir esta condición.

Si $b_0>0$ y $c_0>0$, tomamos $b=b_0$ y $c=c_0$. Si $b_0\leq0$, elegimos un racional positivo $d\in\beta$, que existe por la positividad de $\beta$. Por densidad hay un racional $b$ tal que

$$
0<b<\min\{u,d\}.
$$

Como $b<d$, la clausura inferior da $b\in\beta$. Pongamos $c=u-b$. Por un lado, $b<u$ da $c>0$. Por otro, $b_0<b$ implica

$$
c=u-b<u-b_0=c_0,
$$

luego $c\in\gamma$.

Si $c_0\leq0$, elegimos un racional positivo $e\in\gamma$ y tomamos $0<c<\min\{u,e\}$. Así, $c\in\gamma$ y $b=u-c$ satisface $0<b<u-c_0=b_0$, de modo que $b\in\beta$. En todos los casos hemos conseguido

$$
u=b+c,\qquad b\in\beta_{>0},\quad c\in\gamma_{>0}.
$$

Por distributividad en $\mathbb Q$ tenemos $x<a(b+c)=ab+ac$. Nos falta descomponer $x$ en dos racionales, uno menor que $ab$ y otro menor que $ac$. Para ello escribimos $x-ac<ab$ y elegimos por densidad

$$
x-ac<y<ab.
$$

Con $z=x-y$ se cumple $z<ac$. Por tanto,

$$
y\in\alpha\cdot_D^+\beta,\qquad
z\in\alpha\cdot_D^+\gamma.
$$

Para estas dos pertenencias no se exige que $y$ o $z$ sean positivos. Puesto que $x=y+z$, obtenemos la primera inclusión.

**De la suma al producto.** Sea ahora

$$
x\in(\alpha\cdot_D^+\beta)+_D(\alpha\cdot_D^+\gamma).
$$

Escribimos $x=y+z$ con $y\in\alpha\cdot_D^+\beta$ y $z\in\alpha\cdot_D^+\gamma$. Por la definición de los dos productos, hay racionales

$$
a_1,a_2\in\alpha_{>0},\qquad
b\in\beta_{>0},\quad c\in\gamma_{>0}
$$

tales que $y<a_1b$ y $z<a_2c$. Los factores $a_1$ y $a_2$ pueden ser distintos. Para sustituirlos por un mismo factor, tomamos $m=\max\{a_1,a_2\}$. Como $m$ es uno de esos dos racionales, pertenece a $\alpha$. Por ausencia de máximo hay un $a\in\alpha$ con $m<a$.

Ahora $a>0$ y, como $b,c>0$, se tiene

$$
\begin{aligned}
x=y+z&<a_1b+a_2c\\
     &<ab+ac=a(b+c).
\end{aligned}
$$

Puesto que $b+c>0$ y $b+c\in\beta+_D\gamma$, los racionales $a$ y $b+c$ prueban que $x\in\alpha\cdot_D^+(\beta+_D\gamma)$. Queda demostrada la otra inclusión. ∎

### Lema 6.8.6 — Opuesto de una suma {#ta-i-6-8-6}

Para $\alpha,\beta\in\mathbb R_D$,

$$
\boxed{
-_D(\alpha+_D\beta)
=
(-_D\alpha)+_D(-_D\beta).
}
$$

**Demostración.**

Para identificar el opuesto de $\alpha+_D\beta$ basta encontrar una cortadura que, sumada a ella, dé $0_D$. Por asociatividad y conmutatividad de la suma,

$$
\begin{aligned}
&(\alpha+_D\beta)+_D\bigl((-_D\alpha)+_D(-_D\beta)\bigr)\\
&\quad=\bigl(\alpha+_D(-_D\alpha)\bigr)
+_D\bigl(\beta+_D(-_D\beta)\bigr)\\
&\quad=0_D+_D0_D=0_D.
\end{aligned}
$$

Por la unicidad del inverso aditivo ([Corolario 6.3.11 bis](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-11-bis)), $(-_D\alpha)+_D(-_D\beta)$ es el opuesto buscado. ∎

### Lema 6.8.7 — Reglas de signo para el producto {#ta-i-6-8-7}

Para $\alpha,\beta\in\mathbb R_D$,

$$
\boxed{(-_D\alpha)\cdot_D\beta=-_D(\alpha\cdot_D\beta),}
$$

$$
\boxed{\alpha\cdot_D(-_D\beta)=-_D(\alpha\cdot_D\beta),}
$$

y

$$
\boxed{(-_D\alpha)\cdot_D(-_D\beta)=\alpha\cdot_D\beta.}
$$

**Demostración.**

Por la definición 6.5.4, un factor nulo da producto nulo. Como $-_D0_D=0_D$, las tres igualdades se cumplen si $\alpha=0_D$ o $\beta=0_D$.

Supongamos que ambos factores son no nulos. Por [Proposición 6.5.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-2), cada uno es positivo o negativo. Para aplicar la definición del producto recordemos que el opuesto invierte el signo ([Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3)) y que tomar dos veces el opuesto devuelve la cortadura inicial ([Lema 6.6.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-3)).

Sea $A=\alpha$ si $\alpha>_D0_D$ y $A=-_D\alpha$ si $\alpha<_D0_D$. Definimos $B$ del mismo modo a partir de $\beta$. Entonces $A$ y $B$ son positivas. Escribamos

$$
P=A\cdot_D^+B.
$$

Las cuatro posibilidades para el par $(\alpha,\beta)$ son $(A,B)$, $(A,-_DB)$, $(-_DA,B)$ y $(-_DA,-_DB)$. La definición del producto da

$$
\begin{aligned}
A\cdot_D B&=P,\\
A\cdot_D(-_DB)&=-_DP,\\
(-_DA)\cdot_D B&=-_DP,\\
(-_DA)\cdot_D(-_DB)&=P.
\end{aligned}
$$

En la segunda igualdad el factor positivo que se obtiene de $-_DB$ es $-_D(-_DB)=B$. En la tercera se recupera $A$ y en la cuarta se recuperan los dos factores, por [Lema 6.6.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-3).

Tomar el opuesto del **primer factor** intercambia la primera igualdad con la tercera y la segunda con la cuarta. Tomar el opuesto del **segundo factor** intercambia la primera con la segunda y la tercera con la cuarta. En cada intercambio el valor pasa de $P$ a $-_DP$ o de $-_DP$ a $P$. Como $-_D(-_DP)=P$, en ambos sentidos el nuevo valor es el opuesto del anterior. Esto prueba las dos primeras identidades sin usar la conmutatividad del producto general ni la distributividad.

Aplicamos ahora esas dos identidades sucesivamente y, por último, [Lema 6.6.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-3). Resulta

$$
\begin{aligned}
(-_D\alpha)\cdot_D(-_D\beta)
&=-_D\bigl(\alpha\cdot_D(-_D\beta)\bigr)\\
&=-_D\bigl(-_D(\alpha\cdot_D\beta)\bigr)\\
&=\alpha\cdot_D\beta.
\end{aligned}
$$

∎

### Proposición 6.8.8 — Distributividad para un factor positivo {#ta-i-6-8-8}

Si $\alpha>_D0_D$, entonces, para $\beta,\gamma\in\mathbb R_D$,

$$
\boxed{
\alpha\cdot_D(\beta+_D\gamma)
=
\alpha\cdot_D\beta+_D\alpha\cdot_D\gamma.
}
$$

**Demostración.**

Fijemos $\alpha>_D0_D$ y abreviemos $\alpha\cdot_D\xi$ por $F(\xi)$. La definición del producto y el lema 6.8.7 dan

$$
F(0_D)=0_D,\qquad F(-_D\xi)=-_DF(\xi).
$$

Queremos probar que $F(\beta+_D\gamma)=F(\beta)+_DF(\gamma)$. Distinguimos los signos de $\beta$ y $\gamma$ por 6.5.2.

**Un sumando nulo o dos sumandos positivos.** Si $\beta=0_D$, ambos miembros se reducen a $F(\gamma)$. Si $\gamma=0_D$, se reducen a $F(\beta)$. Cuando ambos sumandos son positivos, también lo es su suma, como vimos al comienzo de la prueba de [Teorema 6.8.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-5). Por tanto, los tres productos coinciden con los productos positivos y se aplica ese teorema.

**Dos sumandos negativos.** Sean $B=-_D\beta$ y $C=-_D\gamma$. Ambas cortaduras son positivas y $\beta=-_DB$, $\gamma=-_DC$. Por [Lema 6.8.6](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-6) tenemos $\beta+_D\gamma=-_D(B+_DC)$. Usamos la regla del opuesto para $F$, la distributividad ya probada para $B,C$ y de nuevo el lema sobre el opuesto de una suma. Obtenemos

$$
\begin{aligned}
F(\beta+_D\gamma)
&=F\bigl(-_D(B+_DC)\bigr)\\
&=-_DF(B+_DC)\\
&=-_D\bigl(F(B)+_DF(C)\bigr)\\
&=\bigl(-_DF(B)\bigr)+_D\bigl(-_DF(C)\bigr)\\
&=F(\beta)+_DF(\gamma).
\end{aligned}
$$

**Sumandos de signos opuestos.** Supongamos $\beta>_D0_D>_D\gamma$ y pongamos $C=-_D\gamma$. Entonces $C>_D0_D$ y $\gamma=-_DC$. En este caso la identidad que buscamos toma la forma

$$
F(\beta-_DC)=F(\beta)-_DF(C).
$$

Por el tercero excluido, o bien $\beta=C$ o bien $\beta\ne C$. En el segundo caso, por la totalidad del orden de Dedekind (5.4.2), tenemos $C<_D\beta$ o $\beta<_DC$. Cuando son distintas, escribiremos la mayor como suma de la menor y una diferencia positiva. Así podremos aplicar la distributividad positiva antes de efectuar una resta.

Si $\beta=C$, el primer miembro es $F(0_D)=0_D$ y el segundo es $F(\beta)-_DF(\beta)=0_D$.

Si $C<_D\beta$, sea $\delta=\beta-_DC$. Por [Corolario 6.8.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-2) se tiene $0_D<_D\delta$. Las leyes aditivas dan $C+_D\delta=\beta$. La distributividad para sumandos positivos da entonces

$$
F(\beta)=F(C)+_DF(\delta).
$$

Al sumar $-_DF(C)$ a ambos miembros y reagrupar obtenemos

$$
F(\beta)-_DF(C)=F(\delta)=F(\beta-_DC).
$$

Si $\beta<_DC$, sea $\delta=C-_D\beta$. Ahora $\delta>_D0_D$ y $C=\beta+_D\delta$. Por la distributividad positiva,

$$
F(C)=F(\beta)+_DF(\delta).
$$

Como $\beta+_D\delta=C$, al sumar $-_DC$ y reagrupar resulta $(\beta-_DC)+_D\delta=0_D$. Por conmutatividad de la suma y unicidad del opuesto (6.3.11 bis), $\beta-_DC=-_D\delta$. De igual manera, la igualdad para $F(C)$ da

$$
\begin{aligned}
\bigl(F(\beta)-_DF(C)\bigr)+_DF(\delta)
&=\bigl(F(\beta)+_DF(\delta)\bigr)-_DF(C)\\
&=F(C)-_DF(C)=0_D.
\end{aligned}
$$

Luego

$$
\begin{aligned}
F(\beta)-_DF(C)&=-_DF(\delta)\\
&=F(-_D\delta)=F(\beta-_DC).
\end{aligned}
$$

Por último, si $\beta<_D0_D<_D\gamma$, el caso anterior se aplica a $\gamma,\beta$. Usando dos veces la conmutatividad de la suma obtenemos

$$
\begin{aligned}
F(\beta+_D\gamma)&=F(\gamma+_D\beta)\\
&=F(\gamma)+_DF(\beta)\\
&=F(\beta)+_DF(\gamma).
\end{aligned}
$$

∎

### Teorema 6.8.9 — Conmutatividad de la multiplicación {#ta-i-6-8-9}

Para $\alpha,\beta\in\mathbb R_D$,

$$
\boxed{\alpha\cdot_D\beta=\beta\cdot_D\alpha.}
$$

**Demostración.**

Usaremos la descripción de $M_D(\alpha,\beta)$ por pertenencia de la definición 6.5.4. Para abreviar, escribimos $O(S)$ por $\Omega_D(S)$ y $P(S,T)$ por $\Pi_D^+(S,T)$. Como en la nota que sigue a esa definición, los símbolos designan aquí los conjuntos dados por las fórmulas de 6.3.2 y 6.4.4 para cualesquiera $S,T\subseteq\mathbb Q$. Podemos así comparar esos conjuntos sin usar [Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3) para determinar el signo de un opuesto.

Sea $q\in\mathbb Q$. La condición $q\in M_D(\alpha,\beta)$ es la disyunción de las cinco condiciones siguientes.

- **Un factor nulo.** Se cumple $\alpha=0_D$ o $\beta=0_D$, y además $q\in0_D$.
- **Dos positivos.** Se tiene $\alpha>_D0_D$, $\beta>_D0_D$ y $q\in P(\alpha,\beta)$.
- **Dos negativos.** Se tiene $\alpha<_D0_D$, $\beta<_D0_D$ y $q\in P(O(\alpha),O(\beta))$.
- **Positivo y negativo.** Se tiene $\alpha>_D0_D>_D\beta$ y $q\in O(P(\alpha,O(\beta)))$.
- **Negativo y positivo.** Se tiene $\beta>_D0_D>_D\alpha$ y $q\in O(P(O(\alpha),\beta))$.

Por el intercambio de racionales de la prueba de [Teorema 6.8.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-3) tenemos $P(S,T)=P(T,S)$. Al permutar $\alpha$ y $\beta$, la primera condición se conserva por la simetría de la disyunción. La segunda y la tercera se conservan por esa igualdad de conjuntos.

La cuarta condición para $\alpha,\beta$ equivale a la quinta para $\beta,\alpha$. En efecto, se exige en ambas $\alpha>_D0_D>_D\beta$ y, por el mismo argumento de [Teorema 6.8.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-3),

$$
P(\alpha,O(\beta))=P(O(\beta),\alpha).
$$

Dos conjuntos iguales tienen los mismos racionales exteriores. Por ello también coinciden los conjuntos obtenidos al aplicarles $O$. Al intercambiar de nuevo $\alpha$ y $\beta$ obtenemos la equivalencia restante entre la quinta condición y la cuarta.

En consecuencia, para todo $q\in\mathbb Q$,

$$
q\in M_D(\alpha,\beta)\iff q\in M_D(\beta,\alpha).
$$

Por extensionalidad ([Teorema 0.2.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-4)) los dos conjuntos son iguales. La definición 6.5.6 identifica estos conjuntos con los productos del enunciado. ∎

*Observación.* También podríamos haber distinguido los signos de ambas cortaduras por [Proposición 6.5.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-2). La prueba anterior parte de una disyunción dada por la pertenencia de $q$ y la transforma en otra. Para esta igualdad de conjuntos se prescinde del tercero excluido. La demostración de que el producto pertenece siempre a $\mathbb R_D$ en 6.5.5 es una cuestión distinta.

### Teorema 6.8.10 — Asociatividad de la multiplicación {#ta-i-6-8-10}

Para $\alpha,\beta,\gamma\in\mathbb R_D$,

$$
\boxed{(\alpha\cdot_D\beta)\cdot_D\gamma
=\alpha\cdot_D(\beta\cdot_D\gamma).}
$$

**Demostración.**

Si algún factor es nulo, el producto que lo contiene es nulo y las dos agrupaciones dan $0_D$. Supongamos que los tres factores son no nulos. Por 6.5.2 cada uno es positivo o negativo.

Para cada uno de ellos, digamos $\xi$, tomemos $N(\xi)=\xi$ si $\xi>_D0_D$ y $N(\xi)=-_D\xi$ si $\xi<_D0_D$. En ambos casos $N(\xi)>_D0_D$ por [Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3). En el segundo caso recuperamos $\xi=-_DN(\xi)$ por [Lema 6.6.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-3). Escribamos

$$
A=N(\alpha),\qquad B=N(\beta),\qquad C=N(\gamma).
$$

**Tres factores positivos.** Los productos $A\cdot_D B$ y $B\cdot_D C$ son positivos por [Proposición 6.5.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-5). Así, en las dos agrupaciones podemos usar el producto positivo en las dos multiplicaciones. Por [Teorema 6.8.4](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-4),

$$
\begin{aligned}
(A\cdot_D B)\cdot_D C
&=(A\cdot_D^+B)\cdot_D^+C\\
&=A\cdot_D^+(B\cdot_D^+C)\\
&=A\cdot_D(B\cdot_D C).
\end{aligned}
$$

**Cambio de signo de un factor.** Veamos por qué la igualdad anterior se conserva al sustituir cualquiera de los factores por su opuesto. Denotemos las dos expresiones, con sus paréntesis, por

$$
\begin{aligned}
L(X,Y,Z)&=(X\cdot_D Y)\cdot_D Z,\\
R(X,Y,Z)&=X\cdot_D(Y\cdot_D Z).
\end{aligned}
$$

Si cambiamos el signo del factor central, el lema 6.8.7 da

$$
\begin{aligned}
L(X,-_DY,Z)
&=\bigl(-_D(X\cdot_D Y)\bigr)\cdot_D Z\\
&=-_DL(X,Y,Z),\\
R(X,-_DY,Z)
&=X\cdot_D\bigl(-_D(Y\cdot_D Z)\bigr)\\
&=-_DR(X,Y,Z).
\end{aligned}
$$

Si sustituimos $X$ por $-_DX$, en $L$ aplicamos la regla de signo al producto interior y luego al exterior. En $R$ basta aplicarla al exterior. Si sustituimos $Z$ por $-_DZ$, ocurre lo inverso. Obtenemos así

$$
\begin{aligned}
L(-_DX,Y,Z)&=-_DL(X,Y,Z),\\
R(-_DX,Y,Z)&=-_DR(X,Y,Z),\\
L(X,Y,-_DZ)&=-_DL(X,Y,Z),\\
R(X,Y,-_DZ)&=-_DR(X,Y,Z).
\end{aligned}
$$

Partimos de $L(A,B,C)=R(A,B,C)$ y tomamos el opuesto en cada posición cuyo factor original era negativo. Cada sustitución cambia ambos miembros por sus opuestos y, por tanto, conserva la igualdad. Las ocho combinaciones de signos quedan cubiertas. Con cero o dos factores negativos se conserva el valor positivo inicial, y con uno o tres se obtiene su opuesto. En todos los casos $L(\alpha,\beta,\gamma)=R(\alpha,\beta,\gamma)$. ∎

### Teorema 6.8.11 — Distributividad general {#ta-i-6-8-11}

Para $\alpha,\beta,\gamma\in\mathbb R_D$,

$$
\boxed{
\alpha\cdot_D(\beta+_D\gamma)
=
\alpha\cdot_D\beta+_D\alpha\cdot_D\gamma.
}
$$

También

$$
\boxed{
(\beta+_D\gamma)\cdot_D\alpha
=
\beta\cdot_D\alpha+_D\gamma\cdot_D\alpha.
}
$$

**Demostración.**

Si $\alpha=0_D$, el miembro izquierdo de la primera igualdad es $0_D$ y el derecho es $0_D+_D0_D=0_D$. Si $\alpha>_D0_D$, la igualdad es [Proposición 6.8.8](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-8).

Queda el caso $\alpha<_D0_D$. Sea $A=-_D\alpha$. Por los lemas 6.5.3 y 6.6.3, $A>_D0_D$ y $\alpha=-_DA$. Podemos aplicar [Proposición 6.8.8](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-8) con el factor $A$. Las reglas de signo del lema 6.8.7 y la fórmula del opuesto de una suma ([Lema 6.8.6](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-6)) dan

$$
\begin{aligned}
\alpha\cdot_D(\beta+_D\gamma)
&=-_D\bigl(A\cdot_D(\beta+_D\gamma)\bigr)\\
&=-_D\bigl(A\cdot_D\beta+_DA\cdot_D\gamma\bigr)\\
&=\bigl(-_D(A\cdot_D\beta)\bigr)
  +_D\bigl(-_D(A\cdot_D\gamma)\bigr)\\
&=\alpha\cdot_D\beta+_D\alpha\cdot_D\gamma.
\end{aligned}
$$

Para obtener la segunda igualdad, usamos la conmutatividad del producto ([Teorema 6.8.9](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-9)) antes y después de distribuir por la izquierda. Así,

$$
\begin{aligned}
(\beta+_D\gamma)\cdot_D\alpha
&=\alpha\cdot_D(\beta+_D\gamma)\\
&=\alpha\cdot_D\beta+_D\alpha\cdot_D\gamma\\
&=\beta\cdot_D\alpha+_D\gamma\cdot_D\alpha.
\end{aligned}
$$

∎

### Teorema 6.8.12 — $\mathbb R_D$ es un cuerpo {#ta-i-6-8-12}

La estructura

$$
\boxed{(\mathbb R_D,+_D,\cdot_D,0_D,1_D)}
$$

es un cuerpo.

**Demostración.**

Por [Teorema 6.3.10](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-10), la suma hace de $\mathbb R_D$ un grupo abeliano con neutro $0_D$. El producto es conmutativo y asociativo por [Teorema 6.8.9](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-9) y [Teorema 6.8.10](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-10). Tiene por unidad a $1_D$ según [Teorema 6.6.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-5) y es distributivo respecto de la suma por ambos lados según [Teorema 6.8.11](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-11). Tenemos, pues, un anillo conmutativo con unidad.

Además, $0_D\ne1_D$ por [Proposición 6.6.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-2) y cada cortadura no nula tiene inverso multiplicativo por [Teorema 6.7.10](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-10). Se satisfacen así todas las condiciones de la definición de cuerpo ([Convención 3.6.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-convencion-cuerpo)). ∎

### Proposición 6.8.13 — Compatibilidad del orden de Dedekind con las operaciones {#ta-i-6-8-13}

Para cualesquiera $\alpha,\beta,\gamma\in\mathbb R_D$ se cumplen las dos propiedades siguientes.

1. Si $\alpha\le_D\beta$, entonces
   $$
   \alpha+_D\gamma\le_D\beta+_D\gamma.
   $$
2. Si $0_D\le_D\alpha$ y $0_D\le_D\beta$, entonces
   $$
   \boxed{0_D\le_D\alpha\cdot_D\beta.}
   $$

**Demostración.**

La primera afirmación es la implicación directa de [Proposición 6.8.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-1). Para la segunda, supongamos $0_D\leq_D\alpha$ y $0_D\leq_D\beta$. Por la tricotomía de 6.5.2, cada factor es nulo o estrictamente positivo.

Si uno de ellos es nulo, el producto es $0_D$ por la definición 6.5.4. Si ambos son positivos, [Proposición 6.5.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-5) da $0_D<_D\alpha\cdot_D\beta$. En los dos casos se cumple $0_D\leq_D\alpha\cdot_D\beta$. ∎

Por conmutatividad de la suma, de $\alpha\leq_D\beta$ se sigue $\gamma+_D\alpha\leq_D\gamma+_D\beta$. Para ver además que $\gamma\cdot_D\alpha\leq_D\gamma\cdot_D\beta$ cuando $0_D<_D\gamma$, traslademos la desigualdad inicial por $-_D\alpha$. Se obtiene $0_D\leq_D\beta-_D\alpha$. Por la segunda afirmación y la distributividad,

$$
0_D\leq_D\gamma\cdot_D(\beta-_D\alpha)
=\gamma\cdot_D\beta-_D\gamma\cdot_D\alpha.
$$

Basta sumar $\gamma\cdot_D\alpha$ a ambos miembros para obtener la comparación buscada.

### Teorema 6.8.14 — El modelo de Dedekind es un cuerpo ordenado {#ta-i-6-8-14}

La estructura

$$
\boxed{(\mathbb R_D,+_D,\cdot_D,0_D,1_D,\le_D)}
$$

es un cuerpo ordenado.

**Demostración.**

Por [Teorema 6.8.12](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-12), las operaciones y las constantes indicadas hacen de $\mathbb R_D$ un cuerpo. La inclusión es un orden total en este conjunto por [Teorema 5.4.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-2). Por [Proposición 6.8.13](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-13), las traslaciones preservan ese orden y el producto de dos elementos no negativos es no negativo. Estas son las dos condiciones de compatibilidad de [Definición 4.1.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado). ∎

### Corolario 6.8.15 — La aplicación canónica es una incrustación de cuerpos ordenados {#ta-i-6-8-15}

La aplicación

$$
\boxed{\iota_D:\mathbb Q\hookrightarrow\mathbb R_D}
$$

es una incrustación de cuerpos ordenados. En particular, para cualesquiera $p,q\in\mathbb Q$,

$$
\begin{aligned}
\iota_D(p+q)&=\iota_D(p)+_D\iota_D(q),\\
\iota_D(pq)&=\iota_D(p)\cdot_D\iota_D(q),\\
\iota_D(0_{\mathbb Q})&=0_D,\\
\iota_D(1_{\mathbb Q})&=1_D,\\
p\le q&\iff\iota_D(p)\le_D\iota_D(q).
\end{aligned}
$$

**Demostración.**

Sabemos por [4.1.4](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-q-cuerpo-ordenado) que $\mathbb Q$ es un cuerpo ordenado y acabamos de probar lo mismo para $\mathbb R_D$. Consideremos la misma función $\iota_D$ de 5.5.1, que a cada racional $q$ le asigna su sección inferior $\delta_q$.

La igualdad para la suma se demostró en [Proposición 6.1.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-1-5) y la del producto en [Proposición 6.5.7](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-7). Por [Definición 6.2.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-2-1) y [Definición 6.6.1](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-6-1), las secciones de $0_{\mathbb Q}$ y $1_{\mathbb Q}$ son precisamente $0_D$ y $1_D$.

Por último, [Proposición 5.5.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-2) asegura que $\iota_D$ preserva y refleja el orden, y [Corolario 5.5.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-3) prueba su inyectividad. Se cumplen así todos los requisitos de una incrustación de cuerpos ordenados según [Definición 4.8.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-incrustacion-cuerpos-ordenados). ∎

### Corolario 6.8.16 — Compatibilidad con los inversos racionales {#ta-i-6-8-16}

Si $p\in\mathbb Q$ y $p\neq0_{\mathbb Q}$, entonces

$$
\boxed{
\iota_D(p^{-1})=\iota_D(p)^{-1_D}.
}
$$

**Demostración.**

Como $p\ne0_{\mathbb Q}$, existe su recíproco racional $p^{-1}$ y por [Proposición 3.6.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-ley-inverso-multiplicativo-racional) se tiene $pp^{-1}=1_{\mathbb Q}$. Al aplicar $\iota_D$ y usar la conservación del producto y de la unidad obtenemos

$$
\iota_D(p)\cdot_D\iota_D(p^{-1})=1_D.
$$

Por inyectividad, $\iota_D(p)\ne\iota_D(0_{\mathbb Q})=0_D$. Está definido, pues, el inverso de $\iota_D(p)$, y [Teorema 6.7.10](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-7-10) da

$$
\iota_D(p)\cdot_D\iota_D(p)^{-1_D}=1_D.
$$

Para comparar los dos inversos escribamos $A=\iota_D(p)$ y $B=\iota_D(p^{-1})$. Tenemos $A\cdot_D B=1_D$ y, por conmutatividad, $A^{-1_D}\cdot_D A=1_D$. Aplicando la ley de la unidad y la asociatividad se obtiene

$$
\begin{aligned}
B&=1_D\cdot_D B\\
&=(A^{-1_D}\cdot_D A)\cdot_D B\\
&=A^{-1_D}\cdot_D(A\cdot_D B)\\
&=A^{-1_D}\cdot_D1_D=A^{-1_D}.
\end{aligned}
$$

Es decir, $\iota_D(p^{-1})=\iota_D(p)^{-1_D}$. ∎

### Corolario 6.8.17 — Compatibilidad con la división racional {#ta-i-6-8-17}

Si $p,q\in\mathbb Q$ y $q\neq0_{\mathbb Q}$, entonces $\iota_D(q)\neq0_D$ y

$$
\iota_D(p/q)=\iota_D(p)\div_D\iota_D(q).
$$

**Demostración.**

Por la inyectividad de $\iota_D$ ([Corolario 5.5.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-3)),

$$
\iota_D(q)\ne\iota_D(0_{\mathbb Q})=0_D.
$$

Así, $\iota_D(q)$ pertenece al dominio del inverso de Dedekind. Usamos sucesivamente la definición de división racional, la conservación del producto, el corolario anterior y la definición de división de 6.7.11. Resulta

$$
\begin{aligned}
\iota_D(p/q)
&=\iota_D(pq^{-1})\\
&=\iota_D(p)\cdot_D\iota_D(q^{-1})\\
&=\iota_D(p)\cdot_D\iota_D(q)^{-1_D}\\
&=\iota_D(p)\div_D\iota_D(q).
\end{aligned}
$$

La única restricción recae sobre el divisor. La igualdad vale también cuando $p=0_{\mathbb Q}$. ∎

Hay otra manera de reconocer el cociente. Si el divisor es distinto de cero, multiplicar por él es inyectivo. Basta entonces comprobar que el producto de la imagen del cociente por la imagen del divisor da la imagen del dividendo. La unicidad identifica los dos resultados de dividir.

*Consulta* · [cuerpo ordenado](../otros/tratado-de-analisis-glosario.md#gl-cuerpo-ordenado)

[Demostraciones de §6.8 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-8)
