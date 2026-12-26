## 4.2. Valor absoluto {#sec-ta-4-2}

Sea $F$ un cuerpo ordenado. Para acotar un elemento $x$ por ambos lados con una misma magnitud $r$, pedimos que $-r\leq x\leq r$. La primera desigualdad equivale a $-x\leq r$. Nos interesa, pues, hallar la menor cota superior de $x$ y $-x$. En este caso la encontramos en el propio par.

### Definición 4.2.1 — Valor absoluto {#ta-valor-absoluto}

*Glosario: [valor absoluto](../otros/tratado-de-analisis-glosario.md#gl-valor-absoluto)*

Dado $x\in F$, la totalidad del orden da

$$
x\leq -x
\qquad\text{o}\qquad
-x\leq x.
$$

En el primer caso $-x$ es el máximo de $\{x,-x\}$ y en el segundo lo es $x$. Por la proposición [0.7.6](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-unicidad-maximo-minimo) el máximo es único. Lo llamamos **valor absoluto** de $x$ y escribimos

$$
\boxed{|x|:=\max\{x,-x\}.}
$$

Así, $|x|$ pertenece al par y satisface

$$
x\leq |x|
\qquad\text{y}\qquad
-x\leq |x|.
$$

> **Nota fundacional.** Si $0\leq x$, al tomar opuestos obtenemos $-x\leq0$, de modo que $-x\leq x$ y $|x|=x$. Si $x\leq0$, se cumple $x\leq0\leq -x$ y por tanto $|x|=-x$. La totalidad nos da al menos una de las dos desigualdades débiles. Cuando se cumplen ambas, $x=0$ y las fórmulas coinciden. Podemos, pues, razonar por estos dos casos sin decidir de antemano si $x$ es cero.

### Proposición 4.2.2 — Propiedades elementales del valor absoluto {#ta-propiedades-elementales-valor-absoluto}

Para cualesquiera $x,y\in F$ se cumplen las siguientes propiedades.

1. $|x|\geq0$.
2. $|x|=0$ si y solo si $x=0$.
3. $|-x|=|x|$.
4. $-|x|\leq x\leq|x|$.
5. $|xy|=|x||y|$.
6. Para todo $r\in F$ con $r\geq0$ se tiene
   $$
   |x|\leq r
   \iff
   -r\leq x\leq r.
   $$

**Demostración.**

Por la definición [4.2.1](#ta-valor-absoluto), tanto $x$ como $-x$ son menores o iguales que $|x|$. De estas dos desigualdades deduciremos primero (1) y (4).

**Cotas.** Si $0\leq x$, entonces $0\leq x\leq |x|$. Si $x\leq0$, por el apartado 2 del lema [4.1.3](#ta-calculo-signos-cuerpo-ordenado) tenemos $0\leq -x\leq |x|$. Esto prueba (1). A su vez, al tomar opuestos en $-x\leq |x|$ mediante el apartado 2 del lema [4.1.3](#ta-calculo-signos-cuerpo-ordenado), obtenemos $-|x|\leq x$. Junto con la otra desigualdad obtenemos la doble desigualdad de (4),

$$
-|x|\leq x\leq|x|.
$$

**Cero y opuesto.** Si $x=0$, el par se reduce a $\{0\}$ y su máximo es $0$. Si $|x|=0$, la doble desigualdad anterior da $0\leq x\leq0$, luego $x=0$ por antisimetría. Así queda probado (2). Para (3) basta observar que al cambiar $x$ por su opuesto se conserva el conjunto cuyo máximo tomamos,

$$
\{-x,-(-x)\}=\{-x,x\}=\{x,-x\}.
$$

**Producto.** Para probar (5) comparamos cada factor con cero.

- Si $0\leq x$ y $0\leq y$, el producto es no negativo y $|xy|=xy=|x||y|$.
- Si ambos factores son no positivos, sus opuestos son no negativos. Luego $xy=(-x)(-y)\geq0$ y
  $$
  |xy|=xy=(-x)(-y)=|x||y|.
  $$
- Si $x\leq0\leq y$, tenemos $-xy=(-x)y\geq0$. Así, $xy\leq0$ y
  $$
  |xy|=-xy=(-x)y=|x||y|.
  $$
- Si $y\leq0\leq x$, intercambiamos los factores y aplicamos el caso anterior.

**Cota común.** Para (6), supongamos $|x|\leq r$. Al tomar opuestos por el apartado 2 del lema [4.1.3](#ta-calculo-signos-cuerpo-ordenado) y usar (4), obtenemos

$$
-r\leq -|x|\leq x\leq |x|\leq r.
$$

Recíprocamente, si $-r\leq x\leq r$, entonces $x\leq r$ y, al tomar opuestos en la desigualdad de la izquierda, también $-x\leq r$. Por tanto $r$ acota superiormente los dos elementos del par y su máximo satisface $|x|\leq r$. ∎

### Teorema 4.2.3 — Desigualdad triangular {#ta-desigualdad-triangular}

*Glosario: [desigualdad triangular](../otros/tratado-de-analisis-glosario.md#gl-desigualdad-triangular)*

*Referencia transversal: [demostraciones, variantes y aplicaciones de la desigualdad triangular](../../teoria/resultados/desigualdad-triangular.qmd#tri-cuerpo-ordenado) (`MA-ART-0003`).*

Para $x,y\in F$,

$$
\boxed{
|x+y|\leq|x|+|y|.
}
$$

**Demostración.**

Por la proposición [4.2.2](#ta-propiedades-elementales-valor-absoluto) disponemos de las cotas

$$
-|x|\leq x\leq|x|,
\qquad
-|y|\leq y\leq|y|.
$$

La compatibilidad del orden con la suma permite sumar miembro a miembro. Puesto que $(-|x|)+(-|y|)$ es el opuesto de $|x|+|y|$, resulta

$$
-(|x|+|y|)\leq x+y\leq |x|+|y|.
$$

La suma $|x|+|y|$ es no negativa. Aplicando el apartado 6 de la proposición [4.2.2](#ta-propiedades-elementales-valor-absoluto) a $x+y$ con esa suma como cota, obtenemos

$$
|x+y|\leq|x|+|y|.
$$

∎

### Corolario 4.2.4 — Desigualdad triangular inversa {#ta-desigualdad-triangular-inversa}

*Glosario: [desigualdad triangular inversa](../otros/tratado-de-analisis-glosario.md#gl-desigualdad-triangular-inversa)*

*Referencia transversal: [desigualdad triangular inversa y su demostración](../../teoria/resultados/desigualdad-triangular.qmd#tri-inversa).*

Para $x,y\in F$,

$$
\boxed{
\bigl||x|-|y|\bigr|
\leq
|x-y|.
}
$$

**Demostración.**

Para estimar la diferencia de los valores absolutos escribimos $x=(x-y)+y$. Por la desigualdad triangular,

$$
|x|=|(x-y)+y|\leq|x-y|+|y|.
$$

Restando $|y|$ en ambos miembros obtenemos

$$
|x|-|y|\leq|x-y|.
$$

Si intercambiamos $x$ e $y$, la cota de la derecha se conserva, pues $y-x=-(x-y)$ y el valor absoluto de un elemento coincide con el de su opuesto. Así,

$$
|y|-|x|\leq|x-y|.
$$

Los miembros izquierdos son opuestos entre sí. Su máximo es $\bigl||x|-|y|\bigr|$ y ambos están acotados por $|x-y|$. Esto prueba la desigualdad. ∎
