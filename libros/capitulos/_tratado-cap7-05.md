## 7.5. Consecuencias inmediatas {#sec-ta-7-5}

### Corolario 7.5.1 — Propiedad del ínfimo en $\mathbb R_D$ {#ta-i-7-5-1}

Todo subconjunto no vacío de $\mathbb R_D$ que esté acotado inferiormente posee ínfimo en $\mathbb R_D$.

**Demostración.**

Sea $\mathcal A\subseteq\mathbb R_D$ con $\mathcal A\ne\varnothing$ y sea $\lambda\in\mathbb R_D$ tal que $\lambda\leq_D\alpha$ para toda $\alpha\in\mathcal A$.

Para aplicar [Proposición 4.6.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-supremo-implica-infimo) a $\mathcal A$ basta comprobar que el cuerpo ordenado en que tomamos las cotas es completo. Así lo garantiza [Teorema 7.4.2](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-4-2) para $\mathbb R_D$. Obtenemos una cota inferior $\gamma\in\mathbb R_D$ de $\mathcal A$ tal que $\mu\leq_D\gamma$ para toda cota inferior $\mu$ de $\mathcal A$ en $\mathbb R_D$. Por tanto, $\gamma=\inf_D\mathcal A$. ∎

El criterio de cota superior tiene una lectura inmediata en términos de conjuntos. Una cortadura contiene a todos los miembros de una familia si y solo si contiene su unión. Al pasar a los opuestos se invierte el orden, lo que convierte la búsqueda de un ínfimo en la de un supremo.

### Corolario 7.5.2 — El cuerpo de Dedekind es arquimediano {#ta-i-7-5-2}

El cuerpo ordenado $\mathbb R_D$ es arquimediano.

**Demostración.**

[Teorema 4.6.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-completo-implica-arquimediano) afirma que todo cuerpo ordenado completo es arquimediano. La completitud de $\mathbb R_D$ quedó establecida en [Teorema 7.4.2](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-4-2). Así, para cada $\alpha\in\mathbb R_D$ existe $n\in\mathbb N$ tal que

$$
\alpha<_D\nu_{\mathbb R_D}(n),
$$

donde $\nu_{\mathbb R_D}(n)$ es el numeral que se obtiene a partir de $0_D$ sumando $n$ veces la unidad $1_D$. ∎

### Proposición 7.5.3 — El modelo de Dedekind es una completación ordenada de $\mathbb Q$ {#ta-i-7-5-3}

El par formado por el cuerpo ordenado completo $\mathbb R_D$ y la incrustación canónica

$$
\iota_D:\mathbb Q\hookrightarrow\mathbb R_D
$$

es una completación ordenada de $\mathbb Q$ en el sentido de [Definición 4.8.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-completacion-ordenada-q).

**Demostración.**

Por [Corolario 6.8.15](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-15), la aplicación $\iota_D$ es una incrustación de cuerpos ordenados. Es inyectiva, conserva el cero, la unidad, la suma y el producto, y preserva y refleja el orden. Por [Teorema 7.4.2](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-4-2), su codominio $\mathbb R_D$ es un cuerpo ordenado completo. El par $(\mathbb R_D,\iota_D)$ satisface así las dos condiciones de [Definición 4.8.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-completacion-ordenada-q). ∎

### Corolario 7.5.4 — Densidad de la copia racional {#ta-i-7-5-4}

La imagen

$$
\boxed{\iota_D[\mathbb Q]}
$$

es densa en $\mathbb R_D$. En particular, si

$$
\alpha<_D\beta,
$$

existe $q\in\mathbb Q$ tal que

$$
\boxed{\alpha<_D\iota_D(q)<_D\beta.}
$$

**Demostración.**

Sean $\alpha,\beta\in\mathbb R_D$ con $\alpha<_D\beta$. Por [Proposición 7.5.3](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-5-3), el par $(\mathbb R_D,\iota_D)$ es una completación ordenada de $\mathbb Q$. Al aplicar [Proposición 4.8.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-imagen-racional-densa-completacion) a este par y a los extremos $\alpha,\beta$ obtenemos un $q\in\mathbb Q$ con $\alpha<_D\iota_D(q)<_D\beta$. Por tanto, el intervalo abierto $(\alpha,\beta)$ contiene un elemento de $\iota_D[\mathbb Q]$. ∎

