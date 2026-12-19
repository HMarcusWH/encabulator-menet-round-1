# Encabulator ↔ Menet benchmark: rounds 1–4

This repository is our side of a benchmark exchange with Julien Menet. It answers two things:

- **Track 1:** his Meshugah audit of the Riemann Encabulator, an MCP server of exact-mathematics tools.
- **Track 2:** his sealed holdout `track2-sealed-v1.0`, problems **H1–H4**.

The problems come from two papers:

- arXiv:2612.26226, on Dani–Mainkar graph Lie algebras (H1, H3, H4) and their 3-Lie analogues (H2);
- arXiv:2611.26896, on cyclic and dihedral Ramsey numbers.

All four rounds use riemann-encabulator 0.2.1, commit `2892cf71cf63761d4708c6916f24db4555e79e42`. Earlier kit
(round 0, public): [encabulator-menet-benchmark](https://github.com/HMarcusWH/encabulator-menet-benchmark).

## In one minute

- **H1 is settled in Lean.** In characteristic 2 the quasi-centroid is Comm ⊕ leaf shifts, for every finite simple
  graph. The proof is a universal Lean 4 proof on Menet's own library.
- **H4 is solved in general, not just for the four instances.** n_G(ℤ) is flattening-SNF rigid **if and only if G is
  a threshold graph**. So G4-B is rigid, and G4-A, G4-C and G4-D are not. Along the way, our own round-2 conjecture
  was refuted by 2K₂.
- **H2 is proved.** All flattening SNFs are 1, and dim Der₀ = n + #{(i,j) : i ≠ j, i ≽ j} over every field.
- **H3 is computed exactly and partly explained.** All 25 dimensions are certified. The F₂ jump for the star G3-C
  (42 → 126) and the zero for the cycle G3-A are now theorems.
- **Track 1 replays.** All 10 headline claims of the audit reproduce. We also report defects in the audit's own
  mutation certificate.
- **One idea runs through all of it:** the vicinal preorder w ≼ u ⇔ N(w)∖{u} ⊆ N(u).

## How to read this repository

| If you have | Read |
|---|---|
| 5 minutes | this page, down to "How the mathematics evolved" |
| 30 minutes | [round-4/H4](round-4/H4/README.md), the full self-contained proof of Theorem C; then [round-4/H3](round-4/H3/README.md) and [round-4/H2](round-4/H2/README.md) |
| an afternoon | the rounds in order: [1](round-1/README.md) → [2](round-2/README.md) → [3](round-3/README.md) → [4](round-4/README.md). Each page links to the next |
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

"L3 candidate" means a complete prose proof that has not yet been through the protocol's audit.

| Result | Statement | Evidence | Home |
|---|---|---|---|
| **H1** | char K = 2: φ is a quasi-centroid of n_G ⇔ φ = ψ + (leaf shifts) with ψ commuting; the split is unique | **L4** (Lean 4, 0 `sorry`, standard axioms) | [round-2/H1](round-2/H1/README.md) |
| **H2 SNFs** | every flattening of the 3-Lie structure tensor has Smith form 1^m | L3 candidate + L2 for all 7 | [round-1/H2](round-1/H2/README.md) |
| **H2 Der₀** | dim Der₀ = n + #{(i,j) : i ≠ j, i ≽ j} over every field, where i ≽ j ⇔ every edge e ∋ j with i ∉ e has (e∖{j})∪{i} ∈ E. No torsion over ℤ | L3 candidate; ≽ is a preorder in **L4**; L2 for all 7; L1 on 2,839 hypergraphs | [round-4/H2](round-4/H2/README.md) |
| **Theorem A** | G has no isolated vertices and is threshold ⇒ every flattening-trivial graded ℤ-form of n_G is standard | L3 candidate + L2 shears | [round-2/H4](round-2/H4/README.md) |
| **2K₂** | counterexample to Conjecture B: threshold components, yet not rigid | L2 | [round-3/H4](round-3/H4/README.md) |
| **Theorem C** | G without isolated vertices: n_G(ℤ) is flattening-SNF rigid ⇔ G is threshold | L3 candidate, self-contained; Lemma R and the case split in **L4**; L2 for 10 representatives; L1 for all 980 non-threshold graphs with n ≤ 7 | [round-4/H4](round-4/H4/README.md) |
| **Lemma R** | u ∈ S and ρ(S) ≤ deg u ⇒ S ⊆ ↓u; and ρ(↓u) = deg u, where ρ(S) = \|N[S]\| − c(G[S]) | **L4**; L2 for 10 graphs; L1 for 1,043 graphs | [round-4/H4](round-4/H4/README.md) |
| **Theorem S** | star K₁,ₖ: dim H²₋₂ = k(k+1) if char ≠ 2, and k²(k+1)/2 if char = 2 | L3 candidate + L2 for k = 3 … 8 | [round-3/H3](round-3/H3/README.md) |
| **Support Lemma** | in a weight −2 cocycle, the v_c-coefficient of φ(v_b, e) vanishes unless c ≼ b, and φ on E×E is determined by φ on V×E | L3 candidate; L1: reduced system = full system on all 155 graphs with n ≤ 6 | [round-4/H3](round-4/H3/README.md) |
| **Theorem Z** | G connected, n ≥ 3, trivial vicinal preorder ⇒ H²₋₂ = 0 over every field (covers every C_n with n ≥ 5) | L3 candidate + L2 for C₅–C₉ | [round-4/H3](round-4/H3/README.md) |

## Final answers to the holdout

| Problem | Answer | Home |
|---|---|---|
| Track 1 | 10/10 headline claims replay; CNV-1 closed; P2-1 conceded; four defects in the audit's mutation certificate | [round-1/Track1](round-1/Track1/README.md), [round-2/Track1](round-2/Track1/README.md) |
| H1 | yes, for every finite simple graph (L4) | [round-2/H1](round-2/H1/README.md) |
| H2 | all SNFs 1; dim Der₀ for all 7 instances, the same in every characteristic, given by the formula above | [round-1/H2](round-1/H2/README.md), [round-4/H2](round-4/H2/README.md) |
| H3 | the table below | [round-1/H3](round-1/H3/README.md) |
| H4 | G4-B rigid; G4-A, G4-C, G4-D not rigid | [round-2/H4](round-2/H4/README.md), [round-4/H4](round-4/H4/README.md) |

**H3: dim H²(n_G, n_G)₋₂** (bold = jump relative to ℚ):

| Graph | ℚ | F₂ | F₃ | F₅ | F₇ | Explained by |
|---|---|---|---|---|---|---|
| G3-A (C₇) | 0 | 0 | 0 | 0 | 0 | Theorem Z (round 4) |
| G3-B (P₇) | 4 | **6** | 4 | 4 | 4 | path pattern, verified up to P₁₂, not proved |
| G3-C (K₁,₆) | 42 | **126** | 42 | 42 | 42 | Theorem S (round 3) |
| G3-D | 21 | **30** | **22** | 21 | 21 | certified only |
| G3-E | 2 | **3** | **5** | 2 | 2 | certified only |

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
  - The Der₀ formula is proved block by block over the torus weights. Every coefficient is ±1, so there is no
    torsion.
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

### The H4 thread at a glance

| Round | State of H4 |
|---|---|
| 1 | G4-A, G4-C, G4-D non-rigid (certified); G4-B open |
| 2 | Theorem A (threshold ⇒ rigid), so G4-B is rigid. Conjecture B: components threshold ⇔ rigid |
| 3 | Conjecture B **false** (2K₂). Theorem C: rigid ⇔ threshold, with two cited steps |
| 4 | Theorem C self-contained; its combinatorial core in Lean; every representative certified by the Encabulator |

### The idea that ties it together

The vicinal preorder w ≼ u ⇔ N(w)∖{u} ⊆ N(u) appears in every problem:

- it decides which shears are automorphisms (H4, Theorem A);
- it marks where ℤ-forms can be glued (H4, Theorem C);
- it bounds the support of weight −2 cocycles (H3, Support Lemma and Theorem Z);
- its hypergraph version counts Der₀ (H2).

## What is not done

- **Lean coverage.** Lean covers H1 in full and the combinatorial cores of H4 and H2. It does not cover:
  - the lattice and linear-algebra steps of Theorem C;
  - Theorem A;
  - H3's Theorems S and Z.

  These are prose proofs with Encabulator certificates and exhaustive small-case checks.
- **H3 family formulas.**
  - Paths: for n ≥ 5, 4 in characteristic ≠ 2 and 6 in characteristic 2, verified up to P₁₂.
  - Complete graphs: F₃ jumps only for K₃ and K₄, verified up to K₈.

  Both are verified, not proved. G3-D and G3-E are certified but not explained by a theorem. The holdout answers do
  not depend on any of this.

## Integrity checks

The final end-to-end pass (2026-12-19) ran from a fresh clone:

| Check | Result |
|---|---|
| `python3 verify_repo.py`: links, JSON and JSONL validity, script syntax, all four manifests | OK |
| Round-4 Lean, rebuilt from clean against the pinned Mathlib; `Verify.lean` axiom report | builds; 0 `sorry`; only `propext`, `Classical.choice`, `Quot.sound` |
| Own-code checks rerun: H2 formula (2,839), H4 Lemma R and case-split screen (1,043 graphs), H3 reduced = full (155), H3 families | identical to the committed JSON and text |
| Live Encabulator replay of the Lemma R certificates for 2K₂ and P₄ | identical to the committed results |

## Layout

| Folder | Contents |
|---|---|
| [`round-1/`](round-1/README.md) | Track 1 counter-audit; H1–H4 first pass; `code/` (system builders, block solver, MCP client) |
| [`round-2/`](round-2/README.md) | Encabulator audit; H1 Lean (L4); H4 Theorem A; certificate replays |
| [`round-3/`](round-3/README.md) | H4: 2K₂ counterexample and Theorem C; H3: Theorem S |
| [`round-4/`](round-4/README.md) | Self-contained Theorem C; Lean for H4 and H2; full H2 proof; H3 Support Lemma and Theorem Z |

Each round folder has:

- a README;
- results JSON;
- the full Encabulator call logs (`calls_*.jsonl`, every request and response);
- its scripts in `code/`;
- a `MANIFEST.sha256` and a `TIMESTAMP_UTC`.

**Encabulator calls logged:**

| Round | Calls |
|---|---|
| 1 | 15,812 |
| 2 | 2,209 |
| 3 | 6,132 |
| 4 | 12,778 (plus 608 in a failed first attempt, kept) |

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

## Licence

Apache License 2.0; see [`LICENSE`](LICENSE). This covers the repository's own content: the scripts, results, call
logs and write-ups. The problem statements H1–H4 and the Track 1 audit belong to Julien Menet's
`track2-sealed-v1.0` benchmark and his audit. They are summarised here only for reference and are not covered by this
licence.
