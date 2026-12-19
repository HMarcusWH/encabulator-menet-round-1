[↑ Round 1](../README.md) · [Master README](../../README.md)

# Track 1: counter-audit of the audit

Script: `code/t1.py`. Results:

- `t1_results.json`
- `t1_c7a_fix.json`: C7a re-run with the reduced rational 68629/200000.

Calls: `calls_track1.jsonl`.

| Claim | Encabulator | Result |
|---|---|---|
| C1 | `prefix_continuations` | 1860 + 231ℤ; 2091 possible, 1861 impossible |
| C2 | `rule90_intersection([15,23,27])` | {−11,−9,9,11} |
| C3/C4 | `rule90_spectrum` m=5,21,85,73,7,6 | matches the ledger (m=85: {0}∪[3,∞)) |
| C5 | `stern_moments` k=3 | z=2: 3·7^(d−1); z=1: 1,2,10,56,316,… |
| C6 | `graph_stack` w=11 | (199,5,341,199), Z=23 |
| C7 | `spectral_tail_rank` | rank 2 at 0.343145, rank 1 at 0.343146 |
| **C8** | `replay_stability(35,4,anchored,finite)` | **verified 22/3 for L ≤ 144**, closing CNV-1 |
| C10 | `replay_stability` 43/2, 43/3 (best), 14/5 | 2, 5/3, 11 |
| all | `replay_study('kits')` | full replay OK |

**Conceded.** P2-1 (stern.md:36, resolvent order) is a valid presentation finding. The theorem is unaffected.

**Defects in `track1_certificate.yaml`:**

- All `output_sha256` values are placeholders (`000…0001`, …).
- Only 9 mutants are listed (02, 08 and 12 are missing), against the claimed "12/12".
- M-T1-10 is labelled T1-C10 but mutates the Claim 8 constant.
- No mutant targets C9 or C10.
