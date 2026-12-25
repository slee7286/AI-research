import CriticalMovement.Statement
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CriticalMovement
noncomputable section

-- Auxiliary weights for a finite summation-by-parts certificate.
private def ell (n : ℕ) : ℝ := Real.log (Real.exp 1 + n)
private def dual (n : ℕ) : ℝ := scale n / ell n
private def weight (n : ℕ) : ℝ := 1 / ((n : ℝ) * ell n)

private theorem ell_pos (n : ℕ) : 0 < ell n := by
  apply Real.log_pos
  exact lt_of_lt_of_le (Real.one_lt_exp_iff.mpr zero_lt_one) (le_add_of_nonneg_right (by positivity))

private theorem scale_pos {n : ℕ} (hn : 1 ≤ n) : 0 < scale n := by
  exact Real.rpow_pos_of_pos (div_pos (ell_pos n) (Nat.cast_pos.mpr hn : 0 < (n : ℝ))) _

private theorem scale_four {n : ℕ} (hn : 1 ≤ n) : scale n ^ 4 = ell n / n := by
  have hx : 0 ≤ ell n / (n : ℝ) := div_nonneg (ell_pos n).le (by positivity)
  change ( (ell n / (n : ℝ)) ^ (1 / 4 : ℝ)) ^ 4 = _
  rw [← Real.rpow_mul_natCast hx]
  norm_num

private theorem dual_pos {n : ℕ} (hn : 1 ≤ n) : 0 < dual n :=
  div_pos (scale_pos hn) (ell_pos n)

private theorem factor {n : ℕ} (hn : 1 ≤ n) : (scale n * dual n) ^ 2 = weight n := by
  have hl := ell_pos n
  have hp : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  calc
    _ = scale n ^ 4 / ell n ^ 2 := by unfold dual; ring
    _ = _ := by rw [scale_four hn]; unfold weight; field_simp

private theorem dual_four {n : ℕ} (hn : 1 ≤ n) :
    dual n ^ 4 * n = 1 / ell n ^ 3 := by
  have hl := ell_pos n
  have hp : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  unfold dual
  rw [div_pow, scale_four hn]
  field_simp

-- Comparing fourth powers avoids differentiating the scale.
private theorem dual_drop {n : ℕ} (hn : 1 ≤ n) :
    scale n * weight n ≤ 8 * (dual n - dual (n + 1)) := by
  have hp : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  have hn' : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hl := ell_pos n
  have hs := dual_pos hn
  have ht := dual_pos (Nat.succ_pos n)
  have hm : ell n ≤ ell (n + 1) := by
    apply Real.log_le_log (by positivity)
    simp only [Nat.cast_add, Nat.cast_one]
    linarith
  have hpow : dual (n + 1) ^ 4 * ((n : ℝ) + 1) ≤ dual n ^ 4 * n := by
    rw [← Nat.cast_succ, dual_four (Nat.succ_pos n), dual_four hn]
    exact one_div_le_one_div_of_le (by positivity) (pow_le_pow_left₀ hl.le hm 3)
  have hsmall : dual (n + 1) ≤ dual n := by
    apply le_of_pow_le_pow_left₀ (by decide : 4 ≠ 0) hs.le
    apply le_of_mul_le_mul_right _ hp
    nlinarith only [hpow, sq_nonneg (dual (n + 1) ^ 2)]
  have hgap : dual n ^ 4 ≤ (dual n ^ 4 - dual (n + 1) ^ 4) * ((n : ℝ) + 1) := by
    linarith only [hpow]
  have hfac : dual n ^ 4 - dual (n + 1) ^ 4 ≤ 4 * dual n ^ 3 * (dual n - dual (n + 1)) := by
    have h := mul_nonneg (sq_nonneg (dual n - dual (n + 1)))
      (show 0 ≤ 3 * dual n ^ 2 + 2 * dual n * dual (n + 1) + dual (n + 1) ^ 2 by positivity)
    linarith only [h]
  have hbound := hgap.trans (mul_le_mul hfac (show (n : ℝ) + 1 ≤ 2 * n by linarith)
    (by positivity) (mul_nonneg (by positivity) (sub_nonneg.mpr hsmall)))
  rw [show scale n * weight n = dual n / n by unfold dual weight; ring]
  apply (div_le_iff₀ hp).mpr
  apply le_of_mul_le_mul_left _ (pow_pos hs 3)
  linarith only [hbound]

-- log log grows without bound, but its single-step increase is at most the weight.
private theorem log_step {n : ℕ} (hn : 1 ≤ n) :
    Real.log (ell (n + 1)) - Real.log (ell n) ≤ weight n := by
  have hp : 0 < (n : ℝ) := Nat.cast_pos.mpr hn
  have hl := ell_pos n
  have hr := ell_pos (n + 1)
  have he := Real.exp_pos 1
  have hu : 0 < Real.exp 1 + (n : ℝ) := by positivity
  have hv : 0 < Real.exp 1 + ((n + 1 : ℕ) : ℝ) := by positivity
  have h : ell (n + 1) - ell n ≤ 1 / (n : ℝ) := by
    unfold ell
    rw [← Real.log_div hv.ne' hu.ne']
    refine (Real.log_le_sub_one_of_pos (div_pos hv hu)).trans ?_
    calc
      _ = 1 / (Real.exp 1 + (n : ℝ)) := by rw [Nat.cast_succ]; field_simp; ring
      _ ≤ _ := one_div_le_one_div_of_le hp (le_add_of_nonneg_left he.le)
  rw [← Real.log_div hr.ne' hl.ne']
  refine (Real.log_le_sub_one_of_pos (div_pos hr hl)).trans ?_
  calc
    _ = (ell (n + 1) - ell n) / ell n := by field_simp
    _ ≤ (1 / (n : ℝ)) / ell n := div_le_div_of_nonneg_right h hl.le
    _ = _ := by unfold weight; ring

