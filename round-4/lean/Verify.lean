import Round4

/-! Axiom audit: each theorem should depend only on `propext`, `Classical.choice` and `Quot.sound` (no `sorryAx`). -/

-- H4 (Theorem C): Lemma R and Lemma 4*
#print axioms ThresholdRigidity.lemmaR_sub
#print axioms ThresholdRigidity.lemmaR_eq
#print axioms ThresholdRigidity.exists_close_incomparable
-- H2: the hypergraph preorder
#print axioms HypergraphPreorder.ge_refl
#print axioms HypergraphPreorder.ge_trans
