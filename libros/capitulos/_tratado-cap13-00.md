## 13.0. De la construcción de los reales al análisis sobre los reales {#sec-ta-13-0}

La Parte I respondió una pregunta fundacional:

$$
\boxed{\text{¿qué son los números reales y por qué podemos trabajar con ellos?}}
$$

Construimos dos realizaciones distintas de la completación de $\mathbb Q$, demostramos su equivalencia mediante un isomorfismo explícito y probamos finalmente que toda completación ordenada de $\mathbb Q$ es única hasta único isomorfismo de cuerpos ordenados compatible con la copia racional.

Retomemos la bisección del capítulo 8. Los extremos eran racionales y la sucesión de extremos inferiores no tenía límite en el cuerpo donde la habíamos construido. Ahora podemos mirar esos mismos términos, mediante la incrustación racional, en un cuerpo ordenado completo.

En el capítulo 8 nos servíamos de sucesiones racionales para construir números. Ahora los términos podrán ser cualesquiera números reales. Queremos saber cuándo se aproximan a un mismo número y qué podemos deducir si solo conocemos las distancias entre términos tardíos.

Podemos resumir el cambio de perspectiva así.

$$
\boxed{
\text{sucesiones para construir }\mathbb R
\quad\longrightarrow\quad
\text{sucesiones dentro de }\mathbb R.
}
$$

La diferencia entre ambos problemas se aprecia al comparar los codominios. Una sucesión racional toma valores en $\mathbb Q$; una sucesión real tendrá codominio $\mathbb R$. Además, la completitud que faltaba en el Capítulo 8 está ahora disponible y se convertirá en una herramienta matemática central: permitirá transformar ciertas formas de control —monotonía y acotación, o la condición de Cauchy— en existencia de límites reales.

Conforme a §12.9, durante la Parte II fijamos una realización de trabajo de la completación ordenada de $\mathbb Q$ y la denotamos por

$$
\mathbb R.
$$

Podemos tomar explícitamente como realización el modelo de Dedekind ya construido; ningún argumento de este capítulo utilizará, sin embargo, la codificación de sus elementos como cortaduras. Todo resultado formulado exclusivamente en términos de la estructura de cuerpo ordenado completo se transporta a cualquier otra realización por el único isomorfismo compatible con la copia racional.

Esta fijación no introduce una nueva identificación conjuntista:

$$
\mathbb R_D\neq\mathbb R_C
$$

como conjuntos en las realizaciones construidas. La letra $\mathbb R$ designa desde aquí una realización de la estructura cuya unicidad fue demostrada en [Teorema 12.8.1](tratado-de-analisis-capitulo-12-unicidad.md#ta-i-12-8-1).

El objetivo del capítulo es construir gradualmente la cadena

$$
\boxed{
\text{sucesión}
\longrightarrow
\text{convergencia}
\longrightarrow
\text{monotonía y completitud}
\longrightarrow
\text{Cauchy}
\longrightarrow
\text{subsucesiones}
\longrightarrow
\text{Bolzano--Weierstrass}.
}
$$

Comenzamos por el objeto más elemental, antes de atribuirle cualquier comportamiento asintótico.
