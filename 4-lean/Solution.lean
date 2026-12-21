module

public import Mathlib.LinearAlgebra.Matrix.Trace
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.Algebra.Group.ForwardDiff
public import Mathlib.Tactic.Ring

/-!
# Rank two sweeps, extreme ratios and stable multiplicities

These results concern traces and finite differences. The existence of geometric
sweep operators or monopole invariants is not a premise of any declaration.
-/

public section
namespace Sweep381

open Matrix Finset

/-- The common-parameter polarized trace identity on actual matrices.
No invertibility assumption and no division by two are needed. -/
theorem polarized {R : Type*} [CommRing R] (A B C : Matrix (Fin 2) (Fin 2) R) :
    trace A * trace B * trace C - trace A * trace (B*C) -
    trace B * trace (C*A) - trace C * trace (A*B) +
    trace (A*B*C) + trace (A*C*B) = 0 := by
  simp only [Matrix.trace, diag_apply, Matrix.mul_apply, Fin.sum_univ_two]
  ring

/-- The scaled determinant identity has no characteristic restriction. -/
theorem determinant_trace {R : Type*} [CommRing R] (A : Matrix (Fin 2) (Fin 2) R) :
    trace A ^ 2 - trace (A*A) = 2 * A.det := by
  simp only [Matrix.trace, diag_apply, Matrix.mul_apply, Fin.sum_univ_two, det_fin_two]
  ring

/-- Inserting an arbitrary matrix after a double traversal. -/
theorem double_pass {R : Type*} [CommRing R] (A B : Matrix (Fin 2) (Fin 2) R) :
    trace (A*A*B) = trace A * trace (A*B) - A.det * trace B := by
  simp only [Matrix.trace, diag_apply, Matrix.mul_apply, Fin.sum_univ_two, det_fin_two]
  ring

/-- A paired trace on a nonnegative power of any rank-two matrix, with
determinants cleared. This form works even on the singular locus. -/
theorem paired_step {R : Type*} [CommRing R] (A : Matrix (Fin 2) (Fin 2) R) (n : ℕ) :
    (trace (A^(n+2)))^2 - 2 * A.det^(n+2) =
      (trace A ^ 2 - 2 * A.det) * ((trace (A^(n+1)))^2 - 2 * A.det^(n+1)) -
      A.det^2 * ((trace (A^n))^2 - 2 * A.det^n) := by
  have step (k : ℕ) : trace (A^(k+2)) = trace A * trace (A^(k+1)) - A.det * trace (A^k) := by
    rw [pow_succ', pow_succ', ← Matrix.mul_assoc, double_pass]
  have cas : (trace (A^(n+1)))^2 - trace A * trace (A^(n+1)) * trace (A^n) +
      A.det * (trace (A^n))^2 = (4*A.det - trace A ^ 2) * A.det^n := by
    induction n with
    | zero =>
      have hone : trace (1 : Matrix (Fin 2) (Fin 2) R) = 2 := by simp
      rw [Nat.zero_add, pow_one, pow_zero, pow_zero, hone]
      ring
    | succ k ih =>
      rw [step k]
      calc
        _ = A.det * ((trace (A^(k+1)))^2 - trace A * trace (A^(k+1)) * trace (A^k) +
              A.det * (trace (A^k))^2) := by ring
        _ = _ := by rw [ih, pow_succ A.det k]; ring
  rw [step n, pow_succ A.det (n+1), pow_succ A.det n]
  calc
    _ = (trace A ^ 2 - 2 * A.det) * ((trace (A^(n+1)))^2 - 2 * (A.det^n * A.det)) -
        A.det^2 * ((trace (A^n))^2 - 2 * A.det^n) +
        2 * A.det * (((trace (A^(n+1)))^2 - trace A * trace (A^(n+1)) * trace (A^n) +
        A.det * (trace (A^n))^2) - (4*A.det - trace A ^ 2) * A.det^n) := by ring
    _ = _ := by rw [cas, sub_self]; ring

