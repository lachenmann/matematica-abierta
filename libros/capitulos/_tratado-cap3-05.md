## 3.5. Incrustación canónica de $\mathbb Z$ {#sec-ta-3-5}

A cada entero $a$ le corresponde una fracción de denominador uno. Veamos por qué esta correspondencia permite efectuar en $\mathbb Q$ los cálculos que hacíamos en $\mathbb Z$ y distinguir todavía unos enteros de otros.

### Definición 3.5.1 — Incrustación entera en los racionales {#ta-incrustacion-entera-racionales}

Para cada $a\in\mathbb Z$ el par $(a,1_{\mathbb Z})$ es un representante válido, pues $1_{\mathbb Z}\ne 0_{\mathbb Z}$. Su clase determina un único racional. Por la proposición 0.6.3 bis queda definida la función

$$
\jmath_{\mathbb Z}^{\mathbb Q}:\mathbb Z\to\mathbb Q,
\qquad
\boxed{\jmath_{\mathbb Z}^{\mathbb Q}(a):=\frac{a}{1_{\mathbb Z}}.}
$$

Abreviaremos $\jmath_{\mathbb Z}^{\mathbb Q}$ a $\jmath$. Su grafo es el conjunto

$$
G_{\jmath}=
\left\{\langle a,q\rangle\in\mathbb Z\times\mathbb Q:
q=\frac{a}{1_{\mathbb Z}}\right\}.
$$

La función es, por tanto, el triple $\langle\mathbb Z,\mathbb Q,G_{\jmath}\rangle$.

### Proposición 3.5.2 — La incrustación preserva la aritmética {#ta-incrustacion-entera-preserva-aritmetica}

La función $\jmath$ es inyectiva. Para cualesquiera $a,c\in\mathbb Z$ se cumplen las identidades

$$
\begin{aligned}
\jmath(0_{\mathbb Z})&=0_{\mathbb Q},&
\jmath(1_{\mathbb Z})&=1_{\mathbb Q},\\
\jmath(a+c)&=\jmath(a)+\jmath(c),&
\jmath(ac)&=\jmath(a)\jmath(c),\\
\jmath(-a)&=-\jmath(a).
\end{aligned}
$$

**Demostración.**

Supongamos que $\jmath(a)=\jmath(c)$. Aplicando [Proposición 3.2.6](tratado-de-analisis-capitulo-3-los-numeros-racionales.md#ta-criterio-igualdad-racionales) a las fracciones de denominador $1_{\mathbb Z}$ obtenemos

$$
a\cdot 1_{\mathbb Z}=1_{\mathbb Z}\cdot c.
$$

Por las leyes de la unidad, $a=c$. Esto demuestra la inyectividad.

Las imágenes de $0_{\mathbb Z}$ y $1_{\mathbb Z}$ son, por definición, las clases de $(0_{\mathbb Z},1_{\mathbb Z})$ y $(1_{\mathbb Z},1_{\mathbb Z})$, respectivamente. Son precisamente $0_{\mathbb Q}$ y $1_{\mathbb Q}$. Escribiendo $1$ por $1_{\mathbb Z}$ en las fracciones, las reglas de suma, producto y opuesto dan

$$
\begin{aligned}
\jmath(a)+\jmath(c)
 &=\frac{a\cdot1+1\cdot c}{1\cdot1}
 =\frac{a+c}{1}=\jmath(a+c),\\
\jmath(a)\jmath(c)
 &=\frac{ac}{1\cdot1}=\frac{ac}{1}=\jmath(ac),\\
-\jmath(a)&=-\frac a1=\frac{-a}{1}=\jmath(-a).
\end{aligned}
$$

∎

### Observación 3.5.3 — Los enteros en el cuerpo racional {#ta-no-identificacion-z-q}

Los enteros se construyeron como clases de pares de naturales y los racionales como clases de pares de enteros con segunda coordenada no nula. La inclusión que tenemos es $\jmath[\mathbb Z]\subseteq\mathbb Q$. La inyectividad permite recuperar cada entero a partir de su imagen, y las identidades anteriores permiten calcular con esas imágenes. Cuando identifiquemos por convenio a un entero $a$ con el racional $\jmath(a)$, lo haremos mediante la incrustación $\jmath_{\mathbb Z}^{\mathbb Q}:\mathbb Z\hookrightarrow\mathbb Q$, sin presuponer la inclusión literal $\mathbb Z\subseteq\mathbb Q$.

*Consulta* · [incrustación canónica](../otros/tratado-de-analisis-glosario.md#gl-incrustacion-canonica)

[Demostraciones de §3.5 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C03.md#s3-5)
