## 4.7. Formulaciones equivalentes de completitud {#sec-ta-4-7}

Si $A$ tiene supremo, este se encuentra entre cada elemento de $A$ y cada cota superior de $A$. ¿Qué ocurriría si, en lugar de tomar todas las cotas superiores, nos dieran solo algunas? Podría haber más de un punto entre los dos conjuntos. Veremos que la existencia de al menos uno en todos los casos caracteriza la completitud.

### Definición 4.7.1 — Propiedad de separación {#ta-propiedad-separacion}

Un cuerpo ordenado $F$ tiene la **propiedad de separación** si se cumple la siguiente condición. Dados dos subconjuntos no vacíos $A,B\subseteq F$ tales que

$$
a\leq b
\qquad
\text{para todo }a\in A,\ b\in B,
$$

existe $c\in F$ tal que

$$
a\leq c\leq b
\qquad
\text{para todo }a\in A,\ b\in B.
$$

Llamaremos a $c$ un *separador* de $A$ y $B$. Las desigualdades admiten la igualdad. Si un elemento $x$ pertenece a ambos conjuntos, todo separador satisface $x\leq c\leq x$ y, por tanto, coincide con $x$. Tampoco se exige que $A\cup B=F$. La noción de cortadura de Dedekind se introducirá en el capítulo siguiente.

**No vaciedad y habitabilidad.** Decir que $A$ es no vacío significa que $A\ne\varnothing$. Decir que está habitado significa que existe un $a_0\in A$. En la lógica clásica del tratado podemos pasar de la primera afirmación a la segunda. En efecto, por el principio del tercero excluido, o bien existe tal elemento o bien $A$ carece de elementos. En el segundo caso, por extensionalidad, $A=\varnothing$.

En la **versión positiva** de la propiedad de separación se parte de conjuntos habitados, con testigos $a_0\in A$ y $b_0\in B$, y se pide igualmente la existencia de un separador. Para el supremo y el ínfimo procederemos del mismo modo, dando un testigo de pertenencia al conjunto del que se busca el extremo.

### Teorema 4.7.2 — Equivalencia entre propiedad del supremo y separación {#ta-supremo-equivale-separacion}

En un cuerpo ordenado $F$ las siguientes afirmaciones son equivalentes.

1. $F$ tiene la propiedad del supremo.
2. $F$ tiene la propiedad de separación.

**Demostración.**

**Del supremo a la separación.** Sean $A,B$ como en la definición anterior. Todo elemento de $B$ es cota superior de $A$. Fijemos $b_0\in B$, lo que es posible por la no vaciedad de $B$. Así disponemos de una cota superior de $A$ y, por la primera propiedad, existe

$$
c:=\sup A.
$$

Por ser cota superior, $c$ satisface $a\leq c$ para todo $a\in A$. Por ser la menor de esas cotas, satisface $c\leq b$ para todo $b\in B$. Luego $c$ separa los dos conjuntos.

**De la separación al supremo.** Sea $A\subseteq F$ no vacío y acotado superiormente. Formemos por separación en $F$ el conjunto de todas sus cotas superiores,

$$
U:=\{u\in F:\forall a\in A\;(a\leq u)\}.
$$

La hipótesis de acotación proporciona una cota $u_0$ y, por tanto, un elemento de $U$. Como cada $a\in A$ es menor o igual que cada $u\in U$, la segunda propiedad proporciona $c\in F$ tal que

$$
a\leq c\leq u
\qquad
\text{para todo }a\in A,\ u\in U.
$$

Al fijar $u=u_0$ obtenemos $a\leq c$ para todo $a\in A$. Así $c\in U$. Ahora podemos fijar $a_0\in A$ por la no vaciedad de $A$. Al tomar $a=a_0$ obtenemos $c\leq u$ para todo $u\in U$. Por tanto $c$ es la menor de las cotas superiores de $A$, es decir, $c=\sup A$. ∎

En las versiones positivas, el primer argumento utiliza $a_0$ para aplicar la propiedad del supremo y $b_0$ como cota. El segundo utiliza $a_0$ y $u_0$ para aplicar la propiedad de separación. Con esos testigos, ambas implicaciones prescinden del tercero excluido.