/-- Weighted power sums on nonzero nodes. Vanishing in the first card-many
positive orders forces vanishing at order zero even with repeated nodes. -/
theorem moment_zero {K ι : Type*} [Field K] (s : Finset ι) (x w : ι → K)
    (hx : ∀ i ∈ s, x i ≠ 0)
    (h : ∀ k : ℕ, k < s.card → ∑ i ∈ s, w i * x i ^ (k+1) = 0) :
    ∑ i ∈ s, w i = 0 := by
  classical
  induction s using Finset.induction_on generalizing w with
  | empty => simp
  | @insert a t ha ih =>
    rw [card_insert_of_notMem ha] at h
    have elim (k : ℕ) (hk : k < t.card) :
        ∑ i ∈ t, (w i * (x i - x a)) * x i ^ (k+1) = 0 := by
      have hv := h k (Nat.lt_succ_of_lt hk)
      have hw := h (k+1) (Nat.succ_lt_succ hk)
      have hf : ∑ i ∈ insert a t, (w i * (x i - x a)) * x i ^ (k+1) = 0 := by
        calc
          _ = (∑ i ∈ insert a t, w i * x i ^ (k+1+1)) -
              (∑ i ∈ insert a t, w i * x i ^ (k+1)) * x a := by
              rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro i _
              rw [pow_succ (x i) (k+1)]
              ring
          _ = 0 := by rw [hw,hv]; ring
      simpa only [sum_insert ha, sub_self, mul_zero, zero_mul, zero_add] using hf
    have ht := ih (fun i => w i * (x i - x a))
      (fun i hi => hx i (mem_insert_of_mem hi)) elim
    have hu : ∑ i ∈ insert a t, w i * (x i - x a) = 0 := by
      simp only [sum_insert ha, sub_self, mul_zero, zero_add, ht]
    have hv := h 0 (Nat.succ_pos _)
    simp only [zero_add, pow_one] at hv
    simp only [mul_sub, sum_sub_distrib, ← Finset.sum_mul, hv, zero_sub, neg_eq_zero] at hu
    exact (mul_eq_zero.mp hu).resolve_right (hx a (mem_insert_self a t))

/-- At most r*s paired powers suffice to detect the extreme residue block.
The second list may be taken to be the inverses of the trailing coefficients. -/
theorem paired_detect {K ι κ : Type*} [Field K] [CharZero K]
    (s : Finset ι) (t : Finset κ) (hs : s.Nonempty) (ht : t.Nonempty)
    (x : ι → K) (y : κ → K) (hx : ∀ i ∈ s, x i ≠ 0) (hy : ∀ j ∈ t, y j ≠ 0) :
    ∃ k : ℕ, 0 < k ∧ k ≤ s.card * t.card ∧
      (∑ i ∈ s, x i ^ k) * (∑ j ∈ t, y j ^ k) ≠ 0 := by
  by_contra! bad
  have hz := moment_zero (s ×ˢ t) (fun ij => x ij.1 * y ij.2) (fun _ => (1 : K))
    (fun ij hij => mul_ne_zero (hx ij.1 (mem_product.mp hij).1) (hy ij.2 (mem_product.mp hij).2))
  have result : ∑ _ij ∈ s ×ˢ t, (1 : K) = 0 := by
    apply hz
    intro k hk
    rw [card_product] at hk
    have ev := bad (k+1) (Nat.succ_pos k) hk
    rw [Finset.sum_mul] at ev
    simpa only [one_mul, mul_pow, Finset.sum_product, Finset.mul_sum] using ev
  have hpos := (Finset.card_pos.mpr (hs.product ht)).ne'
  exact hpos (by simpa using result)

/-- A statistic with vanishing iterated forward difference cannot distinguish
two translates only at multiplicity zero. This works over any additive group. -/
theorem cancel_tail {V : Type*} [AddCommGroup V] (d : ℕ) (f : ℕ → V)
    (hd : (fwdDiff 1)^[d] f = 0) (ht : ∀ n : ℕ, f (n+1) = 0) : f 0 = 0 := by
  induction d generalizing f with
  | zero =>
    have : f = 0 := hd
    rw [this]; rfl
  | succ d ih =>
    rw [Function.iterate_succ_apply] at hd
    have h := ih (fwdDiff 1 f) hd (fun n => by simp only [fwdDiff, ht, sub_zero])
    simpa only [fwdDiff, ht, zero_sub, neg_eq_zero] using h

/-- Diagonal polarization gives the Cayley-Hamilton recurrence for a cyclic
trace, without assuming a representation that realizes it. -/
theorem pseudo_step {R G : Type*} [CommRing R] [Monoid G] (T : G → R)
    (cyc : ∀ a b, T (a*b) = T (b*a))
    (pol : ∀ a b c, T a * T b * T c - T a * T (b*c) - T b * T (c*a) -
      T c * T (a*b) + T (a*b*c) + T (a*c*b) = 0) (g h : G) :
    2*T (g*g*h) = 2*T g*T (g*h) - (T g^2 - T (g*g))*T h := by
  have hi := pol g g h
  rw [cyc h g, cyc (g*h) g, ← mul_assoc g g h] at hi
  calc
    _ = (T g * T g * T h - T g * T (g*h) - T g * T (g*h) -
          T h * T (g*g) + T (g*g*h) + T (g*g*h)) +
          (2*T g*T (g*h) - (T g^2 - T (g*g))*T h) := by ring
    _ = _ := by rw [hi, zero_add]

