[↑ Round 4](../README.md) · [Master README](../../README.md)

# H4, round 4: a self-contained proof of Theorem C

**Theorem C.** Let G be a finite simple graph without isolated vertices. Then

> n_G(ℤ) is flattening-SNF rigid **⇔** G is a threshold graph.

Round 3 proved this, but two steps leaned on outside results:

- **Lemma 3** cited the Deré–Mainkar description of Aut(n_G).
- **Lemma 4** cited the forbidden-subgraph characterisation of threshold graphs and Wolk's theorem.

Round 4 replaces both with short self-contained arguments. Their combinatorial core is proved in **Lean 4 with
Mathlib** (`../lean/`), and every step is checked again by the Encabulator and by our own code.

## What is new, step by step

| Step | Round 3 | Round 4 |
|---|---|---|
| Rank formula: rank ad(x) = ρ(supp x) | not stated | **Lemma 0**, proved below. Own-code check: 727,782 cases, 0 failures |
| Down-sets are intrinsic | cited (Deré–Mainkar Cor. 3.13) | **Lemma R**, proved below. **Lean** (`lemmaR_sub`, `lemmaR_eq`). Encabulator certificate on 10 graphs. Own-code check on 1,043 graphs |
| Obstruction (a standard lattice splits along intrinsic subspaces) | Lemma 3, used the citation | **Lemma 3\***, proved below from Lemmas 0 and R alone |
| Case split | Lemma 4, cited Chvátal–Hammer and Wolk | **Lemma 4\***: connected ⇒ rule P; disconnected ⇒ rule Q. Proof by shortest path. **Lean** (`exists_close_incomparable`). Own-code check on 932 graphs |
| F₃ profiles for n ≥ 6 | not computed | computed by the Encabulator for 3K₂, K₃+K₃, G4-A, G4-C and G4-D |
| Log of the aborted round-3 serial run | not kept | kept: `round3_aborted_serial_run_calls.jsonl` |

Lemmas 1 and 2 (the witnesses are flattening-trivial) and Theorem A (the ⇐ direction) are unchanged from rounds 2–3.
They were already self-contained.

## Setting and notation

This is as in round 3.

- **ℤ-forms.** A flattening-trivial graded ℤ-form is a full lattice Λ ⊂ V = ℚⁿ with E_L = [Λ, Λ]_ℤ, satisfying
  (F1_p) for every prime p: x ↦ [x, ·] is injective on Λ/pΛ.
- **Vicinal preorder.** w ≼ u ⇔ N(w)∖{u} ⊆ N(u), and ↓u = {w : w ≼ u}. G is threshold ⇔ ≼ is total.
- **Coordinate subspaces.** For S ⊆ V(G), V_S = span{v_s : s ∈ S} and ℤ^S = ℤⁿ ∩ V_S.
- **ρ.** ρ(S) = |N[S]| − c(G[S]), where c counts the connected components of the induced subgraph G[S].
- **Rank function.** r(x) = dim [x, n] = rank of ad(x) : V → E.

## Lemma 0 (rank formula)

**Statement.** Over any field, if x ∈ V has support exactly S, then r(x) = ρ(S).

**Proof.** We compute [x, v_j] in two cases.

- **j ∉ S.** Then [x, v_j] = Σ_{s∈S∩N(j)} x_s e_sj. It is non-zero exactly when j ∈ N(S). For different j these vectors
  live on disjoint sets of edges, and also off the edges inside S. So they contribute |N(S)∖S|.
- **j ∈ S.** Write y = Σ_{j∈S} c_j v_j. Then [x, y] = Σ_{st ∈ E(G[S])} (x_s c_t − x_t c_s) e_st. This vanishes exactly
  when c/x is constant on each component of G[S]. So the span of these [x, v_j] has dimension |S| − c(G[S]).

Adding the two gives r(x) = |N(S)∖S| + |S| − c(G[S]) = ρ(S). ∎

**Consequences.**

