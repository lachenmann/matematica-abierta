## 6.5. Extensión del producto a todos los signos {#sec-ta-6-5}

Para multiplicar cortaduras de signo cualquiera, reduciremos cada factor negativo a uno positivo tomando su opuesto. Antes de aplicar esta regla debemos justificar que el opuesto cambia el signo. Para ello examinaremos qué racionales pueden pertenecer a la cortadura opuesta.

### Definición 6.5.1 — Cortaduras estrictamente negativas {#ta-i-6-5-1}

Las cortaduras **estrictamente negativas** forman el conjunto

$$
\boxed{\mathbb R_D^{<0}:=\{\alpha\in\mathbb R_D:\alpha<_D0_D\}.}
$$

Por 5.4.3, $\alpha<_D0_D$ significa que $\alpha\subsetneq0_D$. Que todos los elementos de $\alpha$ sean negativos solo da $\alpha\subseteq0_D$. El propio $0_D$ cumple esa condición.

### Proposición 6.5.2 — Tricotomía respecto del cero {#ta-i-6-5-2}

Para toda $\alpha\in\mathbb R_D$ se cumple exactamente una de las tres relaciones

$$
\boxed{
\alpha<_D0_D,\qquad
\alpha=0_D,\qquad
0_D<_D\alpha.
}
$$

**Demostración.**

Por el tercero excluido, $\alpha=0_D$ o $\alpha\ne0_D$. En el segundo caso, la totalidad del orden establecida en [Teorema 5.4.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-4-2) da $\alpha\leq_D0_D$ o $0_D\leq_D\alpha$. Puesto que los términos son distintos, la desigualdad que se cumpla es estricta.

La igualdad excluye ambas desigualdades estrictas. Si se cumplieran las dos, la antisimetría obligaría a que los términos fueran iguales. Esta exclusión mutua se deduce de las propiedades del orden parcial. ∎

### Lema 6.5.3 — El opuesto intercambia los signos {#ta-i-6-5-3}

Para toda $\alpha\in\mathbb R_D$ se verifican las equivalencias

$$
\boxed{
\alpha<_D0_D\iff0_D<_D(-_D\alpha),
}
$$

$$
\boxed{
0_D<_D\alpha\iff-_D\alpha<_D0_D,
}
$$

y se tiene además

$$
\boxed{-_D0_D=0_D.}
$$

**Demostración.**

Recordemos que un racional $q$ pertenece a $-_D\alpha$ si y solo si existe $s\in\mathbb Q\setminus\alpha$ tal que $q<-s$.

**Si $\alpha<_D0_D$.** De $\alpha\subsetneq0_D$ obtenemos clásicamente un racional $s\in0_D\setminus\alpha$. Como $s<0$, se cumple $0<-s$. Por tanto, $0\in-_D\alpha$ y [Lema 6.4.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-2) da $0_D<_D(-_D\alpha)$.

**Si $0_D<_D\alpha$.** En virtud de 6.4.2 podemos tomar $a\in\alpha$ con $0<a$. Sea $q\in-_D\alpha$ y elijamos $s\in\mathbb Q\setminus\alpha$ con $q<-s$. Por 6.1.1 se tiene $a<s$. Al pasar a los opuestos racionales obtenemos

$$
q<-s<-a<0.
$$

Así, todo elemento de $-_D\alpha$ es negativo y, además, es estrictamente menor que $-a$. Esto prueba a la vez que $-_D\alpha\subseteq0_D$ y que $-a\in0_D\setminus(-_D\alpha)$. La inclusión es propia.

**Si $\alpha=0_D$.** Al aplicar [Corolario 6.3.6](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-6) al cero racional resulta

$$
-_D0_D=-_D\iota_D(0)=\iota_D(-0)=\iota_D(0)=0_D.
$$

**Recíprocas.** Por la tricotomía de 6.5.2, los tres casos anteriores agotan las posibilidades. Si $0_D<_D(-_D\alpha)$, quedan excluidos $\alpha=0_D$ y $0_D<_D\alpha$, luego $\alpha<_D0_D$. Si $-_D\alpha<_D0_D$, quedan excluidos $\alpha=0_D$ y $\alpha<_D0_D$, luego $0_D<_D\alpha$. ∎

