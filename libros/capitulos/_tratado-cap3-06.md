## 3.6. Inversos multiplicativos {#sec-ta-3-6}

Para obtener una fracción cuyo producto con $a/b$ sea la unidad, la regla del producto sugiere intercambiar las dos coordenadas. El antiguo numerador pasa a ser el denominador. Debemos saber, por tanto, para qué clases es posible hacer el intercambio y si la clase resultante depende del par de partida.

### Proposición 3.6.1 — Criterio de nulidad de una fracción {#ta-criterio-nulidad-fraccion}

Para todo $(a,b)\in D_{\mathbb Q}$ se tiene

$$
\boxed{\frac ab=0_{\mathbb Q}\iff a=0_{\mathbb Z}.}
$$

**Demostración.**

Por el criterio de igualdad de racionales, escribiendo $0$ y $1$ por los enteros correspondientes,

$$
\frac ab=\frac01
\quad\Longleftrightarrow\quad
a\cdot1=b\cdot0.
$$

El miembro izquierdo de la igualdad entera vale $a$. El derecho vale $0$, pues $b\cdot0=b(0+0)=b\cdot0+b\cdot0$ y podemos cancelar un sumando común. Así, la igualdad de las clases equivale a $a=0_{\mathbb Z}$. ∎

### Definición 3.6.2 — Racionales no nulos {#ta-racionales-no-nulos}

Por separación en $\mathbb Q$ formamos el conjunto de los racionales no nulos

$$
\mathbb Q_{\neq0}:=\{q\in\mathbb Q:q\ne 0_{\mathbb Q}\}.
$$

### Proposición 3.6.3 — Construcción del recíproco {#ta-construccion-reciproco}

Existe una única función

$$
\operatorname{inv}:\mathbb Q_{\neq0}\to\mathbb Q_{\neq0}
$$

tal que, para toda representación $q=a/b$ de un racional no nulo,

$$
\boxed{\operatorname{inv}(q)=\frac ba.}
$$

**Demostración.**

Restrinjamos primero el conjunto de representantes a

$$
D_{\mathbb Q}^{*}:=\{(a,b)\in D_{\mathbb Q}:a\ne 0_{\mathbb Z}\}.
$$

Sea $q\in\mathbb Q_{\neq0}$. Por sobreyectividad de la proyección, existe un par $(a,b)\in D_{\mathbb Q}$ tal que $q=a/b$. Por [Proposición 3.6.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-nulidad-fraccion), el numerador $a$ es no nulo, de modo que $(a,b)\in D_{\mathbb Q}^{*}$. El intercambio produce un par de ese mismo conjunto, pues $b$ también es no nulo. Por [Proposición 3.6.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-nulidad-fraccion), $b/a\in\mathbb Q_{\neq0}$.

Si $(c,d)$ es otro representante de $q$, también pertenece a $D_{\mathbb Q}^{*}$. El criterio de igualdad da

$$
\frac ab=\frac cd
\quad\Longrightarrow\quad
ad=bc
\quad\Longrightarrow\quad
bc=ad
\quad\Longrightarrow\quad
\frac ba=\frac dc.
$$

La igualdad cruzada que necesitamos después del intercambio es la misma que teníamos antes, leída en sentido inverso.

Formamos por separación el grafo

$$
G=\left\{\langle q,r\rangle\in
\mathbb Q_{\neq0}\times\mathbb Q_{\neq0}:
\exists(a,b)\in D_{\mathbb Q}^{*}\;
\left(q=\frac ab\land r=\frac ba\right)\right\}.
$$

Para cada $q$ del dominio, la existencia de un representante proporciona un valor $r$ y la comparación de dos representantes demuestra su unicidad. Así, $\langle\mathbb Q_{\neq0},\mathbb Q_{\neq0},G\rangle$ es una función con la propiedad enunciada. Cualquier otra función con el mismo dominio, el mismo codominio y esa propiedad coincide con ella en cada $q$ y, por la proposición [0.6.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-funciones), es la misma función. En esta construcción basta la existencia de un representante para cada argumento considerado por separado. ∎

En el par $(b,a)$ que representa el recíproco de $a/b$, la nueva segunda coordenada es admisible precisamente porque $a\ne0$. Una vez fijado el par inicial, sus dos coordenadas fijan sin ambigüedad las del par invertido. Queda aparte la independencia del representante.

### Notación 3.6.4 — Recíproco {#ta-reciproco-racional}

Llamamos **recíproco** de $q\in\mathbb Q_{\neq0}$ al racional

$$
q^{-1}:=\operatorname{inv}(q).
$$

En particular, si $a$ y $b$ son enteros no nulos,

$$
\boxed{\left(\frac ab\right)^{-1}=\frac ba.}
$$

### Proposición 3.6.5 — Ley del inverso multiplicativo {#ta-ley-inverso-multiplicativo-racional}

Para todo $q\in\mathbb Q_{\neq0}$ se tiene

$$
qq^{-1}=1_{\mathbb Q}=q^{-1}q.
$$

