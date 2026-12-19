# External steps (protocol section 1.4: log 2 of 3)

The protocol asks for three separate logs:

1. **Encabulator MCP calls.** See [`encabulator_calls_index.txt`](encabulator_calls_index.txt), which points to every
   `calls_*.jsonl` file.
2. **External Lean / Python / SAT steps.** This file.
3. **`#print axioms` output.** See [`axioms_log.txt`](axioms_log.txt).

An *external step* is anything that is not an Encabulator call:

- our own Python;
- Lean builds.

No SAT solver was used anywhere in Track 2.

## What our own Python is allowed to do

| Role | Examples | Level of what it produces |
|---|---|---|
| **Builder.** Turns a holdout definition into an integer matrix or lattice, which is then sent to the Encabulator | `round-1/code/systems.py`, `round-5/code/h3_blocks.py` (as used by `h3_r5_cert.py`) | none by itself; the Encabulator's answer is the certificate (L2) |
| **Bookkeeping.** Slices matrices, parses results, takes gcds of Encabulator determinants | `solve.py`, `resolve.py`, `h4_lib.py` | none by itself |
| **Search / screen.** Finds candidates, which are then certified by the Encabulator | `h4_screen.py`, `h4_uniform.py`, `h4_subspace_screen.py`, `h3_families.py` | L1 |
| **Exact cross-check.** Exact `Fraction` / mod-p linear algebra testing a written proof on many cases | the table below | L1 |

## Exact own-code cross-checks, by round

| Round | Script | What it checks | Output |
|---|---|---|---|
| 2 | `h4_threshold_screen.py` | rigid ⇔ threshold on small graphs (L1 screen) | `round-2/H4/` |
| 3 | `h3_families.py` | H3 dimensions on graph families | `round-3/H3/` |
| 3 | `h3_snf_check.py` | integer SNF of every stored star block | `round-3/H3/` |
| 3 | `h4_theoremC_screen.py`, `h4_uniform.py`, `h4_subspace_screen.py` | Theorem C witnesses on every non-threshold graph with n ≤ 6 or 7 | `round-3/H4/*.log` |
| 4 | `h2_formula_check.py` | Der₀ formula against round 1's system on 2,839 hypergraphs | `round-4/H2/formula_check.json` |
| 4 | `h3_all.py`, `h3_reduced.py`, `h3_checks.py` | Support Lemma (reduced = full) on 155 graphs; Theorem Z; families | `round-4/H3/` |
| 4 | `h4_lemmaR_screen.py` | Lemma 0, Lemma R and the case split on 1,043 graphs | `round-4/H4/` |
| 5 | `h3_block_check.py` | Block Theorem against round 1's full system, all 1,253 graphs with n ≤ 7 | `round-5/H3/block_check.json` |
| 5 | `h3_closed_check.py` | Theorems F, B2 and B3 (pure counting) against block ranks | `round-5/H3/closed_check.json` |
| 5 | `h3_stress.py` | the same on 439 random graphs with n = 8–12, and 19 full systems with n = 8 | `round-5/H3/stress.json` |
| 5 | `audit_literal.py` | H3 and H2 rebuilt directly from Definitions 3–4, with no lemma used, against all answers | `round-5/audit/audit_literal.json` |

## Lean builds

| Round | Project | Build | Axiom report |
|---|---|---|---|
| 2 | `round-2/H1/lean` (H1, quasi-centroid theorem) | `build.sh`: `lake exe cache get && lake build`, then the `Verify*.lean` files | `round-2/H1/lean/build_output.txt` |
| 4 | `round-4/lean` (H2 preorder, H4 Lemma R, case split) | `build.sh` | `round-4/lean/build_output.txt` |
| 5 | `round-5/lean` (H2 flattening Smith forms) | `build.sh` | `round-5/lean/build_output.txt` |

All three pin Mathlib by commit in `lakefile.toml` / `lake-manifest.json`. The round-5 project was rebuilt for this
audit on 2026-12-19; its axiom report was regenerated then.

## Tooling versions

- Python 3, standard library only. Exact arithmetic uses `fractions.Fraction` and modular integers. `networkx` is
  used once, to list the graph atlas; its output is committed as `round-5/H3/atlas_le7.json`.
- Lean toolchain and Mathlib revision: given in each `lean-toolchain` and `lakefile.toml`.
- Encabulator: `riemann-encabulator` 0.2.1, commit 2892cf71cf63761d4708c6916f24db4555e79e42.
