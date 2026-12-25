import ProjectedShock.Statement
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProjectedShock
open MeasureTheory ProbabilityTheory Filter
open scoped Classical ENNReal
noncomputable section

private theorem mass_bound {a b : ℝ} (ha : 0 ≤ a) (hb : 0 < b) :
    min 1 ((a / b) ^ 2) ≤ 5 * chance a b := by
  have hd : 0 < a ^ 2 + (a + b) ^ 2 := by positivity
  unfold chance
  rw [mul_div_assoc']
  rcases le_total a b with hab | hba
  · apply le_trans (min_le_right _ _)
    rw [div_pow, div_le_div_iff₀ (by positivity) hd]
    have bound : a ^ 2 + (a + b) ^ 2 ≤ 5 * b ^ 2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ a + 2*b by positivity)]
    exact (mul_le_mul_of_nonneg_left bound (sq_nonneg a)).trans_eq (by ring)
  · apply le_trans (min_le_left _ _)
    rw [le_div_iff₀ hd]
    nlinarith [mul_nonneg (sub_nonneg.mpr hba) (show 0 ≤ 3*a + b by positivity)]

private theorem moments {a b : ℝ} (ha : 0 ≤ a) (hb : 0 < b) :
    chance a b * shock a b + (1 - chance a b) * ordinary a b = 1 ∧
    chance a b * shock a b ^ 2 + (1 - chance a b) * ordinary a b ^ 2 =
      (if a = 0 then 1 else 2) := by
  rcases ha.eq_or_lt with h | h
  · subst a
    simp [chance, ordinary]
  rw [ite_eq_right h.ne']
  unfold chance shock ordinary
  constructor <;> field_simp <;> ring

private theorem lands {a b t : ℝ} (ha : 0 < a) (hb : b ≤ 1) (ht : 0 ≤ t) :
    b ≤ clip (t - a * shock a b) := by
  rw [shock, mul_neg, mul_div_cancel₀ b ha.ne', sub_neg_eq_add]
  exact le_max_of_le_right (le_min hb (le_add_of_nonneg_left ht))

-- A summable truncation is eventually smaller than one, hence agrees
-- with the untruncated sequence on a tail, even for unbounded steps.
private theorem divergent {a b : ℕ → ℝ} (ha : ∀ k, 1 ≤ k → 0 ≤ a k)
    (hb : ∀ k, 1 ≤ k → 0 < b k)
    (he : ¬ Summable (fun i : ℕ => (a (i + 1) / b (i + 1)) ^ 2)) :
    ¬ Summable (fun i : ℕ => chance (a (i + 1)) (b (i + 1))) := by
  intro hp
  have ht : Summable (fun i : ℕ => min 1 ((a (i + 1) / b (i + 1)) ^ 2)) :=
    Summable.of_nonneg_of_le (fun _ => le_min zero_le_one (sq_nonneg _))
      (fun i => mass_bound (ha (i+1) (by omega)) (hb (i+1) (by omega))) (hp.mul_left 5)
  apply he
  apply ht.congr_atTop
  filter_upwards [ht.tendsto_atTop_zero.eventually_lt_const zero_lt_one] with i hi
  exact min_eq_right ((min_lt_iff.mp hi).resolve_left (lt_irrefl _)).le

private theorem recurrent {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {s : ℕ → Set Ω} (hm : ∀ i, MeasurableSet (s i))
    (hi : iIndepSet s μ) (hp : ¬ Summable (fun i => μ.real (s i))) :
    ∀ᵐ ω ∂μ, ∀ N : ℕ, ∃ i ≥ N, ω ∈ s i := by
  have hsum : (∑' i, μ (s i)) = ∞ := by
    by_contra h
    exact hp (ENNReal.summable_toReal h)
  have hmeas : MeasurableSet (limsup s atTop) := by
    rw [limsup_eq_iInf_iSup_of_nat]
    simp only [Set.iInf_eq_iInter, Set.iSup_eq_iUnion]
    exact MeasurableSet.iInter fun _ => MeasurableSet.iUnion fun i =>
      MeasurableSet.iUnion fun _ => hm i
  have hfull : limsup s atTop ∈ ae μ :=
    mem_ae_iff.mpr ((prob_compl_eq_zero_iff hmeas).mpr (measure_limsup_eq_one hm hi hsum))
  filter_upwards [hfull] with ω hω
  exact frequently_atTop.mp (mem_limsup_iff_frequently_mem.mp hω)

theorem result : claim := by
  constructor
  · intro a b ha hb
    have hd : 0 < a ^ 2 + (a + b) ^ 2 := by positivity
    refine ⟨div_nonneg (sq_nonneg _) hd.le, (div_lt_one hd).mpr ?_, mass_bound ha hb,
      (moments ha hb).1, (moments ha hb).2, fun h h' _ ht => lands h h' ht⟩
    exact lt_add_of_pos_right _ (by positivity)
  intro a b ha hb hscale he
  have hp := divergent ha hb he
  refine ⟨hp, ?_⟩
  intro Ω _ μ _ s hm hi hprob hzero
  have hmass : ¬ Summable (fun i => μ.real (s i)) := by
    simpa only [hprob] using hp
  obtain ⟨K, hK⟩ := eventually_atTop.mp hscale
  filter_upwards [recurrent hm hi hmass] with ω hω
  intro N
  obtain ⟨i, hiN, hit⟩ := hω (max N K)
  have hpos : 0 < a (i + 1) := by
    refine lt_of_le_of_ne (ha _ (by omega)) ?_
    intro h
    rw [hzero i h.symm] at hit
    exact Set.notMem_empty ω hit
  have ht : 0 ≤ position a b s ω i := by
    cases i with
    | zero => exact zero_le_one
    | succ j => rw [position]; exact le_max_left _ _
  have hstep := hK (i + 1) (by omega)
  refine ⟨i, by omega, hstep.2.trans ?_⟩
  simp only [position, ite_eq_left hit]
  exact lands hpos hstep.1 ht

end
end ProjectedShock