### Definición 4.7.3 — Principio de intersección de intervalos cerrados {#ta-principio-interseccion-intervalos-cerrados}

Un cuerpo ordenado $F$ satisface el **principio de intersección de intervalos cerrados** si, para todo conjunto no vacío $I$ y cualesquiera dos familias de elementos de $F$,

$$
(a_i)_{i\in I},
\qquad
(b_i)_{i\in I},
$$

la condición

$$
a_i\leq b_j
\qquad
\text{para todos }i,j\in I
$$

implica que

$$
\boxed{\bigcap_{i\in I}[a_i,b_i]\ne\varnothing.}
$$

Cada extremo izquierdo debe ser menor o igual que **todos** los extremos derechos. Si solo exigiéramos $a_i\leq b_i$ para cada $i$, los intervalos $[0,0]$ y $[1,1]$ cumplirían ese requisito y, sin embargo, carecerían de punto común. La condición cruzada los excluye, pues exigiría $1\leq0$.

Las familias son funciones de $I$ en $F$. No se exige que los intervalos estén encajados ni que el conjunto de índices tenga un orden. La intersección se forma dentro de $F$ y consta de los $c\in F$ para los que $a_i\leq c\leq b_i$ en cada índice $i$.

En la **versión positiva** se da un índice $i_0\in I$ y, bajo la misma condición cruzada, se exige

$$
\boxed{\exists c\in F\;\forall i\in I\;(a_i\leq c\leq b_i).}
$$

Hay aquí dos usos posibles del paso de no vaciedad a habitabilidad. Si disponemos del principio en su forma positiva y solo sabemos que $I\ne\varnothing$, necesitamos obtener un índice para aplicarlo. A la inversa, si disponemos del principio en su forma original y pedimos un punto común, necesitamos obtenerlo de la no vaciedad de la intersección.

### Teorema 4.7.4 — Equivalencia con el principio de intersección de intervalos {#ta-completitud-equivale-interseccion-intervalos}

En un cuerpo ordenado $F$ las siguientes afirmaciones son equivalentes.

1. $F$ es completo.
2. $F$ satisface el principio de intersección de intervalos cerrados de [Definición 4.7.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-principio-interseccion-intervalos-cerrados).

**Demostración.**

**De la completitud a la intersección.** Supongamos que $F$ es completo. Sean $I$, $(a_i)_{i\in I}$ y $(b_i)_{i\in I}$ como en [Definición 4.7.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-principio-interseccion-intervalos-cerrados). Las imágenes de las dos familias se forman por separación en $F$,

$$
A:=\{a_i:i\in I\},
\qquad
B:=\{b_i:i\in I\}.
$$

Por la no vaciedad de $I$ podemos fijar $i_0\in I$. Así $a_{i_0}\in A$ y $b_{i_0}\in B$. Dados $a\in A$ y $b\in B$, existen $i,j\in I$ con $a=a_i$ y $b=b_j$. Los índices pueden ser distintos, y precisamente por eso usamos la condición cruzada para obtener $a_i\leq b_j$.

Por [Teorema 4.7.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-supremo-equivale-separacion) existe un separador $c$ de $A$ y $B$. Al considerar los dos extremos de un mismo intervalo obtenemos

$$
a_i\leq c\leq b_i
\qquad
\text{para todo }i\in I.
$$

Por consiguiente, $c$ pertenece a la intersección de todos los intervalos.

**De la intersección a la completitud.** Supongamos ahora el principio de intersección. Por [Teorema 4.7.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-supremo-equivale-separacion) basta demostrar la propiedad de separación. Sean $A,B\subseteq F$ no vacíos y tales que $a\leq b$ para todo $a\in A$ y $b\in B$.

Queremos que un mismo punto pertenezca a cada uno de los intervalos $[a,b]$ así obtenidos. Tomemos, pues, como conjunto de índices

$$
I:=A\times B.
$$

Fijemos $a_0\in A$ y $b_0\in B$ por la no vaciedad de ambos conjuntos. El par $\langle a_0,b_0\rangle$ pertenece a $I$. Para $i=\langle a,b\rangle\in I$ ponemos

