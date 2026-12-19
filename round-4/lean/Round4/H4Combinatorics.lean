import Mathlib

/-!
# Round 4, H4: the combinatorial core of Theorem C

Two results about a finite simple graph `G`, formalised with Mathlib.

* `lemmaR_sub` and `lemmaR_eq` (Lemma R): for a vertex `u`, put
  `ρ(S) = |N[S]| − c(G[S])`, where `N[S]` is the closed neighbourhood of `S` and `c(G[S])` is the number of
  connected components of the induced subgraph. Over any field, `ρ(S)` is the rank of `ad x` for every `x ∈ V` with
  support exactly `S`. Then:
  - every `S ∋ u` with `ρ(S) ≤ deg u` lies inside the vicinal down-set `↓u = {w | N(w) \ {u} ⊆ N(u)}`;
  - `ρ(↓u) = deg u`.

  So `V_{↓u}` is the unique irreducible component of the rank locus `{x | rank ad x ≤ deg u}` that contains `v_u`,
  and the down-sets are intrinsic. This is the citation-free replacement for the Deré–Mainkar step of round 3.
* `exists_close_incomparable` (Lemma 4): in a connected graph, if two vertices are incomparable in the vicinal
  preorder, then some incomparable pair is adjacent or has a common neighbour. This is the case split of Theorem C.

The linear-algebra statement "rank ad x = ρ(supp x)" and the lattice arguments are proved in prose
(round-4/H4/README.md). This file proves the graph theory those arguments use.
-/

open Finset

namespace ThresholdRigidity

variable {V : Type*} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- The vicinal preorder: `Vic w u` iff `N(w) \ {u} ⊆ N(u)`. -/
def Vic (w u : V) : Prop := ∀ z, G.Adj w z → z ≠ u → G.Adj u z

instance (w u : V) : Decidable (Vic G w u) := by unfold Vic; infer_instance

/-- The down-set `↓u = {w | w ≼ u}`. -/
def down (u : V) : Finset V := univ.filter (fun w => Vic G w u)

/-- The closed neighbourhood `N[u]`. -/
def cnbhd (u : V) : Finset V := insert u (G.neighborFinset u)

/-- The closed neighbourhood `N[S]` of a set. -/
def cl (S : Finset V) : Finset V := S ∪ S.biUnion (fun s => G.neighborFinset s)

/-- `c(G[S])`, the number of connected components of the induced subgraph `G[S]`. -/
noncomputable def comps (S : Finset V) : ℕ :=
  Nat.card ((G.induce (S : Set V)).ConnectedComponent)

/-- Two vertices are incomparable in the vicinal preorder. -/
def Incomp (a b : V) : Prop := ¬ Vic G a b ∧ ¬ Vic G b a

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
theorem vic_refl (u : V) : Vic G u u := fun _ h _ => h

theorem mem_cnbhd {u x : V} : x ∈ cnbhd G u ↔ x = u ∨ G.Adj u x := by
  simp [cnbhd]

theorem card_cnbhd (u : V) : (cnbhd G u).card = G.degree u + 1 := by
  rw [cnbhd, card_insert_of_notMem (by simp), SimpleGraph.card_neighborFinset_eq_degree]

section LemmaR

variable {G}

/-- `N[u] ∪ (S \ N[u]) ⊆ N[S]` when `u ∈ S`. -/
theorem cnbhd_union_sub_cl {u : V} {S : Finset V} (hu : u ∈ S) :
    cnbhd G u ∪ (S \ cnbhd G u) ⊆ cl G S := by
  intro x hx
  simp only [cl, mem_union, mem_sdiff, mem_biUnion, SimpleGraph.mem_neighborFinset] at hx ⊢
  rcases hx with hx | hx
  · rcases (mem_cnbhd G).1 hx with rfl | hx
    · exact Or.inl hu
    · exact Or.inr ⟨u, hu, hx⟩
  · exact Or.inl hx.1

