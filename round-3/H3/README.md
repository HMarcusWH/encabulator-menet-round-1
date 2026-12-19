[↑ Round 3](../README.md) · [Master README](../../README.md)

> **Later:** Theorem S is re-derived in [round 5](../../round-5/H3/README.md) as a corollary of the Block Theorem.

# H3, round 3: why G3-C jumps at p = 2 (a proof for all stars)

Rounds 1 and 2 certified the H3 numbers. Round 3 explains the largest modular jump: G3-C = K₁,₆ has dimension 42
over ℚ but 126 over F₂. The explanation is a theorem for every star.

**Theorem S.** Let k ≥ 2 and G = K₁,ₖ. Then

| Characteristic | dim H²(n_G, n_G)₋₂ = dim Z²₋₂ |
|---|---|
| char K ≠ 2 | k(k+1) |
| char K = 2 | k²(k+1)/2 |

The jump is k(k−2)(k+1)/2. All of it is 2-torsion: the elementary divisors involved are 2, never 4.

For k = 6 this gives 42 and 126, which is G3-C.

## Proof

**Notation.**

- The centre is v₀, the leaves are v₁ … v_k, and e_l = [v₀, v_l].
- In degree −2 there are no coboundaries, because a degree −2 map n → n is zero. So H² = Z².
- A degree −2 cochain consists of two parts:
  - ψ(a; l) := φ(v_a, e_l) ∈ V, with coefficients P^c_{a,l};
  - χ := φ|_{E×E}.

  Also φ(V,V) = 0, since n has no degree-0 part.

We use the Chevalley–Eilenberg differential for the adjoint module:

  dφ(x,y,z) = [x,φ(y,z)] − [y,φ(x,z)] + [z,φ(x,y)] − φ([x,y],z) + φ([x,z],y) − φ([y,z],x).

The triples involving two or more elements of E vanish identically. The others give four sets of conditions.

1. **(x, y, z) = (v₀, v_i, v_j), with i ≠ j leaves.** This gives φ(e_i, v_j) = φ(e_j, v_i). So P^c_{i,j} = P^c_{j,i}:
   ψ is **symmetric** in its two leaf slots.
2. **(v_i, v_j, e_l), with i ≠ j leaves.** This gives −P⁰_{j,l} e_i + P⁰_{i,l} e_j = 0. So P⁰_{i,l} = 0 for every
   leaf i.
3. **(v₀, v_i, e_l).** This gives χ(e_i, e_l) = Σ_c P^c_{i,l} e_c + P⁰_{0,l} e_i. So χ is determined by P.
4. **χ must be alternating.**
   - For i = l: P^c_{l,l} = 0 for c ≠ l, and P^l_{l,l} = −P⁰_{0,l}.
   - For i ≠ l, using the symmetry from step 1: 2·P^c_{i,l} + δ_{ci}·P⁰_{0,l} + δ_{cl}·P⁰_{0,i} = 0.

   So χ is **antisymmetric** in the same slots in which ψ is symmetric. Over ℚ that forces zero. Over F₂ symmetric
   and antisymmetric coincide.

**Counting the free parameters.**

| Parameters | count | char ≠ 2 | char 2 |
|---|---|---|---|
| P^c_{0,l}, c a leaf | k² | free | free |
| P⁰_{0,l} | k | free | 2P^i_{i,l} + P⁰_{0,l} = 0 forces P⁰_{0,l} = 0 |
| P^c_{{i,l}}, c ∉ {i,l} | C(k,2)(k−2) | 2P = 0 forces 0 | free |
| P^i_{{i,l}} | k(k−1) | = −P⁰_{0,l}/2, determined | free |

- **char ≠ 2:** k² + k = k(k+1).
- **char 2:** k² + C(k,2)(k−2) + k(k−1) = k²(k+1)/2.

Every equation that changes between the two columns has the form 2x = 0 or 2x + y = 0. So all the torsion is
2-torsion. ∎

## Certificates

**Encabulator certification, k = 3 … 8 (`h3_r3_stars.json`).** We built every torus-weight block of Z²₋₂(K₁,ₖ) with
round 1's builder (`systems.ce_weight_minus2`) and solved it with round 1's Encabulator pipeline:

- `lattice_smith` for blocks up to 12×12;
- for larger blocks, `core_linear` plus `exact_matrix` minors, and mod-p kernels checked by `exact_matrix` multiply.

The dimensions over ℚ, F₂, F₃, F₅ and F₇ match Theorem S for every k from 3 to 8. The call log is
`calls_h3_r3.jsonl`.

**Jump structure.** The jump blocks match the proof:

- k blocks of weight −(v₀+v_i), each jumping by k−2;
- k·C(k−1, 2) three-variable blocks, each jumping by 1.

A typical three-variable block, K₁,₃ at weight (−1,−1,−1,1), has the matrix

```
[[-1, 1, 0], [1, 0, -1], [0, 1, 1]]
```

Its determinant is −2: it is a "frustrated" signed triangle, c₁ = c₂, c₁ = c₃ and c₂ = −c₃.

**Integer Smith forms (own code, cross-check, `snf_check.txt`).** `code/h3_snf_check.py` computes the integer Smith
form of every stored block. For each k from 3 to 8, the only non-unit elementary divisors are 2s, and there are exactly
k(k−2)(k+1)/2 of them: 6, 20, 45, 84, 140, 216.

## Other families (search only, L1, `families.json`)

The same builder with our own rank code gives the following dimensions.

| Family | ℚ | F₂ | F₃ |
|---|---|---|---|
| K₁,ₖ, k = 2 … 8 | k(k+1) | k²(k+1)/2 | = ℚ |
| P₄ | 5 | 6 | 5 |
| P_n, n = 5 … 9 | 4 | 6 | 4 |
| C₃ = K₃ | 6 | 6 | 9 |
| C₄ | 4 | 4 | 4 |
| C_n, n = 5 … 9 | 0 | 0 | 0 |
| K₄ | 10 | 10 | 20 |
| K₅, K₆ | 15, 21 | = ℚ | = ℚ |

**What these suggest.**

- The F₃ jumps appear only when there are triangles, and only for K₃ and K₄ among the complete graphs. That fits a
  cyclic-sum identity whose three terms coincide on a triangle, giving a coefficient of 3.
- The paths stabilise at a jump of 2 from P₅ on. G3-B = P₇ is that case.

These are observations, not theorems.
