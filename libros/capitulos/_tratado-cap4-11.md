## 4.11. Hacia las cortaduras de Dedekind {#sec-ta-4-11}

Volvamos al conjunto que motivó este capítulo,

$$
S_2=\{q\in\mathbb Q:0\leq q\ \text{y}\ q^2<2\}.
$$

Sabemos que tiene cotas superiores racionales y que ninguna es la menor. ¿Cómo describir la frontera que buscamos sin disponer todavía de un número que la represente?

Podemos describir los racionales que deberían quedar por debajo de ella. A los elementos de $S_2$ hay que añadir todos los racionales negativos. Obtenemos así el conjunto

$$
\{q\in\mathbb Q:q<0\}\cup S_2.
$$

La distinción importa. El conjunto $S_2$ contiene a $0$ y deja fuera a $-1$. En cambio, el conjunto ampliado contiene, junto con cada uno de sus elementos, todos los racionales menores que él. En efecto, si $r<q$ y $r$ es negativo, ya está incluido. Si $0\leq r<q$ y $q\in S_2$, el lema [3.9.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-monotonia-cuadrado-no-negativos) da $r^2<q^2<2$, luego $r\in S_2$. Esta es una de las propiedades que darán forma a la noción de cortadura.

En el capítulo 5 construiremos las cortaduras de Dedekind, las ordenaremos por inclusión y situaremos entre ellas las imágenes de los racionales. El capítulo 6 se ocupará de la aritmética de las cortaduras. En el capítulo 7 demostraremos que el cuerpo ordenado así obtenido es completo.

[Continuar con el capítulo 5 · Cortaduras de Dedekind](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md)
