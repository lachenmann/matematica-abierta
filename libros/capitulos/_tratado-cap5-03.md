## 5.3. Una cortadura que no proviene de ningún racional {#sec-ta-5-3}

Cada racional $a$ determina una cortadura $\delta_a$. ¿Podemos recorrer así todas las cortaduras? Para encontrar una que quede fuera de esta familia, volvamos al conjunto del capítulo 3,

$$
S_2=\{q\in\mathbb Q:0\leq q\ \text{y}\ q^2<2\}.
$$

Sabemos que $S_2$ tiene elementos y cotas superiores racionales, pero carece de supremo en $\mathbb Q$. Como vimos al final del capítulo 4, $S_2$ contiene a $0$ y deja fuera a $-1$. Para obtener un conjunto cerrado hacia abajo debemos incluir todos los racionales negativos.

### Definición 5.3.1 — Cortadura cuadrática asociada a $2$ {#ta-i-5-3-1}

Definimos por separación en $\mathbb Q$ el conjunto

$$
\boxed{\alpha_2:=\{q\in\mathbb Q:q<0\ \text{o}\ q\in S_2\}.}
$$

Para decidir si un racional $q$ pertenece a $\alpha_2$, basta comprobar si se cumple alguna de las dos desigualdades

$$
q<0\qquad\text{o}\qquad q^2<2.
$$

En efecto, si $q<0$, pertenece a $\alpha_2$ cualquiera que sea su cuadrado. Si $0\leq q$, la pertenencia equivale a $q\in S_2$, es decir, a $q^2<2$. La tricotomía racional ([Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales)) permite distinguir ambos casos.

Así, $-2$ pertenece a $\alpha_2$ aunque $(-2)^2>2$. También $0$ pertenece a $\alpha_2$, pues $0^2<2$. Para comparar dos fracciones positivas cercanas a la frontera, observemos que

$$
\left(\frac75\right)^2=\frac{49}{25}<2,
\qquad
\left(\frac{10}{7}\right)^2=\frac{100}{49}>2.
$$

Por tanto, $7/5$ queda dentro de $\alpha_2$ y $10/7$ queda fuera. Solo hemos efectuado cálculos en $\mathbb Q$. La definición no presupone la existencia de una raíz cuadrada de $2$.

> **Sobre el cálculo.** Dado un nombre fraccionario de $q$, podemos comparar el racional con cero y su cuadrado con dos. En Lean se ha verificado que el procedimiento acepta exactamente los nombres de los elementos de $\alpha_2$ y que conserva la respuesta al cambiar de representante. Por ejemplo, $7/5$ y $(-14)/(-10)$ dan la misma respuesta. El nombre se suministra como dato. Esta verificación no ofrece un método para extraerlo de una clase racional arbitraria ni para decidir la pertenencia a cualquier cortadura.

### Proposición 5.3.2 — $\alpha_2$ es una cortadura de Dedekind {#ta-i-5-3-2}

Se tiene

$$
\boxed{
\alpha_2\in\mathbb R_D.
}
$$

**Demostración.**

Comprobaremos las cuatro condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1).

**Un elemento interior y otro exterior.** Ya vimos que $0\in\alpha_2$. En cambio, $2>0$ y $2^2=4>2$, luego $2\notin\alpha_2$. De aquí se siguen las dos primeras condiciones,

$$
\alpha_2\ne\varnothing,\qquad \alpha_2\ne\mathbb Q.
$$

**Clausura inferior.** Sean $q\in\alpha_2$ y $r\in\mathbb Q$ con $r<q$. Por [Proposición 3.7.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-tricotomia-decidible-racionales) podemos distinguir si $r<0$ o $0\leq r$. En el primer caso $r\in\alpha_2$ por definición. En el segundo, $0\leq r<q$, de modo que $q>0$ y, por pertenecer a $\alpha_2$, cumple $q^2<2$. La monotonía estricta del cuadrado sobre los racionales no negativos ([Lema 3.9.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-monotonia-cuadrado-no-negativos)) da

$$
r^2<q^2<2.
$$

Por tanto, $r\in S_2\subseteq\alpha_2$.

