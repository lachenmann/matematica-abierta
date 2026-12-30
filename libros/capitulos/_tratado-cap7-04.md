## 7.4. Demostración de la propiedad del supremo {#sec-ta-7-4}

### Teorema 7.4.1 — El supremo de una familia de cortaduras es su unión {#ta-i-7-4-1}

Sea $\mathcal A\subseteq\mathbb R_D$ una familia no vacía y acotada superiormente. Entonces $U_D(\mathcal A)$ es el supremo de $\mathcal A$ y, por [Corolario 0.7.9](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-notacion-sup-inf) (por la unicidad demostrada en [Proposición 0.7.8](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-unicidad-supremo-infimo)), podemos escribir

$$
\boxed{\sup_D\mathcal A=\bigcup\mathcal A.}
$$

**Demostración.**

Por [Proposición 7.3.1](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-3-1), la unión $U:=U_D(\mathcal A)=\bigcup\mathcal A$ pertenece a $\mathbb R_D$. Verifiquemos las dos condiciones de [0.7.7](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-supremo-infimo).

**Cota superior.** Sea $\alpha\in\mathcal A$. Si $q\in\alpha$, la propia $\alpha$ es un miembro de $\mathcal A$ que contiene a $q$. Luego $q\in U$. Por tanto, $\alpha\subseteq U$, es decir, $\alpha\leq_D U$.

**Minimalidad.** Sea $\gamma\in\mathbb R_D$ una cota superior de $\mathcal A$. Por [Proposición 7.1.1](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-1-1), toda $\alpha\in\mathcal A$ satisface $\alpha\subseteq\gamma$. Dado $q\in U$, existe $\alpha\in\mathcal A$ tal que $q\in\alpha$. Luego $q\in\gamma$. Así, $U\subseteq\gamma$ y por tanto $U\leq_D\gamma$.

Estas dos condiciones prueban que $U$ es un supremo de $\mathcal A$. Si $s$ es otro supremo, la minimalidad de cada uno da $U\leq_D s$ y $s\leq_D U$. Por doble inclusión, $s=U$. ∎

**La función supremo.** La unión está definida para cualquier familia de cortaduras. ¿Cuándo es a su vez una cortadura? Las hipótesis de 7.3.1 son también necesarias. En efecto, si $\bigcup\mathcal A$ es una cortadura, $\mathcal A$ no puede ser vacía, pues entonces su unión sería vacía. Además, la unión misma es una cota superior de $\mathcal A$.

Formamos por separación en $\mathcal P(\mathbb R_D)$ el dominio

$$
\begin{aligned}
\mathcal S_D:=\{\mathcal A\in\mathcal P(\mathbb R_D):{}&
  \mathcal A\ne\varnothing\ \land{}\\
 &\exists\beta\in\mathbb R_D\;
   \forall\alpha\in\mathcal A\;(\alpha\subseteq\beta)\}.
\end{aligned}
$$

Por separación en el producto cartesiano obtenemos el grafo

$$
G_{\sup,D}:=\{\langle\mathcal A,s\rangle
\in\mathcal S_D\times\mathbb R_D:s=\bigcup\mathcal A\}.
$$

Para cada $\mathcal A\in\mathcal S_D$, la proposición 7.3.1 asegura que $\langle\mathcal A,\bigcup\mathcal A\rangle$ pertenece al grafo. La igualdad que define el grafo determina la segunda coordenada de manera única. Por la regla de 0.6.3 bis obtenemos la función $\operatorname{Sup}_D:\mathcal S_D\to\mathbb R_D$, dada por el triple

$$
\begin{aligned}
\operatorname{Sup}_D
&:=\langle\mathcal S_D,\mathbb R_D,G_{\sup,D}\rangle\\
&=\langle\mathcal S_D,\langle\mathbb R_D,G_{\sup,D}\rangle\rangle.
\end{aligned}
$$

Para $\mathcal A\in\mathcal S_D$ y $s\in\mathbb R_D$, la definición de evaluación y el teorema que acabamos de demostrar dan

$$
\begin{aligned}
\operatorname{Sup}_D(\mathcal A)=s
&\iff \langle\mathcal A,s\rangle\in G_{\sup,D}\\
&\iff s=\bigcup\mathcal A\\
&\iff s\text{ es un supremo de }\mathcal A.
\end{aligned}
$$

En la última equivalencia, la implicación de derecha a izquierda usa la antisimetría. Ningún paso exige elegir una cota para cada familia.

También podemos ver el supremo como una función. Tomemos por dominio las familias no vacías de cortaduras acotadas superiormente. A cada familia $\mathcal A$ le corresponde $\bigcup\mathcal A$. El grafo así obtenido contiene el par $(\mathcal A,\sigma)$ si y solo si $\sigma$ es el supremo de $\mathcal A$, pues dos supremos de la misma familia son iguales.

### Teorema 7.4.2 — Completitud del cuerpo de Dedekind {#ta-i-7-4-2}

La estructura

$$
\boxed{(\mathbb R_D,+_D,\cdot_D,0_D,1_D,\leq_D)}
$$

es un cuerpo ordenado completo.

**Demostración.**

Por [Teorema 6.8.14](tratado-de-analisis-capitulo-6-aritmetica-de-las-cortaduras.md#ta-i-6-8-14), la estructura indicada es un cuerpo ordenado. Sea $\mathcal A$ un subconjunto cualquiera de $\mathbb R_D$ distinto del vacío y con una cota superior en $\mathbb R_D$. Por [Teorema 7.4.1](tratado-de-analisis-capitulo-7-completitud-de-los-reales-de-dedekind.md#ta-i-7-4-1), posee un supremo en ese mismo cuerpo, a saber,

$$
\sup_D\mathcal A=\bigcup\mathcal A\in\mathbb R_D.
$$

Esto prueba la propiedad del supremo de [Definición 4.6.1](tratado-de-analisis-capitulo-4-cuerpos-ordenados-y-el-problema-de-la-completitud.md#ta-propiedad-supremo-cuerpo-completo). Por tanto, $\mathbb R_D$ es un cuerpo ordenado completo. ∎

> **Nota fundacional.** En 7.3.1 podemos conservar la hipótesis $\mathcal A\ne\varnothing$ sin extraer un miembro. Así se prueba que $\operatorname{Sup}_D$ está definida en todo $\mathcal S_D$ sin usar el tercero excluido. También podemos partir de la prueba clásica de 7.3.1, que obtiene una cortadura de la familia y un racional de esa cortadura. En ambos casos, una vez que la unión es una cortadura, el mismo argumento de orden parcial prueba que es la menor cota superior.
>
> La conclusión de 7.4.2 incorpora la demostración clásica de que $\mathbb R_D$ es un cuerpo ordenado. En particular, en 5.4.2 se usó el tercero excluido para establecer la totalidad del orden.
>
> La completitud abarca todos los subconjuntos que satisfacen las dos hipótesis. La construcción en ZF prescinde del axioma de elección. Por sí sola no proporciona una representación efectiva de las familias ni un algoritmo uniforme para calcular sus supremos.

*Consulta* · [supremo](../otros/tratado-de-analisis-glosario.md#gl-supremo) · [cuerpo ordenado completo](../otros/tratado-de-analisis-glosario.md#gl-cuerpo-ordenado-completo)

[Demostraciones de §7.4 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C07.md#s7-4)
