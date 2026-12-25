import Mathlib.Probability.BorelCantelli

namespace ProjectedShock
open MeasureTheory ProbabilityTheory Filter
open scoped Classical
noncomputable section

-- Algebraically equivalent to the two-point design at positive steps.
-- At step zero, the designated event is empty and the ordinary value is one.
def chance (a b : ℝ) : ℝ := a ^ 2 / (a ^ 2 + (a + b) ^ 2)
def shock (a b : ℝ) : ℝ := -(b / a)
def ordinary (a b : ℝ) : ℝ := 1 + a / (a + b)
def clip (x : ℝ) : ℝ := max 0 (min 1 x)

-- Index i denotes the position at manuscript time i+1, before event s i.
def position {Ω : Type} (a b : ℕ → ℝ) (s : ℕ → Set Ω) (ω : Ω) : ℕ → ℝ
  | 0 => 1
  | i + 1 =>
    let step := a (i + 1)
    let scale := b (i + 1)
    let g := if ω ∈ s i then shock step scale else ordinary step scale
    clip (position a b s ω i - step * g)

-- The caller constructs the independent events from uniforms and supplies
-- the scale properties. No independence of positions is assumed.
def claim : Prop :=
  (∀ a b : ℝ, 0 ≤ a → 0 < b →
    let p := chance a b
    let u := shock a b
    let v := ordinary a b
    0 ≤ p ∧ p < 1 ∧ min 1 ((a / b) ^ 2) ≤ 5 * p ∧
    p * u + (1 - p) * v = 1 ∧
    p * u ^ 2 + (1 - p) * v ^ 2 = (if a = 0 then 1 else 2) ∧
    (0 < a → b ≤ 1 → ∀ t : ℝ, 0 ≤ t → b ≤ clip (t - a * u))) ∧
  (∀ a b : ℕ → ℝ, (∀ k : ℕ, 1 ≤ k → 0 ≤ a k) → (∀ k : ℕ, 1 ≤ k → 0 < b k) →
    (∀ᶠ k in atTop, b k ≤ 1 ∧ b (k + 1) ≤ b k) →
    ¬ Summable (fun i : ℕ => (a (i + 1) / b (i + 1)) ^ 2) →
    ¬ Summable (fun i : ℕ => chance (a (i + 1)) (b (i + 1))) ∧
    ∀ {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
      (s : ℕ → Set Ω), (∀ i, MeasurableSet (s i)) → iIndepSet s μ →
      (∀ i, μ.real (s i) = chance (a (i + 1)) (b (i + 1))) →
      (∀ i, a (i + 1) = 0 → s i = ∅) →
      ∀ᵐ ω ∂μ, ∀ N : ℕ, ∃ i ≥ N, b (i + 2) ≤ position a b s ω (i + 1))

end
end ProjectedShock
