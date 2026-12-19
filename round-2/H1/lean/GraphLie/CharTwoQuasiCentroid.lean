import GraphLie.AnyCharacteristic

/-!
# Holdout H1: the characteristic-2 quasicentroid of `n_G` (universal)

Built on Menet's `GraphLie` library (arXiv:2612.26226, `anc/lean/`) and our characteristic-free
extension `AnyCharacteristic.lean`. Let `K` be any field with `1 + 1 = 0` and `G` any finite simple
graph on `Fin n` (`n = 0`, isolated vertices and disconnected graphs included).

* `leafComb G c` is `∑_{w leaf} c_w · E_{w, nbr w}`, where `E_{w,u}` sends `v_u ↦ v_w`, all other
  basis vectors to `0`.
* `isQuasiCentroid_iff_comm_add_leaf`: `φ ∈ QCent(n_G)` iff `φ = ψ + leafComb G c` for some
  `ψ ∈ Comm(n_G)` and some `c`.
* `comm_add_leaf_unique`: in such a decomposition `ψ` and the leaf coefficients `c_w` are unique.

Together: `QCent(n_G) = Comm(n_G) ⊕ ⨁_{N(w) = {u}} K·E_{w,u}`, so
`dim QCent = dim Comm + #{w : deg w = 1}` (the leaf shifts `E_{w,nbr w}` are `leafComb` of the
indicator of `w`, and the coefficient map is a linear bijection onto `K^{leaves}`).
-/

namespace GraphLie

section CharTwo

open Classical

variable {n : Nat} {K : Type u} [CommField K] {G : SimpleGraph n}

/-- `w` is a leaf: it has exactly one neighbour. -/
def IsLeaf (G : SimpleGraph n) (w : Fin n) : Prop :=
  ∃ u, G.adj w u ∧ ∀ v, G.adj w v → v = u

/-- The unique neighbour of a leaf (an arbitrary value, `w`, otherwise). -/
noncomputable def leafNbr (G : SimpleGraph n) (w : Fin n) : Fin n :=
  if h : IsLeaf G w then Classical.choose h else w

theorem leafNbr_spec {w : Fin n} (h : IsLeaf G w) :
    G.adj w (leafNbr G w) ∧ ∀ v, G.adj w v → v = leafNbr G w := by
  unfold leafNbr
  simp only [h, ↓reduceDIte]
  exact Classical.choose_spec h

theorem leafNbr_ne {w : Fin n} (h : IsLeaf G w) : w ≠ leafNbr G w :=
  G.ne_of_adj (leafNbr_spec h).1

/-- `leafComb G c = ∑_{w leaf} c_w · E_{w, nbr w}`. -/
noncomputable def leafComb (G : SimpleGraph n) (c : Fin n → K) : LinMap G K where
  toFun x := ⟨fun w => if IsLeaf G w then c w * x.vert (leafNbr G w) else 0, fun _ => 0⟩
  map_add x y := by
    ext w
    · show (if IsLeaf G w then c w * (x.vert (leafNbr G w) + y.vert (leafNbr G w)) else 0) =
        (if IsLeaf G w then c w * x.vert (leafNbr G w) else 0) +
          (if IsLeaf G w then c w * y.vert (leafNbr G w) else 0)
      by_cases h : IsLeaf G w
      · simp only [h, ↓reduceIte, CommField.left_distrib]
      · simp only [h, ↓reduceIte, CommField.add_zero]
    · show (0 : K) = 0 + 0
      rw [CommField.add_zero]
  map_smul a x := by
    ext w
    · show (if IsLeaf G w then c w * (a * x.vert (leafNbr G w)) else 0) =
        a * (if IsLeaf G w then c w * x.vert (leafNbr G w) else 0)
      by_cases h : IsLeaf G w
      · simp only [h, ↓reduceIte]
        rw [← CommField.mul_assoc, CommField.mul_comm (c w) a, CommField.mul_assoc]
      · simp only [h, ↓reduceIte, CommField.mul_zero]
    · show (0 : K) = a * 0
      rw [CommField.mul_zero]

theorem leafComb_vert (c : Fin n → K) (x : GraphLieAlg G K) (w : Fin n) :
    ((leafComb G c).toFun x).vert w = if IsLeaf G w then c w * x.vert (leafNbr G w) else 0 := rfl

theorem leafComb_edge (c : Fin n → K) (x : GraphLieAlg G K) (e : Edge G) :
    ((leafComb G c).toFun x).edge e = 0 := rfl

theorem leafComb_matA (c : Fin n → K) (w u : Fin n) :
    (leafComb G c).matA w u = if IsLeaf G w then c w * kronecker u (leafNbr G w) else 0 := rfl

