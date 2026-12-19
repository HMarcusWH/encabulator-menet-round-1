# Encabulator siege of the Meshugah Track 1 audit and Track 2 sealed holdout

All mathematical computation in this bundle was done by calls to the Riemann Encabulator MCP server
(riemann-encabulator 0.2.1, commit 2892cf71). Those calls were: rank, Smith and Hermite forms,
determinants, products, stability replays and kit replays. My own code only did the following:

- built the linear systems from the benchmark definitions;
- sliced matrices and parsed the results;
- searched for witnesses in two places, flagged as **search** below.

Every Encabulator request and response is logged in the `calls_*.jsonl` file of each problem folder
(about 15,800 calls in all).

Tier labels follow PROTOCOL.md: L4 Lean universal, L3 audited prose, L2 certified exact instances, L1 uncertified.

---

## Track 1: counter-audit of the audit

### Headline claims, replayed by the Encabulator

| Claim | Encabulator call | Result | vs ledger |
|---|---|---|---|
| C1 | `prefix_continuations` on [2,6,19,45,110,282,730] | 1860 + 231ℤ; 2091 possible, 1861 impossible | ✔ |
| C2 | `rule90_intersection([15,23,27])` | {−11,−9,9,11}, size 4 = 2^popcount(15∧23∧27) | ✔ |
| C3/C4 | `rule90_spectrum` m=5,21,85,73,7,6 | m=5: ℕ; m=21: {0}∪[2,∞); m=85: {0}∪[3,∞); m=7 full only; m=6 empty | ✔ |
| C5 | `stern_moments` k=3, z∈{−1,0,1,2,3} | z=2: 3·7^(d−1); z=1: 1,2,10,56,316,… | ✔ |
| C6 | `graph_stack(11,[5,199,341])` | witness (199,5,341,199), Z=23 | ✔ |
| C7 | `spectral_tail_rank`, n=4,a=3,T=12,F=84 | tail 0.343145 → rank 2; 0.343146 → rank 1 (threshold 6−4√2) | ✔ |
| **C8** | `replay_stability(35,4,anchored,finite)` | **verified, 22/3, critical L ≤ 144**, 17 dual identities | **closes CNV-1** |
| C8 | `replay_stability` all-length (anchored and best); `replay_study('finite')` | 22/3 and 13/3 verified; kit replays | ✔ |
| C10 | `replay_stability` (43,2,anch), (43,3,best), (14,5,anch) | 2, 5/3, 11 verified | ✔ |
| all | `replay_study('kits')` | full kit replay succeeds | ✔ |

**Verdict.**

- The one item the audit "Could Not Verify" was CNV-1, Claim 8 on finite rings L ≤ 144. The audit was blocked there by the
  Windows `resource` import. The Encabulator verifies it on Linux.
- So all 10/10 headlines now replay.
- We concede **P2-1** (stern.md:36). The resolvent identity is written in the order that needs a division by z. The other
  order gives F_z = 2F₂/(z−(z−2)(1−t)F₂) directly. This is a presentation slip only.

### Defects in the audit's own certificate (`track1_certificate.yaml`)

1. **Placeholder hashes.** Every mutant's `output_sha256` is a dummy value (`000…0001`, `000…0003`, …, `000…0011`).
   So none of the mutation results is bound to a real output.
2. **The count doesn't match.** The report says "12/12 targeted Track 1 verifier mutants killed". The yaml lists
   **9** mutants. M-T1-02, M-T1-08 and M-T1-12 are absent.
3. **One mutant has the wrong label.** M-T1-10 has `target_ref: T1-C10`, but it mutates the Rule 35 width-4 constant 22/3.
   That constant is **Claim 8**.
4. **Coverage gaps.** Corrected for item 3, no mutant targets C9 or C10. C9 is the density comparison, and C9 is prose-only.

None of these touches the mathematics. They do mean the "M — Mutation: Pass" row is **not reproducible from the
submitted certificate**.

---

## Track 2: sealed holdout

### H1. Char-2 quasi-centroid theorem

**Result: proof at L3 candidate level, plus L2 instances. No Lean proof yet, so not L4.**

**Proof (prose).** Let k have characteristic 2 and let φ ∈ End(n_G). Put q(x) = [φx, x].

- **Linearization.** In char 2, φ ∈ QCent ⇔ [φx,y] + [φy,x] = 0 for all x, y. This is exactly the condition that the polar
  form of q vanishes. So Comm ⊆ QCent.
- **Comm inside QCent.** For φ ∈ QCent, q is additive with q(cx) = c²q(x). Hence q(Σc_i b_i) = Σc_i² q(b_i), and
  **Comm = ker(Q|_QCent)**, where Q(φ) = ([φb_i, b_i])_i.
