# Float audit (protocol section 1.4: zero floating-point arithmetic in exact algebraic claims)

Scope: every Python file in rounds 1–5 (46 files, `test_blocks.py` scratch excluded and not committed), searched for
`float(`, `numpy`/`np.`, `math.` other than `gcd`, decimal literals, `/` division, `round(`, `scipy`, `evalf`.

| Site | What it is | Verdict |
|---|---|---|
| `round-*/code/h4_screen.py` `coords`: `x / A[c][c]` | entries are `fractions.Fraction` (from `hnf_basis`, which returns `Fr(x, den)`); the result is then asserted integral (`x.denominator == 1`) | exact |
| `round-3/code/h4_theoremC_screen.py` `det`: `M[i][c] / M[c][c]` | `Fraction` matrices (`Fr(1)` seed, `hnf_basis` input) | exact |
| `round-3/code/h4_r3.py`, `round-4/code/h4_lib.py` `detq`: `/ Fr(den) ** len(rows)` | `Fraction` arithmetic on Encabulator determinant strings | exact |
| `round-5/code/h3_blocks.py` `rank`: `1 / M[rk][col]` (p = 0 branch) | entries are `Fraction` in that branch; mod-p branch uses `pow(x, p-2, p)` | exact |
| `round-1/code/t1.py`: `round(time.time()-t, 1)` | wall-clock timing in a log, not mathematics | not a claim |
| `rng.random()` in `h2_formula_check.py`, `audit_literal.py`, `h3_stress.py` | choosing random test graphs; the ranks computed on them are exact | not a claim |
| `round-1/code/t1.py` Track-1 arguments `'343145/1000000'` etc. | sent to the Encabulator as reduced rational strings, as its interface requires | exact |

All ranks, Smith forms and determinants behind the answers are either Encabulator results (the Encabulator works over
ℤ, ℚ and F_p and returns integers/rational strings) or own-code checks in `Fraction`/mod-p arithmetic. **No float enters
any exact claim.**
