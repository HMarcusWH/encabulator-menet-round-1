# How round 1 used the Encabulator, and what round 2 changed

Server: riemann-encabulator 0.2.1, commit `2892cf71`.
Sources read in this study:

- `tools/list`: 121 tools;
- `resources/list`: 7 resources, plus the `encabulator://examples/{name}` template;
- `prompts/list`: 4 prompts;
- `encabulator://catalog`;
- `domain_catalog`: 33 exact JavaScript domains;
- the server's own source.

The calls are logged in `code/calls_study.jsonl`. The catalog and the domain list are saved in `code/`.

## What the catalog says

**Limits per request:**

- 25 s per worker;
- 2 parallel workers;
- 256 KiB per request.

**Size caps:**

| Tools | Cap |
|---|---|
| lattice_smith, lattice_hermite, lattice_module, lattice_homology | 12 × 12 |
| core_linear, exact_matrix | 24 × 24 |
| `tensors` domain | order ≤ 6, ≤ 4096 entries |

**No memory.** The server keeps no state between calls ("No server state persists between calls"). The Encabulator
"learns" only from what the client passes back in:

- Smith and Hermite certificates, given back to the lattice tools for replay;
- `core_rank_check` certificates;
- `discover_quotient(reuse=…)`;
- `search_strategy(knowledge=…)`;
- `native_law_bank` snapshots.

So in round 2, learning from round 1 means keeping round 1's certificates and witnesses and feeding them back in.

## Round 1 shortfalls and round 2 fixes

| Round 1 | Round 2 |
|---|---|
| H3: about 7,900 calls. The large blocks were handled by repeated random `core_linear` minor searches (12 tries per block). | Round-1 minors and mod-p kernels were stored and replayed: **1,386 calls, same answers**. |
| H3/H2: Smith forms kept only their diagonals. | The full `D = U A V` certificates are now stored (`h2_r2.json`, `h3_r2.json`), so anyone can replay them. |
| H2/H4: tensors, transforms and flattenings were built by our own Python. | The Encabulator builds them through `domain_call('tensors', applyTensorMode / flattenTensor)`. |
| H4: witnesses had to be searched for. | Round-1 witnesses (g, h) are replayed directly. The new G4-B proof is certified shear by shear with tensor transforms. |
| One worker. | Two workers (catalog limit). A measured pair of 5.5 s calls finished in 9.1 s, so the overlap is only partial. |
| `lean_replay` / `lean_receipts` unused. | The Encabulator's Lean groups for its stability and spectral kits were kernel-checked in a fresh Lean 4.35 (`Track1/`). |

## What the Encabulator cannot do for these problems

- **Lean export is limited to a few kinds of statement.** `plan_proof`, `admit_proof` and `lean_export` handle only
  these proof-v1 families: affine-quadratic, signed-gram, positive-definite, spectral, linear-program,
  linear-inconsistency, sum-of-squares, Schur, stopping-cover and strict-high-path.
  None of them can state any of the following:
  - a rank over F_p;
  - a Smith form;
  - a quasi-centroid decomposition;
  - a lattice isomorphism.
  So the Encabulator cannot emit Lean for H1–H4. The H1 Lean proof in `H1/lean` was written by hand on Menet's GraphLie
  library and checked by the Lean kernel.
- **No modular linear algebra above 12 × 12.** Ranks over F_p for larger blocks still come from two certified parts:
  - rational minors (exact_matrix determinant);
  - kernel products (exact_matrix multiply).
- **No stored records about Lie algebras or graphs.** `study_records`, `historical_capability` and the `native_*` tools
  hold archived recurrence and stability research, with nothing relevant to H1–H4.