$$
\alpha_i:=a,
\qquad
\beta_i:=b.
$$

Las coordenadas de un par ordenado están determinadas de manera única, de modo que estas reglas definen dos funciones de $I$ en $F$. Si $i=\langle a,b\rangle$ y $j=\langle a',b'\rangle$, la hipótesis sobre $A$ y $B$ da

$$
\alpha_i=a\leq b'=\beta_j.
$$

Se cumple, pues, la condición cruzada. Por hipótesis, la intersección de estos intervalos es no vacía. Por el paso clásico ya explicado, existe

$$
c\in\bigcap_{i\in I}[\alpha_i,\beta_i].
$$

Para cada $a\in A$, el intervalo de índice $\langle a,b_0\rangle$ da $a\leq c$. Para cada $b\in B$, el intervalo de índice $\langle a_0,b\rangle$ da $c\leq b$. Así $c$ separa $A$ y $B$. Por [Teorema 4.7.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-supremo-equivale-separacion), $F$ es completo. ∎

En la primera implicación, un solo índice $i_0$ basta para obtener elementos de ambas imágenes. En la segunda, el par de testigos $a_0,b_0$ sirve para formar un índice y el principio positivo proporciona directamente el punto común. En estas versiones, las dos implicaciones prescinden del tercero excluido. Tampoco se ha elegido un punto en cada intervalo. Las dos familias de extremos están dadas desde el comienzo.

### Corolario 4.7.5 — Cuatro formulaciones de completitud disponibles en esta etapa {#ta-cuatro-formulaciones-completitud}

En un cuerpo ordenado $F$ las cuatro afirmaciones siguientes son equivalentes.

1. Todo subconjunto no vacío de $F$ acotado superiormente posee supremo en $F$.
2. Todo subconjunto no vacío de $F$ acotado inferiormente posee ínfimo en $F$.
3. $F$ tiene la propiedad de separación.
4. $F$ satisface el principio de intersección de intervalos cerrados de [Definición 4.7.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-principio-interseccion-intervalos-cerrados).

**Demostración.**

La equivalencia entre (1) y (3) se demostró en [Teorema 4.7.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-supremo-equivale-separacion) y la equivalencia entre (1) y (4) en [Teorema 4.7.4](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-completitud-equivale-interseccion-intervalos). Por [Proposición 4.6.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-supremo-implica-infimo), (1) implica (2).

Queda probar que (2) implica (1). Sea $A\subseteq F$ no vacío y sea $u$ una cota superior de $A$. Como al tomar opuestos se invierte el orden, consideremos el conjunto

$$
-A:=\{y\in F:\exists a\in A\;(y=-a)\},
$$

formado por separación en $F$. Si $-A$ fuera vacío, tampoco $A$ tendría elementos, pues todo $a\in A$ da $-a\in -A$. Así, $-A\ne\varnothing$. Además, de $a\leq u$ se sigue $-u\leq-a$ para todo $a\in A$. Así $-A$ está acotado inferiormente y por (2) existe

$$
t:=\inf(-A).
$$

Para cada $a\in A$ se tiene $t\leq-a$ y por tanto $a\leq-t$. Luego $-t$ es cota superior de $A$. Si $v$ es cualquier cota superior de $A$, entonces $-v$ es cota inferior de $-A$. Por la definición de ínfimo, $-v\leq t$, de donde $-t\leq v$. Esto demuestra que $-t$ es la menor de las cotas superiores de $A$. En consecuencia,

$$
\sup A=-\inf(-A).
$$

Con un testigo $a_0\in A$ disponemos directamente del testigo $-a_0\in -A$. El mismo traslado de testigos sirve en la implicación de (1) a (2). Junto con las dos equivalencias ya demostradas en sus versiones positivas, esto prueba también la equivalencia de las cuatro formulaciones con testigos. ∎

Estas equivalencias se han obtenido sin recurrir a sucesiones ni a límites. El estudio de las sucesiones monótonas, de las sucesiones de Cauchy y de los intervalos encajados cuyas longitudes tienden a cero requerirá que precisemos antes qué entendemos por convergencia.

[Demostraciones de §4.7 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C04.md#s4-7)
