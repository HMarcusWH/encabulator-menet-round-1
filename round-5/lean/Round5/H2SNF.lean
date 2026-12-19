import Mathlib

/-!
# H2 (1): Smith normal forms of the four flattenings of `T_H`

`H = (Fin n, E)` is a 3-uniform hypergraph: every `e ∈ E` is a 3-element subset of `Fin n`.
`T_H` is the bracket structure tensor of `g_H(ℤ)` (benchmark §0.3): for distinct `i, j, l` with `{i, j, l} = e ∈ E`,
`T_H i j l e` is the sign of the permutation sorting `(i, j, l)`; every other entry is `0`.

Main results (`F₁, F₂, F₃ ∈ ℤ^{n × n²m}`, `F₄ ∈ ℤ^{m × n³}`):
* `colLattice_F₁₂₃`: the column lattice of `F₁`, `F₂` and `F₃` is spanned by the unit vectors of the non-isolated
  vertices;
* `F1_snf`, `F2_snf`, `F3_snf`: that lattice has a Smith normal form (in `ℤⁿ`) whose `#non-isolated` coefficients are
  all `1`; so `SNF(F_k) = (1^{n_{≥1}}, 0, …, 0)`;
* `F4_snf`: the column lattice of `F₄` has a Smith normal form in `ℤ^E` with all `m` coefficients `1`, i.e.
  `SNF(F₄) = (1^m)`.
-/

open Finset

namespace HypergraphSNF

section Generic

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι]

/-- The column lattice (`ℤ`-span of the columns) of an integer matrix. -/
def colLattice (A : Matrix ι κ ℤ) : Submodule ℤ (ι → ℤ) :=
  Submodule.span ℤ (Set.range fun k => fun i => A i k)

/-- If every column is supported on `S`, and every `i ∈ S` has a column equal to `±(unit vector i)`, then the column
lattice is spanned by the unit vectors of `S`. -/
theorem colLattice_eq_span_singles (A : Matrix ι κ ℤ) (S : Set ι)
    (h1 : ∀ i k, A i k ≠ 0 → i ∈ S)
    (h2 : ∀ i ∈ S, ∃ k, ∃ s : ℤ, s * s = 1 ∧ (fun r => A r k) = s • Pi.single i (1 : ℤ)) :
    colLattice A = Submodule.span ℤ ((fun i => (Pi.single i (1 : ℤ) : ι → ℤ)) '' S) := by
  apply le_antisymm
  · apply Submodule.span_le.2
    rintro _ ⟨k, rfl⟩
    show (fun i => A i k) ∈ _
    rw [pi_eq_sum_univ' (fun i => A i k)]
    refine Submodule.sum_mem _ fun r _ => ?_
    by_cases h : A r k = 0
    · simp [h]
    · exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨r, h1 r k h, rfl⟩)
  · apply Submodule.span_le.2
    rintro _ ⟨i, hi, rfl⟩
    obtain ⟨k, s, hs, hk⟩ := h2 i hi
    have hcol : (fun r => A r k) ∈ colLattice A := Submodule.subset_span ⟨k, rfl⟩
    have : (Pi.single i (1 : ℤ) : ι → ℤ) = s • (fun r => A r k) := by
      rw [hk, smul_smul, hs, one_smul]
    show (Pi.single i (1 : ℤ) : ι → ℤ) ∈ colLattice A
    rw [this]
    exact Submodule.smul_mem _ _ hcol

/-- A Smith normal form with all coefficients `1` for a lattice spanned by unit vectors. -/
noncomputable def snfSingles {k : ℕ} (f : Fin k ↪ ι) (N : Submodule ℤ (ι → ℤ))
    (hN : N = Submodule.span ℤ (Set.range fun t => (Pi.single (f t) (1 : ℤ) : ι → ℤ))) :
    Module.Basis.SmithNormalForm N ι k where
  bM := Pi.basisFun ℤ ι
  bN := (Module.Basis.span (v := fun t => (Pi.single (f t) (1 : ℤ) : ι → ℤ))
          (by
            have := (Pi.basisFun ℤ ι).linearIndependent.comp f f.injective
            simpa [Function.comp_def] using this)).map (LinearEquiv.ofEq _ _ hN.symm)
  f := f
  a := fun _ => 1
  snf := by
    intro t
    simp [Module.Basis.span_apply]

