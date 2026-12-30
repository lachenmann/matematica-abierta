## 2.8. Forma normal con signo y ausencia de divisores de cero {#sec-ta-2-8}

Podemos representar una misma clase mediante muchos pares. Por ejemplo, $(a,b)$ y $(S(a),S(b))$ representan el mismo entero, pues

$$
a+S(b)=S(a+b)=S(a)+b=b+S(a).
$$

¿Podemos encontrar en cada clase un par con alguna coordenada igual a cero? Para responder bastará comparar las dos coordenadas en el orden natural. El orden de los enteros se introducirá en la sección siguiente.

### Teorema 2.8.1 — Forma normal con signo {#ta-forma-normal-signo}

Para cada $z\in\mathbb Z$ se cumple exactamente una de las tres afirmaciones siguientes.

1. $z=0_{\mathbb Z}$.
2. Existe un único $n\in\mathbb N$ con $n\neq0$ tal que $z=\iota(n)$.
3. Existe un único $n\in\mathbb N$ con $n\neq0$ tal que $z=-\iota(n)$.

**Demostración.**

**Existencia.** Sea $z=[(a,b)]$. La tricotomía decidible de los naturales ([Proposición 1.6.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-tricotomia-decidible-naturales)) permite distinguir tres casos.

**Si $a=b$**, la igualdad $a+0=b+0$ da $[(a,b)]=[(0,0)]$, de modo que $z=0_{\mathbb Z}$.

**Si $b<a$**, la definición del orden en $\mathbb N$ da un natural $n$ tal que $a=b+n$. Si $n$ fuera cero, tendríamos $a=b$. Por tanto, $n\neq0$. Como $a+0=b+n$, el criterio de igualdad de clases da

$$
z=[(a,b)]=[(n,0)]=\iota(n).
$$

**Si $a<b$**, existe un natural $n$ tal que $b=a+n$. También en este caso $n\neq0$. Ahora $a+n=b+0$, de donde

$$
z=[(a,b)]=[(0,n)]=-\iota(n).
$$

**Unicidad.** Si $\iota(m)=\iota(n)$, la inyectividad da $m=n$. Si $-\iota(m)=-\iota(n)$, las clases de $(0,m)$ y $(0,n)$ coinciden. Por tanto, $0+n=m+0$, y también en este caso $m=n$.

**Exclusión mutua.** La igualdad de la clase de $(n,0)$ o de $(0,n)$ con la de $(0,0)$ implica $n=0$. Falta excluir la coincidencia de las dos formas de signo contrario. Si $\iota(m)=-\iota(n)$, entonces

$$
[(m,0)]=[(0,n)]
\quad\Longrightarrow\quad
m+n=0+0=0.
$$

Por [Proposición 1.4.7](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-suma-nula), se sigue que $m=n=0$. Así, para índices no nulos ambas formas son incompatibles. ∎

Llamamos **forma normal con signo** a la representación obtenida. Aunque el par de partida pueda variar, la alternativa y, cuando corresponde, el natural no nulo quedan determinados por la clase.

Para escribir la forma negativa basta comprobar que $(0,n)$ pertenece a $\mathbb N\times\mathbb N$. Su clase, por tanto, es un entero. Si $n=0$ las dos formas con signo dan la misma clase.

### Proposición 2.8.2 — $0_{\mathbb Z}\neq1_{\mathbb Z}$ {#ta-cero-uno-enteros-distintos}

El cero y la unidad de $\mathbb Z$ son distintos.

**Demostración.**

Si $[(0,0)]=[(1,0)]$, el criterio de igualdad de clases daría $0+0=0+1$ en $\mathbb N$, es decir, $0=1$. Pero $1=S(0)$ y [Proposición 1.2.4](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-cero-no-sucesor) excluye que un sucesor sea cero. ∎

### Proposición 2.8.3 — Ausencia de divisores de cero {#ta-ausencia-divisores-cero-enteros}

Sean $x,y\in\mathbb Z$. Entonces

$$
xy=0_{\mathbb Z}
\quad\Longrightarrow\quad
x=0_{\mathbb Z}\ \text{o}\ y=0_{\mathbb Z}.
$$

**Demostración.**

Supongamos que $xy=0_{\mathbb Z}$. Apliquemos [Teorema 2.8.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-forma-normal-signo) a cada factor. Si alguna de las dos formas normales es cero, ya tenemos la conclusión. En las demás alternativas, $x$ es $\iota(m)$ o $-\iota(m)$ e $y$ es $\iota(n)$ o $-\iota(n)$, con $m$ y $n$ naturales no nulos.

Calculemos los cuatro productos. Por ejemplo, al multiplicar $[(m,0)]$ por $[(0,n)]$ obtenemos

$$
[(m\cdot0+0\cdot n,\;mn+0\cdot0)]=[(0,mn)].
$$

Al aplicar la misma regla a las cuatro combinaciones se obtiene

$$
\begin{aligned}
[(m,0)][(n,0)]&=[(mn,0)],\\
{}[(m,0)][(0,n)]&=[(0,mn)],\\
{}[(0,m)][(n,0)]&=[(0,mn)],\\
{}[(0,m)][(0,n)]&=[(mn,0)].
\end{aligned}
$$

Los signos iguales dan $\iota(mn)$ y los signos contrarios dan $-\iota(mn)$. Como $m\neq0$ y $n\neq0$, por [Proposición 1.5.9](tratado-de-analisis-capitulo-1-los-numeros-naturales.md#ta-producto-nulo) tenemos $mn\neq0$. Por la exclusión mutua demostrada en [Teorema 2.8.1](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-forma-normal-signo), ninguna de las dos clases puede ser $0_{\mathbb Z}$. Esto contradice la hipótesis sobre $xy$ y descarta las cuatro combinaciones. ∎

### Teorema 2.8.4 — $\mathbb Z$ es un dominio de integridad {#ta-dominio-integridad-enteros}

El anillo conmutativo $\mathbb Z$ es un dominio de integridad.

**Demostración.**

Por [Teorema 2.6.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-anillo-conmutativo-enteros), $\mathbb Z$ es un anillo conmutativo con unidad. Por [Proposición 2.8.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-cero-uno-enteros-distintos), su unidad es distinta de cero. Por [Proposición 2.8.3](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-ausencia-divisores-cero-enteros), un producto solo se anula si se anula alguno de los factores. Estas son las condiciones de [Convención 2.6.2](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-terminologia-algebraica). ∎

*Consulta* · [forma normal con signo](../otros/tratado-de-analisis-glosario.md#gl-forma-normal-signo) · [dominio de integridad](../otros/tratado-de-analisis-glosario.md#gl-dominio-integridad)

[Demostraciones de §2.8 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-8)
