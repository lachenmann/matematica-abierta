## 2.7. Incrustación canónica de $\mathbb N$ {#sec-ta-2-7}

¿Dónde aparece el natural $n$ en la aritmética que acabamos de construir? La diferencia formal $(n,0)$ sugiere una respuesta. Debemos averiguar si dos naturales distintos dan lugar a clases distintas y si obtenemos el mismo resultado al sumar o multiplicar antes o después de pasar a las clases.

### Definición 2.7.1 — Incrustación natural en los enteros {#ta-incrustacion-naturales-enteros}

Al natural $n$ le hacemos corresponder la clase de $(n,0)$. Definimos así

$$
\iota_{\mathbb N}^{\mathbb Z}:\mathbb N\longrightarrow\mathbb Z,
\qquad
\boxed{\iota_{\mathbb N}^{\mathbb Z}(n):=[(n,0)].}
$$

Escribiremos $\iota$ cuando el dominio y el codominio se desprendan del contexto.

Para cada $n\in\mathbb N$, el par $(n,0)$ pertenece a $\mathbb N\times\mathbb N$ y determina una única clase en $\mathbb Z$. Por la proposición 0.6.3 bis, la regla anterior define una función. Su grafo es

$$
G_\iota=\{\langle n,z\rangle\in\mathbb N\times\mathbb Z:
z=[(n,0)]\}.
$$

La función que usaremos en lo sucesivo es el triple $\langle\mathbb N,\mathbb Z,G_\iota\rangle$.

### Proposición 2.7.2 — La incrustación es inyectiva y preserva la aritmética {#ta-incrustacion-preserva-aritmetica}

La función $\iota$ satisface las siguientes propiedades para cualesquiera $m,n\in\mathbb N$.

1. Si $\iota(m)=\iota(n)$, entonces $m=n$.
2. $\iota(0)=0_{\mathbb Z}$.
3. $\iota(1)=1_{\mathbb Z}$.
4. $\iota(m+n)=\iota(m)+\iota(n)$.
5. $\iota(mn)=\iota(m)\iota(n)$.

**Demostración.**

El criterio de igualdad de clases ([Proposición 2.2.4](tratado-de-analisis-capitulo-2-los-numeros-enteros.md#ta-igualdad-clases-enteras)) da

$$
\begin{aligned}
\iota(m)=\iota(n)
&\iff [(m,0)]=[(n,0)]\\
&\iff m+0=0+n\\
&\iff m=n.
\end{aligned}
$$

La última equivalencia se sigue de las leyes del cero para la suma natural. Hemos probado la inyectividad de $\iota$. Las definiciones de cero y unidad en $\mathbb Z$ dan directamente

$$
\iota(0)=[(0,0)]=0_{\mathbb Z},
\qquad
\iota(1)=[(1,0)]=1_{\mathbb Z}.
$$

Al sumar las dos clases obtenemos

$$
\begin{aligned}
\iota(m)+\iota(n)
&=[(m,0)]+[(n,0)]\\
&=[(m+n,0+0)]\\
&=[(m+n,0)]=\iota(m+n).
\end{aligned}
$$

Al multiplicarlas, todos los productos de naturales en que interviene el cero se anulan. Por tanto,

$$
\begin{aligned}
\iota(m)\iota(n)
&=[(m,0)][(n,0)]\\
&=[(mn+0\cdot0,\;m\cdot0+0\cdot n)]\\
&=[(mn,0)]=\iota(mn).
\end{aligned}
$$

Quedan probadas las cinco afirmaciones. ∎

La imagen $\iota[\mathbb N]$ es un subconjunto de $\mathbb Z$ cerrado bajo la suma y el producto. Cada uno de sus elementos proviene de un único natural. Conviene distinguir el natural $n$ de su imagen $[(n,0)]$ mientras estudiamos qué enteros quedan fuera de esa imagen.

*Consulta* · [incrustación canónica](../otros/tratado-de-analisis-glosario.md#gl-incrustacion-canonica)

[Demostraciones de §2.7 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C02.md#s2-7)
