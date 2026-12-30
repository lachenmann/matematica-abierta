La bisección del capítulo 8 nos dejó dos sucesiones de Cauchy en $\mathbb Q$, una por cada extremo de los intervalos. Ninguna tiene límite racional. ¿Cuántos números nuevos hacen falta para darles límite?

La distancia entre los extremos tiende a cero. Si queremos que ambas aproximaciones representen el mismo número, la propia diferencia de las sucesiones nos sugiere qué debemos identificar. Distinguiremos, pues,

1. las sucesiones racionales de Cauchy que servirán como representantes;
2. las clases de equivalencia que constituirán los nuevos números.

La construcción seguirá la cadena

$$
\mathcal C_{\mathbb Q}
\longrightarrow
\mathcal N_{\mathbb Q}
\longrightarrow
\sim_C
\longrightarrow
\mathcal C_{\mathbb Q}/{\sim_C}
=
\mathbb R_C.
$$

Todavía no hemos definido $\sim_C$ ni $\mathbb R_C$. Antes debemos identificar qué significa que una sucesión racional sea asintóticamente despreciable y demostrar que esa noción es estable bajo las operaciones que necesitaremos.

La segunda construcción de los reales continúa siendo independiente de $\mathbb R_D$. En todo este capítulo, salvo mención comparativa explícita posterior, trabajaremos únicamente con $\mathbb N$, $\mathbb Q$, sucesiones racionales y resultados del capítulo 8.

## 9.1. El conjunto de sucesiones racionales de Cauchy {#sec-ta-9-1}

El conjunto de representantes ya fue construido en [Definición 8.4.2](tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md#ta-i-8-4-2):

$$
\boxed{
\mathcal C_{\mathbb Q}
=
\{q\in\mathbb Q^{\mathbb N}:q\text{ es de Cauchy}\}.
}
$$

Por tanto, no introduciremos un segundo conjunto bajo la notación $\mathcal C(\mathbb Q)$. La forma $\mathcal C_{\mathbb Q}$ queda conservada como notación canónica.

También sabemos ya dos hechos esenciales:

- $\mathcal C_{\mathbb Q}$ es no vacío, porque contiene todas las sucesiones constantes ([Proposición 8.4.4](tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md#ta-i-8-4-4));
- todo elemento de $\mathcal C_{\mathbb Q}$ es una sucesión racional acotada ([Teorema 8.6.3](tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md#ta-i-8-6-3)).

El segundo hecho será decisivo cuando estudiemos el producto: una perturbación que tienda a cero seguirá tendiendo a cero después de multiplicarla por una sucesión de Cauchy, precisamente porque ésta es acotada.

Antes de usar esa observación debemos aislar formalmente las sucesiones que tienden a cero.