theorem card_lower {u : V} {S : Finset V} (hu : u ∈ S) :
    G.degree u + 1 + (S \ cnbhd G u).card ≤ (cl G S).card := by
  have hdisj : Disjoint (cnbhd G u) (S \ cnbhd G u) := disjoint_sdiff
  calc G.degree u + 1 + (S \ cnbhd G u).card
      = (cnbhd G u ∪ (S \ cnbhd G u)).card := by
        rw [card_union_of_disjoint hdisj, card_cnbhd]
    _ ≤ (cl G S).card := card_le_card (cnbhd_union_sub_cl hu)

/-- The representatives `insert u (S \ N[u])` and the map sending each one to its component of `G[S]`. -/
def repMap {u : V} {S : Finset V} (hu : u ∈ S) :
    {t : V // t ∈ insert u (S \ cnbhd G u)} → (G.induce (S : Set V)).ConnectedComponent :=
  fun t => (G.induce (S : Set V)).connectedComponentMk
    ⟨t.1, by
      rcases mem_insert.1 t.2 with h | h
      · rw [h]; exact_mod_cast hu
      · exact_mod_cast (mem_sdiff.1 h).1⟩

theorem repMap_surjective {u : V} {S : Finset V} (hu : u ∈ S) : Function.Surjective (repMap (G := G) hu) := by
  intro c
  induction c using SimpleGraph.ConnectedComponent.ind with
  | h v =>
    obtain ⟨v, hv⟩ := v
    have hvS : v ∈ S := by exact_mod_cast hv
    by_cases hvn : v ∈ cnbhd G u
    · refine ⟨⟨u, mem_insert_self _ _⟩, ?_⟩
      rcases (mem_cnbhd G).1 hvn with rfl | hadj
      · rfl
      · simp only [repMap]
        exact SimpleGraph.ConnectedComponent.connectedComponentMk_eq_of_adj (by simpa using hadj)
    · exact ⟨⟨v, mem_insert_of_mem (mem_sdiff.2 ⟨hvS, hvn⟩)⟩, rfl⟩

theorem card_reps {u : V} {S : Finset V} :
    Nat.card {t : V // t ∈ insert u (S \ cnbhd G u)} = (S \ cnbhd G u).card + 1 := by
  rw [Nat.card_eq_fintype_card, Fintype.card_coe]
  exact card_insert_of_notMem (fun h => (mem_sdiff.1 h).2 (mem_insert_self _ _))

theorem comps_le {u : V} {S : Finset V} (hu : u ∈ S) : comps G S ≤ (S \ cnbhd G u).card + 1 := by
  rw [← card_reps (G := G)]
  exact Nat.card_le_card_of_surjective _ (repMap_surjective hu)

/-- **Lemma R, part 1.** If `u ∈ S` and `ρ(S) ≤ deg u`, then `S ⊆ ↓u`. -/
theorem lemmaR_sub {u : V} {S : Finset V} (hu : u ∈ S)
    (h : (cl G S).card ≤ G.degree u + comps G S) : S ⊆ down G u := by
  have hlow := card_lower (G := G) hu
  have hcomp := comps_le (G := G) hu
  -- the component count is exactly |S \ N[u]| + 1, so `repMap` is injective
  have hceq : comps G S = (S \ cnbhd G u).card + 1 := by omega
  have hbij : Function.Bijective (repMap (G := G) hu) :=
    (repMap_surjective hu).bijective_of_nat_card_le (by rw [card_reps]; unfold comps at hceq; omega)
  -- and N[S] = N[u] ∪ K
  have hcl : cl G S = cnbhd G u ∪ (S \ cnbhd G u) := by
    symm
    apply eq_of_subset_of_card_le (cnbhd_union_sub_cl hu)
    rw [card_union_of_disjoint disjoint_sdiff, card_cnbhd]; omega
  intro w hw
  simp only [down, mem_filter, mem_univ, true_and]
  intro z hwz hzu
  have hzcl : z ∈ cl G S := by
    simp only [cl, mem_union, mem_biUnion, SimpleGraph.mem_neighborFinset]
    exact Or.inr ⟨w, hw, hwz⟩
  rw [hcl, mem_union] at hzcl
  rcases hzcl with hz | hz
  · rcases (mem_cnbhd G).1 hz with h' | h'
    · exact absurd h' hzu
    · exact h'
  · exfalso
    have hzS : z ∈ S := (mem_sdiff.1 hz).1
    have hzn : z ∉ cnbhd G u := (mem_sdiff.1 hz).2
    have hmk : (G.induce (S : Set V)).connectedComponentMk ⟨z, by exact_mod_cast hzS⟩ =
        (G.induce (S : Set V)).connectedComponentMk ⟨w, by exact_mod_cast hw⟩ :=
      SimpleGraph.ConnectedComponent.connectedComponentMk_eq_of_adj (by simpa using hwz.symm)
    by_cases hwn : w ∈ cnbhd G u
    · -- z and u land in the same component
      have hwu : (G.induce (S : Set V)).connectedComponentMk ⟨w, by exact_mod_cast hw⟩ =
          (G.induce (S : Set V)).connectedComponentMk ⟨u, by exact_mod_cast hu⟩ := by
        rcases (mem_cnbhd G).1 hwn with rfl | hadj
        · rfl
        · exact SimpleGraph.ConnectedComponent.connectedComponentMk_eq_of_adj (by simpa using hadj.symm)
      have := hbij.1 (a₁ := ⟨z, mem_insert_of_mem hz⟩) (a₂ := ⟨u, mem_insert_self _ _⟩)
        (by simp only [repMap]; rw [hmk, hwu])
      have hzu' : z = u := congrArg Subtype.val this
      exact hzn (by rw [hzu']; exact mem_insert_self _ _)
    · have hwK : w ∈ S \ cnbhd G u := mem_sdiff.2 ⟨hw, hwn⟩
      have := hbij.1 (a₁ := ⟨z, mem_insert_of_mem hz⟩) (a₂ := ⟨w, mem_insert_of_mem hwK⟩)
        (by simp only [repMap]; rw [hmk])
      exact hwz.ne (congrArg Subtype.val this).symm

/-- In `G[↓u]`, the vertices of `↓u \ N[u]` are isolated. -/
theorem isolated_in_down {u s t : V} (hs : s ∈ down G u \ cnbhd G u) (ht : t ∈ down G u)
    (hst : G.Adj s t) : False := by
  simp only [down, mem_sdiff, mem_filter, mem_univ, true_and] at hs ht
  obtain ⟨hsv, hsn⟩ := hs
  have hnot : ¬ G.Adj u s := fun h => hsn ((mem_cnbhd G).2 (Or.inr h))
  have hsu : s ≠ u := fun h => hsn ((mem_cnbhd G).2 (Or.inl h))
  by_cases htu : t = u
  · subst htu; exact hnot hst.symm
  · exact hnot (ht s hst.symm hsu)

theorem reach_isolated {u : V} {s y : (down G u : Set V)} (hs : s.1 ∈ down G u \ cnbhd G u)
    (h : (G.induce (down G u : Set V)).Reachable s y) : s = y := by
  rw [SimpleGraph.reachable_iff_reflTransGen] at h
  rcases Relation.ReflTransGen.cases_head h with h | ⟨c, hc, _⟩
  · exact h
  · exfalso
    have hc' : G.Adj s.1 c.1 := by simpa using hc
    have hcS : c.1 ∈ down G u := by exact_mod_cast c.2
    exact isolated_in_down hs hcS hc'

/-- **Lemma R, part 2.** `ρ(↓u) = deg u`. -/
theorem lemmaR_eq (u : V) : (cl G (down G u)).card = G.degree u + comps G (down G u) := by
  have hu : u ∈ down G u := by simp [down, vic_refl]
  -- N[↓u] = N[u] ∪ (↓u \ N[u])
  have hcl : cl G (down G u) = cnbhd G u ∪ (down G u \ cnbhd G u) := by
    apply Subset.antisymm _ (cnbhd_union_sub_cl hu)
    intro x hx
    simp only [cl, mem_union, mem_biUnion, SimpleGraph.mem_neighborFinset] at hx
    rw [mem_union]
    rcases hx with hx | ⟨s, hs, hsx⟩
    · by_cases hxn : x ∈ cnbhd G u
      · exact Or.inl hxn
      · exact Or.inr (mem_sdiff.2 ⟨hx, hxn⟩)
    · left
      by_cases hxu : x = u
      · exact (mem_cnbhd G).2 (Or.inl hxu)
      · have hsv : Vic G s u := by simpa [down] using hs
        exact (mem_cnbhd G).2 (Or.inr (hsv x hsx hxu))
  -- the representative map is injective
  have hinj : Function.Injective (repMap (G := G) hu) := by
    rintro ⟨a, ha⟩ ⟨b, hb⟩ hab
    simp only [repMap] at hab
    have hreach := SimpleGraph.ConnectedComponent.exact hab
    rcases mem_insert.1 ha with rfl | haK
    · rcases mem_insert.1 hb with rfl | hbK
      · rfl
      · have h1 := reach_isolated (s := ⟨b, _⟩) hbK hreach.symm
        have h2 : b = a := congrArg Subtype.val h1
        exact Subtype.ext h2.symm
    · have h1 := reach_isolated (s := ⟨a, _⟩) haK hreach
      have h2 : a = b := congrArg Subtype.val h1
      exact Subtype.ext h2
  have hcomp : comps G (down G u) = (down G u \ cnbhd G u).card + 1 := by
    unfold comps
    rw [← Nat.card_eq_of_bijective _ ⟨hinj, repMap_surjective hu⟩, card_reps]
  rw [hcl, card_union_of_disjoint disjoint_sdiff, card_cnbhd, hcomp]
  omega

end LemmaR

section Lemma4

variable {G}

omit [DecidableEq V] in
/-- **Lemma 4.** In a connected graph, an incomparable pair gives an incomparable pair that is adjacent or has a
common neighbour. With rule Q for disconnected graphs, this is the case split of Theorem C. -/
theorem exists_close_incomparable (hconn : G.Connected) {a b : V} (h : Incomp G a b) :
    ∃ x y, Incomp G x y ∧ (G.Adj x y ∨ ∃ z, G.Adj x z ∧ G.Adj y z) := by
  by_cases hadj : G.Adj a b
  · exact ⟨a, b, h, Or.inl hadj⟩
  by_cases hcom : ∃ z, G.Adj a z ∧ G.Adj b z
  · exact ⟨a, b, h, Or.inr hcom⟩
  obtain ⟨p, hp⟩ := hconn.exists_walk_length_eq_dist a b
  match p, hp with
  | .nil, _ => exact absurd (vic_refl G a) h.1
  | .cons h1 .nil, _ => exact absurd h1 hadj
  | .cons h1 (.cons h2 .nil), _ => exact absurd ⟨_, h1, h2.symm⟩ hcom
  | .cons (v := x1) h1 (.cons (v := x2) h2 (.cons (v := x3) h3 q)), hp =>
    simp only [SimpleGraph.Walk.length_cons] at hp
    refine ⟨x1, x2, ⟨?_, ?_⟩, Or.inl h2⟩
    · intro hv
      have hax2 : a ≠ x2 := by
        rintro rfl
        have := SimpleGraph.dist_le (SimpleGraph.Walk.cons h3 q)
        simp only [SimpleGraph.Walk.length_cons] at this; omega
      have hadj2 : G.Adj x2 a := hv a h1.symm hax2
      have := SimpleGraph.dist_le (SimpleGraph.Walk.cons hadj2.symm (SimpleGraph.Walk.cons h3 q))
      simp only [SimpleGraph.Walk.length_cons] at this; omega
    · intro hv
      have hx31 : x3 ≠ x1 := by
        rintro rfl
        have := SimpleGraph.dist_le (SimpleGraph.Walk.cons h1 q)
        simp only [SimpleGraph.Walk.length_cons] at this; omega
      have hadj13 : G.Adj x1 x3 := hv x3 h3 hx31
      have := SimpleGraph.dist_le (SimpleGraph.Walk.cons h1 (SimpleGraph.Walk.cons hadj13 q))
      simp only [SimpleGraph.Walk.length_cons] at this; omega

end Lemma4

end ThresholdRigidity