Si $\lambda<_D\alpha<_D\mu$ en $\mathbb R_D$, podemos aplicar el corolario a los intervalos $(\lambda,\alpha)$ y $(\alpha,\mu)$. Obtenemos racionales $p,q$ tales que

$$
\lambda<_D\iota_D(p)<_D\alpha<_D\iota_D(q)<_D\mu.
$$

Veamos ahora cómo reconocer los racionales cuya imagen queda por debajo de $\alpha$.

### Lema 7.5.5 — Pertenencia a una cortadura y posición de la copia racional {#ta-i-7-5-5}

Para toda $\alpha\in\mathbb R_D$ y todo $q\in\mathbb Q$,

$$
\boxed{q\in\alpha\iff\iota_D(q)<_D\alpha.}
$$

**Demostración.**

La sección $\delta_q$ es una cortadura por 5.2.2 y es precisamente $\iota_D(q)$. Por tanto, la desigualdad $\iota_D(q)<_D\alpha$ equivale a la inclusión propia $\delta_q\subsetneq\alpha$.

Supongamos que $q\in\alpha$. Todo $r\in\delta_q$ cumple $r<q$, de modo que $r\in\alpha$ por clausura inferior. Así, $\delta_q\subseteq\alpha$. El propio $q$ pertenece a $\alpha$ y queda fuera de $\delta_q$, pues $q<q$ es falso. La inclusión es, por tanto, propia y tenemos

$$
\iota_D(q)=\delta_q<_D\alpha.
$$

Recíprocamente, supongamos que $\iota_D(q)<_D\alpha$. Entonces $\delta_q\subseteq\alpha$ y $\delta_q\ne\alpha$. Si también se cumpliera $\alpha\subseteq\delta_q$, la doble inclusión daría $\alpha=\delta_q$. Por tanto, es falso que todo elemento de $\alpha$ pertenezca a $\delta_q$. Por negación clásica del cuantificador universal existe un $x\in\alpha$ tal que $x\notin\delta_q$.

Como $x$ es racional, la condición $x\notin\delta_q$ excluye $x<q$. Por la tricotomía racional de 3.7.6 se sigue que

$$
q\le x.
$$

Si $q=x$, ya tenemos $q\in\alpha$. Si $q<x$, de $x\in\alpha$ y la clausura inferior se sigue también $q\in\alpha$. ∎

> **Nota fundacional.** En la implicación
>
> $$
> q\in\alpha\Longrightarrow\iota_D(q)<_D\alpha
> $$
>
> el racional $q$ sirve de testigo de la diferencia $\alpha\setminus\delta_q$. En la recíproca, la inclusión propia se define por inclusión y desigualdad de conjuntos. El paso clásico de la prueba consiste en obtener un testigo de la diferencia a partir del fallo de la inclusión inversa. Una vez dado ese testigo, solo se necesitan la comparación racional y la clausura inferior de $\alpha$.

Este criterio permite probar la igualdad de dos cortaduras $\alpha$ y $\beta$. Basta demostrar, para todo $q\in\mathbb Q$, la equivalencia

$$
\iota_D(q)<_D\alpha\iff\iota_D(q)<_D\beta.
$$

Por el lema, $\alpha$ y $\beta$ tienen entonces los mismos elementos. La extensionalidad da $\alpha=\beta$.

La desigualdad entre secciones permite recuperar la cortadura a partir del orden. Reunamos los racionales cuya sección está estrictamente por debajo de $\alpha$. Obtenemos exactamente $\alpha$. Así, dos cortaduras que tienen las mismas secciones racionales estrictamente por debajo son iguales.

### Teorema 7.5.6 — Existencia y unicidad de la raíz cuadrada positiva de $2$ {#ta-i-7-5-6}

Existe un único $\rho\in\mathbb R_D$ tal que

