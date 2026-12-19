[↑ Round 5](README.md) · [Master README](../README.md)

# Track 2 submission bundle (`track2-sealed-v1.0`)

**What this is.** This is the answer sheet. The protocol (§1.3) asks for it before the benchmark authors release
`SEALED_ANSWER_KEY.md`.

**The bundle** is this repository at the commit that adds this file. Its integrity is fixed in three ways:

- each round's `MANIFEST.sha256` hashes every file in that round;
- `python3 verify_repo.py` checks every manifest offline;
- this round's `TIMESTAMP_UTC` records when the bundle was sealed.

**The inputs we worked from.**

| File | Status |
|---|---|
| `TRACK2_SEALED_BENCHMARK.md` | sha256 `b80a89fe…1261`, matches the uploaded `MANIFEST.sha256` |
| `PROTOCOL.md` | sha256 `9be3cb6a…143d`, matches |
| `SEALED_ANSWER_KEY.md` | commitment only: `1ea83266762ff09c6df82f125ec7eff18cd6c643be3da28dd3275eb694bc995c` |

The digest check is logged in [`audit/manifest_check.txt`](audit/manifest_check.txt).

**Tooling.**

- Riemann Encabulator 0.2.1, commit `2892cf71cf63761d4708c6916f24db4555e79e42`.
- Lean 4 (v4.33.0-rc2) with Mathlib `51e6992e`.
- Our own exact Python (`Fraction` and mod-p arithmetic; no floats; see [`audit/float_audit.md`](audit/float_audit.md)).

**Logs, kept separately as protocol §1.4 asks.**

- Encabulator calls: [`audit/encabulator_calls_index.txt`](audit/encabulator_calls_index.txt), 38,166 calls in all
  (plus 608 in a failed attempt, kept).
- External steps: [`audit/external_steps.md`](audit/external_steps.md).
- `#print axioms`: [`audit/axioms_log.txt`](audit/axioms_log.txt).

**Levels** follow MESHUGAH-1.2. "L3 candidate" means a complete prose proof that passed our own adversarial pass
([`audit/REFEREE_PASS.md`](audit/REFEREE_PASS.md)); L3 proper needs the benchmark's pass.

---

## H1: characteristic-2 quasi-centroid theorem

**Answer.** Yes, for every field k of characteristic 2 and **every** finite simple graph G, including K₀, K₁, K₂,
isolated vertices and disconnected graphs:

- QCent(n_G) = Comm(n_G) ⊕ ⊕_{w : N(w) = {u}} k·E_{w,u};
- dim QCent = dim Comm + #{w : deg w = 1}.

| Part | Level | Where |
|---|---|---|
| (1) existence (char 2) and uniqueness (any field) of the decomposition | **L4**: `isQuasiCentroid_iff_comm_add_leaf`, `comm_add_leaf_unique`; axioms ⊆ {propext, Classical.choice, Quot.sound} | [round-2/H1](../round-2/H1/README.md) |
| non-vacuity on K₂ over F₂ | **L4**: `H1_nonvacuous_K2_F2` | same |
| (2) the dimension formula | one-line corollary of the Lean bijection Comm × k^{leaves} ≅ QCent (not a separate Lean statement) | same; [audit finding 7](audit/REFEREE_PASS.md) |
| instances | **L2**, Encabulator | [round-1/H1](../round-1/H1/README.md) |

## H2: 3-uniform hypergraph 3-Lie algebras

**(1) Universal Smith forms.** For every 3-uniform hypergraph H with n_{≥1} non-isolated vertices and m hyperedges:

- SNF(F₁) = SNF(F₂) = SNF(F₃) = (1^{n_{≥1}}, 0, …, 0);
- SNF(F₄) = (1^m).

Level: **L4**, by `F1_snf`, `F2_snf`, `F3_snf` and `F4_snf` in [round-5/lean](lean/Round5/H2SNF.lean), with
non-vacuity on H2-1, H2-5 and an isolated-vertex case. The seven instances are also certified by the Encabulator
(L2, [round-1/H2](../round-1/H2/README.md), [round-2/H2](../round-2/H2)).

**(2) dim_k Der₀(g_H).** The dimension is the same over ℚ, F₂, F₃ and F₅ (and F₇):

| H2-1 | H2-2 | H2-3 | H2-4 | H2-5 | H2-6 | H2-7 |
|---|---|---|---|---|---|---|
| 16 | 13 | 13 | 13 | 18 | 11 | 12 |

Level: **L2**, by Encabulator rank and Smith certificates ([round-1/H2](../round-1/H2/README.md)). The values were
re-derived from Definition 3 by our own code ([audit](audit/audit_literal.json)).

**(3) Universal characterization.**

- **Formula.** For every H and every field, dim Der₀ = n + #{(i, j) : i ≠ j, i ≽ j}, where i ≽ j ⇔ every hyperedge
  e ∋ j with i ∉ e has (e∖{j}) ∪ {i} ∈ E. Explicitly, Der₀ is spanned by:
  - the diagonal maps (A_ii free, with B_ee = Σ_{x∈e} A_xx);
  - for each ordered pair i ≠ j with i ≽ j, one map sending v_i to v_j, with its induced action on the hyperedges.
- **Is ≽ a preorder?** **Yes**: reflexive and transitive, for every H.
- **Does torsion occur?** **No**. Every invariant factor of the integer system is 1, so no prime is a torsion prime.