theorem leafComb_matC (c : Fin n → K) (w : Fin n) (e : Edge G) :
    (leafComb G c).matC w e = 0 := by
  show (if IsLeaf G w then c w * (GraphLieAlg.edgeBasis e : GraphLieAlg G K).vert (leafNbr G w) else 0) = 0
  by_cases h : IsLeaf G w
  · simp only [h, ↓reduceIte, GraphLieAlg.edgeBasis, CommField.mul_zero]
  · simp only [h, ↓reduceIte]

/-! ### Characteristic-free necessary conditions not covered by `isQuasiCentroid_conditions'` -/

/-- Over every field a quasicentroid maps `E_K` into `V_K^iso`. -/
theorem isQuasiCentroid_matC' {φ : LinMap G K} (hq : IsQuasiCentroid G φ) (w : Fin n) (e : Edge G)
    (hw : ¬ G.IsIsolated w) : φ.matC w e = 0 := by
  have hv_ex : ∃ v, G.adj w v :=
    Classical.byContradiction fun hno => hw fun v hwv => hno ⟨v, hwv⟩
  rcases hv_ex with ⟨v, hwv⟩
  let e' := Edge.mkOfAdj hwv
  have h1 := congrArg (fun z => z.edge e')
    (hq (GraphLieAlg.edgeBasis e) (GraphLieAlg.vertBasis v))
  rw [show GraphLieAlg.bracket (GraphLieAlg.edgeBasis e) (φ.toFun (GraphLieAlg.vertBasis v)) = 0 from
    GraphLieAlg.bracket_edgeBasis_left e _] at h1
  simp only [GraphLieAlg.bracket_edge, GraphLieAlg.vertBasis, kronecker, GraphLieAlg.zero_edge] at h1
  unfold e' Edge.mkOfAdj at h1
  have hvw : v ≠ w := (G.ne_of_adj hwv).symm
  show (φ.toFun (GraphLieAlg.edgeBasis e)).vert w = 0
  by_cases hlt : w < v
  · simp only [hlt, ↓reduceDIte, Edge.u, Edge.v, hvw, ↓reduceIte,
      CommField.mul_one, CommField.mul_zero, CommField.sub_eq_add_neg,
      CommField.neg_zero, CommField.add_zero] at h1
    exact h1
  · simp only [hlt, ↓reduceDIte, Edge.u, Edge.v, hvw, ↓reduceIte,
      CommField.mul_one, CommField.mul_zero, CommField.sub_eq_add_neg,
      CommField.zero_add] at h1
    exact (CommField.neg_eq_zero_iff _).mp h1

/-- Over every field a quasicentroid has `A_{u,u} = A_{v,v}` on every edge. -/
theorem isQuasiCentroid_diag' {φ : LinMap G K} (hq : IsQuasiCentroid G φ) (u v : Fin n)
    (huv : G.adj u v) : φ.matA u u = φ.matA v v := by
  let e := Edge.mkOfAdj huv
  have h1 := congrArg (fun z => z.edge e)
    (hq (GraphLieAlg.vertBasis u) (GraphLieAlg.vertBasis v))
  simp only [GraphLieAlg.bracket_edge, GraphLieAlg.vertBasis, kronecker] at h1
  unfold e Edge.mkOfAdj at h1
  have hvu : v ≠ u := (G.ne_of_adj huv).symm
  have huv' : u ≠ v := G.ne_of_adj huv
  show (φ.toFun (GraphLieAlg.vertBasis u)).vert u = (φ.toFun (GraphLieAlg.vertBasis v)).vert v
  by_cases hlt : u < v
  · simp only [hlt, ↓reduceDIte, Edge.u, Edge.v, hvu, huv', ↓reduceIte,
      CommField.mul_one, CommField.mul_zero, CommField.one_mul, CommField.zero_mul,
      CommField.sub_eq_add_neg, CommField.neg_zero, CommField.add_zero] at h1
    exact h1
  · simp only [hlt, ↓reduceDIte, Edge.u, Edge.v, hvu, huv', ↓reduceIte,
      CommField.mul_one, CommField.mul_zero, CommField.one_mul, CommField.zero_mul,
      CommField.sub_eq_add_neg, CommField.zero_add] at h1
    have h2 := congrArg (fun t => -t) h1
    simp only [CommField.neg_neg] at h2
    exact h2

/-! ### Characteristic 2 -/

theorem neg_eq_self_of_char_two (h2 : (1 : K) + 1 = 0) (a : K) : -a = a := by
  have h : a + a = 0 := by
    calc a + a = 1 * a + 1 * a := by rw [CommField.one_mul]
      _ = (1 + 1) * a := (CommField.right_distrib _ _ _).symm
      _ = 0 := by rw [h2, CommField.zero_mul]
  have h' : -a + (a + a) = -a + 0 := congrArg (fun t => -a + t) h
  rw [← CommField.add_assoc, CommField.neg_add_cancel, CommField.zero_add, CommField.add_zero] at h'
  exact h'.symm

theorem sub_comm_of_char_two (h2 : (1 : K) + 1 = 0) (a b : K) : a - b = b - a := by
  rw [CommField.sub_eq_add_neg, CommField.sub_eq_add_neg, neg_eq_self_of_char_two h2,
    neg_eq_self_of_char_two h2, CommField.add_comm]

/-- In characteristic 2 every combination of leaf shifts is a quasicentroid. -/
theorem isQuasiCentroid_leafComb (h2 : (1 : K) + 1 = 0) (c : Fin n → K) :
    IsQuasiCentroid G (leafComb G c) := by
  intro x y
  ext e
  · rfl
  · simp only [GraphLieAlg.bracket_edge, leafComb_vert]
    have hadj := e.adj
    have hne := e.ne
    have nu : IsLeaf G e.u → leafNbr G e.u = e.v := fun h => ((leafNbr_spec h).2 e.v hadj).symm
    have nv : IsLeaf G e.v → leafNbr G e.v = e.u := fun h => ((leafNbr_spec h).2 e.u (G.symm hadj)).symm
    -- swap: (c * a) * b = a * (c * b)
    have sw : ∀ c a b : K, c * a * b = a * (c * b) := by
      intro c a b
      rw [CommField.mul_comm c a, CommField.mul_assoc]
    by_cases hu : IsLeaf G e.u <;> by_cases hv : IsLeaf G e.v
    · simp only [hu, hv, ↓reduceIte, nu hu, nv hv]
      rw [sw (c e.u), sw (c e.v), sub_comm_of_char_two h2]
    · simp only [hu, hv, ↓reduceIte, nu hu, CommField.zero_mul, CommField.mul_zero]
      rw [sw (c e.u), sub_comm_of_char_two h2]
    · simp only [hu, hv, ↓reduceIte, nv hv, CommField.zero_mul, CommField.mul_zero]
      rw [sw (c e.v), sub_comm_of_char_two h2]
    · simp only [hu, hv, ↓reduceIte, CommField.zero_mul, CommField.mul_zero]

/-- `QCent` is closed under addition (every field). -/
theorem isQuasiCentroid_addMap {φ₁ φ₂ : LinMap G K} (h₁ : IsQuasiCentroid G φ₁)
    (h₂ : IsQuasiCentroid G φ₂) : IsQuasiCentroid G (φ₁.addMap φ₂) := by
  intro x y
  show GraphLieAlg.bracket (φ₁.toFun x + φ₂.toFun x) y =
    GraphLieAlg.bracket x (φ₁.toFun y + φ₂.toFun y)
  rw [GraphLieAlg.bracket_add_left, GraphLieAlg.bracket_add_right, h₁ x y, h₂ x y]

theorem addMap_matA (D₁ D₂ : LinMap G K) (w u : Fin n) :
    (D₁.addMap D₂).matA w u = D₁.matA w u + D₂.matA w u := rfl

theorem addMap_matC (D₁ D₂ : LinMap G K) (w : Fin n) (e : Edge G) :
    (D₁.addMap D₂).matC w e = D₁.matC w e + D₂.matC w e := rfl

/-- The commuting part of a quasicentroid: subtract its leaf entries. -/
noncomputable def commPart (φ : LinMap G K) : LinMap G K :=
  φ.addMap (leafComb G (fun w => -(φ.matA w (leafNbr G w))))

/-- In characteristic 2, removing the leaf entries of a quasicentroid leaves a commuting map. -/
theorem isCommutingMap_commPart (h2 : (1 : K) + 1 = 0) {φ : LinMap G K}
    (hq : IsQuasiCentroid G φ) : IsCommutingMap G (commPart φ) := by
  have _ := h2
  obtain ⟨hA, _⟩ := isQuasiCentroid_conditions' hq
  refine (isCommutingMap_iff' _).mpr ⟨?_, ?_, ?_⟩
  · intro w e hw
    rw [commPart, addMap_matC, leafComb_matC, isQuasiCentroid_matC' hq w e hw, CommField.add_zero]
  · intro w u hw hwu
    rw [commPart, addMap_matA, leafComb_matA]
    by_cases hl : IsLeaf G w
    · simp only [hl, ↓reduceIte]
      by_cases hu : u = leafNbr G w
      · subst hu
        simp only [kronecker, ↓reduceIte, CommField.mul_one, CommField.add_neg_cancel]
      · have hk : kronecker u (leafNbr G w) = (0 : K) := by simp [kronecker, hu]
        rw [hk, CommField.mul_zero, CommField.add_zero]
        exact hA w u (leafNbr G w) (leafNbr_spec hl).1 (fun h => hu h.symm) hwu
    · simp only [hl, ↓reduceIte, CommField.add_zero]
      -- `w` is not isolated and not a leaf, so it has a neighbour other than `u`.
      have hv : ∃ v, G.adj w v ∧ v ≠ u := by
        apply Classical.byContradiction
        intro hno
        have hall : ∀ v, G.adj w v → v = u := fun v hwv =>
          Classical.byContradiction fun hvu => hno ⟨v, hwv, hvu⟩
        have hex : ∃ v, G.adj w v :=
          Classical.byContradiction fun hne => hw fun v hwv => hne ⟨v, hwv⟩
        obtain ⟨v, hwv⟩ := hex
        exact hl ⟨u, hall v hwv ▸ hwv, hall⟩
      obtain ⟨v, hwv, hvu⟩ := hv
      exact hA w u v hwv hvu hwu
  · intro u v huv
    rw [commPart, addMap_matA, addMap_matA, leafComb_matA, leafComb_matA,
      isQuasiCentroid_diag' hq u v huv]
    have zu : (if IsLeaf G u then -(φ.matA u (leafNbr G u)) * kronecker u (leafNbr G u) else 0) = (0 : K) := by
      by_cases hl : IsLeaf G u
      · have hk : kronecker u (leafNbr G u) = (0 : K) := by simp [kronecker, leafNbr_ne hl]
        simp only [hl, ↓reduceIte, hk, CommField.mul_zero]
      · simp only [hl, ↓reduceIte]
    have zv : (if IsLeaf G v then -(φ.matA v (leafNbr G v)) * kronecker v (leafNbr G v) else 0) = (0 : K) := by
      by_cases hl : IsLeaf G v
      · have hk : kronecker v (leafNbr G v) = (0 : K) := by simp [kronecker, leafNbr_ne hl]
        simp only [hl, ↓reduceIte, hk, CommField.mul_zero]
      · simp only [hl, ↓reduceIte]
    rw [zu, zv]

/-- `φ = commPart φ + ∑_{leaves} φ_{w, nbr w} E_{w, nbr w}` (every field). -/
theorem commPart_add_leafComb (φ : LinMap G K) :
    φ = (commPart φ).addMap (leafComb G (fun w => φ.matA w (leafNbr G w))) := by
  apply LinMap.ext
  funext x
  ext w
  · show (φ.toFun x).vert w = ((φ.toFun x).vert w +
        (if IsLeaf G w then -(φ.matA w (leafNbr G w)) * x.vert (leafNbr G w) else 0)) +
        (if IsLeaf G w then φ.matA w (leafNbr G w) * x.vert (leafNbr G w) else 0)
    by_cases hl : IsLeaf G w
    · simp only [hl, ↓reduceIte]
      rw [CommField.add_assoc, CommField.neg_mul, CommField.neg_add_cancel, CommField.add_zero]
    · simp only [hl, ↓reduceIte, CommField.add_zero]
  · show (φ.toFun x).edge w = ((φ.toFun x).edge w + 0) + 0
    rw [CommField.add_zero, CommField.add_zero]

/-- **H1, existence.** In characteristic 2, `φ ∈ QCent(n_G)` iff `φ = ψ + ∑_{leaves} c_w E_{w,nbr w}`
with `ψ ∈ Comm(n_G)`. -/
theorem isQuasiCentroid_iff_comm_add_leaf (h2 : (1 : K) + 1 = 0) (φ : LinMap G K) :
    IsQuasiCentroid G φ ↔
      ∃ ψ : LinMap G K, ∃ c : Fin n → K, IsCommutingMap G ψ ∧ φ = ψ.addMap (leafComb G c) := by
  constructor
  · intro hq
    exact ⟨commPart φ, _, isCommutingMap_commPart h2 hq, commPart_add_leafComb φ⟩
  · rintro ⟨ψ, c, hψ, rfl⟩
    exact isQuasiCentroid_addMap (isQuasiCentroid_of_isCommutingMap hψ) (isQuasiCentroid_leafComb h2 c)

/-- **H1, uniqueness (direct sum).** Over every field, if `ψ₁ + ∑ c₁ E = ψ₂ + ∑ c₂ E` with
`ψ₁, ψ₂ ∈ Comm(n_G)`, then the leaf coefficients agree and `ψ₁ = ψ₂`. -/
theorem comm_add_leaf_unique {ψ₁ ψ₂ : LinMap G K} {c₁ c₂ : Fin n → K}
    (h₁ : IsCommutingMap G ψ₁) (h₂ : IsCommutingMap G ψ₂)
    (heq : ψ₁.addMap (leafComb G c₁) = ψ₂.addMap (leafComb G c₂)) :
    (∀ w, IsLeaf G w → c₁ w = c₂ w) ∧ ψ₁ = ψ₂ := by
  have hc : ∀ w, IsLeaf G w → c₁ w = c₂ w := by
    intro w hl
    have hm := congrArg (fun D : LinMap G K => D.matA w (leafNbr G w)) heq
    simp only [addMap_matA, leafComb_matA, hl, ↓reduceIte] at hm
    have hw : ¬ G.IsIsolated w := fun hiso => hiso _ (leafNbr_spec hl).1
    have hne := leafNbr_ne hl
    have z₁ := ((isCommutingMap_iff' ψ₁).mp h₁).2.1 w (leafNbr G w) hw hne
    have z₂ := ((isCommutingMap_iff' ψ₂).mp h₂).2.1 w (leafNbr G w) hw hne
    have hk : kronecker (leafNbr G w) (leafNbr G w) = (1 : K) := by simp [kronecker]
    rw [z₁, z₂, hk, CommField.mul_one, CommField.mul_one, CommField.zero_add, CommField.zero_add] at hm
    exact hm
  refine ⟨hc, ?_⟩
  have hL : ∀ x, (leafComb G c₁).toFun x = (leafComb G c₂).toFun x := by
    intro x
    ext w
    · show (if IsLeaf G w then c₁ w * x.vert (leafNbr G w) else 0) =
        (if IsLeaf G w then c₂ w * x.vert (leafNbr G w) else 0)
      by_cases hl : IsLeaf G w
      · simp only [hl, ↓reduceIte, hc w hl]
      · simp only [hl, ↓reduceIte]
    · rfl
  apply LinMap.ext
  funext x
  have hx := congrArg (fun D : LinMap G K => D.toFun x) heq
  change ψ₁.toFun x + (leafComb G c₁).toFun x = ψ₂.toFun x + (leafComb G c₂).toFun x at hx
  rw [hL x] at hx
  ext w
  · exact CommField.add_right_cancel (congrArg (fun z => z.vert w) hx)
  · exact CommField.add_right_cancel (congrArg (fun z => z.edge w) hx)

/-- The leaf shifts are not commuting maps: `E_{w,nbr w} ∉ Comm` for every leaf `w` (every field). -/
theorem leafShift_not_comm {w : Fin n} (hl : IsLeaf G w) :
    ¬ IsCommutingMap G (leafComb G (fun v => if v = w then (1 : K) else 0)) := by
  intro h
  have hw : ¬ G.IsIsolated w := fun hiso => hiso _ (leafNbr_spec hl).1
  have z := ((isCommutingMap_iff' _).mp h).2.1 w (leafNbr G w) hw (leafNbr_ne hl)
  rw [leafComb_matA] at z
  have hk : kronecker (leafNbr G w) (leafNbr G w) = (1 : K) := by simp [kronecker]
  simp only [hl, ↓reduceIte, hk, CommField.mul_one] at z
  exact CommField.one_ne_zero z

/-! ### Non-vacuity on `K₂` over `F₂` -/

theorem K2_leaf (w : Fin 2) : IsLeaf K2 w := by
  refine ⟨if w = 0 then 1 else 0, ?_, ?_⟩
  · revert w; decide
  · intro v hv
    revert w v; decide

/-- On `K₂` over `F₂` both vertices are leaves, and each leaf shift is a quasicentroid that is
not a commuting map. -/
theorem H1_nonvacuous_K2_F2 :
    (∀ w : Fin 2, IsLeaf K2 w) ∧
    (∀ w : Fin 2, IsQuasiCentroid K2 (leafComb K2 (fun v => if v = w then (1 : F2) else 0)) ∧
      ¬ IsCommutingMap K2 (leafComb K2 (fun v => if v = w then (1 : F2) else 0))) :=
  ⟨K2_leaf, fun w => ⟨isQuasiCentroid_leafComb F2.one_add_one _, leafShift_not_comm (K2_leaf w)⟩⟩

end CharTwo

end GraphLie
