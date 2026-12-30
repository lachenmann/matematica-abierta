## 2.3. Suma de enteros {#sec-ta-2-3}

El par $(a,b)$ registra los datos de la ecuación $b+x=a$ y el par $(c,d)$ los de $d+y=c$. Si ambas ecuaciones tienen solución natural, al sumarlas obtenemos

$$
(b+d)+(x+y)=a+c.
$$

Esto sugiere tomar $(a+c,b+d)$ como representante de la suma, incluso cuando una de las ecuaciones, o ambas, carezcan de solución natural.

El problema es que al cambiar los representantes suele cambiar también el par obtenido. Bastará que se conserve su clase. Para justificar este paso, extendamos a dos argumentos el principio de definición sobre clases del teorema 0.6.15.

### Teorema 2.3.1 — Principio de definición binaria sobre clases {#ta-principio-definicion-binaria-clases}

Sea $\sim$ una relación de equivalencia sobre un conjunto $A$, sea $B$ un conjunto y sea $\psi:A\times A\to B$ una función. Supongamos que, para cualesquiera $a,a',b,b'\in A$,

$$
a\sim a'\ \land\ b\sim b'
\quad\Longrightarrow\quad
\psi(a,b)=\psi(a',b').
$$

Entonces existe una única función

$$
\overline{\psi}:
(A/{\sim})\times(A/{\sim})\to B
$$

tal que

$$
\boxed{\overline{\psi}([a],[b])=\psi(a,b)}
\qquad(a,b\in A).
$$

**Demostración.**

**Construcción del grafo.** Pongamos $Q:=A/{\sim}$. Por separación en $(Q\times Q)\times B$ formamos el conjunto $G$ de los pares $\langle\langle C,D\rangle,y\rangle$ para los cuales existen $a,b\in A$ tales que

$$
C=[a],\qquad D=[b],\qquad y=\psi(a,b).
$$

**Existencia de un valor.** Sea $\langle C,D\rangle\in Q\times Q$. Por definición de cociente existen $a,b\in A$ con $C=[a]$ y $D=[b]$. Como $\psi(a,b)\in B$, tenemos

$$
\langle\langle C,D\rangle,\psi(a,b)\rangle\in G.
$$

**Unicidad del valor.** Supongamos que a $\langle C,D\rangle$ le corresponden en $G$ los valores $y$ e $y'$. Existen entonces $a,b,a',b'\in A$ tales que

$$
\begin{aligned}
C&=[a]=[a'], & D&=[b]=[b'],\\
y&=\psi(a,b), & y'&=\psi(a',b').
\end{aligned}
$$

Por [Lema 0.5.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-clases), se tiene $a\sim a'$ y $b\sim b'$. La hipótesis de invariancia da $y=y'$.

El valor existe y es único para cada argumento de $Q\times Q$. Por consiguiente, $G$ es el grafo de la función

$$
\overline{\psi}:=\langle Q\times Q,B,G\rangle.
$$

Para cualesquiera $a,b\in A$, las clases $[a]$ y $[b]$ pertenecen a $Q$ y la definición de $G$ asigna a $\langle[a],[b]\rangle$ el valor $\psi(a,b)$. Se cumple así la fórmula del enunciado.

**Unicidad de la función.** Sea $F:Q\times Q\to B$ otra función que satisface la misma fórmula. Dados $C,D\in Q$, existen $a,b\in A$ con $C=[a]$ y $D=[b]$. Luego

$$
F(C,D)=F([a],[b])=\psi(a,b)=\overline{\psi}(C,D).
$$

Así, $F$ y $\overline{\psi}$ tienen el mismo grafo. Puesto que también tienen el mismo dominio y el mismo codominio, los triples son iguales por la proposición 0.6.3. ∎

En la prueba hemos usado representantes de dos clases dadas. El grafo se definió mediante una condición de existencia, sin fijar una función que asignara a cada clase uno de sus representantes. El argumento vale también si $A=\varnothing$, pues entonces tanto $Q$ como $G$ son vacíos.

