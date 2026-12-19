[Master README](../README.md) · [Round 2 →](../round-2/README.md)

# Round 1: the siege

> **Later rounds.** H1 reached L4 (Lean) in [round 2](../round-2/H1). G4-B was proved rigid in
> [round 2](../round-2/H4), and the general answer (rigid ⇔ threshold) is in [round 3](../round-3/H4) and
> [round 4](../round-4/H4). The H2 formula is proved in full in [round 4](../round-4/H2).

**Round 1** of the Encabulator ↔ Menet benchmark exchange. Our response to:

- the Meshugah Track 1 audit of Riemann-Encabulator-2;
- the Track 2 sealed holdout `track2-sealed-v1.0`, problems H1–H4.

The two papers in scope:

- arXiv:2612.26226: Dani–Mainkar graph Lie algebras.
- arXiv:2611.26896: cyclic/dihedral Ramsey numbers.

Earlier benchmark kit (round 0): [encabulator-menet-benchmark](https://github.com/HMarcusWH/encabulator-menet-benchmark).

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
| [`Track1`](Track1) | Counter-audit of the Track 1 audit | 10/10 headlines replay (closes CNV-1); defects found in the audit's mutation certificate |
| [`H1`](H1) | Char-2 quasi-centroid = Comm ⊕ leaf shifts | Prose proof + 19 certified F₂ instances; **no Lean (not L4)** |
| [`H2`](H2) | 3-uniform hypergraph 3-Lie algebras | SNFs proved; dim Der₀ for all 7; closed formula; preorder; no torsion |
| [`H3`](H3) | 7-vertex weight −2 cohomology | Exact dims over ℚ, F₂, F₃, F₅, F₇ for all 5 graphs; every jump certified |
| [`H4`](H4) | Flattening-SNF rigidity | G4-A, G4-C, G4-D **not rigid** (certified); G4-B **open** (conjectured rigid) |
| [`code`](code) | All scripts (system builders, block solver, MCP client) | |

The full write-up is [`SIEGE_REPORT.md`](SIEGE_REPORT.md). `MANIFEST.sha256` hashes every file.

## Re-running

1. Install the Encabulator: commit above, Linux, with its NumPy/SciPy stability extras.
2. Run any script from this folder:

```bash
ENCABULATOR_PYTHON=/path/to/encabulator/venv/bin/python ENC_TRANSCRIPT=my_calls.jsonl python3 code/run_h2.py
```

Each script writes its results JSON into its problem folder. Compare it with the committed copy using `git diff`.