1. **Monotonicity.** ρ is monotone under inclusion: rank is lower semicontinuous, and V_S has generic rank ρ(S).
2. **The rank loci are unions of coordinate subspaces.** For each t, the locus X_t = {x : r(x) ≤ t} is the union of
   the V_S with ρ(S) ≤ t. Its irreducible components are the V_S with S **maximal** among the sets with ρ(S) ≤ t.

## Lemma R (the down-sets are intrinsic)

Formalised as `lemmaR_sub` and `lemmaR_eq` in `../lean/Round4/H4Combinatorics.lean`.

**Statement.** For every vertex u:

- (a) if u ∈ S and ρ(S) ≤ deg u, then S ⊆ ↓u;
- (b) ρ(↓u) = deg u.

So V_{↓u} is the unique irreducible component of X_{deg u} that contains v_u.

**Proof.** Let K = S∖N[u].

1. **Lower bound on N[S].** N[S] ⊇ N[u] ⊔ K, so |N[S]| ≥ deg u + 1 + |K|.
2. **Upper bound on components.** Every component of G[S] contains u or a vertex of K, because a vertex of S ∩ N[u]
   lies in u's component. So c(G[S]) ≤ 1 + |K|.
3. **Equality case.** Hence ρ(S) ≥ deg u, with equality only when two things hold:
   - N[S] = N[u] ∪ K;
   - the map "vertex ↦ its component", from {u} ∪ K, is injective.
4. **Conclusion of (a).** Under these two conditions, any neighbour z ≠ u of any w ∈ S is adjacent to u:
   - if z ∈ K, injectivity is violated, since z and w would land in the same component;
   - otherwise z ∈ N[u].

   So w ≼ u.
5. **Proof of (b).** For S = ↓u, the vertices of ↓u∖N[u] are isolated in G[↓u]. If s were adjacent to t ∈ ↓u, then
   t ∈ N(u), and t ≼ u would force s ∈ N(u). Both conditions of step 3 therefore hold, so ρ(↓u) = deg u. ∎

## Lemma 3\* (obstruction, self-contained)

**The family 𝒞.** Let 𝒞 be the closure, under ∩ and ∪, of the vertex sets S whose V_S is an irreducible component of
some X_t.

- By Lemma R, 𝒞 contains every ↓u.
- Hence 𝒞 contains every union of down-sets, for example each connected component (see the rule Q case below).

**Statement.** If L_Λ ≅ n_G(ℤ), then for all A, B ∈ 𝒞:

  (Λ ∩ V_A) + (Λ ∩ V_B) = Λ ∩ V_{A∪B}.

**Proof.**

1. **The isomorphism gives a rank-preserving map ψ.** An isomorphism extends to an automorphism φ of n_G(ℚ). Its
   action ψ on V = n/[n,n] satisfies ψ(Λ) = ℤⁿ. Also r(ψx) = r(x), since φ(x) = ψx + (central) and
   dim[φx, n] = dim φ[x, n].
2. **ψ permutes the coordinate subspaces of 𝒞.** ψ preserves each X_t, which is a finite union of coordinate
   subspaces (Lemma 0).
   - Over the infinite field ℚ, a subspace contained in a finite union of subspaces lies in one of them.
   - So ψ, and likewise ψ⁻¹, sends each maximal V_S into a maximal V_{S'}. It therefore permutes the components. ψ also commutes with ∩ and +, so ψ(V_A) = V_{A'} for every A ∈ 𝒞, with
   A' ∈ 𝒞 and (A∪B)' = A'∪B'.
