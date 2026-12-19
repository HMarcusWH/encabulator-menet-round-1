import Round5.H2SNF

open HypergraphSNF

/-! Non-vacuity on the holdout's hypergraphs, checked by the kernel with plain `decide`. -/

/-- `H2-1`: all four triples on 4 vertices. -/
def H21 : Finset (Finset (Fin 4)) := {{0, 1, 2}, {0, 1, 3}, {0, 2, 3}, {1, 2, 3}}
/-- `H2-5`: two disjoint triples on 6 vertices. -/
def H25 : Finset (Finset (Fin 6)) := {{0, 1, 2}, {3, 4, 5}}
/-- One triple on 5 vertices: two isolated vertices, so `SNF(F₁) = (1, 1, 1, 0, 0)`. -/
def Hiso : Finset (Finset (Fin 5)) := {{0, 1, 2}}

example : ∀ e ∈ H21, e.card = 3 := by decide
example : (nonIsolated H21).card = 4 := by decide
example : ∀ e ∈ H25, e.card = 3 := by decide
example : (nonIsolated H25).card = 6 := by decide
example : ∀ e ∈ Hiso, e.card = 3 := by decide
example : (nonIsolated Hiso).card = 3 := by decide

/-- The theorem applies to `H2-1`: an SNF of `F₁` with four coefficients, all `1`. -/
example : ∃ S : Module.Basis.SmithNormalForm (colLattice (F1 H21)) (Fin 4) 4, ∀ t, S.a t = 1 := by
  have h := F1_snf (E := H21) (by decide)
  rwa [show (nonIsolated H21).card = 4 by decide] at h

/-- The sign convention on concrete triples. -/
example : sgn3 (0 : Fin 3) 1 2 = 1 := by decide
example : sgn3 (1 : Fin 3) 0 2 = -1 := by decide
example : sgn3 (2 : Fin 3) 0 1 = 1 := by decide

#print axioms HypergraphSNF.F1_snf
#print axioms HypergraphSNF.F2_snf
#print axioms HypergraphSNF.F3_snf
#print axioms HypergraphSNF.F4_snf
#print axioms HypergraphSNF.colLattice_F1
#print axioms HypergraphSNF.colLattice_F4
#print axioms HypergraphSNF.T_sorted
#print axioms HypergraphSNF.T_swap12
#print axioms HypergraphSNF.T_swap23
