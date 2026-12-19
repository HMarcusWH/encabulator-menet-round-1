[↑ Round 1](../README.md) · [Master README](../../README.md)

> **Later:** the Der₀ formula is proved in full in [round 4](../../round-4/H2/README.md), and ≽ is proved to be a preorder in Lean. The Smith forms of all four flattenings are proved in Lean for every hypergraph in [round 5](../../round-5/H2/README.md).

# H2: 3-uniform hypergraph 3-Lie algebras

Scripts: `run_h2.py` (Der₀ systems) and `run_h2b.py` (flattening SNFs and the closed-form check).
Results:

- `h2_results.json`: every weight block, with its matrix and Smith diagonal;
- `h2b_results.json`.

Calls: `calls_h2.jsonl`.

**1. Flattening SNFs (L3 proof + L2 instances).**

- SNF(F₁) = SNF(F₂) = SNF(F₃) = (1^{n≥1}). Every column has at most one ±1 entry, in row e∖{b,c}.
- SNF(F₄) = (1^m). Every column is a single ±1 in the row of its edge.

Checked by lattice_smith on all 7 hypergraphs, after deleting zero columns and columns that repeat another up to sign.

**2. dim Der₀** is identical over ℚ, F₂, F₃, F₅ and F₇, with every Smith entry equal to 1:

| H2-1 | H2-2 | H2-3 | H2-4 | H2-5 | H2-6 | H2-7 |
|---|---|---|---|---|---|---|
| 16 | 13 | 13 | 13 | 18 | 11 | 12 |

**3. Characterization.**

**dim Der₀ = n + #{(i,j) : i≠j, i ≽ j}** in every characteristic, where

i ≽ j  ⇔  every edge e ∋ j with i ∉ e has (e∖{j}) ∪ {i} ∈ E.

Why it holds:

- The equations respect the torus ℤⁿ-grading.
- The weight ε_i − ε_j block is spanned by A_ij, with the B-entries forced by unit relations.
- Every other weight forces zero.

The formula matches the Encabulator on all 7 hypergraphs.

≽ is a **preorder**: it is reflexive, and the two-case proof of transitivity is in the report. My own code also
brute-forced 150,839 hypergraphs with n ≤ 6 and found 0 violations.

**No torsion prime ever occurs.**
