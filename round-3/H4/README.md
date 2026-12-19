[↑ Round 3](../README.md) · [Master README](../../README.md)

> **Update (added in round 4).** Two parts of this page are superseded. Theorem C itself is unchanged.
>
> - **Lemma 3** cited Deré–Mainkar. Round 4 replaces the citation with a self-contained argument: Lemma R shows the
>   vicinal down-sets are intrinsic, via the rank formula.
> - **Lemma 4** used forbidden-subgraph theorems. Round 4 replaces it with a shortest-path argument.
>
> Both new lemmas are proved in Lean 4 with Mathlib. Round 4 also supplies the missing p = 3 profiles for n ≥ 6.
> See [`round-4/H4`](../../round-4/H4/README.md).

# H4, round 3: Conjecture B refuted, and Theorem C proved

## Summary

- **Correction.** Round 2's Conjecture B ("n_G(ℤ) is rigid ⇔ every connected component of G is threshold") is
  **false**. The smallest counterexample is 2K₂ (two disjoint edges). Its components are both threshold, but it has a
  non-standard flattening-trivial ℤ-form (below). Round 2's screen missed it because it only tried lattices of the
  form ℤⁿ + ℤx/p, which use one glue vector. The disconnected cases need two glue vectors.
- **Theorem C** (proved below). For a finite simple graph G without isolated vertices:

  > n_G(ℤ) is flattening-SNF rigid **⇔** G is a threshold graph.

  (⇐) is round 2's Theorem A. (⇒) is new: for every non-threshold G and **every prime p**, we construct an explicit
  ℤ-form that is flattening-trivial but not isomorphic to n_G(ℤ).
- **Certificates.**
  - The Encabulator certifies the witnesses for 10 representative graphs at p = 2 and p = 3 (`h4_r3.json`). These
    are 2K₂, P₄, C₄, the bowtie, P₃+K₂, 3K₂, K₃+K₃, and the holdout graphs G4-A, G4-C and G4-D.
  - Our own exact code checks the construction on **all 980 non-threshold graphs with n ≤ 7** at p = 2, 3, 5
    (`theoremC_screen.json`). It found 0 failures.

The holdout verdicts are unchanged: G4-A, G4-C and G4-D are not rigid, and G4-B (threshold) is rigid.

## Setting

- **The ℤ-forms in question.** By rounds 1–2, a graded ℤ-form L of n_G(ℚ) with SNF(F₃) = 1^m is the same thing as a
  full lattice Λ ⊂ V = ℚⁿ, with E_L = [Λ, Λ]_ℤ.
  - SNF(F₁) = 1ⁿ (equivalently SNF(F₂), by skew-symmetry) means: for every prime p, x ↦ [x, ·] is injective from
    Λ/pΛ to Hom(Λ/pΛ, E_L/pE_L).
  - We call this condition **(F1_p)**.
- **Isomorphism.** A Lie-ring isomorphism L_Λ → n_G(ℤ) extends to an automorphism of n_G(ℚ). Its action ψ on
  n/[n,n] = V satisfies ψ(Λ) = ℤⁿ.
- **Vicinal preorder.** w ≼ u ⇔ N(w)∖{u} ⊆ N(u). A **down-set** D is a set of vertices closed under going down: if
  u ∈ D and w ≼ u, then w ∈ D. We write V_D for the span of {v_w : w ∈ D}.

## The witnesses

| Rule | When used | Lattice |
|---|---|---|
| **P** | a, b incomparable, and either adjacent or with a common neighbour | Λ_P = ℤⁿ + ℤ·(v_a + v_b)/p |
| **Q** | ab and cd edges in two different components | Λ_Q = ℤⁿ + ℤ·(v_a + v_d)/p + ℤ·(v_b + v_c)/p |

**Example: 2K₂ at p = 2.** This is rule Q with edges 01 and 23. The lattice is
Λ = ℤ⁴ + ℤ(v₀+v₃)/2 + ℤ(v₁+v₂)/2. The Encabulator certifies:

