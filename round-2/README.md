[Master README](../README.md) · [← Round 1](../round-1/README.md) · [Round 3 →](../round-3/README.md)

> **Erratum (added in round 4).** The H4 conjecture in the table below ("rigid ⇔ every component is threshold") is
> false. Round 3 refuted it and proved the correct criterion, rigid ⇔ G threshold. See the
> [master README](../README.md).

# Round 2

Round 2 began with a close study of the Encabulator; see [`ENCABULATOR_AUDIT.md`](ENCABULATOR_AUDIT.md). The
problems were then attacked again, reusing round 1's certificates rather than recomputing them.

| Problem | Round 1 | Round 2 |
|---|---|---|
| Track 1 | 10/10 headlines replayed; defects found in the audit's mutation certificate | + kernel-checked `lean_replay` of the Encabulator's stability and spectral Lean groups (supporting evidence, not Lean proofs of Menet's exact statements) |
| **H1** | prose proof + 19 instances (not L4) | **L4: universal Lean 4 proof** on Menet's GraphLie library, with 0 `sorry` and axioms ⊆ {propext, Classical.choice, Quot.sound}, plus K₂/F₂ non-vacuity |
| H2 | dims, SNFs, closed formula, preorder | same answers. The Encabulator now builds all four flattenings itself, and the full Smith certificates are stored |
| H3 | exact dims over ℚ, F₂, F₃, F₅, F₇ | same answers, replayed from round-1 certificates in 1,386 calls (down from about 7,900) |
| **H4** | A, C, D not rigid; **B open** | **B proved rigid.** New theorem: a total vicinal preorder (G threshold) implies every F₃-trivial ℤ-form is standard. Conjecture "rigid ⇔ every component is threshold" holds on all 155 graphs with n ≤ 6 |

H4 is now fully classified: G4-A, G4-C and G4-D are not rigid, and G4-B is rigid.

Folders:

- `Track1/`
- `H1/lean/`: run `./build.sh` to fetch Menet's arXiv ancillary files, check their hashes, build, and print the axiom
  audits.
- `H2/`, `H3/`, `H4/`: results JSON and the Encabulator call log for each problem.
- `code/`: all the scripts.

`MANIFEST.sha256` hashes every file.

To re-run a script, go to `round-2/` and run:

```bash
ENCABULATOR_PYTHON=/path/to/venv/bin/python ENC_TRANSCRIPT=calls.jsonl python3 code/h3_r2.py
```

The round-2 scripts read the round-1 certificates from `../round-1/`.
