[↑ Round 2](../README.md) · [Master README](../../README.md)

# H3, round 2: certificate replay

The dimensions are unchanged (`h3_r2.json`):

| Graph | ℚ | F₂ | F₃ | F₅ | F₇ |
|---|---|---|---|---|---|
| G3-A | 0 | 0 | 0 | 0 | 0 |
| G3-B | 4 | **6** | 4 | 4 | 4 |
| G3-C | 42 | **126** | 42 | 42 | 42 |
| G3-D | 21 | **30** | **22** | 21 | 21 |
| G3-E | 2 | **3** | **5** | 2 | 2 |

**How it was rerun.** This run is fed round 1's certificates, so the Encabulator does no new searching:

- **Blocks up to 12×12:** `lattice_smith`, now storing the full certificate.
- **Larger blocks:**
  - one `core_linear` call for the ℚ-rank;
  - an `exact_matrix` determinant for each round-1 minor that is prime to each p;
  - for each jump, the round-1 mod-p kernel, re-checked with `exact_matrix` multiply, plus its rank-p minor.

That took **1,386 calls on two workers** (`calls_h3_r2.jsonl`). Round 1's valid runs took about 7,900. Every block
agrees with round 1.

**Tier:** L2. As in round 1, these are certified exact ranks for the cocycle system that `round-1/code/systems.py`
builds from Definition 4.