private def movement (a : ℕ → ℝ) (n : ℕ) : ℝ := ∑ k ∈ Ico 1 n, a k

private theorem move_nn {a : ℕ → ℝ} (ha : ∀ k : ℕ, 1 ≤ k → 0 ≤ a k) (n : ℕ) :
    0 ≤ movement a n :=
  sum_nonneg fun k hk => ha k (mem_Ico.mp hk).1

private def potential (a : ℕ → ℝ) (ε : ℝ) (n : ℕ) : ℝ :=
  ε ^ 2 * Real.log (ell n) + 16 * ε * dual n * movement a n

-- Charge a positive floor against the drop of the dual weight. Completing
-- a square pays for the new movement using just the normalized energy.
private theorem charge {a : ℕ → ℝ} (ha : ∀ k : ℕ, 1 ≤ k → 0 ≤ a k)
    {ε : ℝ} (he : 0 < ε) {n : ℕ} (hn : 1 ≤ n) (floor : ε ≤ scale n * movement a n) :
    potential a ε (n + 1) ≤ potential a ε n + 64 * (a n / scale n) ^ 2 := by
  have hb := scale_pos hn
  have hw : 0 ≤ weight n := by rw [← factor hn]; exact sq_nonneg _
  have hd := dual_drop hn
  have hmono : dual (n + 1) ≤ dual n := by linarith only [hd, mul_nonneg hb.le hw]
  have h1 : ε * weight n ≤ 8 * (dual n - dual (n + 1)) * movement a n := by
    calc
      _ ≤ scale n * movement a n * weight n := mul_le_mul_of_nonneg_right floor hw
      _ = scale n * weight n * movement a n := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right hd (move_nn ha n)
  have heq : (scale n * dual n) * (a n / scale n) = dual n * a n := by field_simp
  have hy : 16 * ε * dual n * a n ≤ ε ^ 2 * weight n + 64 * (a n / scale n) ^ 2 := by
    have hs := sq_nonneg (ε * (scale n * dual n) - 8 * (a n / scale n))
    rw [sub_sq, mul_pow, factor hn, mul_pow] at hs
    have heq' := congrArg (fun r : ℝ => ε * r) heq
    linarith only [hs, heq']
  have hm : movement a (n + 1) = movement a n + a n := sum_Ico_succ_top hn a
  unfold potential
  rw [hm]
  linarith only [mul_le_mul_of_nonneg_left (log_step hn) (sq_nonneg ε),
    mul_le_mul_of_nonneg_left h1 he.le, hy,
    mul_le_mul_of_nonneg_left hmono (mul_nonneg he.le (ha n hn))]

-- Telescope only finite prefixes; the energy starts at step one.
theorem result : claim := by
  intro a ha hsum ε he N
  by_contra h
  have floor (n : ℕ) (hn : N < n) : ε ≤ scale n * movement a n := by
    apply le_of_not_gt
    intro hlt
    exact h ⟨n, hn, mul_nonneg (scale_pos (by omega : 1 ≤ n)).le (move_nn ha n), hlt⟩
  let energy (i : ℕ) := (a (i + 1) / scale (i + 1)) ^ 2
  have hh : Summable energy := hsum
  have step (m : ℕ) (hm : N ≤ m) : potential a ε (m + 1) ≤
      potential a ε (N + 1) + 64 * ∑ i ∈ range m, energy i := by
    induction m, hm using Nat.le_induction with
    | base =>
      have h0 : 0 ≤ ∑ i ∈ range N, energy i := sum_nonneg fun i _ => sq_nonneg _
      exact le_add_of_nonneg_right (by positivity)
    | succ m hm ih =>
      have hc : potential a ε (m + 1 + 1) ≤ potential a ε (m + 1) + 64 * energy m :=
        charge ha he (Nat.succ_pos m) (floor (m + 1) (by omega))
      rw [sum_range_succ]
      linarith only [ih, hc]
  let B := potential a ε (N + 1) + 64 * ∑' i, energy i
  obtain ⟨j, hj⟩ := exists_nat_gt (Real.exp (Real.exp (B / ε ^ 2)))
  let m := N + j
  have hm : N ≤ m := Nat.le_add_right N j
  have hs : ∑ i ∈ range m, energy i ≤ ∑' i, energy i :=
    hh.sum_le_tsum _ (fun i _ => sq_nonneg _)
  have hu : potential a ε (m + 1) ≤ B :=
    (step m hm).trans (add_le_add le_rfl (mul_le_mul_of_nonneg_left hs (by norm_num)))
  have hb : B / ε ^ 2 < Real.log (ell (m + 1)) := by
    apply (Real.lt_log_iff_exp_lt (ell_pos _)).mpr
    unfold ell
    apply (Real.lt_log_iff_exp_lt (by positivity)).mpr
    exact hj.trans_le ((Nat.cast_le.mpr (show j ≤ m + 1 by dsimp [m]; omega)).trans
      (le_add_of_nonneg_left (Real.exp_pos 1).le))
  have hl := (div_lt_iff₀ (pow_pos he 2)).mp hb
  have hx := mul_nonneg (mul_nonneg (show 0 ≤ 16 * ε by positivity)
    (dual_pos (Nat.succ_pos m)).le) (move_nn ha (m + 1))
  unfold potential at hu
  linarith only [hl, hx, hu]

end
end CriticalMovement