La igualdad $-_D0_D=0_D$ se obtuvo directamente de [Corolario 6.3.6](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-3-6). En ese caso no fue preciso comparar cortaduras arbitrarias.

### Definición 6.5.4 — Producto signado candidato {#ta-i-6-5-4}

Para $\alpha,\beta\in\mathbb R_D$ definimos

$$
\boxed{
M_D(\alpha,\beta)
=
\begin{cases}
0_D,&\alpha=0_D\text{ o }\beta=0_D,\\[1ex]
\alpha\cdot_D^+\beta,&\alpha>_D0_D,\ \beta>_D0_D,\\[1ex]
(-_D\alpha)\cdot_D^+(-_D\beta),&\alpha<_D0_D,\ \beta<_D0_D,\\[1ex]
-_D\bigl(\alpha\cdot_D^+(-_D\beta)\bigr),&\alpha>_D0_D>_D\beta,\\[1ex]
-_D\bigl((-_D\alpha)\cdot_D^+\beta\bigr),&\beta>_D0_D>_D\alpha.
\end{cases}
}
$$

Por [Proposición 6.5.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-2), para cada par de cortaduras se cumple exactamente una de las cinco condiciones. Por [Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3), en cada aplicación de $\cdot_D^+$ los dos argumentos son positivos.

> **Nota lógica.** Podemos formar el conjunto $M_D(\alpha,\beta)$ antes de determinar cuál de las cinco condiciones se cumple. Para ello usamos directamente las fórmulas de pertenencia de 6.3.2 y 6.4.4. Esas fórmulas tienen sentido para subconjuntos cualesquiera de $\mathbb Q$, aun cuando no sepamos si los conjuntos que definen son cortaduras.
>
> Por ejemplo, la cuarta fila aporta a la condición de pertenencia de $x\in\mathbb Q$ el disyunto
>
> $$
> \alpha>_D0_D\ \land\ \beta<_D0_D\ \land\ x\in\Omega_D\bigl(\Pi_D^+(\alpha,\Omega_D(\beta))\bigr).
> $$
>
> Aquí $\Omega_D$ y $\Pi_D^+$ abrevian las fórmulas de separación correspondientes. Al reunir por disyunción las cinco condiciones de pertenencia y separar en $\mathbb Q$ obtenemos un único conjunto. Si conocemos los signos, la exclusión mutua elimina los otros disyuntos y da la igualdad con el conjunto de la fila correspondiente. Ni la separación ni esta simplificación requieren el tercero excluido.
>
> Para afirmar que alguna de las cinco condiciones se cumple para dos cortaduras arbitrarias usamos la tricotomía clásica de [Proposición 6.5.2](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-2). Con ella probaremos que el conjunto obtenido siempre es una cortadura.

### Proposición 6.5.5 — Clausura y regla de signos del producto candidato {#ta-i-6-5-5}

Para cualesquiera $\alpha,\beta\in\mathbb R_D$ se tiene

$$
\boxed{M_D(\alpha,\beta)\in\mathbb R_D.}
$$

El producto es cero si alguno de los factores es cero. Es positivo si los dos factores son no nulos y tienen el mismo signo, y negativo si tienen signos opuestos.

**Demostración.**

Por 6.5.2 podemos distinguir los casos de la definición. Si algún factor es $0_D$, la primera fila da la cortadura $0_D$.

Si los dos factores son positivos, [Proposición 6.4.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-5) asegura que su producto positivo es una cortadura positiva. Si ambos son negativos, sus opuestos son positivos por [Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3), de modo que la misma proposición se aplica al producto de esos opuestos.

Si los signos son opuestos, se sustituye el factor negativo por su opuesto. Los dos factores del producto interior son entonces positivos y su producto es una cortadura positiva. El opuesto de esta última es una cortadura negativa por [Lema 6.5.3](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-3). Esto da la clausura y el signo en las cinco filas. ∎

Antes de comprobar las propiedades de orden del producto hay una comprobación de dominio. El producto de las magnitudes es un conjunto de racionales. Si hay que tomar su opuesto, la construcción de §6.3 vuelve a producir un conjunto de racionales. El mismo conjunto ambiente sirve en todos los casos de signo.

### Definición 6.5.6 — Multiplicación de Dedekind {#ta-i-6-5-6}

