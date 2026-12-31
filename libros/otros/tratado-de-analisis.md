---
title: "Tratado de análisis"
description: "Tratado moderno de análisis que reconstruye los sistemas numéricos desde fundamentos explícitos y desarrolla progresivamente el análisis real."
author: "Gustav A. Tachek"
content-id: MA-BOK-0003
content-type: book
status: published
date-created: 2026-09-09
date-modified: 2026-12-30
areas:
  - fundamentos
  - analisis
level: avanzado
topics:
  - fundamentos
  - teoria-de-conjuntos
  - numeros-naturales
  - numeros-enteros
  - numeros-racionales
  - numeros-reales
  - completitud
prerequisites: []
related:
  - MA-BCH-0005
  - MA-BCH-0006
  - MA-BCH-0007
  - MA-BCH-0019
  - MA-BCH-0020
  - MA-BCH-0029
  - MA-BCH-0051
  - MA-BCH-0052
  - MA-BCH-0053
  - MA-BCH-0054
  - MA-BCH-0055
  - MA-BCH-0056
  - MA-BCH-0057
  - MA-BCH-0058
  - MA-BCH-0059
  - MA-BCH-0060
  - MA-BCH-0061
  - MA-BCH-0067
  - MA-BCH-0068
  - MA-BCH-0069
  - MA-BCH-0070
  - MA-BCH-0071
  - MA-BCH-0072
  - MA-BCH-0073
  - MA-BCH-0074
  - MA-BCH-0075
provenance:
  type: original
  sources: []
license: GFDL-1.3-or-later
---

**Gustav A. Tachek**

¿Dónde está el número cuyo cuadrado es dos? En el capítulo 3 demostramos que ningún racional sirve. Los capítulos 5 y 8 retoman el problema por caminos distintos. Uno reúne los racionales que quedan a la izquierda del número buscado. El otro da aproximaciones cada vez más precisas. En el capítulo 11 veremos por qué ambos caminos conducen al mismo número.

::: {.d-flex .flex-column .flex-md-row .gap-4 .align-items-center}

::: {.w-100}

![](tratado-de-analisis-volumen-i-ficticio.png){fig-alt="Ficticio del volumen I del Tratado moderno de Análisis: libro blanco de tapa dura, lomo ancho y sello Läufer." width="100%"}

<small class="opacity-75">Maqueta de la primera edición. [Cubierta de la edición actual](tratado-de-analisis-volumen-i-cubierta.png).</small>

:::

::: {.w-100}

## Volumen I

**Fundamentos y análisis real** · 25 capítulos

