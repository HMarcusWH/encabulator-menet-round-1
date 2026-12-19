[Master README](../README.md) · [← Round 4](../round-4/README.md)

# Round 5: end-to-end closure

Round 4 left three things open:

- H3 was explained for only two of its five graphs;
- the H2 Smith forms had no Lean proof;
- nothing had yet been through a referee pass or the protocol's compliance checks.

Round 5 closes all three and assembles the timestamped submission bundle that the protocol asks for.

| Open after round 4 | Round 5 |
|---|---|
| H3: only G3-A (Theorem Z) and G3-C (Theorem S) explained; paths and complete graphs only observed | **Block Theorem.** dim H²₋₂ is a sum of four kinds of tiny local block, over every field. It gives a **closed formula** for ℚ and every p ≥ 5 (Theorem F), closed edge-block formulas at p = 2 and p = 3 (B2, B3), and **Theorem J**: no graph has a jump at any p ≥ 5. All 25 holdout numbers are now explained block by block, and the path and K_n formulas are proved. See [`H3/`](H3/README.md) |
| H2(1): the universal Smith forms were prose only | **Lean 4 + Mathlib (L4)** for every 3-uniform hypergraph: F₁, F₂, F₃ have Smith form (1^{n≥1}, 0, …) and F₄ has (1^m). Standard axioms only. See [`H2/`](H2/README.md) and [`lean/`](lean) |
| No referee pass on the L3 candidates | **Adversarial self-audit** of every L3 candidate. It found 7 issues, all in write-ups, none changing an answer. The 5 that needed fixing are fixed; the other 2 are statements of scope. See [`audit/REFEREE_PASS.md`](audit/REFEREE_PASS.md) |
| Protocol §1 compliance not shown | Uploaded manifest verified; the three separate logs (Encabulator calls, external steps, `#print axioms`); forbidden-token scan; float audit. See [`audit/`](audit) |
| No submission bundle | **[`SUBMISSION.md`](SUBMISSION.md)**: the answer sheet for H1–H4 and Track 1, with a level and a certificate for every entry |

## Encabulator use in round 5

| Run | Calls | Log |
|---|---|---|
| Every block of the five H3 holdout graphs, over ℚ, F₂, F₃, F₅, F₇ | 540 | [`H3/calls_h3_r5.jsonl`](H3) |
| Referee pass: 14 boundary graphs (H3, each certified twice) and 8 boundary hypergraphs (H2) | 695 | [`audit/calls_boundary.jsonl`](audit) |
| **Total** | **1,235** | |

Each certificate comes from round 1's pipeline:

- `lattice_smith` for blocks up to 12 × 12;
- `core_linear` and `exact_matrix` minors beyond that;
- mod-p kernel certificates for primes the minors leave open.

## Levels after round 5

| Result | Level |
|---|---|
| H1 (decomposition, uniqueness) | L4 (round 2) |
| H2 Smith forms (universal) | **L4** (new) |
| H2 Der₀ formula, no torsion; ≽ a preorder | L3 candidate (torsion step repaired); preorder L4 (round 4) |
| H3 Block Theorem, F, B2, B3, J and corollaries | L3 candidates (new); the 25 numbers L2 twice over |
| H4 Theorem C (rigid ⇔ threshold); Lemma R and case split | L3 candidate; L4 for the combinatorial core (round 4) |

"L3 candidate" means a complete prose proof that has passed our own referee pass. The protocol grants L3 after the
benchmark's own adversarial pass, which has not yet happened.

## What is still not done

- **Lean for the linear algebra.** Lean does not yet cover:
  - the H3 Block Theorem;
  - the H2 Der₀ formula;
  - Lemmas 0–3\* and Theorem A of H4.

  Each would need a Lean model of n_G and of its cochain complexes, over ℤ and over fields. That is a project in its own
  right, measured in weeks rather than hours.
- **The independent audit.** Our referee pass is a self-audit. The protocol's L3 needs the benchmark authors' pass.
- **The sealed answer key.** It has not been released yet. Per protocol §1.3 it is released after this bundle is
  received. We will then check its SHA-256 against the commitment and compare every entry.

## Folders

| Folder | Contents |
|---|---|
| [`H3/`](H3/README.md) | Block Theorem write-up; Encabulator block certificates; exhaustive, closed-form and random checks |
| [`H2/`](H2/README.md) | The Lean Smith-form result and the repaired torsion argument |
| [`lean/`](lean) | Lake project `Round5` (`H2SNF.lean`, `Verify.lean`). Run `./build.sh`; it pins Mathlib `51e6992e` and Lean v4.33.0-rc2 |
| [`audit/`](audit) | Referee pass, boundary certificates, definition-literal rebuild, and the protocol-compliance logs |
| [`code/`](code) | Every script, each with a usage line in its docstring. Run them from `round-5/` |
| [`SUBMISSION.md`](SUBMISSION.md) | The answer sheet |

`MANIFEST.sha256` hashes every file; `TIMESTAMP_UTC` is the time the round was sealed.
