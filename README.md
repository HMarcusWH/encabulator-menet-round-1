# Encabulator ↔ Menet benchmark: rounds 1–5

This repository is our side of a benchmark exchange with Julien Menet. It answers two things:

- **Track 1:** his Meshugah audit of the Riemann Encabulator, an MCP server of exact-mathematics tools.
- **Track 2:** his sealed holdout `track2-sealed-v1.0`, problems **H1–H4**.

The problems come from two papers:

- arXiv:2612.26226, on Dani–Mainkar graph Lie algebras (H1, H3, H4) and their 3-Lie analogues (H2);
- arXiv:2611.26896, on cyclic and dihedral Ramsey numbers.

All five rounds use riemann-encabulator 0.2.1, commit `2892cf71cf63761d4708c6916f24db4555e79e42`. Earlier kit
(round 0, public): [encabulator-menet-benchmark](https://github.com/HMarcusWH/encabulator-menet-benchmark).

## Unsealed results and independent audit

On 20 December 2026 Julien Menet reported that **all four targets matched his sealed key**.
He reviewed the [original submission at f483200](https://github.com/HMarcusWH/encabulator-menet-round-1/blob/f48320035b9a010460fe9bd77fe7e7cb783cfeaa/round-5/SUBMISSION.md)
under MESHUGAH-1.2. The workflow combined Encabulator computations, custom Python, mathematical reasoning and Lean.

| Target | Comparison with the key | Independent checks |
| --- | --- | --- |
| H1 | Universal decomposition and dimension formula agree | Menet rebuilt the Lean decomposition and uniqueness proofs and checked K₂ over F₂. The dimension formula follows as a corollary. |
| H2 | Four Smith forms and 7/7 derivation dimensions agree | Exact integer checks and a prose review of the preorder and torsion argument |
| H3 | 25/25 dimensions agree, including jumps at 2 and 3 | Menet checked the Block Theorem against direct cohomology calculations in 149 graph cases and accepted the proof excluding jumps at primes ≥ 5 at L3. |
| H4 | 4/4 verdicts agree. Only G4-B is rigid. | Menet verified the three witnesses and accepted Theorem C at L3, with additional tests on 24 non-threshold graphs. |

The H4 certificates use different witnesses and contractions from the key. Our histograms count ranks of
adjoint maps for nonzero vertex vectors. The key counts ranks of alternating forms over edge covectors,
including zero. The [certificates](round-1/H4/README.md) establish the same classifications.

**Audit limits.** Menet reported zero P0 or P1 defects and one P2 Windows path issue, corrected in
[the verifier](verify_repo.py). He reviewed the round 4 and 5 Lean sources and axiom logs without a fresh
Mathlib build. He audited the Git commit directly and did not verify separate tarball bytes. His formal
audit status remains incomplete. The mutation checks rejected ten altered claims, including one Lean
mutation. One additional change preserved the measured dimension.

The released key matched the [original SHA-256 commitment](round-5/audit/manifest_check.txt)
`1ea83266762ff09c6df82f125ec7eff18cd6c643be3da28dd3275eb694bc995c`.
If you have the original key, run `python3 verify_repo.py --key /path/to/SEALED_ANSWER_KEY.md`
to check its bytes. The key and external report are separate from the public submission.
All five round directories preserve the submitted files and their historical status labels.

**Track 1.** Menet accepted [all four certificate findings](round-1/Track1/README.md).
The supplied YAML lists nine mutants, uses placeholder digests, assigns M-T1-10 to the wrong claim
and provides no mutant targeting C9 or C10. Its reported 12/12 cannot be established from that file.
Our Linux replay recovered the Rule 35 finite bound of 22/3 through length 144. Menet could not run
that case on Windows. The Stern proof needed a change in the order of the resolvent factors.

## In one minute

- **H1 is settled in Lean.** In characteristic 2 the quasi-centroid is Comm ⊕ leaf shifts, for every finite simple
  graph. The proof is a universal Lean 4 proof on Menet's own library.
- **H4 generalizes to graphs without isolated vertices.** n_G(ℤ) is flattening-SNF rigid **if and only if G is
  a threshold graph**. So G4-B is rigid, and G4-A, G4-C and G4-D are not. Along the way, our own round-2 conjecture
  was refuted by 2K₂.
- **H2 is proved.** The flattening Smith forms are proved in Lean for every hypergraph: (1^{n≥1}, 0, …) for F₁–F₃
  and (1^m) for F₄. dim Der₀ = n + #{(i,j) : i ≠ j, i ≽ j} over every field, with no torsion.
- **H3 is computed exactly and fully explained.** All 25 dimensions are certified. The round-5 **Block Theorem**
  writes dim H²₋₂ of *any* graph as a sum of tiny local blocks. It gives a closed formula over ℚ, and shows jumps
  can only happen at p = 2 and 3. Every holdout number, and every jump, now has a named cause.
- **One idea runs through all of it:** the vicinal preorder w ≼ u ⇔ N(w)∖{u} ⊆ N(u).

## How to read this repository

| If you have | Read |
|---|---|
| 5 minutes | this page, down to "How the mathematics evolved"; then the answer sheet [round-5/SUBMISSION.md](round-5/SUBMISSION.md) |
| 30 minutes | [round-4/H4](round-4/H4/README.md), the full self-contained proof of Theorem C; [round-5/H3](round-5/H3/README.md), the Block Theorem; then the referee pass [round-5/audit/REFEREE_PASS.md](round-5/audit/REFEREE_PASS.md) |
| an afternoon | the rounds in order: [1](round-1/README.md) → [2](round-2/README.md) → [3](round-3/README.md) → [4](round-4/README.md) → [5](round-5/README.md). Each page links to the next |
| a wish to check | `python3 verify_repo.py` (offline integrity), then [Re-running](#re-running) |

Each round is kept as it was written. Statements that a later round superseded carry a banner on their page.

## Theorem index

Proof levels follow Menet's protocol:

| Level | Meaning |
|---|---|
| L4 | universal Lean proof |
| L3 | audited prose proof |
| L2 | certified exact instances |
| L1 | uncertified computation or search |

“L3 candidate” marks a [self-reviewed proof](round-5/audit/REFEREE_PASS.md) without a separate
external grade recorded here. L4 describes formal coverage. See the audit above for independent rebuilds.

| Result | Statement | Evidence | Home |
|---|---|---|---|
| **H1** | char K = 2: φ is a quasi-centroid of n_G ⇔ φ = ψ + (leaf shifts) with ψ commuting; the split is unique | **L4** (Lean 4, 0 `sorry`, standard axioms) | [round-2/H1](round-2/H1/README.md) |
| **H2 SNFs** | for every 3-uniform hypergraph: SNF(F₁) = SNF(F₂) = SNF(F₃) = (1^{n≥1}, 0, …), where n≥1 counts the non-isolated vertices, and SNF(F₄) = (1^m) | **L4** (round 5) + L2 for all 7 | [round-5/H2](round-5/H2/README.md) |
| **H2 Der₀** | dim Der₀ = n + #{(i,j) : i ≠ j, i ≽ j} over every field, where i ≽ j ⇔ every edge e ∋ j with i ∉ e has (e∖{j})∪{i} ∈ E. No torsion over ℤ | L3 (torsion step repaired in round 5); ≽ is a preorder in **L4**; L2 for all 7; L1 on 2,839 hypergraphs | [round-4/H2](round-4/H2/README.md), [round-5/H2](round-5/H2/README.md) |
| **Theorem A** | G has no isolated vertices and is threshold ⇒ every flattening-trivial graded ℤ-form of n_G is standard | L3 + L2 shears | [round-2/H4](round-2/H4/README.md) |
| **2K₂** | counterexample to Conjecture B: threshold components, yet not rigid | L2 | [round-3/H4](round-3/H4/README.md) |
| **Theorem C** | G without isolated vertices: n_G(ℤ) is flattening-SNF rigid ⇔ G is threshold | L3, self-contained; Lemma R and the case split in **L4**; L2 for 10 representatives; L1 for all 980 non-threshold graphs with n ≤ 7 | [round-4/H4](round-4/H4/README.md) |
| **Lemma R** | u ∈ S and ρ(S) ≤ deg u ⇒ S ⊆ ↓u; and ρ(↓u) = deg u, where ρ(S) = \|N[S]\| − c(G[S]) | **L4**; L2 for 10 graphs; L1 for 1,043 graphs | [round-4/H4](round-4/H4/README.md) |
| **Theorem S** | star K₁,ₖ: dim H²₋₂ = k(k+1) if char ≠ 2, and k²(k+1)/2 if char = 2 | L3 candidate (re-derived in round 5 as a corollary of the Block Theorem) + L2 for k = 3 … 8 | [round-3/H3](round-3/H3/README.md) |
| **Support Lemma** | in a weight −2 cocycle, the v_c-coefficient of φ(v_b, e) vanishes unless c ≼ b, and φ on E×E is determined by φ on V×E | L3 candidate; L1: reduced system = full system on all 155 graphs with n ≤ 6 | [round-4/H3](round-4/H3/README.md) |
| **Theorem Z** | G connected, n ≥ 3, trivial vicinal preorder ⇒ H²₋₂ = 0 over every field (covers every C_n with n ≥ 5) | L3 candidate + L2 for C₅–C₉ | [round-4/H3](round-4/H3/README.md) |
| **Block Theorem** | for every graph and field, dim H²₋₂ = Σ edge blocks D + Σ vertex blocks S + leaf blocks L + triangle blocks T, each a tiny explicit system | L3; L2 for every block of the five holdout graphs and 14 boundary graphs; L1 = full system on all 1,253 graphs with n ≤ 7 | [round-5/H3](round-5/H3/README.md) |
| **Theorem F** | closed formula over ℚ and every F_p, p ≥ 5: dim = #{balanced edges} + Σσ(y) + λ + Σ max(0, f − 1) | L3; L1 on 1,252 + 439 graphs | [round-5/H3](round-5/H3/README.md) |
| **Theorems B2, B3** | closed formulas for the edge blocks in characteristics 2 and 3 | L3; L1 on 20,457 edge blocks | [round-5/H3](round-5/H3/README.md) |
| **Theorem J** | for every graph, dim over F_p = dim over ℚ for all p ≥ 5; the jumps at 2 and 3 are named block by block | L3 | [round-5/H3](round-5/H3/README.md) |
| **Families** | paths P_n (n ≥ 5): 4, or 6 in char 2; K_n: n(n+1)/2, except K₃ = 9 and K₄ = 20 in char 3 | L3 candidate (corollaries of the Block Theorem); L2 for P₅, K₃, K₄ | [round-5/H3](round-5/H3/README.md) |

## Final answers to the holdout

| Problem | Answer | Home |
|---|---|---|
| **All, as one answer sheet** | the timestamped submission bundle | [round-5/SUBMISSION.md](round-5/SUBMISSION.md) |
| Track 1 | 10/10 headline claims replay; Rule 35 replayed on Linux, Stern correction accepted, four defects in the audit's mutation certificate | [round-1/Track1](round-1/Track1/README.md), [round-2/Track1](round-2/Track1/README.md) |
| H1 | yes, for every finite simple graph (L4) | [round-2/H1](round-2/H1/README.md) |
| H2 | SNFs as in the index (L4); dim Der₀ = 16, 13, 13, 13, 18, 11, 12 for H2-1 … H2-7, the same in every characteristic, given by the formula above | [round-1/H2](round-1/H2/README.md), [round-4/H2](round-4/H2/README.md), [round-5/H2](round-5/H2/README.md) |
| H3 | the table below | [round-1/H3](round-1/H3/README.md), [round-5/H3](round-5/H3/README.md) |
| H4 | G4-B rigid; G4-A, G4-C, G4-D not rigid | [round-2/H4](round-2/H4/README.md), [round-4/H4](round-4/H4/README.md) |

**H3: dim H²(n_G, n_G)₋₂** (bold = jump relative to ℚ):

| Graph | ℚ | F₂ | F₃ | F₅ | F₇ | Explained by |
|---|---|---|---|---|---|---|
| G3-A (C₇) | 0 | 0 | 0 | 0 | 0 | Theorem Z (round 4): no blocks |
| G3-B (P₇) | 4 | **6** | 4 | 4 | 4 | path corollary (round 5): S(1), S(5), two leaf blocks; at p = 2 the edge blocks D(1,2), D(4,5) |
| G3-C (K₁,₆) | 42 | **126** | 42 | 42 | 42 | Theorem S (round 3; re-derived in round 5) |
| G3-D | 21 | **30** | **22** | 21 | 21 | Block Theorem (round 5): 3 S + 9 L + 9 T blocks; at p = 2, 9 edge-block parameters from the pendant leaves; at p = 3, the triangle block T(3; {0,1,2}) |
| G3-E | 2 | **3** | **5** | 2 | 2 | Block Theorem (round 5): S(5), L(6;5,4); at p = 2, D(4,5); at p = 3, D(2,3), T(0; {1,2,3}), T(1; {0,2,3}) |

## How the mathematics evolved

### Round 1: the siege ([`round-1/`](round-1/README.md), [report](round-1/SIEGE_REPORT.md))

**The rule.** Every piece of mathematics goes through Encabulator tool calls. Our own code only builds the linear
systems, parses the results and, in a few flagged places, searches for witnesses. The Encabulator then checks each
witness.

- **Track 1** ([folder](round-1/Track1)).
  - All 10 headline claims replay, including C8 (CNV-1), which the audit could not run on Windows.
  - We concede P2-1, a presentation slip.
  - We found four defects in the audit's own mutation certificate: placeholder hashes, 9 mutants listed instead of
    the 12 claimed, a mislabelled mutant, and coverage gaps.
- **H1** ([folder](round-1/H1)). A prose proof plus 19 certified F₂ instances. There was no Lean yet, so not L4.
- **H2** ([folder](round-1/H2)).
  - Smith forms of all four flattenings: all 1.
  - dim Der₀ for all 7 hypergraphs, the same in every characteristic.
  - The closed formula n + #{i ≽ j}, with a sketch.
  - ≽ shown to be a preorder, in prose and by a brute force of 150,839 hypergraphs.
- **H3** ([folder](round-1/H3)). The exact dimensions in the table above. Every modular jump is certified, by
  nonzero minors on one side and by mod-p kernels checked by `exact_matrix` on the other.
- **H4** ([folder](round-1/H4)).
  - G4-A, G4-C and G4-D are **not rigid**. Each has an explicit index-2 ℤ-form with trivial flattening SNFs. Its F₂
    slice-rank histogram shows it is not isomorphic to the standard one.
  - G4-B was **open**.

### Round 2: use the Encabulator properly ([`round-2/`](round-2/README.md), [audit](round-2/ENCABULATOR_AUDIT.md))

**What changed.** We studied the server's catalogue, resources and source.

- The server keeps no state between calls, so "learning from previous attempts" means feeding round 1's
  certificates back in.
- The tensors domain builds flattenings natively.

Results:

- **H1 reaches L4** ([folder](round-2/H1)). A universal Lean 4 proof built on Menet's own GraphLie library.
- **H4 classified** ([folder](round-2/H4)).
  - *Theorem A:* if the **vicinal preorder** w ≼ u ⇔ N(w)∖{u} ⊆ N(u) is total (G is threshold), every
    flattening-trivial ℤ-form is standard.
  - G4-B is threshold, so **G4-B is rigid**.
  - *Conjecture B:* "rigid ⇔ every connected component is threshold". This **later turned out to be false**.
- **H2 and H3 re-certified** ([H2](round-2/H2), [H3](round-2/H3)).
  - The Encabulator builds the flattenings itself.
  - The H3 replay from stored certificates takes 1,386 calls instead of about 7,900.
- **Track 1** ([folder](round-2/Track1)). Kernel-checked `lean_replay` of the Encabulator's own Lean groups.

### Round 3: H4 again, and the biggest H3 jump ([`round-3/`](round-3/README.md))

- **Conjecture B refuted** ([H4](round-3/H4/README.md)).
  - 2K₂ (two disjoint edges) has two threshold components, yet it is **not** rigid.
  - The witness is ℤ⁴ + ℤ(v₀+v₃)/2 + ℤ(v₁+v₂)/2. It needs two glue vectors, and round 2's screen tried only one.
- **Theorem C: n_G(ℤ) is rigid ⇔ G is threshold.** For every non-threshold G and every prime p there is an
  explicit non-standard flattening-trivial ℤ-form:
  - rule P: ℤⁿ + ℤ(v_a+v_b)/p, for an incomparable pair (a, b);
  - rule Q: two glue vectors across components.

  Checks:

  - The Encabulator certified 10 representative graphs at p = 2, 3.
  - Our own code checked all 980 non-threshold graphs with n ≤ 7.

  Two steps still leaned on the literature:

  - non-isomorphism cited Deré–Mainkar's description of Aut(n_G);
  - the case split cited classical threshold-graph theory.
- **Theorem S** ([H3](round-3/H3/README.md)).
  - For the star K₁,ₖ, dim H²₋₂ is k(k+1) in characteristic ≠ 2 and k²(k+1)/2 in characteristic 2.
  - This explains G3-C = K₁,₆ (42 → 126).
  - Encabulator-certified for k = 3 … 8.

### Round 4: close the gaps ([`round-4/`](round-4/README.md))

- **Theorem C made self-contained** ([H4](round-4/H4/README.md)).
  - *Lemma 0:* rank ad(x) = |N[S]| − c(G[S]) for x supported on S.
  - *Lemma R:* ↓u is the unique component of the rank locus {rank ad ≤ deg u} through v_u.

  Together these show the down-sets are intrinsic: every automorphism must respect them. So non-isomorphism no
  longer needs a description of Aut(n_G). The case split is now a short shortest-path argument.

  Checks:

  - **Lean 4 + Mathlib** ([lean](round-4/lean)): Lemma R and the case split.
  - **Encabulator:** Lemma R on all 10 representatives, and the missing F₃ slice-rank profiles for n ≥ 6.
  - **Own code:** the rank formula, Lemma R and the case split on all 1,043 graphs with n ≤ 7.
- **H2 closed** ([H2](round-4/H2/README.md)).
  - The Der₀ formula is proved block by block over the torus weights, with no torsion. (Round 4 argued the torsion
    step from the ±1 coefficients alone, which is not enough. Round 5 repaired it.)
  - The preorder is proved in **Lean**.
  - The formula is checked on 2,839 hypergraphs.
- **H3 extended** ([H3](round-4/H3/README.md)).
  - *Support Lemma:* the cocycle component ψ(b; e) lives on ↓b, and χ is determined by ψ.
  - *Theorem Z:* a connected graph (n ≥ 3) with trivial vicinal preorder has H²₋₂ = 0 over every field. This
    explains G3-A = C₇.
  - The Encabulator certified C₅, C₆, C₈, C₉, P₈ and P₉.
- **Housekeeping.**
  - Erratum banners in rounds 2 and 3.
  - Round 3's aborted run log is now kept.
  - This master README.

### Round 5: end-to-end closure ([`round-5/`](round-5/README.md))

- **H3 explained for every graph** ([H3](round-5/H3/README.md)).
  - *Block Theorem:* the ℤ^V multigrading splits the cocycle space into four kinds of local block. These are edge
    blocks D(u,w), vertex blocks S(y), leaf blocks L(c;x,y) and triangle blocks T(c;T).
  - *Theorem F:* a closed counting formula over ℚ and every p ≥ 5.
  - *Theorems B2 and B3:* closed formulas for the edge blocks at p = 2 and p = 3.
  - *Theorem J:* no graph ever jumps at p ≥ 5.
  - Paths, complete graphs, stars and the trivial-preorder case all follow. All 25 holdout numbers are explained.

  Checks:

  - **Encabulator:** every block of the five holdout graphs (540 calls).
  - **Own code:** blocks = full system on all 1,253 graphs with n ≤ 7, and closed forms = blocks on 439 random graphs
    with n = 8–12.
- **H2(1) in Lean** ([H2](round-5/H2/README.md), [lean](round-5/lean)). The Smith forms of all four flattenings,
  for every 3-uniform hypergraph, in Lean 4 + Mathlib with the standard axioms only.
- **Referee pass and protocol compliance** ([audit](round-5/audit)).
  - *Adversarial self-audit* of every L3 candidate: each step re-derived by hand from the holdout's definitions.
  - *Definition-literal rebuild* of H2 and H3, using none of our lemmas.
  - *Encabulator certificates* on 22 boundary instances (695 calls).
  - *Findings:* 7, all in write-ups, none changing an answer. The 5 that needed fixing are fixed; the other 2 are
    statements of scope.
  - *Protocol §1:* manifest verified; three separate logs; forbidden-token scan clean; float audit clean.
- **Submission bundle:** [SUBMISSION.md](round-5/SUBMISSION.md).

### The H4 thread at a glance

| Round | State of H4 |
|---|---|
| 1 | G4-A, G4-C, G4-D non-rigid (certified); G4-B open |
| 2 | Theorem A (threshold ⇒ rigid), so G4-B is rigid. Conjecture B: components threshold ⇔ rigid |
| 3 | Conjecture B **false** (2K₂). Theorem C: rigid ⇔ threshold, with two cited steps |
| 4 | Theorem C self-contained; its combinatorial core in Lean; every representative certified by the Encabulator |
| 5 | referee pass: every step of Lemmas 0–4\*, 1–2 and Theorem A re-derived; no gap found |

### The idea that ties it together

The vicinal preorder w ≼ u ⇔ N(w)∖{u} ⊆ N(u) appears in every problem:

- it decides which shears are automorphisms (H4, Theorem A);
- it marks where ℤ-forms can be glued (H4, Theorem C);
- it bounds the support of weight −2 cocycles (H3, Support Lemma and Theorem Z), and it decides which local blocks
  of H3 are non-zero (the Block Theorem);
- its hypergraph version counts Der₀ (H2).

## What is not done

- **Lean coverage.** Lean covers:
  - H1 decomposition and uniqueness, with the dimension formula deduced on paper,
  - the H2 Smith forms in full;
  - the combinatorial cores of H4 and of the H2 formula.

  It does not cover the linear algebra and lattice arguments:
  - the H3 Block Theorem;
  - the H2 Der₀ formula;
  - Lemmas 0–3\* and Theorem A of H4.

  Each would need a Lean model of n_G and its cochains over ℤ and over fields. Menet reviewed these arguments as prose proofs. Their full formalization remains open.

## Integrity checks

Round 5's closing pass (2026-12-19):

| Check | Result |
|---|---|
| `python3 verify_repo.py` from a fresh clone: links, JSON and JSONL validity, script syntax, all five manifests | OK |
| Uploaded `MANIFEST.sha256` (protocol §1.1) | both digests match |
| Lean: rounds 2, 4 and 5; `#print axioms` for 62 declarations | only `propext`, `Classical.choice`, `Quot.sound` (or subsets); no `sorryAx` |
| Forbidden tokens (`sorry`, `admit`, `native_decide`, `unsafe`, `partial`, `implemented_by`, axioms, …) in all 11 Lean files | none |
| Floating point in exact claims | none (every division site checked) |
| Round-5 own-code checks rerun from `round-5/` | identical to the committed JSON |
| Earlier rounds (round 4's pass): round-4 Lean rebuilt from clean; own-code checks; live Encabulator replay of Lemma R for 2K₂ and P₄ | identical |

## Layout

| Folder | Contents |
|---|---|
| [`round-1/`](round-1/README.md) | Track 1 counter-audit; H1–H4 first pass; `code/` (system builders, block solver, MCP client) |
| [`round-2/`](round-2/README.md) | Encabulator audit; H1 Lean (L4); H4 Theorem A; certificate replays |
| [`round-3/`](round-3/README.md) | H4: 2K₂ counterexample and Theorem C; H3: Theorem S |
| [`round-4/`](round-4/README.md) | Self-contained Theorem C; Lean for H4 and H2; full H2 proof; H3 Support Lemma and Theorem Z |
| [`round-5/`](round-5/README.md) | H3 Block Theorem and closed formulas; H2 Smith forms in Lean; referee pass and protocol compliance; the submission bundle |

Each round folder has:

- a README;
- results JSON;
- the full Encabulator call logs (`calls_*.jsonl`, every request and response);
- its scripts in `code/`;
- a `MANIFEST.sha256` and a `TIMESTAMP_UTC`.

### Encabulator request counts

The following recount supersedes the original 38,166 figure in the
[sealed index](round-5/audit/encabulator_calls_index.txt). Each `tools/call` request counts once,
including retries and error responses. “Aborted” covers filenames containing `_aborted_` and the
`failed_first_profile_attempt` directory. “Other” counts handshakes and non-tool methods.
The round is the archive location, so round 4 includes an aborted round 3 run.

| Archive | Regular tool requests | Aborted tool requests | All tool requests | Other | JSONL records |
| --- | ---: | ---: | ---: | ---: | ---: |
| round-1 | 9,524 | 6,260 | 15,784 | 28 | 15,812 |
| round-2 | 2,179 | 0 | 2,179 | 30 | 2,209 |
| round-3 | 6,127 | 0 | 6,127 | 5 | 6,132 |
| round-4 | 12,770 | 1,987 | 14,757 | 14 | 14,771 |
| round-5 | 1,235 | 0 | 1,235 | 2 | 1,237 |
| Total | 31,835 | 8,247 | 40,082 | 79 | 40,161 |

`python3 verify_repo.py` recounts the methods and checks this table against the logs.
On Windows, use a fresh checkout to preserve the original line endings of the five rounds.

## Re-running

1. Install the Encabulator: commit above, on Linux.
2. Run a round's scripts from inside that round's folder:

```bash
ENCABULATOR_PYTHON=/path/to/encabulator/venv/bin/python ENC_TRANSCRIPT=my_calls.jsonl python3 code/<script>.py
```

Each script's docstring gives its arguments.

**Offline check.** `python3 verify_repo.py` needs only the standard library. It checks every link, every JSON and
JSONL file, script syntax, and each round's `MANIFEST.sha256`.

**Lean.**

- [`round-2/H1/lean/build.sh`](round-2/H1/lean) fetches Menet's arXiv ancillary files and builds H1.
- [`round-4/lean/build.sh`](round-4/lean) builds the round-4 proofs against a pinned Mathlib.
- [`round-5/lean/build.sh`](round-5/lean) builds the H2 Smith-form proofs against the same pinned Mathlib.

## Licence

Apache License 2.0; see [`LICENSE`](LICENSE). This covers the repository's own content: the scripts, results, call
logs and write-ups. The problem statements H1–H4 and the Track 1 audit belong to Julien Menet's
`track2-sealed-v1.0` benchmark and his audit. They are summarised here only for reference and are not covered by this
licence.
