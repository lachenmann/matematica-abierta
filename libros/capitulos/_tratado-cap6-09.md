## 6.9. Qué hemos construido {#sec-ta-6-9}

El orden de las cortaduras nos permitió reconocer en $\mathbb R_D$ una copia ordenada de $\mathbb Q$. Ahora sabemos también cómo calcular con sus elementos. La suma y el producto, con las secciones de cero y de uno como elementos neutros, hacen de

$$
\boxed{(\mathbb R_D,+_D,\cdot_D,0_D,1_D,\le_D)}
$$

un cuerpo ordenado. El signo menos denota el opuesto cuando precede a una sola cortadura y la sustracción cuando se escribe entre dos. Toda cortadura tiene opuesto. Para tomar el inverso multiplicativo hay que excluir $0_D$, y para dividir basta excluirlo del denominador.

La aplicación que a cada racional $p$ le asigna su sección inferior es una incrustación de cuerpos ordenados

$$
\boxed{\iota_D:\mathbb Q\hookrightarrow\mathbb R_D.}
$$

En efecto, para cualesquiera $p,q\in\mathbb Q$ tenemos

$$
\begin{aligned}
\iota_D(0_{\mathbb Q})&=0_D,\\
\iota_D(1_{\mathbb Q})&=1_D,\\
\iota_D(p+q)&=\iota_D(p)+_D\iota_D(q),\\
\iota_D(-p)&=-_D\iota_D(p),\\
\iota_D(p-q)&=\iota_D(p)-_D\iota_D(q),\\
\iota_D(pq)&=\iota_D(p)\cdot_D\iota_D(q),\\
\iota_D(p^{-1})&=\iota_D(p)^{-1_D}\qquad(p\neq0),\\
\iota_D(p/q)&=\iota_D(p)\div_D\iota_D(q)\qquad(q\neq0).
\end{aligned}
$$

Además, $p\le q$ equivale a $\iota_D(p)\subseteq\iota_D(q)$. Esta descripción del orden sugiere cómo buscar el supremo de una familia $\mathcal A$ de cortaduras. Toda cota superior debe contener a cada miembro de la familia y, por tanto, a su unión. A su vez, la unión contiene a cada miembro. El menor conjunto que cumple esta condición es, pues,

$$
\boxed{\bigcup\mathcal A.}
$$

¿En qué condiciones es esta unión una cortadura? Si la familia es vacía, la unión también lo es. Si la familia contiene todas las secciones racionales, la unión es $\mathbb Q$, pues cada racional $q$ pertenece a la sección de $q+1$. En el capítulo 7 veremos que basta exigir que $\mathcal A$ sea no vacía y esté acotada superiormente. De ello resultará la completitud de $\mathbb R_D$.
