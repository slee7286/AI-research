import StaircaseBarrier.Statement
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset MeasureTheory
namespace StaircaseBarrier
noncomputable section

-- j = 0 here corresponds to the first band in the paper.
private def r (j : ℕ) : ℝ := (1 / 4 : ℝ) ^ (j + 1)

private theorem rp (j : ℕ) : 0 < r j := by unfold r; positivity

private theorem rnext (j : ℕ) : r (j + 1) = r j / 4 := by
  unfold r
  rw [pow_succ _ (j + 1)]
  ring

private theorem ranti : Antitone r := by
  apply antitone_nat_of_succ_le
  intro j
  rw [rnext]
  linarith only [rp j]

private theorem rsmall (j : ℕ) : r j ≤ 1 / 4 := by
  exact (ranti (Nat.zero_le j)).trans (by norm_num [r])

-- First select times. No objective or trajectory has yet been chosen.
private theorem selectBands (a b : ℕ → ℝ) (M : ℝ) (hM : 1 ≤ M)
    (hb : ∀ k : ℕ, 1 ≤ k → 0 < b k)
    (low : ∀ ε : ℝ, 0 < ε → ∀ N : ℕ, ∃ n : ℕ, N < n ∧ b n < ε ∧ b n * before a n < ε) :
    ∃ (n : ℕ → ℕ) (m : ℕ → ℝ), StrictMono n ∧
      ∀ j, 0 < m j ∧ M * m j ≤ r j / 8 ∧ m (j + 1) ≤ m j / 2 ∧
        m j * r j = b (n j) ∧ m j * before a (n j) ≤ r j / 16 := by
  have pick (j N : ℕ) : ∃ k : ℕ, N < k ∧ b k * before a k < r j * r j / 16 ∧
      b k < r j * r j / (8 * M) ∧ b k < b (max 1 N) / 8 := by
    have hp := rp j
    have hprev := hb (max 1 N) (le_max_left _ _)
    have hpos : 0 < M := by linarith only [hM]
    obtain ⟨k, hk, h1, h2⟩ := low (min (r j * r j / 16)
      (min (r j * r j / (8 * M)) (b (max 1 N) / 8))) (by positivity) N
    exact ⟨k, hk, (lt_min_iff.mp h2).1, lt_min_iff.mp (lt_min_iff.mp h1).2⟩
  let f := fun j N => (pick j N).choose
  let n : ℕ → ℕ := Nat.rec (motive := fun _ => ℕ) (f 0 0) (fun j t => f (j + 1) t)
  have hn (j : ℕ) : 1 ≤ n j ∧ b (n j) * before a (n j) < r j * r j / 16 ∧
      b (n j) < r j * r j / (8 * M) := by
    cases j with
    | zero =>
      have h := (pick 0 0).choose_spec
      exact ⟨h.1, h.2.1, h.2.2.1⟩
    | succ j =>
      have h := (pick (j + 1) (n j)).choose_spec
      exact ⟨Nat.lt_of_le_of_lt (Nat.zero_le (n j)) h.1, h.2.1, h.2.2.1⟩
  have hmono : StrictMono n := strictMono_nat_of_lt_succ fun j =>
    (pick (j + 1) (n j)).choose_spec.1
  let m := fun j => b (n j) / r j
  have eq (j : ℕ) : m j * r j = b (n j) := div_mul_cancel₀ _ (rp j).ne'
  refine ⟨n, m, hmono, fun j => ⟨div_pos (hb _ (hn j).1) (rp j), ?_, ?_, eq j, ?_⟩⟩
  · apply le_of_mul_le_mul_right _ (rp j)
    rw [mul_assoc, eq]
    have hpos : 0 < M := by linarith only [hM]
    linarith only [(lt_div_iff₀ (show 0 < 8 * M by positivity)).mp (hn j).2.2]
  · have cut : b (n (j + 1)) < b (max 1 (n j)) / 8 :=
      (pick (j + 1) (n j)).choose_spec.2.2.2
    rw [max_eq_right (hn j).1] at cut
    apply le_of_mul_le_mul_right _ (rp (j + 1))
    have hnxt := eq (j + 1)
    rw [rnext] at hnxt ⊢
    linarith only [cut, eq j, hnxt]
  · apply le_of_mul_le_mul_right _ (rp j)
    rw [mul_right_comm, eq]
    linarith only [(hn j).2.1]