$$
\boxed{0_D<_D\rho\qquad\text{y}\qquad \rho^2=\iota_D(2_{\mathbb Q}).}
$$

**Demostración.**

Escribiremos

$$
2_D:=\iota_D(2_{\mathbb Q}),\qquad
4_D:=\iota_D(4_{\mathbb Q}),\qquad
5_D:=\iota_D(5_{\mathbb Q}).
$$

Para $x,y\in\mathbb R_D$ abreviamos $x\cdot_D y$ por $xy$. De acuerdo con [Notación 3.1.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-notacion-cuadrado), $x^2=x\cdot_D x$. Por las propiedades de los numerales racionales ([3.8.2](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-propiedades-incrustacion-natural-nq) y [3.9.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-numero-dos-tres-sistemas)) y de la incrustación $\iota_D$ (6.8.15),

$$
\begin{gathered}
0_D<_D1_D<_D2_D<_D4_D<_D5_D,\\
2_D=1_D+_D1_D,\qquad 2_D^2=4_D,\qquad 4_D+_D1_D=5_D.
\end{gathered}
$$

**El conjunto y sus cotas.** Por separación en $\mathbb R_D$ formamos

$$
E_2:=\{x\in\mathbb R_D:0_D\leq_D x\ \land\ x^2<_D2_D\}.
$$

Como $1_D^2=1_D<_D2_D$, tenemos $1_D\in E_2$. Si $2_D\leq_D x$, tanto $2_D$ como $x$ son positivos. Al multiplicar la desigualdad por cada uno de ellos obtenemos

$$
4_D=2_D^2\leq_D2_Dx\leq_D x^2.
$$

Como $2_D<_D4_D$, tal $x$ no pertenece a $E_2$. Por tanto, $x<_D2_D$ para todo $x\in E_2$ y $2_D$ es cota superior de $E_2$.

Por completitud (7.4.2) existe $s:=\sup_D E_2$. La condición de cota superior da $1_D\leq_D s$ y la de menor cota superior da $s\leq_D2_D$. En particular,

$$
0_D<_D1_D\leq_D s\leq_D2_D,\qquad 2_Ds\leq_D4_D.
$$

Usaremos las dos propiedades del supremo para probar que $s^2=2_D$. Si el cuadrado fuese menor, podríamos aumentar $s$ y obtener un elemento de $E_2$. Si fuese mayor, podríamos disminuir $s$ y conservar una cota superior.

**Si $s^2<_D2_D$.** Pongamos $d:=2_D-_D s^2$. Por el signo de la diferencia (6.8.2), $d>_D0_D$. Como $5_D$ es positivo, tiene inverso y este es positivo por el lema [4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado). Sea $m$ el menor de $1_D$ y $d\cdot_D5_D^{-1_D}$. El orden es total y ambos elementos son positivos, de modo que $m>_D0_D$.

Por la densidad de la copia racional (7.5.4) existe $\varepsilon\in\iota_D[\mathbb Q]$ tal que $0_D<_D\varepsilon<_D m$. Al multiplicar $\varepsilon<_D d\cdot_D5_D^{-1_D}$ por $5_D$ obtenemos $5_D\varepsilon<_D d$. Por otra parte, de $\varepsilon<_D1_D$ y $2_Ds\leq_D4_D$ se sigue que

$$
2_Ds+_D\varepsilon\leq_D4_D+_D\varepsilon<_D4_D+_D1_D=5_D.
$$

Como $\varepsilon>_D0_D$, resulta

$$
\varepsilon(2_Ds+_D\varepsilon)<_D5_D\varepsilon<_D d.
$$

Al desarrollar el cuadrado obtenemos

$$
\begin{aligned}
(s+_D\varepsilon)^2
&=s^2+_D\varepsilon(2_Ds+_D\varepsilon)\\
&<_D s^2+_D d=2_D.
\end{aligned}
$$

Pero $0_D<_D s<_D s+_D\varepsilon$. Así, $s+_D\varepsilon$ es un elemento de $E_2$ mayor que su cota superior $s$, lo cual es imposible.