**Demostración.**

Escribamos $q=a/b$, donde $a$ y $b$ son enteros no nulos. Su producto $ba$ es no nulo, y

$$
qq^{-1}=\frac ab\cdot\frac ba=\frac{ab}{ba}.
$$

La conmutatividad y la ley de la unidad en $\mathbb Z$ dan

$$
(ab)1_{\mathbb Z}=ab=ba=(ba)1_{\mathbb Z}.
$$

Esta es precisamente la igualdad cruzada que identifica $ab/ba$ con $1_{\mathbb Z}/1_{\mathbb Z}$. Por tanto, $qq^{-1}=1_{\mathbb Q}$. La conmutatividad del producto racional da $q^{-1}q=1_{\mathbb Q}$. ∎

### Definición 3.6.6 — División racional {#ta-division-racional}

Definimos la división como la función de $\mathbb Q\times\mathbb Q_{\neq0}$ en $\mathbb Q$ dada por

$$
\boxed{\frac{x}{y}:=xy^{-1}.}
$$

Para cada par del dominio, el recíproco de $y$ y el producto de $x$ por ese recíproco están unívocamente determinados. El numerador $x$ puede ser cero.

Hasta aquí, para $a,b\in\mathbb Z$ con $b\ne 0_{\mathbb Z}$, la barra de $a/b$ designaba la clase del par $(a,b)$ según [Notación 3.2.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-clases-racionales-notacion-fraccionaria). Comprobemos que esa clase es el cociente de las imágenes de $a$ y $b$. Como $\jmath$ es inyectiva,

$$
\jmath(b)\ne\jmath(0_{\mathbb Z})=0_{\mathbb Q}.
$$

Así, $\jmath(b)$ admite recíproco. Escribiendo $1$ por $1_{\mathbb Z}$ en las fracciones, obtenemos

$$
\jmath(b)^{-1}=\left(\frac b1\right)^{-1}=\frac1b
$$

y, en consecuencia,

$$
\boxed{\frac{\jmath(a)}{\jmath(b)}
=\frac a1\cdot\frac1b=\frac ab.}
$$

### Convención 3.6.7 — Terminología de cuerpo {#ta-convencion-cuerpo}

Llamamos **cuerpo** a un anillo conmutativo $F$ en el que $0_F\ne 1_F$ y todo elemento no nulo posee un inverso multiplicativo.

### Teorema 3.6.8 — $\mathbb Q$ es un cuerpo {#ta-q-es-cuerpo}

Con las operaciones construidas, el sistema

$$
(\mathbb Q,+,\cdot,0_{\mathbb Q},1_{\mathbb Q})
$$

es un cuerpo.

**Demostración.**

Por [Proposición 3.3.8](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-grupo-aditivo-racional), la suma hace de $\mathbb Q$ un grupo abeliano. Por [Proposición 3.4.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-leyes-multiplicativas-distributivas-racionales), el producto es asociativo y conmutativo, tiene por unidad a $1_{\mathbb Q}$ y distribuye sobre la suma por ambos lados. Obtenemos así un anillo conmutativo.

Por [Proposición 3.4.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-cero-uno-racionales-distintos), los elementos $0_{\mathbb Q}$ y $1_{\mathbb Q}$ son distintos. Por [Proposición 3.6.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-ley-inverso-multiplicativo-racional), cada racional no nulo tiene un inverso multiplicativo. Se cumplen, pues, todas las condiciones de [Convención 3.6.7](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-convencion-cuerpo). ∎

### Corolario 3.6.9 — Ausencia de divisores de cero en $\mathbb Q$ {#ta-sin-divisores-cero-racionales}

Sean $x,y\in\mathbb Q$. Si $xy=0_{\mathbb Q}$, entonces $x=0_{\mathbb Q}$ o $y=0_{\mathbb Q}$.

**Demostración.**

Escribamos $x=a/b$ e $y=c/d$, con $b,d$ enteros no nulos. La hipótesis da

$$
\frac{ac}{bd}=xy=0_{\mathbb Q}.
$$

Por [Proposición 3.6.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-nulidad-fraccion), se tiene $ac=0_{\mathbb Z}$. Como en $\mathbb Z$ no hay divisores de cero ([Proposición 2.8.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-ausencia-divisores-cero-enteros)), resulta $a=0_{\mathbb Z}$ o $c=0_{\mathbb Z}$. Una nueva aplicación de [Proposición 3.6.1](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-nulidad-fraccion) da $x=0_{\mathbb Q}$ en el primer caso e $y=0_{\mathbb Q}$ en el segundo. ∎

*Consulta* · [racionales no nulos](../otros/tratado-de-analisis-glosario.md#gl-racionales-no-nulos) · [recíproco racional](../otros/tratado-de-analisis-glosario.md#gl-reciproco-racional) · [división racional](../otros/tratado-de-analisis-glosario.md#gl-division-racional) · [cuerpo](../otros/tratado-de-analisis-glosario.md#gl-cuerpo)

[Demostraciones de §3.6 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-6)
