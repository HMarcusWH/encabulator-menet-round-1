[↑ Round 5](../README.md) · [Master README](../../README.md)

# Referee pass on every L3 candidate (round 5)

**What this is.** This is a self-audit, run in the adversarial style of the protocol. It is **not** the independent
MESHUGAH-1.2 referee pass: that one belongs to the benchmark's authors. The aim is to give that pass as little to find
as possible, and to say plainly what we found.

**Method.** We used four approaches on each claim.

1. **Line-by-line re-derivation by hand.** Every equation, case split and inequality was redone from the holdout's
   Definitions 1–5, not from our earlier write-ups.
2. **The boundary cases.** The holdout names these explicitly ("K₀, K₁, K₂, isolated vertices, disconnected
   graphs"). We also checked characteristics 2 and 3, and m = 0.
3. **A definition-literal rebuild.** `code/audit_literal.py` builds H² and Der₀ directly from Definitions 3 and 4,
   with no lemma of ours. We compared its ranks with every answer. Results: [`audit_literal.json`](audit_literal.json).
4. **Encabulator certificates on boundary instances.** Each H3 instance was certified twice, once as the full cocycle
   system and once through the round-5 blocks. Each H2 instance was certified on round 1's Der₀ system. All were
   compared with the formulas, with the definition-literal rank and with values derived by hand. Results:
   [`boundary_cert.json`](boundary_cert.json); call log [`calls_boundary.jsonl`](calls_boundary.jsonl) (695 calls).

## Verdicts

| Claim | Home | Re-derived | Boundary | Findings | Verdict |
|---|---|---|---|---|---|
| **H1** decomposition, uniqueness, K₂/F₂ | [round-2/H1](../../round-2/H1/README.md) | Lean statements read against Definition 2 | K₀, K₁, K₂ are inside the universal Lean statement | Part (2), the dimension formula, is a one-line consequence and not a Lean statement (finding 7) | **L4** for (1); (2) is a one-line corollary |
| **H2 SNFs** | [round-5/lean](../lean/Round5/H2SNF.lean) | Lean definitions read against Definition 3 | m = 0 and isolated vertices are inside the universal statement | the master README said "1^m" for all four (finding 5) | **L4** |
| **H2 Der₀ formula, no torsion** | [round-4/H2](../../round-4/H2/README.md), [round-5/H2](../H2/README.md) | every weight block | n = 0, m = 0, isolated vertices, complete K₅⁽³⁾ | one invalid inference in the torsion step (finding 4) | **L3 candidate**, gap closed |
| **Theorem A** (threshold ⇒ rigid) | [round-2/H4](../../round-2/H4/README.md) | steps 1–5 | – | none | **L3 candidate** |
| **Theorem C** (rigid ⇔ threshold) | [round-4/H4](../../round-4/H4/README.md), with round-3 Lemmas 1–2 | Lemmas 0, R, 1, 2, 3\*, 4\* and both cases | 2K₂ (disconnected), connected non-threshold | "threshold" is used in the sense "vicinal preorder total" (finding 6) | **L3 candidate** |
| **H3 Block Theorem B** | [round-5/H3](../H3/README.md) §1–§4 | §1 reduction, Lemma 1, every coefficient of Lemma 2, every table of §4 | K₁, K₂, K₂+K₁, K₂+2K₁, 2K₂, P₃, P₄, C₄, K₁,₃, K₃, K₄, K₃+K₁ | Lemma 2 was a sketch (finding 1); λ omitted isolated vertices (finding 2); B3 left edge types unargued (finding 3) | **L3 candidate**, gaps closed |
| **H3 Theorems F, B2, B3, J** | [round-5/H3](../H3/README.md) §4–§5 | every vertex class and edge type, chars 2 and 3 | as above | as above | **L3 candidate** |
| **Corollaries** S (stars), Z (trivial preorder), paths, K_n | [round-5/H3](../H3/README.md) §6 | every block count | P₅, C₅, K₁,₃, K₃, K₄ certified | none | **L3 candidate** |
| **Support Lemma** (round 4) | = round-5/H3 §1 | (V,V,E) disjoint-support argument; converse | – | none | **L3 candidate** |

## Findings

1. **H3 Lemma 2 was a sketch.**
   - *Problem.* The round-5 write-up derived one coefficient ("sample coefficient") and said the rest "are computed the
     same way". A referee would reject that.
   - *Fix.* [H3/README.md §3](../H3/README.md) now has the full derivation:
     - the coefficient formula for χ;
     - for each of the four block types, the multiset condition that picks out its equations;
     - every resulting coefficient.
   - *Outcome.* Every equation of the original table survived, unchanged.
2. **λ omitted isolated vertices.**
   - *Problem.* The closed form for λ was stated "with no isolated vertices". An isolated c satisfies N(c) = ∅ ⊆ {x}, so
     it contributes one leaf block per ordered edge, 2m in all.
   - *Fix.* The formula now includes this term.
   - *Effect.* None on the checks: the code always counted these blocks, and the check that covers them ran on graphs
     with isolated vertices. K₂+K₁ = 5 and K₂+2K₁ = 7, as the Encabulator certifies.
3. **B3 left the unlisted edge types unargued.**
   - *Fix.* The proof now says why every other edge type either cannot occur, by the structural facts, or appears only
     when t = 0 is already forced.
   - *Side observation.* Two rows of the B3 table (W⁺–C⁺⁻, U⁺–C⁻⁺) describe edges that cannot occur. This is harmless,
     and is now said.
4. **H2: an invalid inference in the torsion step.**
   - *Problem.* Round 4 wrote "every coefficient used is ±1, so the Smith entries are all 1". That does not follow in
     general: [[1, 1], [1, −1]] has Smith form (1, 2).
   - *Why the conclusion is still true.* In every weight block:
     - each B-unknown appears in exactly one equation, with coefficient ±1;
     - each equation contains at most one B-unknown;
     - the equations with no B-unknown are single ±A_ij.

     Column operations with the B-columns clear the A-entries of the B-rows, so the block is equivalent to a signed
     partial identity.
   - *Fix.* The corrected argument is in [round-5/H2](../H2/README.md).
5. **H2 SNFs: imprecise summary.**
   - *Problem.* The master README said every flattening has Smith form 1^m. The correct statement, now proved in Lean:
     - F₁, F₂ and F₃ have exactly n_{≥1} unit invariant factors (the number of non-isolated vertices), padded with
       zeros;
     - F₄ has m unit invariant factors.
   - *Fix.* Corrected.
6. **Theorem C: the word "threshold".**
   - *Usage.* Rounds 2–4 use "G is threshold" to mean "the vicinal preorder is total". The holdout does not define the
     word.
   - *Classical fact.* For finite graphs this is the same as being built by repeatedly adding an isolated or a dominating
     vertex (Chvátal–Hammer).
   - *Effect.* None of the H4 answers uses that equivalence. G4-B is checked to have a total preorder directly, and
     G4-A, G4-C and G4-D have explicit incomparable pairs.
7. **H1 part (2) is not a separate Lean statement.**
   - *Why.* The round-2 Lean development is Mathlib-free and has no dimension theory.
   - *What Lean does prove.* The map Comm × K^{leaves} → QCent, (ψ, c) ↦ ψ + Σ c_w E_{w,u}, is onto in characteristic
     2 (`isQuasiCentroid_iff_comm_add_leaf`) and one-to-one in any characteristic (`comm_add_leaf_unique`).
   - *The rest.* The dimension formula follows in one line. We record this as a corollary, not as a Lean theorem.

Findings 1–5 are fixed in round 5. Findings 6 and 7 are statements of scope. No finding changes any answer.

## Boundary instances certified by the Encabulator

Every row agrees four ways: Encabulator on the full system, Encabulator on the blocks, the definition-literal own-code
rank, and the closed formula F (ℚ, F₅, F₇). Rows with a hand value agree with it too.

H3, dim H²₋₂ over ℚ / F₂ / F₃ / F₅ / F₇:

| Graph | Dimensions | Hand value from |
|---|---|---|
| K₁ | 0 / 0 / 0 / 0 / 0 | n = 1, no unknowns |
| K₂ | 3 / 3 / 3 / 3 / 3 | K_n corollary, n(n+1)/2 |
| K₂ + K₁ | 5 / 5 / 5 / 5 / 5 | δ = 1, σ = 2, λ = 2 (isolated vertex, finding 2) |
| K₂ + 2K₁ | 7 / 7 / 7 / 7 / 7 | δ = 1, σ = 2, λ = 4 |
| P₃ = K₁,₂ | 6 / 6 / 6 / 6 / 6 | Theorem S, k = 2: k(k+1) = k²(k+1)/2 = 6 |
| P₄ | 5 / 6 / 5 / 5 / 5 | (closed formula) |
| 2K₂ | 6 / 6 / 6 / 6 / 6 | (closed formula) |
| K₃ | 6 / 6 / **9** / 6 / 6 | K_n corollary |
| K₄ | 10 / 10 / **20** / 10 / 10 | K_n corollary |
| C₄ | 4 / 4 / 4 / 4 / 4 | (closed formula) |
| K₁,₃ | 12 / **18** / 12 / 12 / 12 | Theorem S, k = 3 |
| P₅ | 4 / **6** / 4 / 4 / 4 | path corollary |
| C₅ | 0 / 0 / 0 / 0 / 0 | Theorem Z |
| K₃ + K₁ | 14 / 14 / **17** / 14 / 14 | K₃ (6, or 9 at p = 3) + λ = 2m = 6 + τ(isolated; {0,1,2}) = 2 (three singleton classes) |

H2, dim Der₀ over every field:

| Hypergraph | n | dim | Formula |
|---|---|---|---|
| empty | 0 | 0 | 0 |
| no edges | 1 | 1 | 1 |
| no edges | 3 | 9 | n² |
| one edge | 3 | 9 | 3 + 6 |
| one edge + isolated vertex | 4 | 13 | 4 + 9 |
| two edges sharing a pair | 4 | 12 | 4 + 8 |
| complete K₅⁽³⁾ | 5 | 25 | 5 + 20 |
| H2-4 + isolated vertex | 6 | 19 | 6 + 13 |

## Compliance with protocol section 1

| Requirement | Result | File |
|---|---|---|
| 1.1 verify the uploaded `MANIFEST.sha256` | both listed files match; the answer-key line is a commitment only | [`manifest_check.txt`](manifest_check.txt) |
| 1.4 separate log of Encabulator calls | every `calls_*.jsonl`, indexed with line counts and digests | [`encabulator_calls_index.txt`](encabulator_calls_index.txt) |
| 1.4 separate log of external Lean / Python / SAT steps | every own-code check and Lean build; no SAT | [`external_steps.md`](external_steps.md) |
| 1.4 separate log of `#print axioms` | all three Lean developments, 62 declarations, only `propext`, `Classical.choice`, `Quot.sound` (or subsets), no `sorryAx` | [`axioms_log.txt`](axioms_log.txt) |
| 1.4 no `sorry`, `admit`, `native_decide`, `unsafe`, `partial`, `implemented_by`, custom axioms | 11 Lean files scanned, 0 hits (also `opaque`, `extern`, `ofReduceBool`, `set_option`, `macro`, `elab`) | [`lean_token_scan.txt`](lean_token_scan.txt) |
| 1.4 no floating point in exact claims | every division site checked; all `Fraction` or mod p | [`float_audit.md`](float_audit.md) |