**Si $2_D<_D s^2$.** Pongamos ahora $d:=s^2-_D2_D>_D0_D$. Como $4_D>_D0_D$, su inverso existe y es positivo. Sea $m$ el menor de $s$ y $d\cdot_D4_D^{-1_D}$. De nuevo $m>_D0_D$ y por densidad existe $\varepsilon\in\iota_D[\mathbb Q]$ con $0_D<_D\varepsilon<_D m$. De $0_D<_D\varepsilon<_D s$ se sigue que

$$
0_D<_D s-_D\varepsilon<_D s.
$$

Al multiplicar $\varepsilon<_D d\cdot_D4_D^{-1_D}$ por $4_D$ obtenemos $4_D\varepsilon<_D d$. Por tanto,

$$
2_Ds\varepsilon\leq_D4_D\varepsilon<_D d.
$$

El término $\varepsilon^2$ es estrictamente positivo. Por ello,

$$
\begin{aligned}
(s-_D\varepsilon)^2
&=s^2-_D2_Ds\varepsilon+_D\varepsilon^2\\
&>_D s^2-_D2_Ds\varepsilon\\
&>_D s^2-_D d=2_D.
\end{aligned}
$$

Escribamos $t:=s-_D\varepsilon$. Para ver que $t$ es cota superior de $E_2$, sea $x\in E_2$. Si $t<_D x$, entonces $x-_D t>_D0_D$ y también $x+_D t>_D0_D$, pues $0_D<_D t<_D x$. Se sigue que

$$
x^2-_D t^2=(x-_D t)(x+_D t)>_D0_D.
$$

De aquí resultaría $2_D<_D t^2<_D x^2$, en contradicción con $x\in E_2$. Luego $x\leq_D t$ para todo $x\in E_2$. Como $s$ es la menor cota superior, $s\leq_D t$, lo que contradice $t<_D s$.

Excluidas las dos desigualdades estrictas, la tricotomía da

$$
\boxed{s^2=2_D.}
$$

Tomamos $\rho:=s$, que ya sabemos positivo.

**Unicidad.** Sean $u,v>_D0_D$ con $u^2=v^2=2_D$. Si fuesen distintos, por tricotomía podríamos ordenar los dos elementos de modo que $u<_D v$. Entonces los dos factores de

$$
v^2-_D u^2=(v-_D u)(v+_D u)
$$

serían positivos, aunque la diferencia de los cuadrados es cero. Por tanto, $u=v$. ∎

> **Nota fundacional.** La prueba usa los resultados clásicos de completitud y densidad de la copia racional. Para pasar de la totalidad del orden de las cortaduras (5.4.2) a la tricotomía ([0.7.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-propiedades-orden-estricto)) se aplica el tercero excluido a la igualdad de dos cortaduras. En cada una de las dos perturbaciones basta un solo elemento de la copia racional. No se requiere el axioma de elección.
>
> La expresión $s=\sup_D E_2$ no proporciona por sí sola un algoritmo para aproximar $s$. En cambio, la definición 5.3.1 da una regla para decidir la pertenencia a
> $$
> \alpha_2=\{q\in\mathbb Q:q<0\ \lor\ (0\leq q\land q^2<2)\}.
> $$
> Basta comparar $q$ con cero y, si es no negativo, $q^2$ con dos. Estas comparaciones se apoyan en la tricotomía racional ([Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales)), que se demostró sin recurrir al tercero excluido.
>
> La certificación descrita en TA-LEAN-0004 §6 no incluía el procedimiento de cálculo. Como se indica en 5.3.1, la verificación en Lean de este procedimiento parte de un nombre fraccionario de $q$ y garantiza que la respuesta es afirmativa exactamente cuando $q\in\alpha_2$. Cambiar el representante conserva la respuesta.

¿De qué racionales consta la cortadura $\rho$ que acabamos de obtener por completitud?

### Corolario 7.5.7 — La cortadura $\alpha_2$ es la raíz cuadrada positiva de $2$ {#ta-i-7-5-7}

La cortadura introducida en el Capítulo 5 satisface

$$
\boxed{0_D<_D\alpha_2}
$$

y

