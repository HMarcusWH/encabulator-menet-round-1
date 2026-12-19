[↑ Round 4](../README.md) · [Master README](../../README.md)

> **Later:** the last step of the proof below ("every coefficient used is ±1, so the Smith entries are all 1") does
> not follow as written. The conclusion is true, and [round 5](../../round-5/H2/README.md) gives the correct argument.

# H2, round 4: the Der₀ formula, written out in full; the preorder in Lean

Rounds 1–2 settled H2:

- the flattening Smith forms;
- dim Der₀ for all seven hypergraphs;
- no torsion.

They stated the universal formula **dim Der₀ = n + #{(i,j) : i ≠ j, i ≽ j}** with only a three-line sketch, and proved
transitivity of ≽ in prose. Round 4 closes both:

- the full proof of the formula is below;
- reflexivity and transitivity of ≽ are proved in **Lean 4 with Mathlib**: `HypergraphPreorder.ge_refl` and
  `ge_trans` in `../lean/Round4/H2Preorder.lean`, with an axiom audit in `../lean/build_output.txt`.

## The formula

**Setting.** H is a 3-uniform hypergraph on [n]. The 3-Lie algebra has [v_a, v_b, v_c] = ±e_abc for each edge abc and
0 otherwise. The e's are central.

A degree-0 derivation is D v_j = Σ_i A_ij v_i and D e = Σ_f B_fe e_f, such that
D[v_a,v_b,v_c] = [Dv_a,v_b,v_c] + [v_a,Dv_b,v_c] + [v_a,v_b,Dv_c] for every vertex triple.

Write i ≽ j ⇔ every edge e with j ∈ e and i ∉ e has (e∖{j}) ∪ {i} ∈ E.

**Theorem.** Over every field, dim Der₀ = n + #{(i, j) : i ≠ j, j ≽ i}. All Smith entries of the system are 1. The
count is the same as round 1's #{(i,j): i ≽ j}, since the ordered pairs are just read the other way.

**Proof.** Every equation is homogeneous for the torus ℤⁿ-grading:

- A_ij has weight ε_i − ε_j;
- B_fe has weight wt(f) − wt(e), where wt(e) = Σ_{x∈e} ε_x.

So the system splits into weight blocks.

1. **Weight 0** (unknowns A_ii and B_ee). The equation for the triple e ∈ E is B_ee = A_aa + A_bb + A_cc. Non-edges
   give nothing. So the A_ii are free, B_ee is determined, and the block has dimension n.
2. **Weight ε_i − ε_j, i ≠ j.**
   - *Unknowns.* A_ij, and B_fe for f = (e∖{j}) ∪ {i}, that is, e ∋ j, i ∉ e and f ∈ E.
   - *Equations.* For a triple T ∋ j with i ∉ T, set f = (T∖{j}) ∪ {i}. When f ∈ E, the equation reads
     [T ∈ E]·B_{f,T} = ±A_ij.
   - *When some such T is a non-edge.* That equation reads 0 = ±A_ij, so A_ij = 0.
   - *Otherwise.* A_ij is free and each B_{f,T} equals ±A_ij. Each B_{f,T} occurs in exactly one equation.
   - Triples containing both i and j contribute nothing, since v_i would appear twice.
   - So the block has dimension 1 exactly when every edge f ∋ i with j ∉ f has (f∖{i}) ∪ {j} ∈ E, that is, j ≽ i.
3. **Every other weight.** Only B unknowns occur. Each B_fe appears in the equation for the triple e, with no A-term of
   that weight. So it is forced to be zero.

Every coefficient used is ±1, so the Smith entries are all 1 and the dimension is the same over every field. ∎

## Checks

**Own code (`formula_check.json`, from `code/h2_formula_check.py`).** The formula matches the dimension of round 1's
system (`systems.der0_system`) over ℚ, F₂ and F₃ for 2,839 hypergraphs, with 0 failures:

- every labelled 3-uniform hypergraph with n ≤ 5 (1,039 of them);
- 1,500 random ones with n = 6;
- 300 random ones with n = 7.

**Earlier results.**

- The Encabulator certified all seven holdout instances (rounds 1–2).
- Round 1's brute force of transitivity over 150,839 hypergraphs is now superseded by the Lean proof.