### Definición 2.3.2 — Suma de diferencias formales {#ta-suma-diferencias-formales}

Definimos

$$
\sigma_{\mathbb Z}:
(\mathbb N\times\mathbb N)\times(\mathbb N\times\mathbb N)
\to\mathbb N\times\mathbb N
$$

mediante la regla

$$
\boxed{
\sigma_{\mathbb Z}\bigl((a,b),(c,d)\bigr)
:=(a+c,b+d).
}
$$

Las coordenadas de cada par están determinadas de manera única. Las dos sumas son naturales y determinan a su vez un único par. Por la proposición 0.6.3 bis, la regla define una función.

### Proposición 2.3.3 — Compatibilidad de la suma con $\sim_{\mathbb Z}$ {#ta-compatibilidad-suma-enteros}

Si

$$
(a,b)\sim_{\mathbb Z}(a',b')
\qquad\text{y}\qquad
(c,d)\sim_{\mathbb Z}(c',d'),
$$

entonces

$$
(a+c,b+d)\sim_{\mathbb Z}(a'+c',b'+d').
$$

**Demostración.**

Por hipótesis, $a+b'=b+a'$ y $c+d'=d+c'$. Para comparar los pares resultantes formamos las dos sumas cruzadas. Por asociatividad y conmutatividad,

$$
\begin{aligned}
(a+c)+(b'+d')
&=(a+b')+(c+d')\\
&=(b+a')+(d+c')\\
&=(b+d)+(a'+c').
\end{aligned}
$$

En la segunda igualdad hemos aplicado las dos hipótesis. La igualdad entre el primer y el último miembro expresa la equivalencia buscada. ∎

### Definición 2.3.4 — Suma en $\mathbb Z$ {#ta-suma-enteros}

Sea $\pi_{\mathbb Z}:\mathbb N\times\mathbb N\to\mathbb Z$ la proyección canónica, que a cada par $(a,b)$ asigna su clase $[(a,b)]$. Consideremos la composición

$$
\psi:=\pi_{\mathbb Z}\circ\sigma_{\mathbb Z}.
$$

Para aplicar [Teorema 2.3.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-principio-definicion-binaria-clases) debemos comprobar que $\psi$ conserva su valor al cambiar los representantes. Si sustituimos los dos pares de entrada por otros equivalentes, [Proposición 2.3.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-compatibilidad-suma-enteros) garantiza que los pares obtenidos mediante $\sigma_{\mathbb Z}$ son equivalentes. Al aplicar $\pi_{\mathbb Z}$ obtenemos, por tanto, la misma clase.

Aplicando el principio de definición binaria con $A=\mathbb N\times\mathbb N$ y $B=\mathbb Z$, definimos la suma entera como la única función

$$
+_{\mathbb Z}:\mathbb Z\times\mathbb Z\to\mathbb Z
$$

que satisface

$$
\boxed{
[(a,b)]+_{\mathbb Z}[(c,d)]
=
[(a+c,b+d)].
}
$$

Cuando el tipo de los sumandos sea inequívoco, escribiremos $x+y$.

Volvamos a la ecuación $1+x=0$ que nos sirvió de punto de partida. Con la suma que acabamos de definir obtenemos

$$
[(1,0)]+[(0,1)]=[(1,1)]=[(0,0)].
$$

La última igualdad se sigue del criterio de las sumas cruzadas. En la sección siguiente veremos por qué la clase $[(0,0)]$ es el elemento neutro de la suma y qué papel desempeña el intercambio de coordenadas.

*Consulta* · [principio de definición binaria sobre clases](../otros/tratado-de-analisis-glosario.md#gl-definicion-binaria-clases) · [suma entera](../otros/tratado-de-analisis-glosario.md#gl-suma-entera)

[Demostraciones de §2.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-3)
