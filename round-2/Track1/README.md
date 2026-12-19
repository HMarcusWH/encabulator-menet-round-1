[↑ Round 2](../README.md) · [Master README](../../README.md)

# Track 1, round 2

`lean_replay` compiled the Encabulator's own Lean proof groups in a fresh Lean 4.35.0 process, with
`kernel_checked: true` and `trust: 0`. Results are in `lean_replay_r2.json` and the calls in `calls_track1_r2.jsonl`.

| Group | What it contains |
|---|---|
| `rule14` | 13 stability declarations: `Stability.critical`, `local_global`, `stability_opt`, … |
| `spectral` | `DifferenceGram.overlap_gap`, `DifferenceGram.two_site` |
| `local` | `Stability.coding`, `Stability.budget`, `Stability.cuts`, `Stability.obstruction` |
| `ring` | `Ring.conservation`, `Ring.output`, `Ring.maximality` |
| `composition` | `EncabulatorComposition.noCycles`, `inheritsTransitiveAssumptions`, `conditionalSound` |
| `slot-sum` | `EncabulatorSlotSum.slotSumSound`, `mixFirstSound`, `stateSumSound`, … |

Every audited declaration depends only on propext, Classical.choice and Quot.sound, or on fewer.

**What this does and does not show.**

- These are the Encabulator's internal proofs behind the stability (C9, C10) and spectral (C7) kits.
- They make those kits' foundations kernel-checked.
- They are **not** Lean proofs of Menet's exact headline statements, so the Track 1 verdicts are unchanged from round 1.