Escribamos $D=\mathbb R_D$. Por separación en $(D\times D)\times D$ formamos

$$
G_{\cdot_D}:=
\{\langle\langle\alpha,\beta\rangle,\gamma\rangle\in(D\times D)\times D:
\gamma=M_D(\alpha,\beta)\}.
$$

Por [Proposición 6.5.5](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-5-5), para cada $\langle\alpha,\beta\rangle\in D\times D$ el conjunto $M_D(\alpha,\beta)$ pertenece a $D$. Es el único $\gamma$ que satisface la condición del grafo. Por la regla de 0.6.3 bis obtenemos así una función en todo $D\times D$.

De acuerdo con [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), llamamos **multiplicación de Dedekind** al triple

$$
\cdot_D:=\langle D\times D,\langle D,G_{\cdot_D}\rangle\rangle.
$$

Su dominio, su codominio y su regla de evaluación son

$$
\boxed{
\begin{aligned}
\cdot_D&:\mathbb R_D\times\mathbb R_D\longrightarrow\mathbb R_D,\\
\alpha\cdot_D\beta&=M_D(\alpha,\beta).
\end{aligned}
}
$$

Si $\alpha,\beta>_D0_D$, la segunda fila de 6.5.4 da $\alpha\cdot_D\beta=\alpha\cdot_D^+\beta$.

> **Nota fundacional.** La tricotomía de 6.5.2 permite demostrar que a cada par de cortaduras le corresponde un valor en $\mathbb R_D$. Esta demostración de la totalidad de la función no suministra un algoritmo que decida el signo de una cortadura a partir de una presentación arbitraria. En el caso de secciones dadas por sus extremos racionales, podemos comparar esos extremos con el cero racional.

### Proposición 6.5.7 — La multiplicación de Dedekind prolonga la multiplicación racional {#ta-i-6-5-7}

Para cualesquiera $p,q\in\mathbb Q$ se cumple

$$
\boxed{\iota_D(pq)=\iota_D(p)\cdot_D\iota_D(q).}
$$

**Demostración.**

Como $0_D=\iota_D(0)$, por [Corolario 5.5.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-3) se tiene $\iota_D(p)=0_D$ si y solo si $p=0$, y el signo de $\iota_D(p)$ es el de $p$. Lo mismo vale para $q$. Basta, pues, la tricotomía racional de [3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales) para determinar qué fila de 6.5.4 se aplica.

Si $p=0$ o $q=0$, tenemos $pq=0$ y ambos miembros valen $0_D$. Si $p,q>0$, la igualdad es [Proposición 6.4.8](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-4-8).

En los casos restantes usaremos 6.3.6 para escribir $-_D\iota_D(r)=\iota_D(-r)$ y 6.4.8 para multiplicar las secciones de racionales positivos. Los cambios de signo en los productos racionales se justifican por [4.1.2](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-identidades-elementales-cuerpo) y [4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado), aplicados al cuerpo ordenado $\mathbb Q$.

Si $p,q<0$, tenemos $-p,-q>0$ y

$$
\begin{aligned}
\iota_D(p)\cdot_D\iota_D(q)
&=(-_D\iota_D(p))\cdot_D^+(-_D\iota_D(q))\\
&=\iota_D(-p)\cdot_D^+\iota_D(-q)\\
&=\iota_D((-p)(-q))=\iota_D(pq).
\end{aligned}
$$

Si $p>0>q$, la cuarta fila da

$$
\begin{aligned}
\iota_D(p)\cdot_D\iota_D(q)
&=-_D\bigl(\iota_D(p)\cdot_D^+\iota_D(-q)\bigr)\\
&=-_D\iota_D(p(-q))\\
&=\iota_D\bigl(-(p(-q))\bigr)=\iota_D(pq).
\end{aligned}
$$

Si $p<0<q$, la quinta fila da

$$
\begin{aligned}
\iota_D(p)\cdot_D\iota_D(q)
&=-_D\bigl(\iota_D(-p)\cdot_D^+\iota_D(q)\bigr)\\
&=-_D\iota_D((-p)q)\\
&=\iota_D\bigl(-((-p)q)\bigr)=\iota_D(pq).
\end{aligned}
$$

∎

[Demostraciones de §6.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C06.md#s6-5)
