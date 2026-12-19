[↑ Round 4](../README.md) · [Master README](../../README.md)

> **Later:** [round 5](../../round-5/H3/README.md) proves the Block Theorem. It explains every graph, including G3-B,
> G3-D and G3-E, and proves the path and complete-graph formulas observed here.

# H3, round 4: the structure behind the weight −2 cohomology

Round 3 proved Theorem S (stars) and listed the other families as observations. Round 4 adds three things:

- a general reduction that explains *why* the vicinal preorder controls H²₋₂;
- a new theorem that covers the cycles, including G3-A = C₇;
- more certified and computed data.

## Support Lemma (proved)

A weight −2 cocycle has two parts:

- ψ(b; e) := φ(v_b, e) ∈ V, for a vertex b and an edge e;
- χ := φ|_{E×E}.

**Statement.**

1. P^c_{b,e}, the coefficient of v_c in ψ(b; e), is zero unless c ≼ b in the vicinal preorder.
2. χ is determined by ψ: for an edge f = ab, χ(e_ab, e) = Σ_{c∈N(a)} P^c_{b,e} e_ac − Σ_{c∈N(b)} P^c_{a,e} e_bc.
3. The cocycle conditions reduce to two kinds of equation:
   - (A) ψ(c; [v_a,v_b]) + ψ(a; [v_b,v_c]) + ψ(b; [v_c,v_a]) = 0 for distinct vertices a, b, c;
   - **χ must be alternating.**

**Proof.** Apply the Chevalley–Eilenberg condition to (v_a, v_b, e).

- **a, b non-adjacent.** It reads Σ_{c∈N(a)} P^c_{b,e} e_ac = Σ_{c∈N(b)} P^c_{a,e} e_bc. The two sides involve disjoint
  edge sets, so both vanish. Hence P^c_{b,e} = 0 whenever c has a neighbour a ≠ b that is not adjacent to b, that is,
  whenever c ⋠ b. This proves 1.
- **a, b adjacent.** The same condition is the formula for χ in 2.
- **The remaining triples.** (v,v,v) gives (A). Every triple with two or more elements of E holds automatically. ∎

**Check.** The reduced system (unknowns P^c_{b,e} with c ≼ b; equations (A) plus alternation of χ) has exactly the same
dimension as round 1's full system, over ℚ, F₂ and F₃, for **all 155 graphs with n ≤ 6**. There were 0 mismatches
(`reduced_vs_full.txt`, from `code/h3_reduced.py`).

## Theorem Z (proved)

**Statement.** If G is connected, n ≥ 3, and the vicinal preorder is trivial (c ≼ b only for c = b), then
H²(n_G, n_G)₋₂ = 0 over **every** field.

**Proof.** By the Support Lemma only p_{b,e} := P^b_{b,e} survives, and χ(e_ab, e) = (p_{a,e} + p_{b,e})·e_ab.

1. **Alternation.** χ(e_ab, e) = −χ(e, e_ab). For e ≠ e_ab, the two sides are multiples of different basis edges, so
   both vanish. Together with χ(e,e) = 0, this gives p_{a,e} = −p_{b,e} for every edge ab. So for a fixed e, |p_{·,e}|
   is constant on the connected graph.
2. **Equation (A).** Let e = ab and let c ∉ e be adjacent to a or b; such a c exists since G is connected and n ≥ 3.
   Then (A) for the triple (a, b, c) involves v_a, v_b and v_c, which are independent, so p_{c,e} = 0.
3. **Conclusion.** Hence p_{·,e} ≡ 0. ∎

**Coverage.**

- Theorem Z covers C_n for n ≥ 5, including **G3-A = C₇**: dimension 0 over ℚ, F₂, F₃, F₅ and F₇, as certified in
  round 1. Round 1's certificate is now explained.
- Own code checked it on all 11 connected graphs with n ≤ 7 and trivial preorder: every one has dimension 0 over ℚ,
  F₂ and F₃.

## How Theorems S and Z fit together

**Theorem S (stars, round 3).** The star has the opposite extreme of preorder: every leaf is ≼ every other leaf and ≼
the centre. That gives many surviving unknowns P^c_{b,e}.

- In characteristic ≠ 2, the symmetric condition from (A) and the antisymmetric condition from alternation cancel them.
- In characteristic 2, symmetric and antisymmetric coincide, which gives the k(k−2)(k+1)/2 extra dimensions.

**The pattern.** So in both cases, the char-2 jumps come from the alternation of χ meeting a symmetric condition. The
jumps can occur only where the preorder is non-trivial.

## Certificates and data

**Encabulator (`h3_r4_families.json`).**

- **Cycles:** C₅, C₆, C₈ and C₉ have dimension 0 over ℚ, F₂, F₃, F₅ and F₇, as Theorem Z predicts.
- **Paths:** P₈ and P₉ have dimension 4 over ℚ, F₃, F₅ and F₇, and 6 over F₂.

These use round 1's builder and Encabulator solver. The call log is `calls_h3_r4.jsonl`.

**Own code (`families_extended.txt`).**

| Family | ℚ | F₂ | F₃ | F₅ |
|---|---|---|---|---|
| P₃ | 6 | 6 | 6 | |
| P₄ | 5 | 6 | 5 | |
| P_n, n = 5 … 12 | 4 | 6 | 4 | |
| K₃ | 6 | 6 | 9 | 6 |
| K₄ | 10 | 10 | 20 | 10 |
| K₅ … K₈ | 15, 21, 28, 36 | = ℚ | = ℚ | = ℚ |

## What remains open (stated, not hidden)

- **Paths.** Closed formulas for P_n (4 and 6 for n ≥ 5) are verified up to n = 12, and certified for n = 7, 8, 9, but
  not proved for all n.
- **Complete graphs.** dim_ℚ = C(n+1, 2), with F₃ jumps only for n = 3, 4. Verified up to n = 8, not proved.
- **A general formula.** None is known for arbitrary graphs. The Support Lemma reduces the question to a linear system
  indexed by the comparable pairs (c ≼ b) and the edges.

None of these affect the H3 answers. All five holdout graphs have certified dimensions (rounds 1–2). G3-C is explained
by Theorem S and G3-A by Theorem Z.

## Files

- **Results:**
  - `h3_r4_families.json`;
  - `calls_h3_r4.jsonl`;
  - `reduced_vs_full.txt`;
  - `families_extended.txt`;
  - `h3_all_n6.json` (full-system dimensions for all 155 graphs with n ≤ 6).
- **Code (`../code/`):**
  - `h3_r4.py` (Encabulator);
  - `h3_reduced.py` (the Support-Lemma reduction, compared with the full system);
  - `h3_all.py` (full-system dimensions);
  - `h3_checks.py` (Theorem Z check and the family data).