- T_L is integral;
- SNF(F₁) = SNF(F₂) = 1⁴ and SNF(F₃) = 1²;
- the F₂ slice-rank profiles differ: Λ has {rank 1: 3, rank 2: 12}, while n_{2K₂}(ℤ) has {rank 1: 6, rank 2: 9};
- at p = 3, Λ has {1: 4, 2: 36}, against {1: 8, 2: 32} for the standard form.

## Proof of Theorem C (⇒)

### Lemma 1 (rule P reduces to another graph)

**Statement.** Let a ≠ b and Λ = ℤⁿ + ℤf with f = (v_a+v_b)/p. Write:

- R = V(G)∖{a,b};
- C = N(a)∩N(b)∩R;
- A = (N(a)∖N(b))∩R;
- B = (N(b)∖N(a))∩R.

Then:

1. {f, v_a} ∪ {v_j : j ∈ R} is a ℤ-basis of Λ.
2. E_L has the ℤ-basis made of the following m elements:
   - e_ab/p, if ab is an edge;
   - for j ∈ C: (e_aj+e_bj)/p and e_aj;
   - for j ∈ A: e_aj/p;
   - for j ∈ B: e_bj/p;
   - for i, j ∈ R: e_ij for each edge ij.
3. In these bases, (Λ ⊕ E_L)/p is the graph Lie algebra n_{G'}(F_p). G' is G with a and b replaced by f and a, where:
   - N'(f) = A ∪ B ∪ C, together with a if ab is an edge;
   - N'(a) = C, together with f if ab is an edge.
4. At primes q ≠ p, Λ ⊗ ℤ₍q₎ is the standard lattice.

**Proof.**

- *Each listed element is in E_L.* Each one is a bracket of basis elements:
  - [v_a, f] = e_ab/p;
  - [f, v_j] gives (e_aj+e_bj)/p for j ∈ C, e_aj/p for j ∈ A, and e_bj/p for j ∈ B;
  - [v_a, v_j] = e_aj;
  - [v_i, v_j] = e_ij.
- *Every bracket of basis elements is in their span.* The one case to check is [v_a, v_j] for j ∈ A. It equals
  p·(e_aj/p).
- *They form a basis.* There are m of them.
- *Reduction mod p.* The only brackets that vanish mod p, beyond the non-edges of G', are [v_a, v_j] = p·(e_aj/p) for
  j ∈ A. The rest is read off the list. ∎

**Consequences.**

- (F1_p) holds exactly when n_{G'}(F_p) has no central vertex vector. That happens exactly when G' has no isolated
  vertex, which is equivalent to: **ab is an edge, or a and b have a common neighbour.**
  - A vertex j ∈ R keeps its degree.
  - f always has a neighbour.
  - a has a neighbour exactly when C ≠ ∅ or ab is an edge.
- (F1_q) for q ≠ p is the standard case.
- So in the situation of rule P, Λ_P is flattening-trivial for every p.

### Lemma 2 (rule Q is flattening-trivial)

**Statement.** Let ab and cd be edges in different components, and let:

- R = V(G)∖{a,b,c,d};
- f = (v_a+v_d)/p and g = (v_b+v_c)/p.

Then {f, g, v_a, v_b} ∪ {v_j : j ∈ R} is a ℤ-basis of Λ_Q, and E_L has the following ℤ-basis:

- u = (e_ab + e_dc)/p²;
- w = e_ab/p;
- e_xj/p, for x ∈ {a,b,c,d} and j ∈ N(x)∩R;
- e_ij, for each edge ij inside R.

**Proof.** Because ac, ad, bc and bd are non-edges, the brackets of the basis are:

| Bracket | Value |
|---|---|
| [f,g] | u |
| [f,v_b] | w |
| [g,v_a] | −w |
| [f,v_a], [g,v_b] | 0 |
| [v_a,v_b] | p·w |
| [f,v_j] | e_aj/p or e_dj/p (at most one is non-zero) |
| [g,v_j] | e_bj/p or e_cj/p |
| [v_a,v_j], [v_b,v_j] | p·(e_aj/p), p·(e_bj/p) |
| [v_i,v_j] | e_ij |

Also e_dc/p = p·u − w. This gives the basis.

**(F1_p).** Suppose x̄ = αf + βg + γ_a v_a + γ_b v_b + Σ γ_j v_j is central mod p. Then:

- [x̄, v_a] = −βw, so β = 0;
- [x̄, v_b] = αw, so α = 0;
- [x̄, f] = 0 forces γ_b = 0, and γ_j = 0 for j ∈ N(a)∪N(d);
- [x̄, g] = 0 forces γ_a = 0, and γ_j = 0 for j ∈ N(b)∪N(c);
- [x̄, v_k] = 0 for k ∈ R forces γ_j = 0 for every j ∈ R with a neighbour in R.

Every j ∈ R has a neighbour, so x̄ = 0. At the other primes the lattice is standard. ∎

### Lemma 3 (obstruction)

This lemma uses a published theorem: Deré–Mainkar, arXiv:2008.09717, Cor. 3.13, in characteristic 0.

**Statement.** If L_Λ ≅ n_G(ℤ), then for any two down-sets D₁, D₂:

  (Λ ∩ V_{D₁}) + (Λ ∩ V_{D₂}) = Λ ∩ V_{D₁∪D₂}.

**Proof.**

1. **Cited.** By Deré–Mainkar Cor. 3.13, Aut(n_G(ℚ)) = U·T, where:
   - U acts trivially on n/[n,n];
   - T = P(Aut G)·G⁰, with P(Aut G) the graph-automorphism permutations;
   - G⁰ is contained in the parabolic subgroup P_≼ = {g : g v_u ∈ span(v_w : w ≼ u)}.

   The last point is our reading of their structure result G⁰(K) = ∏ GL(V_λ, K)·M(K), where the λ are the classes of
   ≼. By their Prop. 3.2, quoting [DM05, Prop. 4.1], the transvection I + tE_{αβ} (v_β ↦ v_β + t·v_α) lies in G
   exactly when α ≼ β. **This is the one step we take from the literature rather than prove.** Readers should check it
   against the paper.
2. **Λ is a G⁰-translate of ℤⁿ.** So ψ = π·t, with π a vertex permutation and t ∈ G⁰(ℚ). Since πℤⁿ = ℤⁿ, we get
   Λ = t⁻¹ℤⁿ.
3. **The identity follows.** t⁻¹ preserves each V_D, so Λ ∩ V_D = t⁻¹ℤ^D. Hence the left side is t⁻¹ℤ^{D₁∪D₂}, which
   is the right side. ∎

**Rule P breaks it.** Take D₁ = ↓a and D₂ = ↓b.

- Since a and b are incomparable, b ∉ D₁ and a ∉ D₂.
- An element z + k·f of Λ that lies in V_{D₁} has b-coordinate z_b + k/p = 0, so p | k. Hence Λ ∩ V_{D₁} = ℤ^{D₁}, and
  likewise Λ ∩ V_{D₂} = ℤ^{D₂}.
- But f ∈ Λ ∩ V_{D₁∪D₂}. The index is p.

**Rule Q breaks it.** Take D₁ = the component containing a and b, and D₂ = its complement.

- Both are down-sets: w ≼ u forces w and u into the same component, because N(w) ≠ ∅.
- The same coordinate argument gives Λ ∩ V_{D₁} = ℤ^{D₁} and Λ ∩ V_{D₂} = ℤ^{D₂}.
- Their sum is ℤⁿ, which has index p² in Λ_Q.

**A second route for rule P.** For odd p there is an independent argument by Mainkar (GGD 9 (2015), char ≠ 2):
non-isomorphic graphs have non-isomorphic Lie algebras.

- By Lemma 1, Λ_P ≅ n_G(ℤ) would force n_{G'}(F_p) ≅ n_G(F_p).
- But G' ≇ G. With x = |A| ≥ 1, y = |B| ≥ 1 and c = |C|, the degrees of the two changed vertices are
  {x+y+c+ε, c+ε} in G', against {x+c+ε, y+c+ε} in G. Here ε = 1 if ab is an edge and 0 otherwise.

**A third route, needing no citation.** The F_p slice-rank profile is an isomorphism invariant. It differs from the
standard one in every case computed: all 980 graphs at p = 2 and p = 3, and 18 of them at p = 5.

### Lemma 4 (combinatorics)

**Statement.** Let G be non-threshold, with no isolated vertices. Then either:

- (P) some incomparable pair is adjacent or has a common neighbour; or
- (Q) G is disconnected, and every component is threshold.

**Proof.**

1. **Standard facts.** G is threshold ⇔ ≼ is total ⇔ G has no induced 2K₂, P₄ or C₄ (Chvátal–Hammer). Each
   component's preorder is the restriction of ≼.
2. **Suppose a component H is not threshold.**
   - If H has an induced P₄ a–b–c–d, then (b,c) is an adjacent incomparable pair: a ∈ N(b)∖N[c] and d ∈ N(c)∖N[b].
   - If H has an induced C₄ a–b–c–d–a, then (a,b) is an adjacent incomparable pair.
   - Otherwise H is connected and {P₄, C₄}-free, so it has a universal vertex u (Wolk 1962).
     - u is ≽ every vertex, so it is not in any incomparable pair.
     - H has an incomparable pair (a,b), because it is not threshold.
     - u is a common neighbour of a and b.

   In each case we are in (P).
3. **Otherwise every component is threshold.** Since G is not threshold, it has at least two components. That is (Q). ∎

### Conclusion

Lemmas 1–4 prove Theorem C (⇒): every non-threshold G has, for every prime p, a flattening-trivial ℤ-form that is not
isomorphic to n_G(ℤ).

- (⇐) is Theorem A (round 2).
- A threshold graph without isolated vertices has a dominating vertex, so it is connected. This makes Theorem A's
  hypothesis exactly "G threshold".

## Encabulator certificates (`h4_r3.json`)

Each row was computed by the Encabulator:

- the witness lattice and E_L, by `lattice_hermite`;
- T_L, by `applyTensorMode` and `exact_matrix` inverse;
- the three flattening Smith forms, by `flattenTensor` and `lattice_smith`;
- the Lemma-3 index, by `lattice_hermite` intersections and `exact_matrix` determinants;
- the slice-rank profile of every projective point, by `applyTensorMode` contraction and `lattice_smith`.

For each graph, the shear test also reproduces the vicinal preorder (`threshold = False`). For n ≥ 6 at p = 3, the
profile was not computed by the Encabulator. There are 364 or more points per lattice, and the own-code screen covers
those cases.

| Graph | threshold | p | rule | T_L integral | SNF F1/F2/F3 trivial | Lemma-3 index | F_p profile L vs standard |
|---|---|---|---|---|---|---|---|
| 2K2 | False | 2 | Q | True | True | 4 | {'1': 3, '2': 12} vs {'1': 6, '2': 9} |
| 2K2 | False | 3 | Q | True | True | 9 | {'1': 4, '2': 36} vs {'1': 8, '2': 32} |
| P4 | False | 2 | P | True | True | 2 | {'1': 7, '3': 8} vs {'1': 2, '2': 9, '3': 4} |
| P4 | False | 3 | P | True | True | 3 | {'1': 13, '3': 27} vs {'1': 2, '2': 20, '3': 18} |
| C4 | False | 2 | P | True | True | 2 | {'1': 1, '2': 6, '3': 8} vs {'2': 6, '3': 9} |
| C4 | False | 3 | P | True | True | 3 | {'1': 1, '2': 12, '3': 27} vs {'2': 8, '3': 32} |
| 3K2 | False | 2 | Q | True | True | 4 | {'1': 6, '2': 21, '3': 36} vs {'1': 9, '2': 27, '3': 27} |
| 3K2 | False | 3 | Q | True | True | 9 | not computed (too many points) |
| K3+K3 | False | 2 | Q | True | True | 4 | {'1': 3, '2': 12, '4': 48} vs {'2': 14, '4': 49} |
| K3+K3 | False | 3 | Q | True | True | 9 | not computed (too many points) |
| G4-A(C7) | False | 2 | P | True | True | 2 | {'1': 1, '2': 7, '3': 20, '4': 40, '5': 39, '6': 20} vs {'2': 7, '3': 14, '4': 42, '5': 49, '6': 15} |
| G4-A(C7) | False | 3 | P | True | True | 3 | not computed (too many points) |
| G4-C(P7) | False | 2 | P | True | True | 2 | {'1': 4, '2': 11, '3': 38, '4': 30, '5': 36, '6': 8} vs {'1': 2, '2': 10, '3': 26, '4': 53, '5': 32, '6': 4} |
| G4-C(P7) | False | 3 | P | True | True | 3 | not computed (too many points) |
| G4-D | False | 2 | P | True | True | 2 | {'1': 2, '2': 7, '3': 20, '4': 46, '5': 44, '6': 8} vs {'1': 1, '2': 8, '3': 17, '4': 41, '5': 48, '6': 12} |
| G4-D | False | 3 | P | True | True | 3 | not computed (too many points) |
| bowtie | False | 2 | P | True | True | 2 | {'1': 1, '2': 6, '3': 8, '4': 16} vs {'2': 6, '3': 9, '4': 16} |
| bowtie | False | 3 | P | True | True | 3 | {'1': 1, '2': 12, '3': 27, '4': 81} vs {'2': 8, '3': 32, '4': 81} |
| P3+K2 | False | 2 | Q | True | True | 4 | {'1': 5, '2': 10, '3': 16} vs {'1': 6, '2': 13, '3': 12} |
| P3+K2 | False | 3 | Q | True | True | 9 | {'1': 7, '2': 33, '3': 81} vs {'1': 8, '2': 41, '3': 72} |

The profile is a self-contained invariant. Every computed row differs from the standard form, so each of those
witnesses is certified non-standard without using Lemma 3.

## How sure each part is

| Part | Tier |
|---|---|
| Lemmas 1, 2 and 4 | prose proofs, checked by machine on all 980 non-threshold graphs with n ≤ 7 at p = 2, 3, 5 |
| Lemma 3 | prose proof resting on the cited Deré–Mainkar Cor. 3.13 |
| Non-isomorphism without citations | profile certificates on all 980 graphs at p = 2 and p = 3 |
| Representatives | Encabulator certificates (L2) for 10 graphs, at p = 2 and p = 3 |

None of this is in Lean.

## Files

**Results:**

- `h4_r3.json`: Encabulator certificates for the 10 representative graphs at p ∈ {2, 3}. Each entry records:
  - the vicinal preorder, by shear test;
  - the witness lattice basis and E_L basis;
  - integrality of T_L;
  - SNF(F₁), SNF(F₂) and SNF(F₃);
  - the Lemma-3 index, from `lattice_hermite` intersections and `exact_matrix` determinants;
  - the F_p slice-rank profiles of T_L and of the standard form, computed with `applyTensorMode` and `lattice_smith`.

  The run was split into four parallel subsets (`h4_r3_part_*.json`, merged by `code/h4_r3_merge.py`).
  - It made 5,174 Encabulator calls, logged in `calls_h4_r3.jsonl`, with the console output in `h4_r3.log`.
  - An earlier serial run of the same script made about 1,300 calls and was stopped, so that it could be restarted in
    parallel. It wrote no results, and its log is not kept.
  - The summary table is `h4_r3_summary.md` (reproduced below).
- `theoremC_screen.json`: our own exact check of the construction on every isolated-vertex-free graph with n ≤ 7
  (1,043 graphs: 63 threshold and 980 not), at p = 2, 3, 5. The input graph list is `graphs_le7.json`, from the
  networkx graph atlas.
- `subspace_disconnected.json` and `subspace_threshold.json`: the search that found the counterexample. It covers every
  subspace lattice pℤⁿ ⊂ Λ ⊂ ℤⁿ at p = 2, n ≤ 6:
  - witnesses for all 11 disconnected all-threshold graphs;
  - no distinguished lattice for any threshold graph with n ≤ 5, as Theorem A predicts.
- `uniform_rule.json`: rule P tried on every incomparable pair of every non-threshold graph with n ≤ 6:
  - adjacent pairs: 451/451 are witnesses;
  - non-adjacent pairs: witnesses exactly when there is a common neighbour; otherwise (F1) fails.
- `r2_threshold_screen.json`: round 2's screen (input).

**Code (in `../code/`):** `h4_r3.py`, `h4_r3_merge.py`, `h4_theoremC_screen.py`, `h4_subspace_screen.py`, `h4_uniform.py`,
`h4_screen.py`.