theorem snfSingles_a {k : ℕ} (f : Fin k ↪ ι) (N : Submodule ℤ (ι → ℤ))
    (hN : N = Submodule.span ℤ (Set.range fun t => (Pi.single (f t) (1 : ℤ) : ι → ℤ))) (t : Fin k) :
    (snfSingles f N hN).a t = 1 := rfl

end Generic

variable {n : ℕ} (E : Finset (Finset (Fin n)))

/-- The sign of the permutation sorting `(i, j, l)`, for distinct entries (the Vandermonde sign). -/
def sgn3 (i j l : Fin n) : ℤ := Int.sign (((j : ℤ) - i) * ((l : ℤ) - i) * ((l : ℤ) - j))

theorem tri_213 (i j l : Fin n) : ({j, i, l} : Finset (Fin n)) = {i, j, l} := by
  ext a; simp only [mem_insert, mem_singleton]; tauto

theorem tri_132 (i j l : Fin n) : ({i, l, j} : Finset (Fin n)) = {i, j, l} := by
  ext a; simp only [mem_insert, mem_singleton]; tauto

theorem tri_231 (i j l : Fin n) : ({j, l, i} : Finset (Fin n)) = {i, j, l} := by
  ext a; simp only [mem_insert, mem_singleton]; tauto

theorem mem_tri {r i j l : Fin n} (h : r ∈ ({i, j, l} : Finset (Fin n))) (hj : r ≠ j) (hl : r ≠ l) : r = i := by
  simp only [mem_insert, mem_singleton] at h
  rcases h with h | h | h
  · exact h
  · exact absurd h hj
  · exact absurd h hl

theorem sgn3_sorted {i j l : Fin n} (h1 : i < j) (h2 : j < l) : sgn3 i j l = 1 := by
  have a : (0 : ℤ) < (j : ℤ) - i := by have := Fin.lt_def.1 h1; omega
  have b : (0 : ℤ) < (l : ℤ) - i := by
    have := Fin.lt_def.1 h1; have := Fin.lt_def.1 h2; omega
  have c : (0 : ℤ) < (l : ℤ) - j := by have := Fin.lt_def.1 h2; omega
  exact Int.sign_eq_one_of_pos (mul_pos (mul_pos a b) c)

theorem sgn3_swap12 (i j l : Fin n) : sgn3 j i l = - sgn3 i j l := by
  unfold sgn3
  rw [← Int.sign_neg]; congr 1; ring

theorem sgn3_swap23 (i j l : Fin n) : sgn3 i l j = - sgn3 i j l := by
  unfold sgn3
  rw [← Int.sign_neg]; congr 1; ring

theorem sgn3_mul_self {i j l : Fin n} (h1 : i ≠ j) (h2 : i ≠ l) (h3 : j ≠ l) : sgn3 i j l * sgn3 i j l = 1 := by
  unfold sgn3
  have a : ((j : ℤ) - i) ≠ 0 := by
    intro h; apply h1; ext; omega
  have b : ((l : ℤ) - i) ≠ 0 := by
    intro h; apply h2; ext; omega
  have c : ((l : ℤ) - j) ≠ 0 := by
    intro h; apply h3; ext; omega
  have hx : ((j : ℤ) - i) * ((l : ℤ) - i) * ((l : ℤ) - j) ≠ 0 := mul_ne_zero (mul_ne_zero a b) c
  rcases lt_or_gt_of_ne hx with h | h
  · rw [Int.sign_eq_neg_one_of_neg h]; norm_num
  · rw [Int.sign_eq_one_of_pos h]; norm_num

/-- The structure tensor `T_H`. -/
def T (i j l : Fin n) (e : E) : ℤ :=
  if ({i, j, l} : Finset (Fin n)) = e.1 ∧ i ≠ j ∧ i ≠ l ∧ j ≠ l then sgn3 i j l else 0

/-- Fidelity: `T_H` is alternating in its first two (and last two) vertex slots. -/
theorem T_swap12 (i j l : Fin n) (e : E) : T E j i l e = - T E i j l e := by
  unfold T
  have hs : ({j, i, l} : Finset (Fin n)) = {i, j, l} := tri_213 i j l
  by_cases h : ({i, j, l} : Finset (Fin n)) = e.1 ∧ i ≠ j ∧ i ≠ l ∧ j ≠ l
  · rw [if_pos h, if_pos ⟨hs ▸ h.1, h.2.1.symm, h.2.2.2, h.2.2.1⟩, sgn3_swap12]
  · rw [if_neg h, if_neg, neg_zero]
    rintro ⟨h1, h2, h3, h4⟩; exact h ⟨hs ▸ h1, h2.symm, h4, h3⟩

