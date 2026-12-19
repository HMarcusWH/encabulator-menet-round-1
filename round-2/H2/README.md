[↑ Round 2](../README.md) · [Master README](../../README.md)

# H2, round 2

The results are unchanged from round 1 (`h2_r2.json`; 227 calls in `calls_h2_r2.jsonl`):

| | H2-1 | H2-2 | H2-3 | H2-4 | H2-5 | H2-6 | H2-7 |
|---|---|---|---|---|---|---|---|
| dim Der₀ over ℚ, F₂, F₃, F₅, F₇ | 16 | 13 | 13 | 13 | 18 | 11 | 12 |

Every Smith entry is 1, so there is no torsion.

**What is new:**

- The Encabulator builds all four mode flattenings F₁–F₄ itself, using
  `domain_call('tensors','flattenTensor', T_H, [axis])`.
- Their Smith forms come from `lattice_hermite` folding followed by `lattice_smith`:
  - F₁ = F₂ = F₃ = (1^{n≥1});
  - F₄ = (1^m).
- Every Der₀ weight block is replayed with `lattice_smith`, and its full certificate D = U A V is stored.

The universal statements are unchanged from round 1 (L3 prose):

- the SNF formulas;
- dim Der₀ = n + #{(i,j): i ≽ j};
- ≽ is a preorder;
- there is no torsion.
