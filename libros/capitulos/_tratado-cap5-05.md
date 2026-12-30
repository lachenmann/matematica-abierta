## 5.5. La copia racional en el modelo de Dedekind {#sec-ta-5-5}

Si $p<q$, todo racional menor que $p$ es también menor que $q$. Además, el propio $p$ pertenece a $\delta_q$ y queda fuera de $\delta_p$. Esta observación sugiere que la posición relativa de dos racionales puede leerse en sus secciones inferiores. Para precisarla, construyamos la función que asigna a cada racional su sección inferior.

### Definición 5.5.1 — Aplicación canónica de $\mathbb Q$ en $\mathbb R_D$ {#ta-i-5-5-1}

Formamos el producto cartesiano $\mathbb Q\times\mathbb R_D$ y definimos en él, por separación, el conjunto

$$
G_D:=\{\langle q,\alpha\rangle\in\mathbb Q\times\mathbb R_D:
\alpha=\delta_q\}.
$$

Para cada $q\in\mathbb Q$, por [Proposición 5.2.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-2-2) se tiene $\delta_q\in\mathbb R_D$. Por tanto, $\langle q,\delta_q\rangle\in G_D$. Si también $\langle q,\alpha\rangle\in G_D$, la condición que define el grafo da $\alpha=\delta_q$. Así, a cada racional le corresponde una única cortadura en este grafo.

De acuerdo con [Definición 0.6.1](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-funcion) y [Convención 0.3.5](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-tuplas-finitas), llamamos **aplicación canónica de Dedekind** al triple

$$
\begin{aligned}
\iota_D
&:=\langle\mathbb Q,\mathbb R_D,G_D\rangle\\
&=\langle\mathbb Q,\langle\mathbb R_D,G_D\rangle\rangle.
\end{aligned}
$$

Tenemos, pues,

$$
\boxed{\iota_D:\mathbb Q\longrightarrow\mathbb R_D,
\qquad \iota_D(q)=\delta_q.}
$$

Esta construcción es un caso de la regla unívoca de 0.6.3 bis. La fórmula $\alpha=\delta_q$ determina por completo el valor en $q$, de modo que la formación del grafo prescinde del axioma de elección.

Conviene distinguir el argumento de su imagen. El racional $q$ es una clase de pares de enteros con segunda coordenada no nula ([3.2.4](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-conjunto-numeros-racionales)). Su imagen $\iota_D(q)$ es el conjunto de los racionales estrictamente menores que $q$. En particular, el argumento $q$ queda fuera de su propia sección.

### Proposición 5.5.2 — Caracterización del orden mediante la aplicación canónica {#ta-i-5-5-2}

Para cualesquiera $p,q\in\mathbb Q$ se cumple

$$
\boxed{p\leq_{\mathbb Q}q
\iff
\iota_D(p)\leq_D\iota_D(q).}
$$

Por la definición del orden de Dedekind, esto equivale a

$$
p\leq_{\mathbb Q}q
\iff
\delta_p\subseteq\delta_q.
$$

**Demostración.**

**Preservación.** Supongamos $p\leq q$ y sea $r\in\delta_p$. Entonces $r<p\leq q$. La transitividad da $r\leq q$. Si $r=q$, tendríamos $p\leq r$ y, por antisimetría, $p=r$, lo que contradice $r<p$. Luego $r<q$ y $r\in\delta_q$. Esto prueba la inclusión.

**Reflexión.** Supongamos $\delta_p\subseteq\delta_q$. Por [Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales) se cumple una de las tres alternativas $p<q$, $p=q$ o $q<p$. Las dos primeras dan $p\leq q$. La tercera situaría a $q$ en $\delta_p$ y, por inclusión, en $\delta_q$. Esto exigiría $q<q$. Queda así excluida la tercera alternativa. ∎

La comparación que interviene en la vuelta es la tricotomía racional de [Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales). La prueba prescinde del tercero excluido y de la totalidad del orden de las cortaduras. Cuando se dan nombres fraccionarios de $p$ y $q$, el comparador de 3.7.6 permite decidir la inclusión de sus secciones. Basta comprobar si el resultado es «menor» o «igual». Este procedimiento se aplica a secciones con los extremos racionales dados.

### Corolario 5.5.3 — $\iota_D$ es inyectiva y preserva y refleja el orden estricto {#ta-i-5-5-3}

La función $\iota_D:\mathbb Q\to\mathbb R_D$ es inyectiva y, para cualesquiera $p,q\in\mathbb Q$,

$$
\boxed{p<_{\mathbb Q}q
\iff
\iota_D(p)<_D\iota_D(q).}
$$

**Demostración.**

Si $\iota_D(p)=\iota_D(q)$, cada sección está contenida en la otra. Aplicando [Proposición 5.5.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-2) en ambos sentidos obtenemos $p\leq q$ y $q\leq p$. La antisimetría del orden racional da $p=q$, lo que prueba la inyectividad.

Supongamos $p<q$. Por [Proposición 5.5.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-2) se tiene $\iota_D(p)\leq_D\iota_D(q)$. Como $p\ne q$, la inyectividad excluye que las imágenes sean iguales. Luego $\iota_D(p)<_D\iota_D(q)$.

Recíprocamente, si $\iota_D(p)<_D\iota_D(q)$, la desigualdad débil entre las imágenes da $p\leq q$ por [Proposición 5.5.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-2). Si $p=q$, las imágenes serían iguales. Por tanto, $p\ne q$ y $p<q$. ∎

Así, $\iota_D$ es una **incrustación de órdenes**. Para establecerlo ha bastado comparar secciones racionales, sin recurrir a la comparación de cortaduras arbitrarias ni al tercero excluido. La cuestión de cómo se comporta esta misma función respecto de la suma y del producto quedará para el capítulo siguiente, una vez definidas esas operaciones en $\mathbb R_D$.

### Corolario 5.5.4 — La copia racional no agota $\mathbb R_D$ {#ta-i-5-5-4}

La aplicación $\iota_D:\mathbb Q\to\mathbb R_D$ no es sobreyectiva. En particular,

$$
\boxed{\iota_D[\mathbb Q]\subsetneq\mathbb R_D.}
$$

**Demostración.**

Por la definición de imagen de [0.6.9](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-imagen-preimagen) y la regla de evaluación de $\iota_D$,

$$
\iota_D[\mathbb Q]
=\{\alpha\in\mathbb R_D:
\exists q\in\mathbb Q\;(\alpha=\delta_q)\}.
$$

Por [Proposición 5.3.2](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-3-2) se tiene $\alpha_2\in\mathbb R_D$. Si $\alpha_2$ perteneciera a la imagen, existiría un racional $q$ tal que $\alpha_2=\delta_q$, en contradicción con [Proposición 5.3.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-3-3). Tenemos, pues,

$$
\alpha_2\in\mathbb R_D
\quad\text{y}\quad
\alpha_2\notin\iota_D[\mathbb Q].
$$

Esto prueba a la vez que la imagen es un subconjunto propio del codominio y que la aplicación no es sobreyectiva. ∎

La **copia racional** en el modelo de Dedekind es la imagen $\iota_D[\mathbb Q]$. En ella podemos recuperar todas las comparaciones entre racionales. La cortadura $\alpha_2$ muestra que, al pasar de esta copia al conjunto de todas las cortaduras, hemos ampliado estrictamente el sistema ordenado.

[Demostraciones de §5.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C05.md#s5-5)
