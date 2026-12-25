import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Algebra.InfiniteSum.Real

/- The sequence is indexed by positive integers. Its value at zero is unused.
   For a nonnegative sequence, arbitrarily small terms arbitrarily far out
   are equivalent to having lower limit zero. -/
namespace CriticalMovement

noncomputable def scale (n : ℕ) : ℝ :=
  (Real.log (Real.exp 1 + n) / (n : ℝ)) ^ (1 / 4 : ℝ)

def claim : Prop :=
  ∀ a : ℕ → ℝ, (∀ k : ℕ, 1 ≤ k → 0 ≤ a k) →
    Summable (fun i : ℕ => (a (i + 1) / scale (i + 1)) ^ 2) →
    ∀ ε : ℝ, 0 < ε → ∀ N : ℕ, ∃ n : ℕ, N < n ∧
      0 ≤ scale n * (∑ k ∈ Finset.Ico 1 n, a k) ∧
      scale n * (∑ k ∈ Finset.Ico 1 n, a k) < ε

end CriticalMovement
