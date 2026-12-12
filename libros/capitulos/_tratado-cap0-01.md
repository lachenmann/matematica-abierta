## 0.1. Lenguaje lógico y axiomas conjuntistas disponibles

Al demostrar que cierto conjunto existe, tendremos que precisar de dónde procede. A veces bastará identificar el axioma que garantiza su existencia. Otras veces habrá que construir primero un conjunto que contenga todos los objetos buscados y separar luego los que cumplan la condición deseada.

Fijemos, pues, el lenguaje en que formularemos las demostraciones y los principios de la teoría de conjuntos de Zermelo y Fraenkel (ZF) que admitimos como punto de partida.

### Convención 0.1.1 — Metanivel y nivel objeto {#ta-metanivel-nivel-objeto}

*Glosario: [metanivel](../otros/tratado-de-analisis-glosario.md#gl-metanivel) · [nivel objeto](../otros/tratado-de-analisis-glosario.md#gl-nivel-objeto)*

En todo el tratado distinguiremos dos niveles.

1. En el **metanivel** hablamos de fórmulas, demostraciones, variables, definiciones y dependencias.
2. En el **nivel objeto** las variables recorren conjuntos.

La numeración de capítulos, secciones y resultados pertenece al metanivel editorial. Podemos, por ejemplo, remitir al capítulo 1 antes de haber construido los números naturales.

### Convención 0.1.2 — Lógica ambiente {#ta-logica-ambiente}

*Glosario: [lógica clásica](../otros/tratado-de-analisis-glosario.md#gl-logica-clasica)*

Trabajaremos en lógica clásica de primer orden con igualdad. Usaremos las reglas habituales de inferencia, entre ellas el *modus ponens*, la introducción y la eliminación de cuantificadores y la sustitución de iguales. También podremos razonar por contraposición o por reducción al absurdo y recurrir al principio del tercero excluido.

La igualdad $=$ es lógica y primitiva. La pertenencia $\in$ es el único símbolo no lógico primitivo del lenguaje conjuntista.

Escribiremos $x\notin A$ y $x\ne y$ para negar $x\in A$ y $x=y$, respectivamente. Las expresiones $\forall x\in A\,\varphi(x)$ y $\exists x\in A\,\varphi(x)$ abrevian, en ese orden,

$$
\forall x\,(x\in A\rightarrow\varphi(x)),
\qquad
\exists x\,(x\in A\land\varphi(x)).
$$

Escribimos $\exists!\,x\,\varphi(x)$ cuando existe un $x$ que satisface $\varphi$ y cualquier otro objeto que la satisfaga es igual a él. En $\exists!\,x\in A\,\varphi(x)$, tanto la existencia como la unicidad se entienden dentro de $A$. El signo $:=$ introduce una definición.

No registraremos como resultados del tratado las tautologías puramente lógicas.

### Inventario axiomático {#ta-zf}

*Glosario: [ZF](../otros/tratado-de-analisis-glosario.md#gl-zf)*

El inventario que sigue permitirá reconocer qué axiomas intervienen en cada construcción. Los esquemas de separación y de reemplazo admiten parámetros conjuntistas. En ambos esquemas, la variable que designa el conjunto cuya existencia se afirma no debe figurar libre en la fórmula que lo determina.

#### Extensionalidad {#ta-axioma-extensionalidad}

*Glosario: [extensionalidad](../otros/tratado-de-analisis-glosario.md#gl-extensionalidad)*

$$
\forall A\,\forall B\,
\Bigl[
\forall x\,(x\in A\leftrightarrow x\in B)
\;\Longrightarrow\;
A=B
\Bigr].
$$

#### Par

Para cualesquiera conjuntos $a,b$ existe un conjunto $P$ cuyos elementos son exactamente $a$ y $b$.

$$
\forall a\,\forall b\,\exists P\,\forall x
\bigl(x\in P\leftrightarrow(x=a\lor x=b)\bigr).
$$

#### Unión

Para todo conjunto $A$ existe un conjunto $U$ tal que, para todo $x$,

$$
x\in U
\iff
\exists B\,(B\in A\land x\in B).
$$

Por extensionalidad, esta condición determina un único $U$. Lo llamaremos **unión** de $A$ y lo denotaremos por $\bigcup A$.

#### Conjunto potencia

Para todo conjunto $A$ existe un conjunto $P$ tal que, para todo $X$,

$$
X\in P
\iff
\forall x\,(x\in X\rightarrow x\in A).
$$

#### Esquema de separación

Dados un conjunto $A$ y una fórmula $\varphi(x)$, existe un conjunto $B$ tal que, para todo $x$,

$$
x\in B
\iff
(x\in A\land\varphi(x)).
$$

#### Esquema de reemplazo

Si para cada $x$ de un conjunto $A$ hay un único $y$ que satisface $\varphi(x,y)$, existe el conjunto de todos esos valores de $y$. En símbolos,

$$
\forall x\in A\;\exists!\,y\;\varphi(x,y)
\;\Longrightarrow\;
\exists B\;\forall y\,\bigl(y\in B\leftrightarrow\exists x\in A\;\varphi(x,y)\bigr).
$$

#### Infinito

Formulamos el axioma de infinito en el lenguaje primitivo, de modo que podamos leerlo antes de introducir la notación del conjunto vacío.

$$
\exists I\Bigl[
\exists e\bigl(e\in I\land\forall z\,(z\notin e)\bigr)
\land
\forall x\Bigl(
x\in I\rightarrow
\exists y\bigl(
y\in I\land
\forall z\,(z\in y\leftrightarrow(z\in x\lor z=x))
\bigr)
\Bigr)
\Bigr].
$$

Para este capítulo basta saber que el axioma garantiza la existencia de al menos un conjunto. En el capítulo 1 nos serviremos de la condición completa.

#### Fundación

El axioma de fundación pertenece a ZF. Afirma que todo conjunto que tenga algún elemento contiene uno con el que no comparte elemento alguno. En este capítulo no necesitaremos invocarlo.

### Notación 0.1.3 — Separación restringida {#ta-separacion-restringida}

*Glosario: [separación restringida](../otros/tratado-de-analisis-glosario.md#gl-separacion-restringida)*

Si $A$ es un conjunto y $P(x)$ una condición expresada por una fórmula, escribiremos

$$
\{x\in A:P(x)\}
$$

para designar el conjunto de los elementos de $A$ que satisfacen $P$. Su existencia se sigue del esquema de separación y su unicidad, de la extensionalidad.

El conjunto ambiente $A$ acota la construcción. El esquema de separación por sí solo no permite formar $\{x:P(x)\}$ sin disponer de tal conjunto.
