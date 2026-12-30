## 11.8. Compatibilidad con $\mathbb Q$ {#sec-ta-11-8}

En cada construcción partimos del mismo cuerpo $\mathbb Q$. Para incorporar los racionales a los dos modelos empleamos las aplicaciones

$$
\iota_C:\mathbb Q\longrightarrow\mathbb R_C,
\qquad
\iota_D:\mathbb Q\longrightarrow\mathbb R_D.
$$

Queremos comprobar que el recorrido

$$
\mathbb Q
\xrightarrow{\ \iota_C\ }
\mathbb R_C
\xrightarrow{\ \Phi\ }
\mathbb R_D
$$

produce el mismo resultado que la aplicación directa $\iota_D$. En otros términos, queremos probar que

$$
\Phi\circ\iota_C=\iota_D.
$$

Esta compatibilidad no necesita la sobreyectividad demostrada en §11.7. La traza racional de $\Phi$ y la reflexión del orden por $\iota_C$ ya determinan completamente la imagen de cada racional.

### Proposición 11.8.1 — Compatibilidad de $\Phi$ con las copias racionales {#ta-i-11-8-1}

Para todo $q\in\mathbb Q$,

$$
\boxed{
\Phi(\iota_C(q))=\iota_D(q).
}
$$

En consecuencia,

$$
\boxed{
\Phi\circ\iota_C=\iota_D.
}
$$

**Demostración.**

Fijemos $q\in\mathbb Q$. Los dos miembros

$$
\Phi(\iota_C(q)),
\qquad
\iota_D(q)
$$

son elementos de $\mathbb R_D$ y, por tanto, subconjuntos de $\mathbb Q$. Para probar que son la misma cortadura basta comparar sus elementos.

Sea $r\in\mathbb Q$. Por la traza racional de $\Phi$, [Lema 11.4.1](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-4-1),

$$
r\in\Phi(\iota_C(q))
\iff
\iota_C(r)<_C\iota_C(q).
$$

Como $\iota_C$ preserva y refleja el orden racional ([Proposición 9.9.5](tratado-de-analisis-capitulo-9-el-cuerpo-de-cauchy.md#ta-i-9-9-5)), esta condición equivale a

$$
\iota_C(r)<_C\iota_C(q)
\iff
r<q.
$$

Por la definición de la cortadura principal $\delta_q$,

$$
r<q
\iff
r\in\delta_q,
$$

y [Definición 5.5.1](tratado-de-analisis-capitulo-5-cortaduras-de-dedekind.md#ta-i-5-5-1) define precisamente

$$
\iota_D(q)=\delta_q.
$$

Así, para todo $r\in\mathbb Q$,

$$
r\in\Phi(\iota_C(q))
\iff
r\in\iota_D(q).
$$

El criterio extensional [Teorema 0.2.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-i-0-2-4) da entonces

$$
\Phi(\iota_C(q))=\iota_D(q).
$$

Como $q$ era arbitrario, ambas funciones

$$
\Phi\circ\iota_C,
\qquad
\iota_D
$$

tienen dominio $\mathbb Q$, codominio $\mathbb R_D$ y coinciden en cada argumento. Sus grafos son, pues, iguales. Por [Definición 0.6.4](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-identidad-composicion-funciones) y [Proposición 0.6.3](tratado-de-analisis-capitulo-0-fundamento-logico-y-conjuntista.md#ta-igualdad-funciones),

$$
\Phi\circ\iota_C=\iota_D.
$$

∎

> **Independencia lógica de §11.7.** Para establecer la compatibilidad con $\mathbb Q$ bastan la traza racional y las propiedades de las dos incrustaciones. La prueba prescinde de [Teorema 11.7.6](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-7-6) y [Corolario 11.7.7](tratado-de-analisis-capitulo-11-dedekind-y-cauchy.md#ta-i-11-7-7).

[Demostraciones de §11.8 en Lean](https://github.com/lachenmann/tratado-analisis-lean/blob/main/docs/pruebas/C11.md#s11-8)
