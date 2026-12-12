## 11.3. Descenso al cociente y aplicación canónica {#sec-ta-11-3}

El principio de definición sobre clases permite ahora construir la aplicación buscada. Disponemos de la relación de equivalencia

$$
\sim_C
$$

sobre $\mathcal C_{\mathbb Q}$, del cociente

$$
\mathbb R_C=\mathcal C_{\mathbb Q}/{\sim_C},
$$

y de la función

$$
\Lambda_C:\mathcal C_{\mathbb Q}\longrightarrow\mathbb R_D
$$

que, por la proposición 11.2.1, toma el mismo valor en sucesiones equivalentes. Podemos, pues, factorizarla a través de la proyección canónica del cociente sin escoger un representante distinguido en cada clase.

### Definición 11.3.1 — Aplicación canónica de Cauchy a Dedekind

Por la proposición 9.3.2, $\sim_C$ es una relación de equivalencia sobre $\mathcal C_{\mathbb Q}$, y por la definición 9.4.2 su cociente es $\mathbb R_C$. La función $\Lambda_C$ está definida en la definición 11.1.4, y la proposición 11.2.1 demuestra que

$$
a\sim_C b
\Longrightarrow
\Lambda_C(a)=\Lambda_C(b).
$$

Por el principio de definición sobre clases (teorema 0.6.15), existe una única función

$$
\boxed{
\Phi:\mathbb R_C\longrightarrow\mathbb R_D
}
$$

tal que

$$
\boxed{
\Phi\circ\pi_{\sim_C}=\Lambda_C,
}
$$

donde

$$
\pi_{\sim_C}:\mathcal C_{\mathbb Q}\longrightarrow\mathbb R_C
$$

es la proyección canónica del cociente.

Definimos $\Phi$ como esa única función inducida. Para todo $a\in\mathcal C_{\mathbb Q}$ se tiene entonces

$$
\pi_{\sim_C}(a)=[a]_C,
$$

y por tanto

$$
\boxed{
\Phi([a]_C)
=
\Lambda_C(a)
=
\mathcal L_C(a).
}
$$

La expresión $\mathcal L_C(a)$ se define a partir de una sucesión. La igualdad anterior permite usar cualquiera de los representantes de $[a]_C$ para describir la misma cortadura.

### Proposición 11.3.2 — Caracterización universal de $\Phi$

Sea

$$
\Psi:\mathbb R_C\longrightarrow\mathbb R_D
$$

una función. Entonces

$$
\boxed{
\Psi=\Phi
\iff
\forall a\in\mathcal C_{\mathbb Q},
\quad
\Psi([a]_C)=\mathcal L_C(a).
}
$$

**Demostración.**

Si $\Psi=\Phi$, entonces para todo $a\in\mathcal C_{\mathbb Q}$,

$$
\Psi([a]_C)
=
\Phi([a]_C)
=
\mathcal L_C(a)
$$

por la definición 11.3.1.

Recíprocamente, supongamos que

$$
\forall a\in\mathcal C_{\mathbb Q},
\qquad
\Psi([a]_C)=\mathcal L_C(a).
$$

Para demostrar $\Psi=\Phi$, fijemos un elemento arbitrario

$$
x\in\mathbb R_C.
$$

Por la proposición 9.4.4, existe una sucesión $a\in\mathcal C_{\mathbb Q}$ tal que

$$
x=[a]_C.
$$

Para este representante local,

$$
\Psi(x)
=
\Psi([a]_C)
=
\mathcal L_C(a),
$$

mientras que la definición 11.3.1 da

$$
\Phi(x)
=
\Phi([a]_C)
=
\mathcal L_C(a).
$$

Por consiguiente,

$$
\Psi(x)=\Phi(x).
$$

Como $x\in\mathbb R_C$ era arbitrario, ambas funciones coinciden en todo su dominio y tienen el mismo grafo. La proposición 0.6.3 da entonces

$$
\Psi=\Phi.
$$

∎

Queda así determinada $\Phi$ por sus valores sobre las clases de las sucesiones racionales de Cauchy.