-- The strict test takes the left slope at a boundary. The supremum also
-- describes the extension above the first band and below zero.
private theorem profile (M : ℝ) (hM : 1 ≤ M) (m : ℕ → ℝ)
    (pos : ∀ j, 0 < m j) (cap : ∀ j, M * m j ≤ r j / 8)
    (drop : ∀ j, m (j + 1) ≤ m j / 2) :
    ∃ h : ℝ → ℝ, Monotone h ∧ (∀ t, 0 ≤ h t ∧ h t ≤ 1) ∧
      (∀ t, 0 ≤ t → M * h t ≤ t / 4) ∧
      (∀ j t, t ≤ 2 * r j → h t ≤ m j) ∧ (∀ j t, r j / 2 < t → m j ≤ h t) := by
  have dec : Antitone m := antitone_nat_of_succ_le fun j => by
    linarith only [drop j, pos j]
  have mp : 0 < M := by linarith only [hM]
  let g (t : ℝ) (j : ℕ) := if r j / 2 < t then m j else 0
  let h (t : ℝ) := ⨆ j, g t j
  have rangeG (t : ℝ) (j : ℕ) : 0 ≤ g t j ∧ g t j ≤ 1 := by
    have hmul := mul_le_mul_of_nonneg_right hM (pos j).le
    dsimp [g]
    split
    · exact ⟨(pos j).le, by linarith only [hmul, cap j, rsmall j]⟩
    · exact ⟨le_rfl, zero_le_one⟩
  have bd (t : ℝ) : BddAbove (Set.range (g t)) := by
    refine ⟨1, ?_⟩
    rintro _ ⟨j, rfl⟩
    exact (rangeG t j).2
  refine ⟨h, ?_, ?_, ?_, ?_, ?_⟩
  · intro s t hst
    apply ciSup_mono (bd t)
    intro i
    by_cases hx : r i / 2 < s
    · simp only [g, ite_eq_left hx, ite_eq_left (hx.trans_le hst), le_refl]
    · change g s i ≤ g t i
      rw [show g s i = 0 from ite_eq_right hx]
      exact (rangeG t i).1
  · intro t
    exact ⟨(rangeG t 0).1.trans (le_ciSup (bd t) 0), ciSup_le fun j => (rangeG t j).2⟩
  · intro t ht
    rw [mul_comm, ← le_div_iff₀ mp]
    apply ciSup_le
    intro j
    apply (le_div_iff₀ mp).mpr
    dsimp [g]
    split
    · rename_i hx
      linarith only [cap j, hx]
    · linarith only [ht]
  · intro j t ht
    apply ciSup_le
    intro i
    rcases le_or_gt j i with hji | hij
    · dsimp [g]
      split
      · exact dec hji
      · exact (pos j).le
    · have hle := ranti (show i + 1 ≤ j from hij)
      rw [rnext] at hle
      have hx : ¬ r i / 2 < t := by linarith only [ht, hle]
      simpa only [g, ite_eq_right hx] using (pos j).le
  · intro j t ht
    have lo : g t j ≤ h t := le_ciSup (bd t) j
    simpa only [g, ite_eq_left ht] using lo

-- A monotone slope has a convex primitive. Open intervals let both
-- adjacent slopes support the primitive even at a jump.
private def area (h : ℝ → ℝ) (x : ℝ) : ℝ := ∫ t in (0 : ℝ)..x, h t

private theorem supportAt {h : ℝ → ℝ} (mono : Monotone h) {x v : ℝ}
    (left : ∀ t, t < x → h t ≤ v) (right : ∀ t, x < t → v ≤ h t) :
    supports (area h) x v := by
  intro y
  have add (s t : ℝ) : area h s + (∫ u in s..t, h u) = area h t :=
    intervalIntegral.integral_add_adjacent_intervals mono.intervalIntegrable mono.intervalIntegrable
  rcases le_total x y with xy | yx
  · have hle : (∫ _ in x..y, v) ≤ ∫ t in x..y, h t :=
      intervalIntegral.integral_mono_on_of_le_Ioo xy intervalIntegrable_const
        mono.intervalIntegrable (fun t ht => right t ht.1)
    rw [intervalIntegral.integral_const, smul_eq_mul] at hle
    linarith only [add x y, hle]
  · have hle : (∫ t in y..x, h t) ≤ ∫ _ in y..x, v :=
      intervalIntegral.integral_mono_on_of_le_Ioo yx mono.intervalIntegrable
        intervalIntegrable_const (fun t ht => left t ht.2)
    rw [intervalIntegral.integral_const, smul_eq_mul] at hle
    linarith only [add y x, hle]

