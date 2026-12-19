[Master README](../README.md) · [← Round 3](../round-3/README.md) · [Round 5 →](../round-5/README.md)

> **Update (added in round 5).** The H3 path and complete-graph formulas listed below as "not proved" are now
> corollaries of the round-5 Block Theorem, and the H2 Smith forms are proved in Lean. See [round 5](../round-5/README.md).

# Round 4: closing the gaps

Round 3 ended with a list of honest gaps. Round 4 closes them, and tightens H2 and H3 while it is at it.

| Gap after round 3 | Round 4 |
|---|---|
| Theorem C (H4) relied on a published description of Aut(n_G) (Deré–Mainkar) | **Removed.** Two new lemmas replace it: Lemma 0 (rank formula) and Lemma R (the vicinal down-sets are intrinsic). The proof now needs only that automorphisms preserve rank ad(x). See [`H4/README.md`](H4/README.md) |
| Theorem C's case split cited Chvátal–Hammer and Wolk | **Removed.** A two-line shortest-path argument replaces them (Lemma 4\*) |
| No Lean for rounds 3's theorems | **Lean 4 + Mathlib** proofs of Lemma R, Lemma 4\* and the H2 preorder, with no `sorry` and the standard axioms only. See [`lean/`](lean) |
| Encabulator had not certified the non-isomorphism step without the citation | **Lemma R certified by the Encabulator** on all 10 representative graphs. Round 3's splitting indices are now citation-free certificates |
| F₃ slice-rank profiles missing for n ≥ 6 | **Computed by the Encabulator** for 3K₂, K₃+K₃, G4-A, G4-C and G4-D |
| Round 3's aborted serial run: log not kept | **Kept**: [`H4/round3_aborted_serial_run_calls.jsonl`](H4) |
| Round 2 still stated the refuted Conjecture B | **Erratum banners** added to round 2 and round 3, linking here |
| H2: the formula dim Der₀ = n + #{i ≽ j} had only a sketch | **Full proof written out**; preorder **in Lean**; formula checked on 2,839 hypergraphs. See [`H2/README.md`](H2/README.md) |
| H3: only stars explained | **Support Lemma** (ψ(b;e) lives on ↓b) and **Theorem Z** (trivial preorder ⇒ H²₋₂ = 0 over every field, explaining G3-A = C₇); more families certified. See [`H3/README.md`](H3/README.md) |

## What is still not done

- **Lean coverage.** Lean covers the combinatorial core, not the linear algebra or the lattice arguments:
  - Lemma 0;
  - Lemmas 1, 2 and 3\*;
  - Theorem A;
  - Theorems S and Z.

  These are prose proofs backed by Encabulator certificates and exhaustive own-code checks. A full Lean development
  of graph Lie algebras over ℤ would be a project of its own.
- **H3 path and complete-graph formulas.** These are verified, for paths up to n = 12 and complete graphs up to n = 8,
  but not proved for all n. They go beyond what H3 asked.

## Folders

- **`H4/`:** the self-contained proof of Theorem C, Lemma R certificates, F₃ profiles, own-code screens and logs.
- **`H3/`:** the Support Lemma, Theorem Z, family certificates and the reduced-system check.
- **`H2/`:** the full proof of the Der₀ formula and the formula check.
- **`lean/`:** one Lake project (`Round4`) with `H4Combinatorics.lean` and `H2Preorder.lean`. Run `./build.sh`; it
  pins Mathlib `51e6992e` and Lean v4.33.0-rc2.
- **`code/`:** every script, each with a usage line in its docstring. Run them from `round-4/`.

`MANIFEST.sha256` hashes every file.
