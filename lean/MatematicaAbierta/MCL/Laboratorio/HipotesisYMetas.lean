/-!
# Laboratorio de Lean · Hipótesis y metas

Pruebas de referencia para MA-LES-0005. No dependen de Mathlib, de modo que
pueden copiarse como ejemplos autónomos a Lean Web.
-/

namespace MatematicaAbierta.MCL.Laboratorio.HipotesisYMetas

example (P : Prop) : P → P := by
  intro h
  exact h

example (P Q : Prop) : P ∧ Q → Q := by
  intro h
  exact h.right

example (P Q : Prop) : P ∧ Q → Q ∧ P := by
  intro h
  constructor
  · exact h.right
  · exact h.left

end MatematicaAbierta.MCL.Laboratorio.HipotesisYMetas