-- Charge at most m times the entire prefix while inside. A step from
-- outside resets the position above 3r/2, with no charge needed.
private theorem barrier {a x : ℕ → ℝ} {h : ℝ → ℝ} {M m R : ℝ}
    (ha : ∀ k : ℕ, 1 ≤ k → 0 ≤ a k ∧ a k ≤ M)
    (init : x 1 = 1)
    (step : ∀ k : ℕ, 1 ≤ k → x (k + 1) = max 0 (min 1 (x k - a k * h (x k))))
    (nn : ∀ t, 0 ≤ h t) (cap : ∀ t, 0 ≤ t → M * h t ≤ t / 4)
    (small : R ≤ 1 / 4) (pos : 0 < m) (inside : ∀ t, t ≤ 2 * R → h t ≤ m)
    (n : ℕ) (hn : 1 ≤ n) (budget : m * before a n ≤ R / 16) :
    23 * R / 16 ≤ x n := by
  have inv (k : ℕ) (hk : 1 ≤ k) : 0 ≤ x k ∧ x k ≤ 1 ∧ 3 * R / 2 ≤ x k + m * before a k := by
    induction k, hk using Nat.le_induction with
    | base =>
      rw [init]
      have emp : before a 1 = 0 := by simp [before]
      rw [emp, mul_zero, add_zero]
      exact ⟨zero_le_one, le_rfl, by linarith only [small]⟩
    | succ k hk ih =>
      obtain ⟨lo, hi, charge⟩ := ih
      have d0 := mul_nonneg (ha k hk).1 (nn (x k))
      have d1 := (mul_le_mul_of_nonneg_right (ha k hk).2 (nn (x k))).trans (cap _ lo)
      have l : 0 ≤ x k - a k * h (x k) := by linarith only [lo, d1]
      have u : x k - a k * h (x k) ≤ 1 := by linarith only [hi, d0]
      rw [step k hk, min_eq_right u, max_eq_right l]
      refine ⟨l, u, ?_⟩
      rcases le_or_gt (x k) (2 * R) with hIn | hOut
      · have split : before a (k + 1) = before a k + a k := sum_Ico_succ_top hk a
        rw [split]
        linarith only [charge, mul_le_mul_of_nonneg_left (inside _ hIn) (ha k hk).1]
      · have s : 0 ≤ before a (k + 1) :=
          sum_nonneg fun i hi => (ha i (mem_Ico.mp hi).1).1
        linarith only [d1, hOut, mul_nonneg pos.le s]
  linarith only [(inv n hn).2.2, budget]

theorem result : claim := by
  intro a b M hM ha hb low
  obtain ⟨n, m, inc, spec⟩ := selectBands a b M hM hb low
  have pos (j : ℕ) := (spec j).1
  have drop (j : ℕ) := (spec j).2.2.1
  obtain ⟨h, mono, bounds, cap, upper, lower⟩ :=
    profile M hM m pos (fun j => (spec j).2.1) drop
  have atZero : area h 0 = 0 := intervalIntegral.integral_same
  have hzero : h 0 ≤ 0 := by
    linarith only [cap 0 le_rfl, mul_le_mul_of_nonneg_right hM (bounds 0).1]
  have nn (t : ℝ) : 0 ≤ area h t := by
    have zeroSupport : supports (area h) 0 0 := supportAt mono
      (fun _ ht => (mono ht.le).trans hzero) (fun u _ => (bounds u).1)
    simpa only [atZero, zero_mul, add_zero] using zeroSupport t
  have boundary (j : ℕ) : supports (area h) (r j / 2) (m j) :=
    supportAt mono (fun u hu => upper j u (by linarith only [hu, rp j])) (lower j)
  let x : ℕ → ℝ := Nat.rec (motive := fun _ => ℝ) 1 fun k z =>
    if k = 0 then 1 else max 0 (min 1 (z - a k * h z))
  have init : x 1 = 1 := by simp [x]
  have step (k : ℕ) (hk : 1 ≤ k) : x (k + 1) = max 0 (min 1 (x k - a k * h (x k))) := by
    exact ite_eq_right (show k ≠ 0 by omega)
  refine ⟨area h, h, x, atZero, nn, ?_, ?_, init, step, ?_⟩
  · intro t
    exact ⟨(bounds t).1, (bounds t).2,
      supportAt mono (fun _ hu => mono hu.le) (fun _ hu => mono hu.le)⟩
  · refine ⟨r 0 / 2, m 0, by linarith only [rp 0], by linarith only [rsmall 0], ?_, boundary 0⟩
    have edge : r 0 / 2 ≤ 2 * r 1 := by norm_num [r]
    linarith only [upper 1 _ edge, drop 0, pos 0]
  · intro N
    let j := N + 1
    have late : N < n j := lt_of_lt_of_le (Nat.lt_succ_self N) (inc.id_le j)
    have hn : 1 ≤ n j := Nat.lt_of_le_of_lt (Nat.zero_le N) late
    obtain ⟨charge, budget⟩ := (spec j).2.2.2
    have floor := barrier ha init step (fun t => (bounds t).1) cap (rsmall j) (pos j) (upper j)
      (n j) hn budget
    have dist : r j / 2 ≤ x (n j) - r j / 2 := by linarith only [floor, rp j]
    refine ⟨n j, late, ?_⟩
    linarith only [boundary j (x (n j)), nn (r j / 2), charge,
      mul_le_mul_of_nonneg_left dist (pos j).le]

end
end StaircaseBarrier