[Leer por capítulos](#contenido-disponible) · [Consultar el glosario](tratado-de-analisis-glosario.md)

[**Descargar el volumen I en PDF**](tratado-de-analisis-volumen-i.pdf){download="tratado-de-analisis-volumen-i.pdf"}

Edición A4 en blanco y negro, compuesta en Palatino, Optima y Euler.

[Concordancia con Lean](tratado-de-analisis-concordancia.zip){download="tratado-de-analisis-concordancia.zip"}

La descarga incluye el índice en ambos sentidos y el lector *Demostraciones.html*. Abra el lector para comparar cada una de las 830 demostraciones con las declaraciones de Lean, sus hipótesis y sus pruebas. Cada ficha incluye el dictamen de la revisión matemática asistida por agentes. Lean verifica las pruebas formales. El dictamen explica la relación con el argumento en español.

[Formalización y verificación en PowerShell](https://github.com/lachenmann/tratado-analisis-lean)

:::

:::

## Prefacio

Dibujemos un cuadrado de lado uno. Podemos trazar su diagonal de una vez. En cambio, si queremos dar su longitud mediante una fracción, tendremos que abandonar el intento. El capítulo 3 explica por qué. ¿Qué clase de número nos hace falta para medir una línea que ya hemos dibujado?

Una posibilidad es reunir los racionales que quedan por debajo de la longitud buscada. Otra consiste en encerrar la longitud entre dos racionales y estrechar el intervalo tantas veces como queramos. El primer procedimiento nos da un conjunto de racionales. El segundo nos da sucesiones de aproximaciones. Si los dos han de servir para medir la misma diagonal, nos corresponde explicar en qué sentido producen el mismo número.

El **volumen I** comienza antes de que dispongamos siquiera de las fracciones. La primera parte construye los sistemas numéricos y compara las dos realizaciones de los reales. En la segunda estudiamos sucesiones y series, la topología de la recta, los límites de funciones, la continuidad, la derivación y la integración. El último capítulo vuelve a plantear un problema de aproximación. Si conocemos todas las derivadas de una función en un punto, ¿hasta dónde podemos reconstruir la función?

Seguiremos una regla a lo largo del libro.

> **Nada debe utilizarse antes de haber sido definido, construido o demostrado, salvo aquello que haya sido declarado explícitamente como fundamento.**

Por eso, al construir la suma de dos fracciones nos detendremos en algo que rara vez preocupa al hacer una cuenta. Si cambiamos los dos denominadores y los numeradores correspondientes sin alterar ninguna de las fracciones, ¿qué nos garantiza que la suma siga siendo la misma? El día en que podamos prescindir de esa pregunta será porque ya la hemos contestado.

## Cómo leer este libro

Para seguir el problema de la diagonal, pase del final del capítulo 3 a la cortadura del capítulo 5. En el capítulo 7 verá por qué su cuadrado vale dos. El otro camino comienza con la bisección del capítulo 8. Ambos se encuentran en el capítulo 11.

En una lectura seguida, pruebe a detenerse antes de una demostración y a decidir en qué paso espera usar cada hipótesis. Hay una buena ocasión en el capítulo 18. Una función continua en un intervalo cerrado y acotado alcanza su máximo y su mínimo y toma todos los valores comprendidos entre ellos. ¿Qué parte de esta conclusión seguiría en pie si el dominio constara de dos puntos?

El [índice del volumen](#contenido-disponible) permite saltar de un capítulo a otro. El [glosario matemático](tratado-de-analisis-glosario.md) y el [índice de símbolos](tratado-de-analisis-volumen-i.pdf#nameddest=notacion) ayudan a localizar una definición. En la versión impresa, el índice de resultados remite a la página de cada enunciado.

Al comparar dos capítulos conviene prestar atención a las aplicaciones que enlazan los sistemas numéricos. Por ejemplo, construiremos una aplicación canónica

$$
\mathbb Q\longrightarrow\mathbb R,
$$

y demostraremos que conserva las operaciones y el orden. A partir de entonces podremos escribir una misma fracción en un cálculo racional y en otro real. La aplicación sigue ahí aunque dejemos de escribirla.

## La demostración escrita y la formalización

A cada resultado registrado le corresponde un identificador estable. Por ejemplo,

$$
\texttt{TA-DEF-00079},
\qquad
\texttt{TA-THM-00056},
\qquad
\texttt{TA-PRF-00211}.
$$

Los dos primeros designan una definición y un teorema. El tercero designa una prueba. La concordancia que acompaña al volumen permite pasar del número de una entrada a las declaraciones de Lean relacionadas con ella y recorrer el camino inverso. Para comparar una demostración con su versión formal, busquemos primero dónde se introduce cada hipótesis. Una afirmación sobre un intervalo puede exigir extremos distintos. Una construcción que asigna un objeto a cada índice puede requerir una regla de elección. En ambos casos, omitir una condición cambia lo que se ha demostrado.

En varios argumentos una distinción de casos se apoya en el principio del tercero excluido. Lean lo recibe como hipótesis explícita en esas pruebas. Conviene distinguirlo de la elección numerable de reales, que se supone de modo condicional en seis demostraciones de los capítulos 15 a 18.

Una sola línea puede reunir la existencia de una función, su unicidad y la regla que da sus valores. En Lean cada afirmación puede requerir un lema distinto. También hay pruebas que siguen caminos diferentes. Compárense las dos que identifican la raíz positiva de dos en el capítulo 7.

En el capítulo 10 importa distinguir qué datos tenemos. Para calcular el límite con un error prefijado necesitamos saber cómo aproximar cada término y desde qué índice se cumple la cota de Cauchy que pidamos.

## Contenido disponible

### Parte I — Fundamentos y construcción de los reales

0. [**Fundamento lógico y conjuntista**](../capitulos/tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md).

    Fija la lógica ambiente y los axiomas conjuntistas; desarrolla conjuntos, relaciones, cocientes, funciones, familias indexadas y órdenes, y establece el lenguaje deductivo necesario para construir los sistemas numéricos.

1. [**Los números naturales**](../capitulos/tratado-de-analisis-capitulo-1-los-numeros-naturales.md).

    Construye $\mathbb N=\omega$ y desarrolla inducción, recursión, suma, producto y orden natural; demuestra la estructura de Peano, la tricotomía decidible, el buen orden y la inducción fuerte.

2. [**Los números enteros**](../capitulos/tratado-de-analisis-capitulo-2-los-numeros-enteros.md).

    Construye $\mathbb Z$ como cociente de diferencias formales; define sus operaciones y su orden, demuestra que es un dominio íntegro ordenado y establece la incrustación canónica de $\mathbb N$.

3. [**Los números racionales**](../capitulos/tratado-de-analisis-capitulo-3-los-numeros-racionales.md).

    Construye $\mathbb Q$ mediante fracciones de enteros; demuestra su estructura de cuerpo ordenado, densidad y arquimedianidad, y exhibe una falla concreta de completitud que conduce a los números reales.

4. [**Cuerpos ordenados y el problema de la completitud**](../capitulos/tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md).

    Desarrolla cuerpos ordenados, valor absoluto, intervalos, densidad y arquimedianidad; formula con precisión el problema de la completitud y prepara la construcción de los reales mediante cortaduras de Dedekind.

5. [**Cortaduras de Dedekind**](../capitulos/tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md).

    Construye las cortaduras como subconjuntos de $\mathbb Q$, caracteriza sus propiedades, ordena el nuevo sistema por inclusión e incorpora canónicamente los racionales en el futuro cuerpo de los reales.

6. [**Aritmética de las cortaduras**](../capitulos/tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md).

    Define la suma, el cero y las operaciones fundamentales sobre cortaduras; verifica su buena definición y compatibilidad con el orden, avanzando desde la estructura ordenada hacia la estructura algebraica real.

7. [**Completitud de los reales de Dedekind**](../capitulos/tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md).

    Construye el supremo de todo conjunto no vacío y acotado de cortaduras, demuestra la completitud del modelo de Dedekind y cierra la primera construcción rigurosa del cuerpo de los reales.

8. [**Sucesiones racionales y aproximación**](../capitulos/tratado-de-analisis-capitulo-8-sucesiones-racionales-y-aproximacion.md).

    Introduce sucesiones en $\mathbb Q$, distancia racional, convergencia y condición de Cauchy; muestra la incompletitud secuencial de los racionales y prepara una segunda construcción de los números reales.

9. [**El cuerpo de Cauchy**](../capitulos/tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md).

    Construye el cociente de las sucesiones racionales de Cauchy por las sucesiones nulas; define operaciones y orden sobre clases y establece la estructura algebraica del nuevo modelo real.

10. [**Completitud del cuerpo de Cauchy**](../capitulos/tratado-de-analisis-capitulo-10-completitud-del-cuerpo-de-cauchy.md).

    Desarrolla sucesiones de Cauchy en el nuevo cuerpo, construye aproximantes racionales y una diagonal convergente, y demuestra que la completación de Cauchy de $\mathbb Q$ es secuencialmente completa.

11. [**Dedekind y Cauchy**](../capitulos/tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md).

    Construye la correspondencia entre clases de sucesiones de Cauchy y cortaduras de Dedekind; prueba su buena definición y demuestra que preserva el orden y las operaciones fundamentales.

12. [**Unicidad**](../capitulos/tratado-de-analisis-capitulo-12-unicidad.md).

    Pasa de los dos modelos concretos a la caracterización abstracta de los cuerpos ordenados completos; construye la copia racional canónica y demuestra la unicidad esencial del sistema de los reales.

### Parte II — Núcleo del análisis real

13. [**Sucesiones reales**](../capitulos/tratado-de-analisis-capitulo-13-sucesiones-reales.md).

    Inicia el análisis sobre $\mathbb R$ mediante sucesiones como funciones; estudia colas, propiedades eventuales, convergencia, subsucesiones y límites inferior y superior, apoyándose en la completitud previamente construida.

14. [**Series numéricas**](../capitulos/tratado-de-analisis-capitulo-14-series-numericas.md).

    Define series y sumas parciales; desarrolla el criterio de Cauchy, convergencia absoluta, comparación, series geométricas y armónicas, y criterios basados en raíces y límites superiores.

15. [**Topología de la recta real**](../capitulos/tratado-de-analisis-capitulo-15-topologia-de-la-recta-real.md).

    Construye la topología de $\mathbb R$ mediante bolas y vecindades; estudia interior, exterior, adherencia, conjuntos abiertos y cerrados, densidad e intervalos como preparación para límites y continuidad.

16. [**Límites de funciones**](../capitulos/tratado-de-analisis-capitulo-16-limites-de-funciones.md).

    Define el límite funcional y demuestra su unicidad; establece el criterio secuencial, el álgebra de límites, la composición y los límites laterales con dominios e hipótesis explícitos.

17. [**Continuidad**](../capitulos/tratado-de-analisis-capitulo-17-continuidad.md).

    Desarrolla continuidad puntual y global, su caracterización secuencial y el álgebra de funciones continuas; estudia restricciones, composiciones y continuidad sobre intervalos dentro de la recta real.

18. [**Compacidad y conexidad en la recta**](../capitulos/tratado-de-analisis-capitulo-18-compacidad-y-conexidad-en-la-recta.md).

    Caracteriza compacidad y conexidad en $\mathbb R$; demuestra Heine–Borel, la existencia de extremos y el teorema del valor intermedio, explicitando las dependencias fundacionales de cada equivalencia.

19. [**Diferenciación**](../capitulos/tratado-de-analisis-capitulo-19-diferenciacion.md).

    Introduce la derivada como límite y desarrolla sus reglas algebraicas, la regla de la cadena, derivadas laterales y aproximación lineal, manteniendo explícitos dominios, puntos de acumulación e hipótesis.

20. [**Teoremas fundamentales del cálculo diferencial**](../capitulos/tratado-de-analisis-capitulo-20-teoremas-fundamentales-del-calculo-diferencial.md).

    Estudia los extremos locales y demuestra los teoremas de Rolle y del valor medio; deriva consecuencias sobre monotonía, convexidad, constancia y la regla de L’Hôpital.

21. [**Integral de Riemann**](../capitulos/tratado-de-analisis-capitulo-21-integral-de-riemann.md).

    Construye la integral mediante particiones, refinamientos y sumas de Darboux; caracteriza la integrabilidad de Riemann y demuestra sus propiedades de linealidad, monotonía, aditividad y estimación.

22. [**Teorema fundamental del cálculo**](../capitulos/tratado-de-analisis-capitulo-22-teorema-fundamental-del-calculo.md).

    Relaciona integración y diferenciación mediante funciones de acumulación; demuestra las dos formas del teorema fundamental del cálculo, la fórmula de Newton–Leibniz y el cambio de variable.

23. [**Sucesiones y series de funciones**](../capitulos/tratado-de-analisis-capitulo-23-sucesiones-y-series-de-funciones.md).

    Distingue convergencia puntual y uniforme; estudia continuidad, integración y diferenciación de límites, y desarrolla series de funciones, el criterio uniforme de Cauchy y el criterio de Weierstrass.

24. [**Series de potencias**](../capitulos/tratado-de-analisis-capitulo-24-series-de-potencias.md).

    Desarrolla conjunto y radio de convergencia, comportamiento en los extremos y fórmula de Cauchy–Hadamard; justifica operaciones término a término y conecta derivadas, series de Taylor y analiticidad.

26. [**Glosario matemático**](tratado-de-analisis-glosario.md) — glosario vivo con enlaces a las nociones publicadas.

El texto se publica bajo la **GNU Free Documentation License 1.3 o posterior**. La licencia completa figura al final del volumen.