**Ausencia de máximo.** Fijemos $q\in\alpha_2$. Si $q<0$, por la densidad de $\mathbb Q$ existe un racional $r$ con $q<r<0$. Este $r$ pertenece a $\alpha_2$.

Supongamos ahora que $0\leq q$. Buscamos un incremento racional $h>0$ que mantenga el cuadrado de $q+h$ por debajo de $2$. La diferencia disponible es $d:=2-q^2>0$. Como

$$
(q+h)^2-q^2=2qh+h^2,
$$

si conseguimos que $h\leq1$, tendremos $h^2\leq h$ y bastará exigir que $(2q+1)h<d$. Para que este último producto sea exactamente la mitad de $d$, tomemos

$$
h:=\frac{d}{2(2q+1)}.
$$

El denominador es al menos $2$, pues $q\geq0$. Además $0<d\leq2$, de donde $0<h\leq1$. Se cumple, en efecto,

$$
2qh+h^2\leq (2q+1)h=\frac d2<d.
$$

Así, el racional $r:=q+h$ es mayor que $q$, es positivo y satisface

$$
r^2<q^2+d=2.
$$

Por tanto, $r\in S_2\subseteq\alpha_2$. El cálculo incluye el caso $q=0$, en el que $d=2$ y $h=1$.

Se cumplen las cuatro condiciones de [Definición 5.1.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-1). Por [Definición 5.1.3](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-1-3), concluimos que $\alpha_2\in\mathbb R_D$. ∎

Hemos demostrado directamente que $\alpha_2$ es una cortadura. Para distinguirla de las secciones racionales también nos bastará trabajar con racionales concretos.

### Proposición 5.3.3 — $\alpha_2$ no es una cortadura racional {#ta-i-5-3-3}

No existe $a\in\mathbb Q$ tal que

$$
\boxed{
\alpha_2=\delta_a.
}
$$

**Demostración.**

Fijemos $a\in\mathbb Q$. Encontraremos un racional que pertenece a uno solo de los conjuntos $\alpha_2$ y $\delta_a$.

**Si $a\leq0$**, el propio $0$ los distingue. Tenemos $0\in\alpha_2$ y $0\notin\delta_a$, pues para pertenecer a $\delta_a$ tendría que cumplir $0<a$.

Supongamos de aquí en adelante que $a>0$. Comparemos $a^2$ con $2$. Por [Teorema 3.9.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-no-raiz-racional-dos) queda excluida la igualdad, de modo que la tricotomía racional deja dos casos.

**Si $a^2<2$**, tenemos $a\in S_2\subseteq\alpha_2$. En cambio, $a\notin\delta_a$ porque $a<a$ es imposible.

**Si $2<a^2$**, el racional $a$ queda fuera de ambos conjuntos. Para distinguirlos buscaremos un racional positivo algo menor que $a$ cuyo cuadrado siga siendo mayor que $2$.

Escribamos $d:=a^2-2$ y tomemos

$$
h:=\frac{d}{2(2a+1)},\qquad b:=a-h.
$$

Veamos primero que $b$ es positivo. Como $0<a<2a+1$, tenemos

$$
0<d<a^2<a(2a+1).
$$

Al dividir por $2(2a+1)>0$ obtenemos $0<h<a/2<a$. Por tanto, $0<b<a$ y $b\in\delta_a$.

Queda por comprobar que al pasar de $a$ a $b$ el cuadrado disminuye en menos de $d$. De $a<2a+1$ y $h>0$ se sigue que

$$
2ah<2(2a+1)h=d.
$$

Por consiguiente,

$$
b^2=a^2-2ah+h^2>a^2-d=2.
$$

Como $b>0$, resulta $b\notin\alpha_2$.

En cada caso hemos exhibido un racional que distingue las dos cortaduras. Así, $\alpha_2\ne\delta_a$ para todo $a\in\mathbb Q$. ∎

La prueba usa la inexistencia de un racional de cuadrado $2$ ([Teorema 3.9.5](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-no-raiz-racional-dos)). La ausencia de supremo racional de $S_2$ motivó la construcción, pero pudimos verificar las propiedades de $\alpha_2$ y distinguirla de cada sección racional sin recurrir a ese hecho.

[Demostraciones de §5.3 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C05.md#s5-3)