| Part | Level | Where |
|---|---|---|
| formula and no torsion | **L3 candidate**; the torsion step was repaired in round 5 | [round-4/H2](../round-4/H2/README.md), [round-5/H2](H2/README.md) |
| preorder | **L4** (`ge_refl`, `ge_trans`) | [round-4/lean](../round-4/lean) |
| checks | 2,839 + 196 hypergraphs (own code, L1); 8 boundary hypergraphs (Encabulator, L2) | [round-4/H2](../round-4/H2/README.md), [audit](audit/boundary_cert.json) |

## H3: weight −2 cohomology of the five 7-vertex graphs

**Answer.** dim H²_CE(n_G, n_G)₋₂. **Bold** marks a jump over ℚ.

| Graph | F₂ | F₃ | F₅ | F₇ | ℚ | Jumps |
|---|---|---|---|---|---|---|
| G3-A | 0 | 0 | 0 | 0 | 0 | none |
| G3-B | **6** | 4 | 4 | 4 | 4 | p = 2 (+2) |
| G3-C | **126** | 42 | 42 | 42 | 42 | p = 2 (+84) |
| G3-D | **30** | **22** | 21 | 21 | 21 | p = 2 (+9), p = 3 (+1) |
| G3-E | **3** | **5** | 2 | 2 | 2 | p = 2 (+1), p = 3 (+3) |

**Certificates.**

- *Exact finite-field and integer ranks, L2, twice over.*
  - Round 1 certified the full cocycle systems ([round-1/H3](../round-1/H3/README.md)).
  - Round 5 certified every local block ([`H3/h3_r5_blocks.json`](H3)): Smith forms up to 12 × 12, and beyond that
    exact minors plus mod-p kernel certificates.
- *Explanation, L3 candidate.* The Block Theorem gives every number as a sum of named local blocks, and Theorem J
  says jumps can only occur at p = 2 and p = 3 ([round-5/H3](H3/README.md)):
  - **G3-A**: no blocks (Theorem Z).
  - **G3-B**: S(1), S(5), L(0;1,2), L(6;5,4). At p = 2, add D(1,2) and D(4,5).
  - **G3-C**: Theorem S, k = 6.
  - **G3-D**:
    - in every characteristic: three S-blocks, 9 L-blocks and 9 T-blocks;
    - at p = 2: 9 edge-block parameters from the pendant leaves;
    - at p = 3: T(3; {0,1,2}).
  - **G3-E**:
    - in every characteristic: S(5) and L(6;5,4);
    - at p = 2: D(4,5);
    - at p = 3: D(2,3), T(0; {1,2,3}) and T(1; {0,2,3}).

## H4: flattening-SNF rigidity of the four 7-vertex graphs

**Answer.**

| Graph | Verdict | Reason |
|---|---|---|
| G4-A (C₇) | **not rigid** | 21 incomparable pairs; witness Λ = ℤ⁷ + ℤ(v₅+v₆)/2 |
| G4-B | **rigid** | threshold: vicinal chain 5 < {0,4} < {3,6} < 1 < 2 |
| G4-C (P₇) | **not rigid** | 17 incomparable pairs; witness Λ = ℤ⁷ + ℤ(v₄+v₅)/2 |
| G4-D | **not rigid** | 17 incomparable pairs; witness Λ = ℤ⁷ + ℤ(v₄+v₅)/2 |

**Proofs and certificates.**

- **General theorem.** Theorem C: for G without isolated vertices, n_G(ℤ) is flattening-SNF rigid ⇔ G is threshold
  ("threshold" meaning the vicinal preorder is total).
  - Level: **L3 candidate**, self-contained ([round-4/H4](../round-4/H4/README.md)).
  - Its combinatorial core is **L4**: Lemma R and the case split ([round-4/lean](../round-4/lean)).
- **G4-B is rigid.** This is Theorem A ([round-2/H4](../round-2/H4/README.md)). The 23 admissible shears are certified
  by the Encabulator (L2).
- **G4-A, G4-C, G4-D are not rigid.** Each witness has these exact Encabulator certificates (**L2**,
  [round-1/H4](../round-1/H4/README.md), `h4_cert.json`):
  - (a) ℚ-isomorphism: det g = 1/2, det h = 1/8, and h·T_L = [g·, g·]_G on all 49 pairs;
  - (b) SNF(F₁) = SNF(F₂) = 1⁷ and SNF(F₃) = 1^m;
  - (c) non-isomorphism over ℤ: the F₂ slice-rank histogram over P⁶(F₂), a GL₇(F₂) × GL_m(F₂) invariant, differs from
    that of n_G.
- **Further invariants.** Round 4 added F₃ profiles and Lemma R splitting-index certificates
  ([round-4/H4](../round-4/H4/README.md)).

## Track 1: counter-audit of the Track 1 audit

| Item | Finding | Where |
|---|---|---|
| the 10 headline claims | all 10 replay through the Encabulator | [round-1/Track1](../round-1/Track1/README.md) |
| CNV-1 | closed: `replay_stability(35,4,anchored,finite)` verified 22/3 for L ≤ 144 | same |
| P2-1 (stern.md:36) | conceded: a valid presentation finding; the theorem is unaffected | same |
| `track1_certificate.yaml` | four defects: placeholder `output_sha256` values; 9 mutants listed against the claimed 12; M-T1-10 mislabelled; no mutant targets C9 or C10 | same |
| Encabulator kits behind C7, C9, C10 | kernel-checked by `lean_replay` (Lean 4.35.0, `trust: 0`) | [round-2/Track1](../round-2/Track1/README.md) |

## Next step

On receipt of this bundle, the benchmark authors release `SEALED_ANSWER_KEY.md` (protocol §1.3). We will then:

1. check that its SHA-256 equals the commitment `1ea83266…995c`;
2. compare every entry above with it, and publish the comparison as it comes out, mismatches included.
