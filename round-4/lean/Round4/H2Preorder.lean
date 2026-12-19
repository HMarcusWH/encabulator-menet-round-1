import Mathlib

/-!
# Round 4, H2: the hypergraph preorder is transitive

For a hypergraph `E` (a finset of finsets of vertices), say `i ≽ j` (`Ge E i j`) when every edge `e` containing `j`
but not `i` has `(e \ {j}) ∪ {i} ∈ E`. Round 1 showed that dim Der₀ = n + #{(i,j) : i ≠ j, i ≽ j}, and that `≽` is a
preorder, by a two-case prose argument. This file proves reflexivity and transitivity in Lean. Nothing here needs
3-uniformity.
-/

open Finset

namespace HypergraphPreorder

variable {V : Type*} [DecidableEq V]

/-- `i ≽ j`: every edge `e` with `j ∈ e` and `i ∉ e` has `insert i (e.erase j) ∈ E`. -/
def Ge (E : Finset (Finset V)) (i j : V) : Prop :=
  ∀ e ∈ E, j ∈ e → i ∉ e → insert i (e.erase j) ∈ E

theorem ge_refl (E : Finset (Finset V)) (i : V) : Ge E i i := fun _ _ hj hi => absurd hj hi

theorem ge_trans {E : Finset (Finset V)} {i j k : V} (hij : Ge E i j) (hjk : Ge E j k) : Ge E i k := by
  intro e he hk hi
  by_cases hik : i = k
  · subst hik; exact absurd hk hi
  by_cases hjk' : j = k
  · subst hjk'; exact hij e he hk hi
  by_cases hij' : i = j
  · subst hij'; exact hjk e he hk hi
  by_cases hje : j ∈ e
  · -- e contains k and j: first swap j for i, then swap k for j
    have h1 : insert i (e.erase j) ∈ E := hij e he hje hi
    have hk1 : k ∈ insert i (e.erase j) := mem_insert_of_mem (mem_erase.2 ⟨Ne.symm hjk', hk⟩)
    have hj1 : j ∉ insert i (e.erase j) := by
      simp only [mem_insert, mem_erase, ne_eq, not_true_eq_false, false_and, or_false]
      exact Ne.symm hij'
    have h2 := hjk _ h1 hk1 hj1
    have heq : insert j ((insert i (e.erase j)).erase k) = insert i (e.erase k) := by
      ext x
      simp only [mem_insert, mem_erase]
      constructor
      · rintro (rfl | ⟨hxk, rfl | ⟨hxj, hxe⟩⟩)
        · exact Or.inr ⟨hjk', hje⟩
        · exact Or.inl rfl
        · exact Or.inr ⟨hxk, hxe⟩
      · rintro (rfl | ⟨hxk, hxe⟩)
        · exact Or.inr ⟨hik, Or.inl rfl⟩
        · by_cases hxj : x = j
          · exact Or.inl hxj
          · exact Or.inr ⟨hxk, Or.inr ⟨hxj, hxe⟩⟩
    rw [← heq]; exact h2
  · -- e contains k but not j: first swap k for j, then swap j for i
    have h1 : insert j (e.erase k) ∈ E := hjk e he hk hje
    have hj1 : j ∈ insert j (e.erase k) := mem_insert_self _ _
    have hi1 : i ∉ insert j (e.erase k) := by
      simp only [mem_insert, mem_erase, not_or, not_and]
      exact ⟨hij', fun _ => hi⟩
    have h2 := hij _ h1 hj1 hi1
    have heq : insert i ((insert j (e.erase k)).erase j) = insert i (e.erase k) := by
      congr 1
      rw [erase_insert (fun h => hje (mem_erase.1 h).2)]
    rw [← heq]; exact h2

end HypergraphPreorder
