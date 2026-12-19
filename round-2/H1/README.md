[↑ Round 2](../README.md) · [Master README](../../README.md)

# H1, round 2: universal Lean 4 proof (L4)

File: `lean/GraphLie/CharTwoQuasiCentroid.lean`, 331 lines. It sits on top of:

- Menet's own `GraphLie` library (arXiv:2612.26226, `anc/lean/`), which is not redistributed here. `build.sh` fetches it
  and checks it against pinned SHA-256 sums.
- Our characteristic-free extension `AnyCharacteristic.lean`, from the earlier benchmark kit.

The toolchain is Menet's pin, `leanprover/lean4:v4.36.0`. There is no Mathlib.

**Statements.** Throughout, `K` is any `CommField` with `1 + 1 = 0`, and `G : SimpleGraph n` for any `n`. That covers
`K₀`, isolated vertices and disconnected graphs. The definitions of `IsQuasiCentroid` and `IsCommutingMap` are Menet's.

| Theorem | Content |
|---|---|
| `isQuasiCentroid_iff_comm_add_leaf` | φ ∈ QCent ⇔ ∃ ψ ∈ Comm, ∃ c, φ = ψ + `leafComb G c`, where `leafComb G c = ∑_{w leaf} c_w E_{w,nbr w}` |
| `comm_add_leaf_unique` | if ψ₁ + leafComb c₁ = ψ₂ + leafComb c₂ with ψᵢ ∈ Comm, then c₁ = c₂ on every leaf and ψ₁ = ψ₂. This holds over every field |
| `isQuasiCentroid_leafComb` | every combination of leaf shifts is a quasicentroid (char 2) |
| `leafShift_not_comm` | no single leaf shift E_{w,nbr w} is a commuting map (every field) |
| `H1_nonvacuous_K2_F2` | on K₂ over F₂, both vertices are leaves, and each leaf shift is in QCent but not in Comm |

**Consequence.** Together these say that the map (ψ, (c_w)_{w leaf}) ↦ ψ + leafComb c is a linear bijection
Comm × K^{leaves} → QCent. That is the direct sum QCent = Comm ⊕ ⨁_{N(w)={u}} K·E_{w,u}.

The formula dim QCent = dim Comm + #{deg 1} is the one-line consequence of that bijection. It is not a separate Lean
statement, because GraphLie, being Mathlib-free, has no dimension theory.

**Axiom audit** (`build_output.txt`): all five theorems depend on `[propext, Classical.choice, Quot.sound]`. The build
script also greps for `sorry`, `admit`, `native_decide` and user `axiom`, and finds none.

**Proof route**, mirroring the round-1 prose:

1. Comm ⊆ QCent. This is the existing `isQuasiCentroid_of_isCommutingMap`.
2. Every combination of leaf shifts is in QCent (char 2).
3. For φ ∈ QCent, subtracting its leaf entries gives a commuting map. This uses our
   `isQuasiCentroid_conditions'`, two new characteristic-free lemmas (`isQuasiCentroid_matC'`, `isQuasiCentroid_diag'`)
   and the characterization `isCommutingMap_iff'`.
4. Uniqueness follows from the off-diagonal condition in `isCommutingMap_iff'`.