- **Where Q can be nonzero.** Brackets with E vanish, so Q(φ) only sees the coordinates φ_{yx} = ⟨v_y, φv_x⟩ with y ∈ N(x).
  Take φ ∈ QCent and test the pair (v_x, v_z) with z ∈ N(y)∖{x}. Read off the coefficient of e_{yz}:
  - the left side contributes ±φ_{yx};
  - the right side lives on edges through x, so it contributes nothing.
  Hence φ_{yx} = 0 unless N(y) = {x}.
  So Q(φ) = Σ_{leaves y, N(y)={x}} φ_{yx} Q(E_{y,x}).
- **Leaf shifts lie in QCent.** E_{w,u} ∈ QCent: the only nontrivial pair is (v_u, v_u), which needs [v_w,v_u] = [v_u,v_w].
  That holds in char 2.
- **Independence.** Q(E_{w,u}) = ±e_{uw}, placed in slot u. Distinct leaves give distinct (slot, edge) pairs, so these
  vectors are independent.
- **Conclusion.** This gives the direct sum, and the dimension formula follows.
- **Edge cases.** K₀, K₁ and isolated vertices have no leaves, so they are covered. K₂ has 2 leaves.

**Encabulator instances (L2), over F₂.** QCent and Comm were solved per weight block with lattice_smith. Leaf shifts were
plugged in with exact_matrix multiply.

| Graph | dim QCent | dim Comm | # leaves |
|---|---|---|---|
| K1 | 1 | 1 | 0 |
| 2K1 | 4 | 4 | 0 |
| K2 | 6 | 4 | 2 |
| K2+K1 | 11 | 9 | 2 |
| P3 | 13 | 11 | 2 |
| K3 | 19 | 19 | 0 |
| P4 | 24 | 22 | 2 |
| K1,3 | 25 | 22 | 3 |
| C4 | 33 | 33 | 0 |
| paw | 34 | 33 | 1 |
| 2K2 | 18 | 14 | 4 |
| K4−e | 46 | 46 | 0 |
| K4 | 61 | 61 | 0 |
| K3+K1 | 29 | 29 | 0 |
| P5 | 39 | 37 | 2 |
| K1,4 | 41 | 37 | 4 |
| bull | 53 | 51 | 2 |
| C5 | 51 | 51 | 0 |
| spider | 40 | 37 | 3 |

In all 19 cases, dim QCent − dim Comm = #leaves, and every leaf shift lies in QCent (mod 2).

The K₂/F₂ non-vacuity check also holds: QCent is 6-dimensional and Comm is 4-dimensional.

### H2. 3-Lie algebras of 3-uniform hypergraphs

**1. Flattening SNFs (universal).**

- SNF(F₁) = SNF(F₂) = SNF(F₃) = (1^{n≥1}, 0, …), where n≥1 is the number of non-isolated vertices.
- SNF(F₄) = (1^m).

Proof:

- Each column of F₁ (index (b,c,e)) has at most one nonzero entry, ±1, in row e∖{b,c}.
- Each non-isolated vertex row has at least one such entry.
- So the column lattice is ⊕_{a non-isolated} ℤ·u_a. F₂ and F₃ are the same up to sign and permutation.
- Each column (i,j,l) of F₄ is a single ±1 in the row of the edge {i,j,l}.

Status: L3 prose. It is also checked by Encabulator lattice_smith on all seven instances. Before each Smith call, zero
columns and columns that repeat another up to sign were removed; this does not change the SNF.

**2. dim Der₀.** Each weight block was solved by an Encabulator lattice_smith call. All 7 targets give the same value over
ℚ, F₂, F₃, F₅ and F₇, with **no Smith entry other than 1**.

| Target | dim Der₀ (every field) |
|---|---|
| H2-1 | 16 |
| H2-2 | 13 |
| H2-3 | 13 |
| H2-4 | 13 |
| H2-5 | 18 |
| H2-6 | 11 |
| H2-7 | 12 |

**3. Characterization.**

**dim Der₀(g_H) = n + #{(i,j) : i ≠ j, i ≽ j}** in every characteristic, where

i ≽ j  ⇔  for every edge e with j ∈ e and i ∉ e, the set (e∖{j}) ∪ {i} is also an edge.

Why this holds:

- The equations respect the torus ℤⁿ-grading.
- The weight-0 block is the diagonal, of dimension n.
- The weight ε_i−ε_j block is spanned by A_ij, with the B-entries forced by unit relations. It is 1-dimensional if i ≽ j
  and 0 otherwise.
- Every other weight forces zero.

The formula matches the Encabulator dimension on all 7 targets.

**Is ≽ a preorder? Yes.** Reflexivity is trivial. For transitivity, take e ∋ k with i ∉ e:

- if j ∉ e, use j≽k and then i≽j;
- if e = {k,j,x}, then i≽j gives {k,i,x}, and j≽k applied to that edge gives {i,j,x}.

A brute-force check of 150,839 hypergraphs with n ≤ 6 found 0 violations. This brute force is my code, not the Encabulator.

