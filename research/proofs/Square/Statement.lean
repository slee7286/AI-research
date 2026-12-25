import Mathlib.Algebra.Order.Ring.Basic

-- Integration control, not a new research result.
def Square.claim : Prop :=
  ∀ {R : Type} [Ring R] [LinearOrder R] [IsStrictOrderedRing R] (x : R), 0 ≤ x ^ 2