/-- The finite histogram argument with signed weights. Matching all moments
through the number of allowed nodes forces the mean to be an allowed node.
This formulation does not require positive weights or distinct labels. -/
theorem grid_support {K ι : Type*} [Field K] (s : Finset ι) (x w : ι → K)
    (p c : K) (hc : c ≠ 0)
    (h : ∀ k : ℕ, k ≤ s.card → ∑ i ∈ s, w i * x i ^ k = c * p ^ k) :
    ∃ i ∈ s, x i = p := by
  classical
  induction s using Finset.induction_on generalizing w c with
  | empty =>
    have hm := h 0 (Nat.zero_le _)
    simp only [sum_empty, pow_zero, mul_one] at hm
    exact (hc hm.symm).elim
  | @insert a t ha ih =>
    by_cases eq : x a = p
    · exact ⟨a, mem_insert_self _ _, eq⟩
    rw [card_insert_of_notMem ha] at h
    have he (k : ℕ) (hk : k ≤ t.card) :
        ∑ i ∈ t, (w i * (x i - x a)) * x i ^ k = c * (p - x a) * p ^ k := by
      have hv := h k (Nat.le_succ_of_le hk)
      have hw := h (k+1) (Nat.succ_le_succ hk)
      have hf : ∑ i ∈ insert a t, (w i * (x i - x a)) * x i ^ k =
          c * (p - x a) * p ^ k := by
        calc
          _ = (∑ i ∈ insert a t, w i * x i ^ (k+1)) -
              (∑ i ∈ insert a t, w i * x i ^ k) * x a := by
              rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro i _
              rw [pow_succ]
              ring
          _ = _ := by rw [hw,hv,pow_succ]; ring
      simpa only [sum_insert ha, sub_self, mul_zero, zero_mul, zero_add] using hf
    obtain ⟨i,hi,hp⟩ := ih (fun i => w i * (x i - x a)) (c * (p - x a))
      (mul_ne_zero hc (sub_ne_zero.mpr (Ne.symm eq))) he
    exact ⟨i,mem_insert_of_mem hi,hp⟩

/-- Polynomial statistics on a commutative monoid cannot witness failure of
cancellation. The only degree hypothesis concerns the difference on one ray. -/
theorem invisible_stabilizer {M V : Type*} [AddCommMonoid M] [AddCommGroup V]
    (v : M → V) (a b z t : M) (stable : a+z = b+z) (d : ℕ)
    (hd : (fwdDiff 1)^[d] (fun n : ℕ => v (t + (a + n • z)) - v (t + (b + n • z))) = 0) :
    v (t+a) = v (t+b) := by
  have tail (n : ℕ) : v (t + (a + (n+1) • z)) - v (t + (b + (n+1) • z)) = 0 := by
    rw [succ_nsmul, add_comm (n • z) z, ← add_assoc a, stable, add_assoc b, sub_self]
  have res := cancel_tail d (fun n : ℕ => v (t + (a + n • z)) - v (t + (b + n • z))) hd tail
  simpa only [zero_smul, add_zero, sub_eq_zero] using res

/-- Exact sharpness witness. For a root of order r*s the two lists of
residues with exponents s*i and j give zero paired moments in every earlier
positive order, and a nonzero moment at order r*s. -/
theorem paired_sharp {K : Type*} [Field K] [CharZero K] (r s : ℕ)
    (hr : 0 < r) (hs : 0 < s) (z : K) (hz : z^(r*s) = 1)
    (hprim : ∀ k : ℕ, 0 < k → k < r*s → z^k ≠ 1) :
    let Q := fun k : ℕ => (∑ i ∈ range r, (z^(s*i))^k) * (∑ j ∈ range s, (z^j)^k)
    (∀ k : ℕ, 0 < k → k < r*s → Q k = 0) ∧ Q (r*s) ≠ 0 := by
  have series (a : K) (n : ℕ) : (∑ i ∈ range n, a^i) * (a-1) = a^n - 1 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ, add_mul, ih, pow_succ]
      ring
  have swap (a b : ℕ) : (z^a)^b = (z^b)^a := by
    rw [← pow_mul, ← pow_mul, Nat.mul_comm a b]
  have normal (k : ℕ) : (∑ i ∈ range r, (z^(s*i))^k) * (∑ j ∈ range s, (z^j)^k) =
      (∑ i ∈ range r, ((z^k)^s)^i) * (∑ j ∈ range s, (z^k)^j) := by
    congr 1
    · apply sum_congr rfl
      intro i _
      rw [swap (s*i) k, pow_mul]
    · apply sum_congr rfl
      intro j _
      rw [swap j k]
  dsimp only
  constructor
  · intro k hk hkr
    rw [normal]
    apply (mul_eq_zero.mp (show
        ((∑ i ∈ range r, ((z^k)^s)^i) * (∑ j ∈ range s, (z^k)^j)) * (z^k-1) = 0 from
      by rw [mul_assoc, series, series, ← pow_mul, Nat.mul_comm s r, swap k (r*s),
             hz, one_pow, sub_self])).resolve_right (sub_ne_zero.mpr (hprim k hk hkr))
  · rw [normal, hz]
    simp [hr.ne', hs.ne']