theorem T_swap23 (i j l : Fin n) (e : E) : T E i l j e = - T E i j l e := by
  unfold T
  have hs : ({i, l, j} : Finset (Fin n)) = {i, j, l} := tri_132 i j l
  by_cases h : ({i, j, l} : Finset (Fin n)) = e.1 ∧ i ≠ j ∧ i ≠ l ∧ j ≠ l
  · rw [if_pos h, if_pos ⟨hs ▸ h.1, h.2.2.1, h.2.1, h.2.2.2.symm⟩, sgn3_swap23]
  · rw [if_neg h, if_neg, neg_zero]
    rintro ⟨h1, h2, h3, h4⟩; exact h ⟨hs ▸ h1, h3, h2, h4.symm⟩

/-- Fidelity: for `a < b < c` with `{a, b, c} ∈ E`, `[v_a, v_b, v_c] = + e_{abc}`. -/
theorem T_sorted {a b c : Fin n} (h1 : a < b) (h2 : b < c) (e : E) (he : ({a, b, c} : Finset (Fin n)) = e.1) :
    T E a b c e = 1 := by
  unfold T
  rw [if_pos ⟨he, ne_of_lt h1, ne_of_lt (h1.trans h2), ne_of_lt h2⟩, sgn3_sorted h1 h2]

/-- The four flattenings. -/
def F1 : Matrix (Fin n) (Fin n × Fin n × E) ℤ := fun i c => T E i c.1 c.2.1 c.2.2
def F2 : Matrix (Fin n) (Fin n × Fin n × E) ℤ := fun j c => T E c.1 j c.2.1 c.2.2
def F3 : Matrix (Fin n) (Fin n × Fin n × E) ℤ := fun l c => T E c.1 c.2.1 l c.2.2
def F4 : Matrix E (Fin n × Fin n × Fin n) ℤ := fun e c => T E c.1 c.2.1 c.2.2 e

/-- Vertices of degree `≥ 1`. -/
def nonIsolated : Finset (Fin n) := univ.filter fun i => ∃ e ∈ E, i ∈ e

variable {E}

theorem exists_triple {i : Fin n} {e : Finset (Fin n)} (hi : i ∈ e) (he : e.card = 3) :
    ∃ j l, i ≠ j ∧ i ≠ l ∧ j ≠ l ∧ e = {i, j, l} := by
  obtain ⟨x, y, z, hxy, hxz, hyz, rfl⟩ := Finset.card_eq_three.1 he
  simp only [mem_insert, mem_singleton] at hi
  rcases hi with rfl | rfl | rfl
  · exact ⟨y, z, hxy, hxz, hyz, rfl⟩
  · exact ⟨x, z, hxy.symm, hyz, hxz, tri_213 _ _ _⟩
  · exact ⟨x, y, hxz.symm, hyz.symm, hxy, tri_231 _ _ _⟩

theorem eq_of_triple {r i j l : Fin n} (hrj : r ≠ j) (hrl : r ≠ l)
    (h : ({r, j, l} : Finset (Fin n)) = {i, j, l}) : r = i := by
  have : r ∈ ({i, j, l} : Finset (Fin n)) := h ▸ by simp
  simp only [mem_insert, mem_singleton] at this
  rcases this with h' | h' | h'
  · exact h'
  · exact absurd h' hrj
  · exact absurd h' hrl

/-- Every nonzero entry of `T_H` sits at a non-isolated vertex in each slot. -/
theorem mem_nonIsolated_of_T (i j l : Fin n) (e : E) (h : T E i j l e ≠ 0) :
    i ∈ nonIsolated E ∧ j ∈ nonIsolated E ∧ l ∈ nonIsolated E := by
  unfold T at h
  split_ifs at h with hc
  · have hmem : ∀ x ∈ ({i, j, l} : Finset (Fin n)), x ∈ nonIsolated E := by
      intro x hx
      simp only [nonIsolated, mem_filter, mem_univ, true_and]
      exact ⟨e.1, e.2, hc.1 ▸ hx⟩
    exact ⟨hmem i (by simp), hmem j (by simp), hmem l (by simp)⟩
  · exact absurd rfl h

variable (hE : ∀ e ∈ E, e.card = 3)
include hE