**Torsion: none.** Every Smith entry is 1. That holds on the instances, and universally because each block's relations
have unit coefficients.

### H3. Weight −2 cohomology on 7 vertices

Each weight block was solved in one of two ways:

- **Blocks up to 12×12:** Encabulator lattice_smith.
- **Larger blocks:** Encabulator core_linear for the ℚ-rank, then exact_matrix determinants of pivot minors.

Some F₂ cases were left open by the minor gcds. For these, the exact rank r mod p is certified by two Encabulator checks:

- an r×r minor whose determinant is not divisible by p;
- p-kernel vectors with M·K ≡ 0 (exact_matrix multiply) that are independent through an identity minor.

The witnesses for these checks were found by **search** (my F_p elimination).

As a cross-check, a whole-system elimination without the block split (my code) agrees on every entry.

| Graph | ℚ | F₂ | F₃ | F₅ | F₇ | Jumps |
|---|---|---|---|---|---|---|
| G3-A (C₇) | 0 | 0 | 0 | 0 | 0 | none |
| G3-B (P₇) | 4 | **6** | 4 | 4 | 4 | p=2: 2 blocks |
| G3-C (K₁,₆) | 42 | **126** | 42 | 42 | 42 | p=2: 60 blocks (+1) and 6 blocks (+4) |
| G3-D | 21 | **30** | **22** | 21 | 21 | p=2: 6 blocks; p=3: 1 block |
| G3-E | 2 | **3** | **5** | 2 | 2 | p=2: 1 block; p=3: 3 blocks |

The weights and certificates of every jump block are in `h3_final.json`.

**Tier:** L2. These are exact certificates for the cocycle system generated from Definition 4. The equation builder is
`systems.py:ce_weight_minus2` and is open to audit.

### H4. Flattening-SNF rigidity

**Reduction.** A ℤ-form with SNF(F₃) = 1^m is the same thing as a vertex lattice Λ ⊂ ℚ⁷:

- its edge lattice is forced to be the ℤ-span of the brackets;
- isomorphism means being in the same Aut_gr(n_G(ℚ))-orbit.

| Graph | Classification | Witness / status |
|---|---|---|
| **G4-A (C₇)** | **not rigid** | Λ = ℤ⁷ + ℤ·(v₅+v₆)/2 |
| **G4-B** | **rigid conjectured, not proved** (L1) | 2,412 admissible non-coordinate index-2/3 lattices, none distinguished by F₂ or F₃ slice-rank profiles |
| **G4-C (P₇)** | **not rigid** | Λ = ℤ⁷ + ℤ·(v₄+v₅)/2 |
| **G4-D** | **not rigid** | Λ = ℤ⁷ + ℤ·(v₄+v₅)/2 |

For each non-rigid witness the Encabulator certifies (L2):

- **(a)** ℚ-isomorphism. det g = 1/2 and det h = 1/8. h·T_L(i,j) = [g_i, g_j]_G holds for all 49 pairs, checked with
  exact_matrix multiply.
- **(b)** SNF(F₁) = SNF(F₂) = 1⁷ and SNF(F₃) = 1^m. Each column lattice was folded through lattice_hermite and then put
  through lattice_smith.
- **(c)** Non-isomorphism over ℤ. The histogram of rank_{F₂} ad(v) over the 127 points of P⁶(F₂) differs from the one for
  n_G. Each rank is an Encabulator lattice_smith call.

The F₂ slice-rank histograms:

- **G4-A:** L {1:1, 2:7, 3:20, 4:40, 5:39, 6:20} vs n_G {2:7, 3:14, 4:42, 5:49, 6:15}
- **G4-C:** L {1:4, 2:11, 3:38, 4:30, 5:36, 6:8} vs n_G {1:2, 2:10, 3:26, 4:53, 5:32, 6:4}
- **G4-D:** L {1:3, 2:4, 3:27, 4:45, 5:24, 6:24} vs n_G {1:1, 2:8, 3:17, 4:41, 5:48, 6:12}

The full T_L, g and h for each witness are in `h4_cert.json`. The witnesses were found by **search** (`h4_screen.py`).

On G4-B: its automorphism group is large. Vertices 0 and 4 are twins, and many neighbourhood shears exist. That is
consistent with rigidity. But **no proof is offered**, and larger-index lattices were not searched.

---

## Honest limits

- **No L4 for H1.** The Encabulator exports Lean only for instance certificates, not universal theorems. A universal Lean
  proof of H1 could be built on our existing `AnyCharacteristic.lean` QCent lemmas (from the round-0 kit; round 2 did exactly this, see `../round-2/H1/lean`), but that work goes beyond the Encabulator.
- **Some steps are my search code, not Encabulator math.** These are flagged as search: H3 mod-2 kernel witnesses, H4
  candidate screening, and the H2 transitivity brute force. The resulting certificates were all checked by the Encabulator.
- **G4-B is unresolved.**
