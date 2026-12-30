## 7.2. Construcción del candidato a supremo {#sec-ta-7-2}

### Definición 7.2.1 — Unión de una familia de cortaduras {#ta-i-7-2-1}

Sea $\mathcal A\subseteq\mathbb R_D$. Definimos

$$
\boxed{U_D(\mathcal A):=\bigcup\mathcal A.}
$$

Equivalentemente,

$$
\boxed{q\in U_D(\mathcal A)\iff \exists\alpha\in\mathcal A\;(q\in\alpha).}
$$

El axioma de unión garantiza la existencia de este conjunto y da la equivalencia anterior para cualquier conjunto $\mathcal A$. La hipótesis $\mathcal A\subseteq\mathbb R_D$ interviene al probar que

$$
U_D(\mathcal A)\subseteq\mathbb Q.
$$

En efecto, si $q\in U_D(\mathcal A)$, existe $\alpha\in\mathcal A$ tal que $q\in\alpha$. Como $\alpha$ es una cortadura, $\alpha\subseteq\mathbb Q$ y, por tanto, $q\in\mathbb Q$.

Dos ejemplos muestran por qué esta inclusión aún no basta. Si $\mathcal A=\varnothing$, ningún racional puede pertenecer a un miembro de $\mathcal A$. En el otro extremo, si $\mathcal A=\mathbb R_D$, cada racional $q$ pertenece a la sección $\delta_{q+1}$, que es una cortadura por 5.2.2. Así,

$$
U_D(\varnothing)=\varnothing,
\qquad
U_D(\mathbb R_D)=\mathbb Q.
$$

Ninguno de estos dos conjuntos es una cortadura.
