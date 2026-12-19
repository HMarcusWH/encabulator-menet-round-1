[↑ Round 1](../README.md) · [Master README](../../README.md)

> **Later:** G4-B was proved rigid in [round 2](../../round-2/H4/README.md). The general answer, rigid ⇔ G threshold, is Theorem C ([round 3](../../round-3/H4/README.md), made self-contained in [round 4](../../round-4/H4/README.md)).

# H4: flattening-SNF rigidity

Scripts:

- `h4_screen.py`: **search**, my own code (L1). It screens index-2 and index-3 super- and sublattices of ℤ⁷.
- `h4_cert.py`: Encabulator certificates.

Results: `h4_screen.json`, `h4_cert.json`. The full T_L, g and h for each witness are in `h4_cert.json`.
Calls: `calls_h4.jsonl`.

**Reduction.** A ℤ-form with SNF(F₃) = 1^m is a vertex lattice Λ ⊂ ℚ⁷:

- its edge lattice is the ℤ-span of the brackets;
- isomorphism means being in the same Aut_gr(n_G(ℚ))-orbit.

| Graph | Verdict | Witness |
|---|---|---|
| G4-A (C₇) | **not rigid** | Λ = ℤ⁷ + ℤ·(v₅+v₆)/2 |
| G4-B | **open**: conjectured rigid (L1) | none found among 2,412 admissible candidates |
| G4-C (P₇) | **not rigid** | Λ = ℤ⁷ + ℤ·(v₄+v₅)/2 |
| G4-D | **not rigid** | Λ = ℤ⁷ + ℤ·(v₄+v₅)/2 |

**Certified by the Encabulator for each non-rigid witness:**

- **(a) ℚ-isomorphism.** det g = 1/2 and det h = 1/8. h·T_L = [g·, g·]_G holds for all 49 pairs (exact_matrix).
- **(b) Trivial flattening SNFs.** SNF(F₁) = SNF(F₂) = 1⁷ and SNF(F₃) = 1^m. Column lattices were folded with
  lattice_hermite, then put through lattice_smith.
- **(c) Non-isomorphism over ℤ.** The histogram of rank_{F₂} ad(v) over P⁶(F₂) differs from n_G. That histogram is a
  GL₇(F₂) × GL_m(F₂) invariant, and each rank is a lattice_smith call.

F₂ slice-rank histograms, as rank : count:

| Graph | L | n_G |
|---|---|---|
| G4-A | 1:1, 2:7, 3:20, 4:40, 5:39, 6:20 | 2:7, 3:14, 4:42, 5:49, 6:15 |
| G4-C | 1:4, 2:11, 3:38, 4:30, 5:36, 6:8 | 1:2, 2:10, 3:26, 4:53, 5:32, 6:4 |
| G4-D | 1:3, 2:4, 3:27, 4:45, 5:24, 6:24 | 1:1, 2:8, 3:17, 4:41, 5:48, 6:12 |

**G4-B.** Vertices 0 and 4 are twins, and there are many neighbourhood shears, which is consistent with rigidity.
No proof is given, and larger-index lattices were not searched.
