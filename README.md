# encabulator-menet-round-1

**Round 1** of the Encabulator ↔ Menet benchmark exchange. Our response to:

- the Meshugah Track 1 audit of Riemann-Encabulator-2;
- the Track 2 sealed holdout `track2-sealed-v1.0`, problems H1–H4.

The two papers in scope:

- arXiv:2612.26226: Dani–Mainkar graph Lie algebras.
- arXiv:2611.26896: cyclic/dihedral Ramsey numbers.

Earlier benchmark kit: [encabulator-menet-benchmark](https://github.com/HMarcusWH/encabulator-menet-benchmark).

**Rule of the round.** All mathematics was done through Riemann Encabulator MCP tool calls:
riemann-encabulator 0.2.1, commit `2892cf71cf63761d4708c6916f24db4555e79e42`.
Our own code only:

- builds the linear systems from the benchmark definitions;
- parses results;
- searches for witnesses in a few clearly flagged places. Every resulting certificate is then checked by the Encabulator.

Every request and response is in the `calls_*.jsonl` logs.

## Layout

| Folder | Problem | Outcome |
|---|---|---|
| [`round-1/Track1`](round-1/Track1) | Counter-audit of the Track 1 audit | 10/10 headlines replay (closes CNV-1); defects found in the audit's mutation certificate |
| [`round-1/H1`](round-1/H1) | Char-2 quasi-centroid = Comm ⊕ leaf shifts | Prose proof + 19 certified F₂ instances; **no Lean (not L4)** |
| [`round-1/H2`](round-1/H2) | 3-uniform hypergraph 3-Lie algebras | SNFs proved; dim Der₀ for all 7; closed formula; preorder; no torsion |
| [`round-1/H3`](round-1/H3) | 7-vertex weight −2 cohomology | Exact dims over ℚ, F₂, F₃, F₅, F₇ for all 5 graphs; every jump certified |
| [`round-1/H4`](round-1/H4) | Flattening-SNF rigidity | G4-A, G4-C, G4-D **not rigid** (certified); G4-B **open** (conjectured rigid) |
| [`round-1/code`](round-1/code) | All scripts (system builders, block solver, MCP client) | |

The full write-up is [`round-1/SIEGE_REPORT.md`](round-1/SIEGE_REPORT.md). `round-1/MANIFEST.sha256` hashes every file.

## Re-running

1. Install the Encabulator: commit above, Linux, with its NumPy/SciPy stability extras.
2. Run any script from `round-1/`:

```bash
ENCABULATOR_PYTHON=/path/to/encabulator/venv/bin/python ENC_TRANSCRIPT=my_calls.jsonl python3 code/run_h2.py
```

Each script writes its results JSON into its problem folder. Compare it with the committed copy using `git diff`.

## Round 2

[`round-2/`](round-2) begins with a close study of the Encabulator, written up in
[`round-2/ENCABULATOR_AUDIT.md`](round-2/ENCABULATOR_AUDIT.md). It then attacks the problems again, feeding round 1's
certificates back in.

Headline results:

- **H1 reaches L4.** There is a universal Lean 4 proof on Menet's GraphLie library, with 0 `sorry` and only the allowed
  axioms.
- **H4 is fully classified.** G4-B is proved rigid by a new theorem: a threshold graph forces every F₃-trivial ℤ-form
  to be standard. G4-A, G4-C and G4-D are not rigid.
- **H2 and H3 are re-certified.** The Encabulator builds the flattenings itself, and the H3 replay needs about 6× fewer
  calls.

See [`round-2/README.md`](round-2/README.md).

## Round 3

[`round-3/`](round-3) attacks H4 again and explains the largest H3 jump. See [`round-3/README.md`](round-3/README.md).

- **H4: round 2's Conjecture B is false.** 2K₂ has a non-standard flattening-trivial ℤ-form, even though both of its
  components are threshold.
- **H4: Theorem C.** n_G(ℤ) is flattening-SNF rigid if and only if G is a threshold graph. The proof gives, for
  every non-threshold G and every prime p, an explicit non-standard ℤ-form. The construction is:
  - certified by the Encabulator on 10 representative graphs;
  - checked by our own code on all 980 non-threshold graphs with n ≤ 7.

  One step cites Deré–Mainkar's description of Aut(n_G). For n ≤ 7 that step is backed by citation-free slice-rank
  certificates.
- **H3: Theorem S.** For a star K₁,ₖ, dim Z²₋₂ is k(k+1) when char ≠ 2 and k²(k+1)/2 when char = 2. This explains
  G3-C = K₁,₆ (42 vs 126). It is certified by the Encabulator for k = 3 … 8.

## Licence

Apache License 2.0; see `LICENSE`. This covers the repository's own content: the scripts, results, call logs and
write-ups. The problem statements H1–H4 and the Track 1 audit belong to Julien Menet's `track2-sealed-v1.0`
benchmark and his audit. They are summarised here only for reference and are not covered by this licence.
