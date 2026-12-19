[↑ Round 1](../README.md) · [Master README](../../README.md)

> **Later:** a universal Lean 4 proof (L4) was given in [round 2](../../round-2/H1/README.md).

# H1: char-2 quasi-centroid theorem

**Claim.** Let char k = 2 and let G be any finite simple graph. Then

- QCent(n_G) = Comm(n_G) ⊕ ⊕_{N(w)={u}} k·E_{w,u};
- dim QCent − dim Comm = #{vertices of degree 1}.

**Status.**

- Prose proof: L3 candidate; it is in `../SIEGE_REPORT.md`.
- Certified F₂ instances: L2.
- **No universal Lean proof is supplied, so this is not L4.** The Encabulator only exports Lean for instance certificates.

**Proof sketch.**

1. In char 2, QCent is the set of φ for which the polar form of q(x) = [φx,x] vanishes. So Comm ⊆ QCent.
2. On QCent, q is Frobenius-semilinear. So Comm = ker of φ ↦ ([φb_i, b_i])_i.
3. A QCent test on the pair (v_x, v_z) with z ∈ N(y)∖{x} kills every coordinate φ_{yx} (y ∈ N(x)) unless N(y) = {x}.
4. The leaf shifts lie in QCent, which uses char 2, and their images are independent.

**Instances** (`run_h1.py`, results in `h1_results.json`, calls in `calls_h1.jsonl`). Weight blocks were solved with
lattice_smith, and each leaf shift was plugged in with exact_matrix multiply. There are 19 graphs:

- K1, 2K1, K2, K2+K1, P3, K3, P4, K1,3, C4
- paw, 2K2, K4−e, K4, K3+K1, P5, K1,4, bull, C5, spider

In every case:

- dim QCent − dim Comm = #leaves;
- every E_{w,u} ∈ QCent mod 2.

On K₂/F₂, QCent is 6-dimensional and Comm is 4-dimensional (non-vacuity check).
