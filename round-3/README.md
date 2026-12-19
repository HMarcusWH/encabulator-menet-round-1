[Master README](../README.md) · [← Round 2](../round-2/README.md) · [Round 4 →](../round-4/README.md)

> **Update (added in round 4).** Round 4 closes the gaps listed below:
>
> - Theorem C no longer depends on a published theorem;
> - its combinatorial core is in Lean;
> - the p = 3 profiles for n ≥ 6 are computed;
> - the aborted run's log is kept.
>
> See [`round-4/`](../round-4/README.md) and the [master README](../README.md).

# Round 3

Round 3 went back to H4 and to the problem that still had unexplained structure, H3.

| Problem | Round 2 | Round 3 |
|---|---|---|
| **H4** | G4-A, G4-C, G4-D not rigid; G4-B rigid (Theorem A). Conjecture B: rigid ⇔ every component threshold | **Conjecture B is false** (2K₂ is a counterexample). **Theorem C:** n_G(ℤ) is flattening-SNF rigid ⇔ G is threshold. Proof in [`H4/README.md`](H4/README.md); Encabulator certificates for 10 representative graphs at p = 2, 3; exhaustive own-code check of all 980 non-threshold graphs with n ≤ 7 |
| **H3** | exact dimensions, re-certified | **Theorem S:** for every star K₁,ₖ, dim Z²₋₂ = k(k+1) when char ≠ 2 and k²(k+1)/2 when char = 2, with only 2-torsion. This explains G3-C (42 → 126). Proof in [`H3/README.md`](H3/README.md); Encabulator-certified for k = 3 … 8 |
| H1, H2, Track 1 | settled in rounds 1–2 | not reopened |

## H4 in one paragraph

The construction behind Theorem C works for every non-threshold graph and every prime p:

- **Rule P.** If two incomparable vertices a, b are adjacent or share a neighbour, then ℤⁿ + ℤ(v_a+v_b)/p is a
  flattening-trivial ℤ-form whose reduction mod p is the graph Lie algebra of a different graph.
- **Rule Q.** Otherwise G is a disjoint union of threshold graphs, and two glue vectors (v_a+v_d)/p and (v_b+v_c)/p
  across two components do the job.

Non-isomorphism comes from Lemma 3: a standard lattice must split along every pair of down-sets of the vicinal
preorder. Lemma 3 cites the automorphism-group description of Deré–Mainkar. It is backed by citation-free slice-rank
certificates for every graph with n ≤ 7. The round-2 screen missed the disconnected cases because it only tried one
glue vector.

## Proof levels

| Result | Level |
|---|---|
| Theorem C | prose proof; Lemma 3 rests on a published theorem; machine-checked for n ≤ 7; Encabulator certificates for representatives |
| Theorem S | prose proof, with an Encabulator certificate for k ≤ 8 and an own-code Smith-form cross-check |

Neither theorem is in Lean.

## Folders

- `H4/`: proof, certificates `h4_r3.json`, exhaustive screen, and the search that found the counterexample.
- `H3/`: proof, certificates `h3_r3_stars.json`, Smith-form cross-check, and family data `families.json`.
- `code/`: every script. `enc.py` is the same MCP client as in rounds 1–2. `h3_r3.py` reuses round 1's builder and
  solver from `../round-1/code`.

`MANIFEST.sha256` hashes every file.

## Re-running

Run these from `round-3/`.

The Encabulator certificates:

```bash
ENCABULATOR_PYTHON=/path/to/venv/bin/python ENC_TRANSCRIPT=calls.jsonl python3 code/h4_r3.py
```

```bash
ENCABULATOR_PYTHON=/path/to/venv/bin/python ENC_TRANSCRIPT=calls.jsonl python3 code/h3_r3.py
```

The own-code checks need no Encabulator:

```bash
python3 code/h4_theoremC_screen.py H4/graphs_le7.json out.json 7 2,3,5
```

```bash
python3 code/h3_snf_check.py
```

`h4_r3.py` takes graph names as arguments to run a subset. We ran it as four parallel subsets and merged the results;
see `H4/README.md`.