/-- For a non-isolated `i`, a hyperedge `{i, j, l}` gives columns of `F₁, F₂, F₃` equal to `± e_i`. -/
theorem single_col (i : Fin n) (hi : i ∈ nonIsolated E) :
    ∃ j l : Fin n, ∃ e : E, i ≠ j ∧ i ≠ l ∧ j ≠ l ∧ e.1 = {i, j, l} ∧
      (∀ r, T E r j l e = if r = i then sgn3 i j l else 0) ∧
      (∀ r, T E j r l e = if r = i then sgn3 j i l else 0) ∧
      (∀ r, T E j l r e = if r = i then sgn3 j l i else 0) := by
  simp only [nonIsolated, mem_filter, mem_univ, true_and] at hi
  obtain ⟨e, he, hie⟩ := hi
  obtain ⟨j, l, hij, hil, hjl, rfl⟩ := exists_triple hie (hE _ he)
  refine ⟨j, l, ⟨_, he⟩, hij, hil, hjl, rfl, ?_, ?_, ?_⟩
  · intro r
    unfold T
    by_cases hr : r = i
    · subst hr; rw [if_pos ⟨rfl, hij, hil, hjl⟩, if_pos rfl]
    · rw [if_neg hr, if_neg]
      rintro ⟨h1, h2, h3, -⟩
      have h1' : ({r, j, l} : Finset (Fin n)) = {i, j, l} := h1
      exact hr (mem_tri (h1' ▸ by simp) h2 h3)
  · intro r
    unfold T
    by_cases hr : r = i
    · subst hr; rw [if_pos ⟨tri_213 _ _ _, Ne.symm hij, hjl, hil⟩, if_pos rfl]
    · rw [if_neg hr, if_neg]
      rintro ⟨h1, h2, h3, h4⟩
      have h1' : ({j, r, l} : Finset (Fin n)) = {i, j, l} := h1
      exact hr (mem_tri (h1' ▸ by simp) (Ne.symm h2) h4)
  · intro r
    unfold T
    by_cases hr : r = i
    · subst hr; rw [if_pos ⟨tri_231 _ _ _, hjl, Ne.symm hij, Ne.symm hil⟩, if_pos rfl]
    · rw [if_neg hr, if_neg]
      rintro ⟨h1, h2, h3, h4⟩
      have h1' : ({j, l, r} : Finset (Fin n)) = {i, j, l} := h1
      exact hr (mem_tri (h1' ▸ by simp) (Ne.symm h3) (Ne.symm h4))

theorem colLattice_F1 :
    colLattice (F1 E) = Submodule.span ℤ ((fun i => (Pi.single i (1 : ℤ) : Fin n → ℤ)) '' ↑(nonIsolated E)) := by
  apply colLattice_eq_span_singles
  · rintro i ⟨j, l, e⟩ h; exact (mem_nonIsolated_of_T i j l e h).1
  · intro i hi
    obtain ⟨j, l, e, hij, hil, hjl, -, h1, -, -⟩ := single_col hE i hi
    refine ⟨(j, l, e), sgn3 i j l, sgn3_mul_self hij hil hjl, ?_⟩
    funext r; simp only [F1, h1 r, Pi.smul_apply, Pi.single_apply, smul_eq_mul]; split_ifs <;> simp

theorem colLattice_F2 :
    colLattice (F2 E) = Submodule.span ℤ ((fun i => (Pi.single i (1 : ℤ) : Fin n → ℤ)) '' ↑(nonIsolated E)) := by
  apply colLattice_eq_span_singles
  · rintro i ⟨j, l, e⟩ h; exact (mem_nonIsolated_of_T j i l e h).2.1
  · intro i hi
    obtain ⟨j, l, e, hij, hil, hjl, -, -, h2, -⟩ := single_col hE i hi
    refine ⟨(j, l, e), sgn3 j i l, sgn3_mul_self (Ne.symm hij) hjl hil, ?_⟩
    funext r; simp only [F2, h2 r, Pi.smul_apply, Pi.single_apply, smul_eq_mul]; split_ifs <;> simp

theorem colLattice_F3 :
    colLattice (F3 E) = Submodule.span ℤ ((fun i => (Pi.single i (1 : ℤ) : Fin n → ℤ)) '' ↑(nonIsolated E)) := by
  apply colLattice_eq_span_singles
  · rintro i ⟨j, l, e⟩ h; exact (mem_nonIsolated_of_T j l i e h).2.2
  · intro i hi
    obtain ⟨j, l, e, hij, hil, hjl, -, -, -, h3⟩ := single_col hE i hi
    refine ⟨(j, l, e), sgn3 j l i, sgn3_mul_self hjl (Ne.symm hij) (Ne.symm hil), ?_⟩
    funext r; simp only [F3, h3 r, Pi.smul_apply, Pi.single_apply, smul_eq_mul]; split_ifs <;> simp

omit hE in
theorem span_image_eq_range (s : Finset (Fin n)) :
    Submodule.span ℤ ((fun i => (Pi.single i (1 : ℤ) : Fin n → ℤ)) '' ↑s) =
      Submodule.span ℤ (Set.range fun t => (Pi.single (s.orderEmbOfFin rfl t) (1 : ℤ) : Fin n → ℤ)) := by
  congr 1
  rw [Set.range_comp' (fun i => (Pi.single i (1 : ℤ) : Fin n → ℤ)) (s.orderEmbOfFin rfl), Finset.range_orderEmbOfFin]

/-- **H2 (1), modes 1–3.** `SNF(F_k) = (1^{#non-isolated}, 0, …)`: the column lattice of `F_k` has a Smith normal
form in `ℤⁿ` whose `#non-isolated` coefficients are all `1`. -/
theorem F1_snf : ∃ S : Module.Basis.SmithNormalForm (colLattice (F1 E)) (Fin n) (nonIsolated E).card,
    ∀ t, S.a t = 1 :=
  ⟨snfSingles ((nonIsolated E).orderEmbOfFin rfl).toEmbedding _
    ((colLattice_F1 hE).trans (span_image_eq_range _)), fun _ => rfl⟩

theorem F2_snf : ∃ S : Module.Basis.SmithNormalForm (colLattice (F2 E)) (Fin n) (nonIsolated E).card,
    ∀ t, S.a t = 1 :=
  ⟨snfSingles ((nonIsolated E).orderEmbOfFin rfl).toEmbedding _
    ((colLattice_F2 hE).trans (span_image_eq_range _)), fun _ => rfl⟩

theorem F3_snf : ∃ S : Module.Basis.SmithNormalForm (colLattice (F3 E)) (Fin n) (nonIsolated E).card,
    ∀ t, S.a t = 1 :=
  ⟨snfSingles ((nonIsolated E).orderEmbOfFin rfl).toEmbedding _
    ((colLattice_F3 hE).trans (span_image_eq_range _)), fun _ => rfl⟩

/-- **H2 (1), mode 4.** The column lattice of `F₄` is all of `ℤ^E`. -/
theorem colLattice_F4 : colLattice (F4 E) = ⊤ := by
  rw [colLattice_eq_span_singles (F4 E) Set.univ (fun _ _ _ => trivial)]
  · rw [Set.image_univ, ← (Pi.basisFun ℤ E).span_eq]
    congr 1
    ext v; simp
  · rintro e -
    obtain ⟨x, y, z, hxy, hxz, hyz, hxyz⟩ := Finset.card_eq_three.1 (hE e.1 e.2)
    refine ⟨(x, y, z), sgn3 x y z, sgn3_mul_self hxy hxz hyz, ?_⟩
    funext e'
    simp only [F4, Pi.smul_apply, Pi.single_apply, smul_eq_mul, T]
    by_cases h : e' = e
    · subst h; rw [if_pos ⟨hxyz.symm, hxy, hxz, hyz⟩, if_pos rfl, mul_one]
    · rw [if_neg, if_neg h, mul_zero]
      rintro ⟨h1, -⟩; exact h (Subtype.ext (h1.symm.trans hxyz.symm))

/-- **H2 (1), mode 4.** `SNF(F₄) = (1^m)`. -/
theorem F4_snf : ∃ S : Module.Basis.SmithNormalForm (colLattice (F4 E)) E (Fintype.card E), ∀ t, S.a t = 1 := by
  refine ⟨snfSingles (Fintype.equivFin E).symm.toEmbedding _ ?_, fun _ => rfl⟩
  rw [colLattice_F4 hE]
  symm; rw [eq_top_iff]
  have : Set.range (fun t => (Pi.single ((Fintype.equivFin E).symm.toEmbedding t) (1 : ℤ) : E → ℤ)) =
      Set.range (Pi.basisFun ℤ E) := by
    ext v; simp only [Set.mem_range, Pi.basisFun_apply, Equiv.toEmbedding_apply]
    exact ⟨fun ⟨t, ht⟩ => ⟨_, ht⟩, fun ⟨e, he⟩ => ⟨Fintype.equivFin E e, by simpa using he⟩⟩
  rw [this, (Pi.basisFun ℤ E).span_eq]

end HypergraphSNF
