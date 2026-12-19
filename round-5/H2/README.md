[↑ Round 5](../README.md) · [Master README](../../README.md)

# H2, round 5: the Smith forms in Lean, and a repaired torsion argument

| Part | Before round 5 | Round 5 |
|---|---|---|
| H2(1): SNFs of F₁–F₄ for **every** 3-uniform hypergraph | prose (L3 candidate) and the 7 instances (L2) | **Lean 4 + Mathlib, L4** (`../lean/Round5/H2SNF.lean`) |
| H2(2): dims for H2-1 … H2-7 | L2 (Encabulator, rounds 1–2) | re-derived from the definitions by own code (`../audit/audit_literal.json`) |
| H2(3): Der₀ formula, preorder, torsion | formula: L3 candidate; preorder: L4 (round 4) | the torsion step is repaired (below). The referee pass found its inference invalid as written, though the conclusion holds |

## H2(1) in Lean

**Statement.** Let H = (Fin n, E) be any 3-uniform hypergraph, with m = |E| and n_{≥1} non-isolated vertices.

- **F₁, F₂, F₃** (`F1_snf`, `F2_snf`, `F3_snf`): SNF = (1^{n_{≥1}}, 0, …, 0). Their column lattice is exactly the span
  of the unit vectors of the non-isolated vertices (`colLattice_F1` and its analogues).
- **F₄** (`F4_snf`): SNF = (1^m). Its column lattice is all of ℤ^E (`colLattice_F4`).

The statement covers every n and every E, so m = 0, isolated vertices and n < 3 are all included.

**How "SNF" is stated.** Mathlib's `Module.Basis.SmithNormalForm N ι k` packages four things:

- a basis bM of ℤ^ι;
- a basis bN of the submodule N;
- an embedding f : Fin k ↪ ι;
- coefficients a with bN t = a t • bM (f t).

For N the column lattice of a matrix A, the a t are exactly the non-zero invariant factors of A. So "there is such an
S with every a t = 1 and k = n_{≥1}" is the statement SNF(A) = (1^{n_{≥1}}, 0, …).

**Definition fidelity, checked against holdout §0.3.**

- `T i j l e` is `sgn3 i j l` when {i, j, l} = e and i, j, l are distinct, and 0 otherwise.
- `sgn3 i j l = sign((j−i)(l−i)(l−j))`. This is the sign of the permutation that sorts (i, j, l).
- Three Lean lemmas pin this down: `T_sorted` (value 1 on sorted triples), `T_swap12` and `T_swap23` (alternating).
- `F1`, `F2` and `F3` are the mode-1/2/3 flattenings (n × n²m). `F4` is the hyperedge-mode flattening (m × n³).

**Non-vacuity** (`Verify.lean`, kernel `decide`):

- H2-1 has 4 non-isolated vertices and 4 hyperedges.
- H2-5 has 6 and 2.
- {{0,1,2}} on 5 vertices has 3 non-isolated vertices, so the isolated-vertex case is exercised.
- `F1_snf` is instantiated on H2-1.

**Axioms** (`../lean/build_output.txt`): all nine reported declarations depend only on `propext`,
`Classical.choice` and `Quot.sound`. The forbidden-token scan (`../audit/lean_token_scan.txt`) finds nothing.

## H2(3): the repaired torsion argument

Round 4 proved dim Der₀ = n + #{(i, j) : i ≠ j, i ≽ j} by splitting the equations into torus-weight blocks. That
argument is complete and re-checked in the referee pass.

The last line, however, said "every coefficient used is ±1, so the Smith entries are all 1". That does not follow
in general: [[1, 1], [1, −1]] has Smith form (1, 2). Here is the argument that does work.

**Lemma.** The integer matrix of the Der₀ system has all invariant factors equal to 1. So Der₀ has the same dimension
over every field, and the cokernel over ℤ has no torsion.

*Proof.* The equations are indexed by pairs (T, f): T a vertex triple, f an edge. The unknowns are A_ij and B_fe.

1. **Each B-unknown is in exactly one row.** B_{f,e} occurs only in the row (T, f) with T = e, with coefficient ±1.
2. **Each row has at most one B-unknown.** Row (T, f) contains B_{f,T} if T ∈ E, and no other B.
3. **The rows with no B are single ±A_ij.**
   - Such a row has T ∉ E.
   - Its A-terms are the A_{ij} with (T∖{j}) ∪ {i} = f.
   - That forces j = the unique vertex of T∖f and i = the unique vertex of f∖T. So there is at most one A-term.
   - Rows of weight 0 always have T = f ∈ E, so they contain a B.
4. **Reduce.** For each B-row, subtract multiples of its B-column from the A-columns to clear the row's A-entries.
   These are integer column operations. Afterwards:
   - each B-row is a single ±1 in its own column;
   - each remaining row is 0 or a single ±1 in an A-column.

   Rows that repeat the same ±A_ij are dependent, and the matrix is now a signed partial permutation matrix padded with
   zero rows. So every invariant factor is 1. ∎

**Checks.** Round 1's system has, over ℚ, F₂, F₃, F₅ and F₇, the dimensions the formula predicts:

- for the 7 holdout hypergraphs and 196 random ones with n ≤ 6 (own code, definition-literal, `../audit/audit_literal.json`);
- for 2,839 hypergraphs (round 4);
- for 8 boundary hypergraphs, by the Encabulator (`../audit/boundary_cert.json`): n = 0, m = 0, a single edge, an
  isolated vertex, and complete K₅⁽³⁾.
