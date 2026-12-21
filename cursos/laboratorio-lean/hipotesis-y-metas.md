---
title: "Hipótesis y metas"
description: "Lee el estado de una demostración en Lean y decide qué paso conviene dar."
content-id: MA-LES-0005
content-type: lesson
status: review
draft: true
date-created: 2026-12-06
date-modified: 2026-12-06
areas: [fundamentos]
level: introductorio
topics: [logica, demostraciones, lean]
prerequisites: []
related: [MA-CRS-0002]
provenance:
  type: original
  sources: []
license: GFDL-1.3-or-later
page-layout: full
toc: false
css: hipotesis-y-metas.css
resources:
  - hipotesis-y-metas.js
---

::::: {.lean-lesson}
:::: {.lean-lesson-intro}

[← Volver al laboratorio](index.qmd)

Si quiero demostrar «si $P$, entonces $P$», puedo empezar suponiendo $P$. Lo que no puedo hacer es dar $P$ por verdadero desde el comienzo. La diferencia parece pequeña, pero en Lean se ve con claridad. Antes del primer paso, la meta es la implicación entera. Después, tengo una prueba de $P$ bajo el nombre que yo elegí y solo falta demostrar $P$ dentro de ese contexto.

::::

:::: {#editor-lean .lean-lesson-panel role="complementary" aria-label="Editor de Lean Web" tabindex="-1"}

[Abrir en otra pestaña][lean-ejemplo]{target="_blank" rel="noopener" aria-label="Abrir el ejemplo guiado de Lean Web en otra pestaña"}

<iframe
  title="Lean Web: editor y metas"
  src="https://live.lean-lang.org/?mobile=true#code=example%20%28P%20%3A%20Prop%29%20%3A%20P%20%E2%86%92%20P%20%3A%3D%20by%0A%20%20skip%0A"
  loading="eager">
</iframe>

::::

:::: {.lean-lesson-reading}

## Leer el estado de una prueba

En `(P : Prop)`, `P` es una proposición. En el panel de metas, una línea `h : P` significa que tenemos una prueba de esa proposición llamada `h`. La línea que empieza con `⊢` indica lo que falta por demostrar.

Edita el ejemplo en Lean Web. Debajo del editor, **Lean Infoview** muestra en **Tactic state** las hipótesis y la meta en la posición del cursor. Si aparece «No info found», haz clic al principio de la línea `skip`. Lean revisa el código a medida que lo editas.

El editor abre con este código:

```lean
example (P : Prop) : P → P := by
  skip
```

`skip` no cambia la meta. Está ahí para que puedas inspeccionarla con el cursor en esa línea. Es normal que Lean avise «unsolved goals» (**metas pendientes**), porque la prueba aún no está terminada.

Al principio, con el cursor al comienzo de `skip`, verás `P : Prop` y la meta `⊢ P → P`. Agrega `intro h` en una línea nueva justo antes de `skip`, con los mismos dos espacios de sangría, y vuelve a mirar el panel con el cursor al comienzo de `skip`.

```text
P : Prop
h : P
⊢ P
```

La regla de introducción de la implicación permite suponer el antecedente mientras se demuestra el consecuente. Eso es lo que hace `intro h`. Ahora la meta coincide con la proposición de la que `h` ya es una prueba. Sustituye `skip` por `exact h`. Lean debería quedarse sin metas pendientes.

```lean
example (P : Prop) : P → P := by
  intro h
  exact h
```

## Ejercicio 1 · Usar una conjunción

Demuestra que si se cumplen $P$ y $Q$, entonces se cumple $Q$. Después de `intro h`, ¿es `h` por sí sola una prueba de lo que pide la meta?

::: {.lean-practice}

<button type="button" class="btn btn-primary" aria-label="Cargar en el editor el ejercicio 1" aria-controls="editor-lean" aria-describedby="aviso-ejercicio-1">Cargar en el editor</button>

[Al cargar el ejercicio se reemplaza lo escrito en el editor.]{#aviso-ejercicio-1 .lean-practice-note}

```lean
example (P Q : Prop) : P ∧ Q → Q := by
  intro h
  skip
```

:::

Con el cursor al comienzo de `skip`, el estado debe ser:

```text
P Q : Prop
h : P ∧ Q
⊢ Q
```

La conjunción está entre las hipótesis; la meta solo pide su segundo componente. Sustituye `skip` por el paso que cierre esa meta.

<details>
<summary>Ver pista</summary>

`h` prueba la conjunción entera. Puedes obtener una prueba del lado izquierdo con `h.left` y una del lado derecho con `h.right`. ¿Cuál tiene el tipo de la meta?

</details>

<details>
<summary>Ver solución razonada</summary>

La meta pide `Q`, no `P ∧ Q`. La regla de eliminación de la conjunción permite usar por separado cualquiera de sus dos componentes. Aquí usamos la segunda.

```lean
example (P Q : Prop) : P ∧ Q → Q := by
  intro h
  exact h.right
```

</details>

## Ejercicio 2 · Construir una conjunción

Demuestra que de $P \land Q$ se sigue $Q \land P$. Antes de tocar el código, escribe o di en voz alta qué dos metas habría que resolver y en qué orden.

::: {.lean-practice}

<button type="button" class="btn btn-primary" aria-label="Cargar en el editor el ejercicio 2" aria-controls="editor-lean" aria-describedby="aviso-ejercicio-2">Cargar en el editor</button>

[Al cargar el ejercicio se reemplaza lo escrito en el editor.]{#aviso-ejercicio-2 .lean-practice-note}

```lean
example (P Q : Prop) : P ∧ Q → Q ∧ P := by
  intro h
  skip
```

:::

Al comienzo de `skip` tienes `h : P ∧ Q` y una sola meta, `⊢ Q ∧ P`. La hipótesis ya contiene dos pruebas; la meta pide reunirlas en el orden inverso. Tener `h` no cierra esa meta, porque `P ∧ Q` y `Q ∧ P` son proposiciones distintas.

<details>
<summary>Ver primera pista</summary>

Esta vez la **meta** es una conjunción. Agrega `constructor` en una línea nueva antes de `skip`, con la misma sangría, para dividirla en dos. Al comienzo de `skip`, Lean muestra primero `case left` con `⊢ Q` y después `case right` con `⊢ P`; ambas conservan `h : P ∧ Q`. Aquí `left` y `right` nombran las partes de la **meta** `Q ∧ P`. Compara ese orden con el de los componentes de la **hipótesis** `h`.

</details>

<details>
<summary>Ver segunda pista</summary>

Las metas son primero `Q` y luego `P`. Sustituye `skip` por los pasos para resolverlas. Puedes dedicar un bloque, marcado con `·`, a cada una. Para escribir ese punto en Lean Web, teclea `\.` y luego un espacio. También puedes resolverlas en orden con dos líneas `exact` seguidas.

</details>

<details>
<summary>Ver solución razonada</summary>

La regla de introducción de la conjunción exige una prueba de cada componente. La primera meta es `Q` y se cierra con la componente derecha de `h`. La segunda es `P` y se cierra con la izquierda.

```lean
example (P Q : Prop) : P ∧ Q → Q ∧ P := by
  intro h
  constructor
  · exact h.right
  · exact h.left
```

</details>

## Qué mirar la próxima vez

La misma conjunción cumple dos papeles distintos. Si está entre las hipótesis, puedes sacar de ella una prueba de cada componente. Si está en la meta, tienes que aportar ambas pruebas. Antes de elegir un comando, localiza dónde aparece la fórmula.

::::
:::::

[lean-ejemplo]: https://live.lean-lang.org/#code=example%20%28P%20%3A%20Prop%29%20%3A%20P%20%E2%86%92%20P%20%3A%3D%20by%0A%20%20skip%0A

<script src="hipotesis-y-metas.js" defer></script>
