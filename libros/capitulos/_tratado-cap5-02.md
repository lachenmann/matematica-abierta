## 5.2. Cortaduras determinadas por racionales {#sec-ta-5-2}

Volvamos al ejemplo inicial, ahora con un racional cualquiera $q$. Nos proponemos reunir todos los racionales situados estrictamente por debajo de $q$. La desigualdad estricta es esencial. Si admitiéramos también a $q$, obtendríamos un conjunto con máximo.

### Definición 5.2.1 — Sección inferior determinada por un racional {#ta-i-5-2-1}

Sea $q\in\mathbb Q$. La **sección inferior determinada por $q$** es el conjunto

$$
\boxed{\delta_q:=\{r\in\mathbb Q:r<q\}.}
$$

La condición $r<q$ se expresa mediante el orden racional. La sección existe por separación en $\mathbb Q$.

En particular, $q\notin\delta_q$, pues $q<q$ es falso. Para concluir que $\delta_q$ es una cortadura debemos verificar las cuatro condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1).

> **Comparación efectiva.** Dados nombres fraccionarios de $r$ y de $q$, la tricotomía racional de [Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales) permite decidir si $r\in\delta_q$. Se comparan los racionales en ese orden y se acepta exactamente cuando el primero es menor que el segundo. Sustituir cualquiera de los dos nombres por otro equivalente deja intacta la respuesta. La verificación en Lean cubre esta prueba de pertenencia sobre nombres suministrados. El dato de $q$ es lo que permite aplicar aquí el comparador racional.

### Proposición 5.2.2 — Toda sección racional es una cortadura {#ta-i-5-2-2}

Para todo $q\in\mathbb Q$ se cumple

$$
\boxed{\delta_q\in\mathbb R_D.}
$$

**Demostración.**

Fijemos $q\in\mathbb Q$ y verifiquemos las condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1).

**No vaciedad.** Como $\mathbb Q$ es un cuerpo ordenado por [Proposición 4.1.4](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-q-cuerpo-ordenado), podemos aplicar [Lema 4.1.3](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-calculo-signos-cuerpo-ordenado). Tenemos $0_{\mathbb Q}<1_{\mathbb Q}$. Al tomar opuestos y trasladar por $q$ obtenemos sucesivamente

$$
-1_{\mathbb Q}<0_{\mathbb Q},
\qquad
q-1_{\mathbb Q}<q.
$$

Así, $q-1_{\mathbb Q}$ pertenece a $\delta_q$.

**Subconjunto propio.** El propio $q$ es un racional que queda fuera de $\delta_q$. Por tanto, $\delta_q\neq\mathbb Q$.

**Clausura inferior.** Si $r\in\delta_q$ y $s\in\mathbb Q$ cumple $s<r$, entonces $s<r<q$. Por transitividad, $s<q$, luego $s\in\delta_q$.

**Ausencia de máximo.** Sea $r\in\delta_q$. De $r<q$ y la densidad de todo cuerpo ordenado, demostrada en [Teorema 4.1.11](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-cuerpo-ordenado-denso), obtenemos un racional $s$ tal que

$$
r<s<q.
$$

La segunda desigualdad asegura que $s\in\delta_q$ y la primera que $s$ supera a $r$.

Se cumplen las cuatro condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1). Por [Definición 5.1.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-3), concluimos que $\delta_q\in\mathbb R_D$. ∎

La demostración proporciona los dos testigos. El interior es $q-1_{\mathbb Q}$ y el exterior es $q$. No hizo falta extraerlos de las dos desigualdades de conjuntos.

**El racional y su sección.** La relación entre ambos se expresa por la asignación

$$
q\longmapsto\delta_q.
$$

Que $q$ no pertenezca a su sección se deduce de la irreflexividad del orden. Que $q$ sea distinto de su sección requiere otro argumento. Para probarlo, recordemos cómo se construyeron los racionales.

Cada racional es una clase de pares de enteros. Si uno de sus representantes es $(a,b)$, con $b\neq0$, la misma clase contiene los tres pares

$$
(a,b),\qquad(2a,2b),\qquad(3a,3b).
$$

En efecto, multiplicar las dos coordenadas por un entero no nulo conserva la clase, como vimos en [3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales). Los enteros $1,2,3$ son distintos y no nulos por la inyectividad de la incrustación de los naturales. Como $b\neq0$, la cancelación en los enteros muestra que $b,2b,3b$ son distintos. También lo son los tres pares, por la igualdad de pares ordenados de 0.3.4.

En cambio, el par de Kuratowski

$$
(a,b)=\{\{a\},\{a,b\}\}
$$

tiene a lo sumo dos elementos. Por consiguiente, ningún par ordenado es un racional de los que hemos construido. Tomemos ahora un representante $(a,b)$ de $q$. Este par pertenece a $q$, pero no puede pertenecer a $\delta_q$, cuyos elementos son todos racionales. Queda así probado que $q\neq\delta_q$.

En §5.5 veremos que la asignación $q\mapsto\delta_q$ preserva y refleja el orden. Antes examinaremos si las secciones racionales agotan las cortaduras.

[Demostraciones de §5.2 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C05.md#s5-2)
