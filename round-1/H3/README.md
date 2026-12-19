[↑ Round 1](../README.md) · [Master README](../../README.md)

> **Later:** G3-C is explained by Theorem S ([round 3](../../round-3/H3/README.md)), and G3-A by Theorem Z ([round 4](../../round-4/H3/README.md)). All five graphs are explained block by block by the Block Theorem ([round 5](../../round-5/H3/README.md)).

# H3: weight −2 cohomology for the 7-vertex graphs

Scripts: `run_h3.py` (G3-A to D) and `run_h3b.py` (G3-E and exact mod-p resolution).
Results:

- `h3_final.json`: every weight block, with matrices, ranks and certificates;
- `h3_results.json`: intermediate output.

| Graph | ℚ | F₂ | F₃ | F₅ | F₇ |
|---|---|---|---|---|---|
| G3-A (C₇) | 0 | 0 | 0 | 0 | 0 |
| G3-B (P₇) | 4 | **6** | 4 | 4 | 4 |
| G3-C (K₁,₆) | 42 | **126** | 42 | 42 | 42 |
| G3-D | 21 | **30** | **22** | 21 | 21 |
| G3-E | 2 | **3** | **5** | 2 | 2 |

Jumps occur only at p = 2 and p = 3. The weights of the jump blocks are listed under `jumps` in `h3_final.json`.

**How each block was certified:**

- **Blocks up to 12×12:** lattice_smith.
- **Larger blocks:** core_linear rank plus exact_matrix determinants of pivot minors.
- **Mod-p cases the minor gcds left open:**
  - an r×r minor with p ∤ det, giving rank_p ≥ r;
  - kernel vectors with M·K ≡ 0 (mod p) and an identity minor, giving rank_p ≤ r.
  Both are Encabulator calls. The witnesses came from my own F_p elimination (search).

**Cross-check.** A whole-system elimination without the block split agrees on every entry.

**Tier:** L2 for the cocycle system built from Definition 4 by `code/systems.py:ce_weight_minus2`.

**Call logs:**

- `calls_h3_run1_G3A-D.jsonl`
- `calls_h3_run2_aborted_loop_bug.jsonl`: an aborted run in which a folding loop spun on a full-rank 24-column block.
  It was killed, fixed and rerun. No result depends on it.
- `calls_h3_run3_G3E_and_exact_mod2.jsonl`
