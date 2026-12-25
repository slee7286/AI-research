import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Intervals

namespace StaircaseBarrier

noncomputable def before (a : ℕ → ℝ) (n : ℕ) : ℝ := ∑ k ∈ Finset.Ico 1 n, a k

def supports (F : ℝ → ℝ) (t v : ℝ) : Prop :=
  ∀ y : ℝ, F t + v * (y - t) ≤ F y

/- Scalar reduction. The caller supplies bounded steps and simultaneous
   late smallness of the scale and normalized strict prefix. One function,
   slope selection and projected trajectory work for all cutoffs. Two
   distinct supporting slopes witness a kink inside the feasible interval. -/
def claim : Prop :=
  ∀ (a b : ℕ → ℝ) (M : ℝ), 1 ≤ M →
    (∀ k : ℕ, 1 ≤ k → 0 ≤ a k ∧ a k ≤ M) →
    (∀ k : ℕ, 1 ≤ k → 0 < b k) →
    (∀ ε : ℝ, 0 < ε → ∀ N : ℕ, ∃ n : ℕ, N < n ∧ b n < ε ∧ b n * before a n < ε) →
    ∃ (F h : ℝ → ℝ) (x : ℕ → ℝ),
      F 0 = 0 ∧ (∀ t : ℝ, 0 ≤ F t) ∧
      (∀ t : ℝ, 0 ≤ h t ∧ h t ≤ 1 ∧ supports F t (h t)) ∧
      (∃ t v : ℝ, 0 < t ∧ t < 1 ∧ h t < v ∧ supports F t v) ∧
      x 1 = 1 ∧
      (∀ k : ℕ, 1 ≤ k → x (k + 1) = max 0 (min 1 (x k - a k * h (x k)))) ∧
      ∀ N : ℕ, ∃ n : ℕ, N < n ∧ b n / 2 ≤ F (x n)

end StaircaseBarrier