/-- In a surviving product, keeping any two of three witnesses may not omit
a negative position. Therefore exactly one position carries every negative. -/
theorem forced_witness {ι : Type*} (bad : ι → Prop) (a b c : ι)
    (ha : bad a) (hb : bad b) (hc : bad c)
    (keep : ∀ i, bad i → (i=a ∨ i=b) ∧ (i=a ∨ i=c) ∧ (i=b ∨ i=c)) :
    a=b ∧ b=c ∧ ∀ i, bad i → i=a := by
  have ab : a=b := (keep a ha).2.2.elim id fun h =>
    (keep b hb).2.1.elim Eq.symm fun h' => h.trans h'.symm
  have uniq (i) (hi : bad i) : i=a :=
    (keep i hi).1.elim id fun e => e.trans ab.symm
  exact ⟨ab, (uniq b hb).trans (uniq c hc).symm, uniq⟩

/-- With total charge sum -3, a lower bound -3 on the sole possible
negative position forces every other four-component charge to be zero. -/
theorem charge_collapse {ι : Type*} (s : Finset ι) (j : ι) (hj : j ∈ s)
    (a b c d : ι → ℤ) (tot : (∑ i ∈ s, (a i + b i + c i + d i)) = -3)
    (cap : -3 ≤ a j + b j + c j + d j)
    (pos : ∀ i ∈ s, i ≠ j → 0 ≤ a i ∧ 0 ≤ b i ∧ 0 ≤ c i ∧ 0 ≤ d i) :
    ∀ i ∈ s, i ≠ j → a i = 0 ∧ b i = 0 ∧ c i = 0 ∧ d i = 0 := by
  classical
  let f := fun i => a i + b i + c i + d i
  have nn (i) (hi : i ∈ s.erase j) : 0 ≤ f i := by
    obtain ⟨h,hi⟩ := mem_erase.mp hi
    have := pos i hi h
    dsimp [f]
    omega
  have e : (∑ i ∈ s.erase j, f i) = 0 := by
    have ht := add_sum_erase s f hj
    have hn := sum_nonneg nn
    change (∑ i ∈ s, f i) = -3 at tot
    change -3 ≤ f j at cap
    omega
  intro i hi h
  have hz := (sum_eq_zero_iff_of_nonneg nn).mp e i (mem_erase.mpr ⟨h,hi⟩)
  have := pos i hi h
  dsimp [f] at hz
  omega

/-- A single additive word statistic, its two generator values, an additive
swap and polynomiality along common tails certify stable multiplicity recovery. -/
theorem stable_rank_two {M K : Type*} [AddCommMonoid M] [Field K] [CharZero K]
    (x y : M) (J : M →+ M) (jx : J x = y) (jy : J y = x)
    (v : M → K) (vx : v x ≠ 0) (vy : v y = 0)
    (word : ∀ m n : ℕ, v (m • x + n • y) = m • v x + n • v y)
    (poly : ∀ a b z : M, ∃ d : ℕ, (fwdDiff 1)^[d]
      (fun k : ℕ => v (a + k • z) - v (b + k • z)) = 0)
    (m n p q : ℕ) (z : M) (eq : m • x + n • y + z = p • x + q • y + z) :
    m = p ∧ n = q := by
  have first (r s t u : ℕ) (w : M)
      (h : r • x + s • y + w = t • x + u • y + w) : r = t := by
    obtain ⟨d,hd⟩ := poly (r • x + s • y) (t • x + u • y) w
    have he := invisible_stabilizer v _ _ w 0 h d (by simpa only [zero_add] using hd)
    simp only [zero_add, word, vy, smul_zero, add_zero, nsmul_eq_mul] at he
    exact Nat.cast_injective (R := K) (mul_right_cancel₀ vx he)
  refine ⟨first m n p q z eq, first n m q p (J z) ?_⟩
  have rev := congrArg J eq
  simp only [map_add, map_nsmul, jx, jy] at rev
  rw [add_comm (n • x), add_comm (q • x)]
  exact rev

end Sweep381