$$
\boxed{\alpha_2^2=\iota_D(2_{\mathbb Q}).}
$$

En particular, $\alpha_2$ es el único elemento positivo de $\mathbb R_D$ cuyo cuadrado es $\iota_D(2_{\mathbb Q})$.

**Demostración.**

Sea $\rho$ la raíz positiva que proporciona [Teorema 7.5.6](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-5-6). Sabemos que $\alpha_2$ es una cortadura por 5.3.2. Para probar que $\rho=\alpha_2$ compararemos sus miembros, sin suponer nada sobre el cuadrado de $\alpha_2$.

Fijemos $q\in\mathbb Q$. Por la tricotomía racional (3.7.6) podemos distinguir dos casos.

**Si $q<0_{\mathbb Q}$.** Por definición $q\in\alpha_2$, cualquiera que sea su cuadrado. Como $\iota_D$ preserva el orden estricto y el cero,

$$
\iota_D(q)<_D0_D<_D\rho.
$$

Por [Lema 7.5.5](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-5-5), tenemos también $q\in\rho$.

**Si $0_{\mathbb Q}\leq q$.** Escribamos $a:=\iota_D(q)$. Tenemos $0_D\leq_D a$. Por [Definición 5.3.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-3-1) y [Definición 3.9.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-conjunto-s2), en este caso

$$
q\in\alpha_2\iff q\in S_2\iff q^2<2_{\mathbb Q}.
$$

Supongamos primero $q\in\alpha_2$. Como la incrustación preserva el producto y el orden estricto,

$$
a^2=\iota_D(q^2)<_D\iota_D(2_{\mathbb Q})=\rho^2.
$$

Si $\rho\leq_D a$, al multiplicar por $\rho$ y por $a$, ambos no negativos, obtendríamos $\rho^2\leq_D\rho a\leq_D a^2$. Queda excluida esa posibilidad. Luego $a<_D\rho$ y, por [Lema 7.5.5](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-5-5), $q\in\rho$.

Recíprocamente, si $q\in\rho$, el mismo lema da $a<_D\rho$. En consecuencia, $\rho-_D a>_D0_D$. Además, $\rho+_D a\geq_D\rho>_D0_D$, incluso si $q=0_{\mathbb Q}$. Por tanto,

$$
\rho^2-_D a^2=(\rho-_D a)(\rho+_D a)>_D0_D.
$$

Se sigue que

$$
\iota_D(q^2)=a^2<_D\rho^2=\iota_D(2_{\mathbb Q}).
$$

Como $\iota_D$ refleja el orden estricto (5.5.3), $q^2<2_{\mathbb Q}$. Así, $q\in S_2$ y $q\in\alpha_2$.

En ambos casos hemos probado que $q\in\rho$ si y solo si $q\in\alpha_2$. Las dos cortaduras son subconjuntos de $\mathbb Q$, de modo que por extensionalidad obtenemos

$$
\boxed{\rho=\alpha_2.}
$$

Al sustituir $\rho$ por $\alpha_2$ obtenemos $0_D<_D\alpha_2$ y $\alpha_2^2=\iota_D(2_{\mathbb Q})$. La unicidad se sigue de [Teorema 7.5.6](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-5-6). ∎

Por el teorema [3.9.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-no-raiz-racional-dos), ningún racional tiene cuadrado igual a dos. La cortadura definida en el capítulo 5 mediante comparaciones racionales es precisamente el supremo de $E_2$ y su cuadrado es la imagen de dos en $\mathbb R_D$.

En la construcción mediante los pares de Pell, la positividad de cada denominador permite pasar del par a un único cociente racional. Las estimaciones por debajo y por encima de la frontera se traducen en las dos inclusiones entre el cuadrado de la cortadura y la sección de $2$. La unicidad de la raíz positiva identifica la cortadura una vez probadas ambas inclusiones.

*Consulta* · [ínfimo](../otros/tratado-de-analisis-glosario.md#gl-infimo) · [propiedad arquimediana](../otros/tratado-de-analisis-glosario.md#gl-propiedad-arquimediana)

[Demostraciones de §7.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C07.md#s7-5)