3. **The identity follows.** Λ ∩ V_A = ψ⁻¹(ℤ^{A'}). The left side is therefore ψ⁻¹(ℤ^{A'} + ℤ^{B'}) = ψ⁻¹(ℤ^{A'∪B'}),
   which is the right side. ∎

No description of Aut(n_G) is used: only that automorphisms preserve r.

## Lemma 4\* (case split)

Formalised as `exists_close_incomparable` in Lean.

**Statement.** If G is connected and not threshold, then some incomparable pair is adjacent or has a common neighbour.

**Proof.**

1. Take an incomparable pair a, b. If they are adjacent or share a neighbour, we are done. Otherwise d(a,b) ≥ 3.
2. Take a shortest path a, x₁, x₂, x₃, …, b. Then x₁ and x₂ are adjacent and incomparable:
   - a ∈ N(x₁)∖N[x₂], since d(a,x₂) = 2;
   - x₃ ∈ N(x₂)∖N[x₁], since d(a,x₃) = 3. ∎

## Proof of Theorem C (⇒)

Let G be non-threshold, without isolated vertices, and let p be any prime.

- **G connected.** Lemma 4\* gives an incomparable pair (a,b) that is adjacent or has a common neighbour.
  - Λ_P = ℤⁿ + ℤ(v_a+v_b)/p is flattening-trivial by round 3, Lemma 1.
  - Take A = ↓a and B = ↓b in 𝒞. Since a and b are incomparable, b ∉ A and a ∉ B.
  - So Λ_P ∩ V_A = ℤ^A and Λ_P ∩ V_B = ℤ^B. Their sum is ℤ^{A∪B}, which does not contain (v_a+v_b)/p ∈ Λ_P ∩ V_{A∪B}.
  - By Lemma 3\*, Λ_P is not standard.
- **G disconnected.** Take edges ab and cd in different components.
  - Λ_Q = ℤⁿ + ℤ(v_a+v_d)/p + ℤ(v_b+v_c)/p is flattening-trivial by round 3, Lemma 2.
  - Take A = the component C₁ containing a and b, and B = its complement. Both are unions of down-sets, because
    ↓u ⊆ (u's component) and u ∈ ↓u. So both are in 𝒞.
  - Λ_Q ∩ V_A = ℤ^A and Λ_Q ∩ V_B = ℤ^B, whose sum is ℤⁿ. That has index p² in Λ_Q.
  - By Lemma 3\*, Λ_Q is not standard.

(⇐) is Theorem A (round 2): a total preorder lets the shears and the torus generate a flag parabolic, which moves ℤⁿ to
any lattice. That proof cites nothing. ∎

## What is now proved, and how

| Part | Prose | Lean 4 + Mathlib | Encabulator | Own code |
|---|---|---|---|---|
| Lemma 0 (rank formula) | ✓ | – | rank calls inside the Lemma R certificate | 727,782 checks (ℚ, F₂, F₃) |
| Lemma R | ✓ | ✓ `lemmaR_sub`, `lemmaR_eq` | 10 graphs (`lemmaR_*.json`) | 1,043 graphs |
| Lemma 3\* | ✓ | – | splitting indices for 10 graphs at p = 2, 3 (round 3, [`h4_r3.json`](../../round-3/H4/h4_r3.json)) | 980 graphs at p = 2, 3, 5 (round 3) |
| Lemmas 1, 2 (F1-triviality) | ✓ (round 3) | – | 10 graphs at p = 2, 3 (round 3) | 980 graphs at p = 2, 3, 5 (round 3) |
| Lemma 4\* | ✓ | ✓ `exists_close_incomparable` | – | 932 connected non-threshold graphs |
| Theorem A (⇐) | ✓ (round 2) | – | G4-B shears (round 2) | 155 graphs (round 2) |

**Lean axiom audit** (`../lean/build_output.txt`): each theorem depends only on `propext`, `Classical.choice` and
`Quot.sound`, with no `sorry`. To rebuild, run `../lean/build.sh`. It pins Mathlib `51e6992e` and Lean v4.33.0-rc2.

**Not in Lean:** the linear algebra (Lemma 0), the lattice arguments (Lemmas 1, 2, 3\*) and Theorem A. These are prose
proofs, backed by the certificates above.

## Encabulator certificates (round 4)

**Lemma R (`lemmaR_2K2.json`, `lemmaR_3K2.json`).** For every vertex u of each of the 10 representative graphs, the
Encabulator computed the following ranks:

- deg u = rank ad(v_u);
- rank ad(1_{↓u}) = deg u;
- rank ad(1_{{u,w}}) > deg u for each w ∉ ↓u.

Here ↓u comes from the Encabulator shear test; ad(x) is `tensors.applyTensorMode`, and its rank is `core_linear`.

- Together with the monotonicity of ρ, this certifies Lemma R on these graphs.
- It turns round 3's splitting indices (`../../round-3/H4/h4_r3.json`) into **citation-free** non-isomorphism
  certificates.
- Result: **10/10 graphs pass.**

| Graph | calls |
|---|---|
| 2K₂, P₄, C₄ | 68 each |
| bowtie | 104 |
| P₃+K₂ | 108 |
| 3K₂ | 162 |
| K₃+K₃ | 150 |
| G4-A | 238 |
| G4-C | 230 |
| G4-D | 228 |

**F₃ slice-rank profiles for n ≥ 6 (`profile_p3_*.json`).** Round 3 skipped these because of their size. The witness
T_L is rebuilt as in round 3. ad(x) is computed for 16 points per `applyTensorMode` call, which is the tensors
domain's extent cap, and each rank mod 3 comes from a `lattice_smith` diagonal.

| Graph | Rule | Witness Λ: rank ad(x) mod 3 → #points | Standard ℤⁿ | Differ | Calls |
|---|---|---|---|---|---|
| 3K2 | Q | 1:8, 2:68, 3:288 | 1:12, 2:96, 3:256 | **yes** | 871 |
| K3+K3 | Q | 1:4, 2:36, 4:324 | 2:26, 4:338 | **yes** | 873 |
| G4-A(C7) | P | 1:1, 2:9, 3:57, 4:232, 5:362, 6:432 | 2:7, 3:28, 4:182, 5:476, 6:400 | **yes** | 2458 |
| G4-C(P7) | P | 1:5, 2:23, 3:189, 4:246, 5:414, 6:216 | 1:2, 2:15, 3:82, 4:370, 5:480, 6:144 | **yes** | 2458 |
| G4-D | P | 1:2, 2:11, 3:60, 4:282, 5:522, 6:216 | 1:1, 2:11, 3:51, 4:214, 5:528, 6:288 | **yes** | 2458 |

Each histogram is over the points of P^{n−1}(F₃) (364 for n = 6, 1093 for n = 7). In every case the witness and
standard histograms differ, so the two ℤ-forms are not isomorphic, with no appeal to Aut(n_G). Files: `profile_p3_<graph>.json`.

**Logs.**

- All calls are in `calls_h4_r4.jsonl`.
- `failed_first_profile_attempt/` holds a first profile attempt. It batched more than 16 points per call, and the
  server refused that with "invalid tensor extent". No results came from it.
- `round3_aborted_serial_run_calls.jsonl` is round 3's stopped serial run (1,385 calls), now kept for the
  record. It produced no results.

## Files

- **`../lean/`:** `Round4/H4Combinatorics.lean`, plus the shared `Verify.lean`, `lakefile.toml`, `lean-toolchain`,
  `build.sh` and `build_output.txt`.
- **Encabulator results:**
  - `lemmaR_2K2.json` (2K₂, P₄, C₄, bowtie, P₃+K₂);
  - `lemmaR_3K2.json` (3K₂, K₃+K₃, G4-A, G4-C, G4-D);
  - `profile_p3_*.json`;
  - `calls_h4_r4.jsonl`.
- **Own-code checks:** `lemmaR_screen.json`, from `code/h4_lemmaR_screen.py`.
- **Code (`../code/`):**
  - `h4_r4.py`;
  - `h4_lib.py` (round 3's helpers, unchanged);
  - `h4_lemmaR_screen.py`;
  - `h4_screen.py` (round 2's helpers).
