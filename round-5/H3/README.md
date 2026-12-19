[↑ Round 5](../README.md) · [Master README](../../README.md)

# H3, round 5: a closed formula for every graph and every field

Rounds 1–4 computed the 25 holdout numbers and explained two of the five graphs (G3-A by Theorem Z, G3-C by
Theorem S). Round 5 explains **all** of them, and every other graph too.

| Result | Statement | Status |
|---|---|---|
| **Block Theorem (B)** | dim H²(n_G, n_G)₋₂ is a sum of contributions from four kinds of local block, each a tiny explicit linear system | prose proof below; Encabulator-certified on every block of the five holdout graphs; equal to the full cocycle system on all 1,253 graphs with n ≤ 7 |
| **Theorem F** | a closed combinatorial formula for the dimension over ℚ and over every F_p with p ≥ 5 | prose proof; equal to the block systems on all 1,252 graphs with 1 ≤ n ≤ 7 and on 439 random graphs with n = 8–12 |
| **Theorems B2, B3** | closed formulas for the edge blocks in characteristics 2 and 3 | prose proofs; equal to the block systems on 20,457 edge blocks |
| **Theorem J** | for **every** finite simple graph, the dimension over F_p equals the dimension over ℚ for all p ≥ 5. Jumps can only happen at p = 2 and p = 3, and the theorem says exactly which blocks cause them | follows from B, F, B2, B3 |
| **Corollaries** | stars (Theorem S, re-derived), trivial preorder (Theorem Z, re-derived), paths, complete graphs, and the five holdout graphs block by block | prose |

H3 is therefore closed: each holdout number is a sum of named local blocks, and each modular jump has a named cause.

## 0. Conventions

Notation:

- **Fields and graphs:** k is any field and G = (V, E) any finite simple graph.
- **Brackets:** for an ordered pair of vertices write e_ab := [v_a, v_b]. This is ± the basis edge if ab ∈ E, and 0
  otherwise, so e_ba = −e_ab.
- **The cochain:** a weight −2 cochain is φ with ψ(b; e) := φ(v_b, e) ∈ V and χ := φ|_{E×E}. Write
  ψ(b; e) = Σ_c P^c_{b,e} v_c.
- **The vicinal preorder:** c ≼ b ⇔ N(c)∖{b} ⊆ N(b), and ↓b := {c : c ≼ b}.

As the holdout's Definition 4 notes, H²₋₂ = Z²₋₂: a degree −2 map n_G → n_G is zero. So we compute dim Z²₋₂.

## 1. Reduction (the round-4 Support Lemma, restated)

Evaluate d²φ = 0 on the basis triples:

- **(V,V,V)** gives the cyclic identity:

  (A) ψ(c; e_ab) + ψ(a; e_bc) + ψ(b; e_ca) = 0 for distinct a, b, c.

- **(V,V,E)** gives [v_a, ψ(b; e)] − [v_b, ψ(a; e)] = χ([v_a, v_b], e).
  - For a ≠ b with a ≁ b the right side is 0. The two sides of [v_a, ψ(b; e)] = [v_b, ψ(a; e)] lie on disjoint sets of edges,
    so both sides vanish. This is equivalent to the support condition:

    (S) P^c_{b,e} = 0 unless c ≼ b.

  - For a ∼ b it *defines* χ:

    χ(e_ab, e) = Σ_c P^c_{b,e} e_ac − Σ_c P^c_{a,e} e_bc.

- **(V,E,E) and (E,E,E)** hold automatically, because [V, E] = [E, n] = 0 and φ(V, V) = 0.

So Z²₋₂ ≅ {P satisfying (S), (A) and (Alt)}, where:

(Alt) the χ defined above is alternating: χ(f, e) = −χ(e, f) and χ(e, e) = 0.

## 2. The multigrading

n_G is ℤ^V-graded, with deg v_a = ε_a and deg e_ab = ε_a + ε_b, and the bracket preserves the grading. So every
equation above is homogeneous:

- the unknown P^c_{b,xy} has multidegree ε_c − ε_b − ε_x − ε_y;
- the v_t-component of (A) on (a, b, c) has multidegree ε_t − ε_a − ε_b − ε_c;
- the e_g-component of (Alt) on (f, e) has multidegree ε_g − ε_f − ε_e, where ε_f is the sum of f's endpoints.

This is a grading, not a torus action, so it works over every field, F₂ included. Z²₋₂ is therefore the direct sum
of its multidegree pieces ("blocks").

**Lemma 1 (block types).** Every unknown allowed by (S) has multidegree of exactly one of the four forms below.

| Block | Multidegree | Unknowns |
|---|---|---|
| **D(u,w)**, for an edge uw | −ε_u − ε_w | p_d := P^d_{d,uw} for every d ∈ V; q_x := P^x_{u,xw} for x ∈ A_u := {x ∉ {u,w} : x ∼ w, x ≼ u}; r_x := P^x_{w,xu} for x ∈ A_w := {x ∉ {u,w} : x ∼ u, x ≼ w} |
| **S(y)**, for a vertex y | −2ε_y | s_x := P^x_{y,xy} for x ∈ B_y := {x ∈ N(y) : x ≼ y} |
| **L(c; x, y)**, c, x, y distinct, xy ∈ E | ε_c − 2ε_x − ε_y | the single unknown P^c_{x,xy}, present when c ≼ x |
| **T(c; T)**, T a 3-set with c ∉ T | ε_c − Σ_{t∈T} ε_t | α_t := P^c_{t, e_{t′t″}} for t ∈ T with (t, t′, t″) the cyclic order of T, present when t′t″ ∈ E and c ≼ t |

*Proof.* μ = ε_c − ε_b − ε_x − ε_y, with xy ∈ E and c ≼ b. Consider the cases:

- c = b: μ = −ε_x − ε_y, block D(x, y), unknown p.
- c ∈ {x, y}, say c = x:
  - if b = y: μ = −2ε_y, block S;
  - otherwise μ = −ε_b − ε_y. This is block D(b, y), with unknown q or r according to which end b is.
- c ∉ {b, x, y}:
  - if b ∈ {x, y}: block L;
  - otherwise: block T.

For a non-edge pair {u, w} the D-type multidegree has no unknowns. Indeed, x ≼ u together with x ∼ w and w ≠ u
forces w ∈ N(u). ∎

## 3. The block equations

**Lemma 2.** In each block, (A) and (Alt) reduce to exactly the following equations.

| Block | Equation | Statement | For |
|---|---|---|---|
| D(u,w) | (A_d) | p_d − q_d + r_d = 0 | every d ∉ {u, w} |
| | (α) | p_u + p_w = 0 | |
| | (β₀) | p_a + p_b = 0 | every edge ab disjoint from {u, w} |
| | (β_u) | p_u + p_b − r_b = 0 | every edge ub with b ≠ w |
| | (β_w) | p_w + p_b + q_b = 0 | every edge wb with b ≠ u |
| | (γ) | q_y − r_x = 0 | x ∈ N(u)∖{w}, y ∈ N(w)∖{u}, x ≠ y, x ∼ y |
| S(y) | | s_x = s_z | every triangle y x z |
| L(c; x, y) | | P^c_{x,xy} = 0 | whenever some z ∈ N(x) has z ∼ c |
| T(c; T) | (A) | Σ_{t∈T} α_t = 0 | |
| | | α_t = 0 | whenever some z ∉ T ∪ {c} has z ∼ t and z ∼ c |
| | | α_{t′} = α_{t″} | whenever t ∼ t′, t ∼ t″ and c ∼ t, for (t, t′, t″) the cyclic order of T |

An unknown that is absent (forbidden by (S), or indexed by a non-edge) is read as 0 throughout.

*Proof.* Write P^c_{b,xy} for the v_c-coefficient of ψ(b; e_xy), for an ordered pair (x, y); so P^c_{b,yx} = −P^c_{b,xy},
and P^c_{b,xy} = 0 if xy ∉ E. Reading off §1:

- **(A)** on distinct a, b, c, v_t-coordinate: P^t_{c,ab} + P^t_{a,bc} + P^t_{b,ca} = 0.
- **The coefficients of χ.** For edges ab and xy, χ(e_ab, e_xy) = Σ_c P^c_{b,xy} e_ac − Σ_c P^c_{a,xy} e_bc. So its
  coefficient on the basis edge g is:
  - P^b_{b,xy} + P^a_{a,xy} on e_ab;
  - P^c_{b,xy} on e_ac, for c ≠ b;
  - −P^c_{a,xy} on e_bc, for c ≠ a;
  - 0 if g does not meet {a, b}.
- **(Alt)** is: χ(f, e) + χ(e, f) = 0 for distinct edges f, e, and χ(f, f) = 0 for each edge f. In characteristic
  ≠ 2 the second follows from the first; in characteristic 2 it is a separate condition, so we keep both.

A component of an equation belongs to a block when its multidegree is the block's. For (A) on {a, b, c}, the
v_t-component has multidegree ε_t − ε_a − ε_b − ε_c. For (Alt) on {f, e}, the e_g-component has multidegree
ε_g − ε_f − ε_e. Matching these against each block's multidegree μ gives every equation of the block.

**D(u,w), μ = −ε_u − ε_w.**

- *(A).* We need t ∈ {a, b, c} and the other two equal to {u, w}. So t = d ∉ {u, w}, and the triple is (d, u, w):
  P^d_{d,uw} + P^d_{u,wd} + P^d_{w,du} = p_d − q_d + r_d. This is (A_d).
- *(Alt).* We need the multiset f ∪ e to equal g ∪ {u, w}. There are three cases.
  - f = e = uw. Then g = uw. The e_uw-coefficient of χ(e_uw, e_uw) is P^w_{w,uw} + P^u_{u,uw} = p_w + p_u. This is (α).
  - f = uw and e = ab ≠ uw. Then g = ab. The e_ab-coefficient of χ(e_ab, e_uw) is p_a + p_b.
    - If ab is disjoint from {u, w}, χ(e_uw, e_ab) has no e_ab term. This gives (β₀).
    - If a = u, χ(e_uw, e_ub) contributes P^b_{w,ub} = −r_b. This gives (β_u).
    - If a = w, χ(e_uw, e_wb) contributes −P^b_{u,wb} = q_b. This gives (β_w).
  - Neither f nor e is uw. The multiset condition forces f = ux and e = wy with x, y ∉ {u, w}, x ≠ y and g = xy ∈ E.
    - The e_xy-coefficient of χ(e_ux, e_wy) is −P^y_{u,wy} = q_y.
    - The e_xy-coefficient of χ(e_wy, e_ux) is P^x_{w,ux} = −r_x.

    This gives (γ).

**S(y), μ = −2ε_y.**

- *(A).* There is none: −2ε_y has a coefficient −2, and an (A) multidegree has every coefficient ≥ −1.
- *(Alt).* We need f ∪ e = g ∪ {y, y}. So f = yx, e = yz and g = xz, where y x z is a triangle.
  - The e_xz-coefficient of χ(e_yx, e_yz) is −P^z_{y,yz} = s_z.
  - That of χ(e_yz, e_yx) is −s_x.
  - χ(f, f) has no component of this multidegree.

**L(c; x, y), μ = ε_c − 2ε_x − ε_y.**

- *(A).* There is none, for the same reason.
- *(Alt).* We need c ∈ g, say g = cz, and f ∪ e = {x, x, y, z}. So f and e both contain x.
  - z = y gives f = e = xy. The e_cy-coefficient of χ(e_xy, e_xy) is −P^c_{x,xy}.
  - z ≠ y gives f = xz, e = xy. The e_cz-coefficient of χ(e_xz, e_xy) is P^c_{x,xy}, and χ(e_xy, e_xz) has no e_cz term.

**T(c; T), μ = ε_c − Σ_{t∈T} ε_t.**

- *(A).* Only the v_c-component of (A) on T itself qualifies. It reads α_a + α_b + α_d = 0.
- *(Alt).* We need c ∈ g, say g = cz, and f ∪ e = T ∪ {z}.
  - **z = t ∈ T.** Then f = tt′, e = tt″ and g = ct.
    - χ(e_tt′, e_tt″) contributes −P^c_{t′,tt″} = α_{t′} to e_ct.
    - χ(e_tt″, e_tt′) contributes −P^c_{t″,tt′} = −α_{t″}.
  - **z ∉ T ∪ {c}.** Then f = tz, e = t′t″ and g = cz.
    - χ(e_tz, e_t′t″) contributes P^c_{t,t′t″} = α_t to e_cz.
    - χ(e_t′t″, e_tz) has no e_cz term.
  - χ(f, f) has no component of this multidegree.

Every equation of every block is now accounted for, and the lists match the table. ∎

**Equation-level check.** Our own code (`code/audit_literal.py`) rebuilds H²₋₂ directly from Definitions 1 and 4. It
uses no Support Lemma and no blocks. Its ranks equal the block sums on all 52 graphs with 1 ≤ n ≤ 5, over F₂, F₃, F₅,
F₇ and a large prime. They also equal the 25 holdout values (`../audit/audit_literal.json`).

## 4. Solving the blocks

For an edge uw, put X := (N(u) ∪ N(w))∖{u, w} and sort its vertices d as follows.

| Class | Meaning |
|---|---|
| W⁺ / W⁻ | d ∼ w only; with d ≼ u / without |
| U⁺ / U⁻ | d ∼ u only; with d ≼ w / without |
| C⁺⁺ | d ∼ u and d ∼ w, d ≼ u and d ≼ w |
| C⁺⁻ | d ∼ u and d ∼ w, d ≼ u only |
| C⁻⁺ | d ∼ u and d ∼ w, d ≼ w only |
| C⁻⁻ | d ∼ u and d ∼ w, neither |

Write t := p_u, so that (α) gives p_w = −t. (A_d) gives p_d = q_d − r_d, so p_d = 0 for d ∉ X.

The per-vertex equations (β_u) and (β_w) then read:

| d | equations |
|---|---|
| W⁺ | 2q_d = t |
| U⁺ | 2r_d = t |
| C⁺⁺ | t + q_d − 2r_d = 0 and −t + 2q_d − r_d = 0, so 3(r_d − t) = 0 and q_d = 2r_d − t |
| C⁺⁻ | t + q_d = 0 and −t + 2q_d = 0, so 3t = 0 |
| C⁻⁺ | t − 2r_d = 0 and −t − r_d = 0, so 3t = 0 |
| W⁻, U⁻, C⁻⁻ | t = 0 |

Two structural facts are used throughout:

- A vertex of A_u has all its neighbours other than u inside N(u). A vertex of A_w has all its neighbours other
  than w inside N(w).
- So a C⁺⁺ vertex is adjacent only to u, w and common neighbours. Neither W⁺ nor U⁺ has neighbours outside X ∪ {u, w}.

**Theorem B0 (edge blocks, char k ∉ {2, 3}).** δ(u,w) = 1 if N(w)∖{u} ⊆ ↓u and N(u)∖{w} ⊆ ↓w. Otherwise
δ(u,w) = 0.

*Proof.* With 2 and 3 invertible, the table either gives t = 0 or fixes every q and r as a multiple of t.

- If t = 0, the block vanishes.
- t can survive only when X = W⁺ ∪ U⁺ ∪ C⁺⁺, which is the stated condition. The values are then
  q = t/2 on W⁺, r = t/2 on U⁺, and q = r = t on C⁺⁺. So p = t/2, −t/2, 0 respectively.
- By the structural facts, the only edges outside {u, w} join W⁺ to U⁺, or C⁺⁺ to C⁺⁺, or lie away from X. All
  of (β₀) and (γ) then hold identically. So t is free and δ = 1. ∎

**Theorem B2 (edge blocks, char 2).**

- If X = C⁺⁺, then δ = 1.
- Otherwise δ is the number of connected components K of G[W⁺ ∪ U⁺] with N(K) ⊆ W⁺ ∪ U⁺ ∪ {u, w}.

*Proof.* In char 2:

- W⁺ and U⁺ force t = 0 but leave q_d and r_d free.
- C⁺⁺ gives q = r = t.
- Every other class forces t = 0.

If t survives, then X = C⁺⁺ and δ = 1, as in B0. Otherwise:

- p = q on W⁺, p = r on U⁺ (since −1 = 1), and p = 0 elsewhere.
- (β₀) and (γ) on a W⁺–U⁺ edge give q_a = r_b.
- An edge from W⁺ ∪ U⁺ to any other vertex outside {u, w} kills that variable.

So one free parameter survives per clean component. ∎

**Theorem B3 (edge blocks, char 3).** Here 2 = −1, and the table gives:

- q = −t on W⁺ and C⁺⁻;
- r = −t on U⁺ and C⁻⁺;
- on C⁺⁺: r_d =: ρ_d is free, and q_d = −ρ_d − t.

The remaining equations, by edge type:

| Edge type | Equation |
|---|---|
| W⁺–U⁺, W⁺–C⁻⁺, U⁺–C⁺⁻, C⁺⁻–C⁻⁺ | none |
| W⁺–C⁺⁻, U⁺–C⁻⁺, C⁺⁻–C⁺⁻, C⁻⁺–C⁻⁺ | t = 0 |
| C⁺⁺–C⁺⁺ | ρ_a + ρ_b = −t |
| C⁺⁺–C⁺⁻ | ρ_a = −t |
| C⁺⁺–(C⁻⁺ or C⁻⁻) | ρ_a = 0 |

Substitute ρ = t + σ. The C⁺⁺–C⁺⁺ edges become σ_a + σ_b = 0. Each component K of G[C⁺⁺] then carries one
parameter if it is bipartite (σ = ±s_K) and none otherwise. Anchors pin σ_a = +t (a C⁺⁻ neighbour) or σ_a = −t
(a C⁻⁺ or C⁻⁻ neighbour).

Every other edge type adds nothing new, for one of two reasons:

- **It cannot occur.** The structural facts rule out several edge types:
  - C⁺⁺–(W ∪ U), W⁺–W and U⁺–U;
  - C⁺⁻–W and C⁻⁺–U. So the rows W⁺–C⁺⁻ and U⁺–C⁻⁺ above never arise; they are listed only for completeness;
  - any edge from W⁺, U⁺, C⁺⁺, C⁺⁻ or C⁻⁺ to a vertex outside X ∪ {u, w}.
- **t = 0 is already forced.** The edge meets W⁻, U⁻ or C⁻⁻, so t = 0. Its (β₀) or (γ) then reads 0 = 0,
  or repeats an anchor.

So δ(u,w) = [t free] + #{bipartite components of G[C⁺⁺] with no anchor}. Here t is free exactly when:

- W⁻, U⁻ and C⁻⁻ are empty;
- no edge of a "t = 0" type is present;
- every anchored component of G[C⁺⁺] is bipartite, with (colour × anchor sign) constant across its anchors. ∎

**Vertex blocks, all characteristics.** σ(y) is the number of components of G[B_y] with no edge to N(y)∖B_y.

**Leaf blocks, all characteristics.** L(c; x, y) contributes 1 exactly when N(c) ⊆ {x}. Since c ≼ x,
N(c) ∩ N(x) = N(c)∖{x}. Write λ for the total. In closed form,
λ = Σ_{leaves c} (deg(neighbour of c) − 1) + 2m·#{isolated vertices}. An isolated c has N(c) = ∅ ⊆ {x}, so it
contributes one leaf block for each ordered edge (x, y).

**Triangle blocks.**

- τ(c; T) = 0 unless N(c) ⊆ T.
- Otherwise, form the equality classes of the α's. A class containing an absent α is dead. Let f be the number of
  live classes.
- (A) is Σ_C |C|·a_C = 0. So τ = f − 1, except when f = 1 and char k divides the size of the single live class
  (2 or 3); then τ = 1. If f = 0, then τ = 0.

## 5. The theorems

**Theorem B (Block Theorem).** Over every field k,

> dim H²(n_G, n_G)₋₂ = Σ_{uw∈E} δ(u,w) + Σ_{y∈V} σ(y) + λ + Σ_{c, T} τ(c; T),

with the block values of §4.

**Theorem F (closed formula, char 0 and every p ≥ 5).**

> dim = #{uw ∈ E : N(w)∖{u} ⊆ ↓u and N(u)∖{w} ⊆ ↓w} + Σ_y σ(y) + λ + Σ_{c,T} max(0, f(c;T) − 1).

Every term is a pure graph count. No linear algebra is left.

**Theorem J (where jumps can occur).** For every finite simple graph and every prime p ≥ 5,
dim_{F_p} = dim_ℚ. The jumps are:

- **at 2:** J₂ = Σ_{uw} (δ₂ − δ₀) + #{(c, T) : the single live class has size 2};
- **at 3:** J₃ = Σ_{uw} (δ₃ − δ₀) + #{(c, T) : the single live class has size 3}.

*Proof.* σ and λ do not depend on the field. B0 holds in every characteristic other than 2 and 3, and τ changes
only when char k is 2 or 3. ∎

## 6. Corollaries

- **Stars K₁,ₖ, k ≥ 2 (Theorem S again).** The blocks give:

  | Block | char ≠ 2 | char 2 |
  |---|---|---|
  | D | k | k(k−1) |
  | S | k | k |
  | L | k(k−1) | k(k−1) |
  | T | 0 | k·C(k−1, 2) |

  Each T-block in char 2 has one live class {a, b} of size 2. The totals are k(k+1) and k²(k+1)/2.
- **Trivial preorder, G connected, n ≥ 3 (Theorem Z again).** Every block needs a pair c ≼ b with c ≠ b, except the
  t-part of D. That part dies because X ≠ ∅ while ↓u = {u}. So the dimension is 0 over every field.
- **Paths P_n, n ≥ 5.** The only relations are 0 ≼ 1, 0 ≼ 2, n−1 ≼ n−2 and n−1 ≼ n−3. The nonzero blocks are:
  - S(1), S(n−2);
  - L(0; 1, 2), L(n−1; n−2, n−3);
  - in char 2 only, D(1,2) and D(n−3, n−2), each with one clean component (the leaf) by B2.

  So the dimension is **4**, or **6** in char 2. This proves the round-4 observation for every n ≥ 5.
- **Complete graphs K_n, n ≥ 2.** All vertices are equivalent. Every edge block is C⁺⁺-only, so δ = 1 (B0, B2).
  In char 3, add the bipartite components of G[C⁺⁺] = K_{n−2}: one for n = 3 and n = 4, none for n ≥ 5.
  - σ(y) = 1 for each y.
  - λ = 0 for n ≥ 3.
  - τ ≠ 0 only for n = 4: one live class of size 3, so a jump at 3.

  So dim = n(n+1)/2 over every field, except **9** (K₃) and **20** (K₄) in char 3.
- **Cycles C_n, n ≥ 5:** 0 by Theorem Z.

### The five holdout graphs, block by block

| Graph | Blocks in every characteristic | Extra in char 2 | Extra in char 3 | ℚ / F₂ / F₃ / F₅ / F₇ |
|---|---|---|---|---|
| G3-A = C₇ | none (Theorem Z) | – | – | 0 / 0 / 0 / 0 / 0 |
| G3-B = P₇ | S(1), S(5); L(0;1,2), L(6;5,4) | D(1,2), D(4,5): the leaf is a clean component (B2) | – | 4 / 6 / 4 / 4 / 4 |
| G3-C = K₁,₆ | D(0,i) ×6; S(0) = 6; L ×30 | D grows 6 → 30; T ×60 (live class of size 2) | – | 42 / 126 / 42 / 42 / 42 |
| G3-D | S(0), S(1), S(2) (each with the pendant leaf as clean component); L ×9; T(ℓ; {x, a, b}) ×9 for each pendant leaf ℓ at x and each pair {a, b} of the other K₄ vertices, with f = 2 | D(0,1), D(0,2), D(1,2): 2 each; D(i,3): 1 each, for 9 in all (clean leaf components) | **T(3; {0,1,2})**: N(3) = {0,1,2} is a triangle under 3, one live class of size 3 | 21 / 30 / 22 / 21 / 21 |
| G3-E | S(5), L(6;5,4) | D(4,5): leaf 6 is a clean component | **D(2,3)**: C⁺⁺ = {0,1} is an unanchored edge (bipartite), with t killed by C⁻⁻ = {4}; **T(0; {1,2,3})** and **T(1; {0,2,3})**: one live class of size 3 each | 2 / 3 / 5 / 2 / 2 |

So the F₃ jumps of G3-D and G3-E come from vertices whose neighbourhood is a triangle sitting under them, and from
an edge of K₄ whose common neighbourhood is bipartite. The F₂ jumps all come from pendant leaves.

## 7. Evidence

| Check | Scope | Result | File |
|---|---|---|---|
| **Encabulator:** every block of the five holdout graphs, rank over ℚ, F₂, F₃, F₅, F₇ (lattice_smith up to 12×12; core_linear plus exact_matrix minors and mod-p kernel certificates beyond) | 5 graphs, 540 calls | the block sums equal round 1's certified answers, all 25 | `h3_r5_blocks.json`, `calls_h3_r5.jsonl` |
| Own code: Block Theorem vs round 1's full cocycle builder, over F₂, F₃, F₅, F₇ and a large prime standing in for ℚ | **all 1,253 graphs with n ≤ 7** (networkx atlas; empty, disconnected and isolated-vertex graphs included) | 0 mismatches; jump primes seen: {2, 3} | `block_check.json` |
| Own code: Theorem F (pure counting) vs exact block ranks over ℚ | all 1,252 graphs with 1 ≤ n ≤ 7 + 439 random graphs (n = 8–12) | 0 mismatches | `closed_check.json`, `stress.json` |
| Own code: B2 and B3 closed forms vs block ranks over F₂ and F₃ | 12,342 edge blocks (n ≤ 7) + 8,115 (n = 8–12) | 0 mismatches | `closed_check.json`, `stress.json` |
| Own code: Block Theorem vs full system, n = 8 | 19 random graphs | 0 mismatches | `stress.json` |
| **Encabulator**, referee pass: 14 boundary graphs (K₁, K₂, K₂+K₁, K₂+2K₁, P₃, P₄, 2K₂, K₃, K₄, C₄, K₁,₃, P₅, C₅, K₃+K₁), each certified twice (full cocycle system and blocks) | 14 graphs × 5 fields | full = blocks = definition-literal own code = closed formula = hand value | `../audit/boundary_cert.json` |
| Own code, referee pass: H² rebuilt literally from Definitions 1 and 4 (no Support Lemma, no blocks) | 52 graphs with 1 ≤ n ≤ 5, and the 5 holdout graphs | 0 mismatches | `../audit/audit_literal.json` |

**Levels.**

- Theorems B, F, B2, B3 and J: L3 candidates. The prose proofs above are complete and passed our own adversarial
  referee pass ([`../audit/REFEREE_PASS.md`](../audit/REFEREE_PASS.md)). The independent audit is the benchmark's.
- The holdout numbers: L2 twice over, once by round 1's direct certificates and once by round 5's block
  certificates.
- Exhaustive and random checks: L1.
- There is no Lean for H3.

## Files

- **Results:** `h3_r5_blocks.json` (every certified block, with matrix, method and dimensions), `block_check.json`,
  `closed_check.json`, `stress.json`, `atlas_le7.json` (the input graph list).
- **Logs:** `calls_h3_r5.jsonl` (540 Encabulator calls) and the run logs.
- **Code** (in `../code/`):
  - `h3_blocks.py`: the block systems;
  - `h3_closed.py`: Theorem F, B2 and B3 as pure counting;
  - `h3_r5_cert.py`: Encabulator certification;
  - `h3_block_check.py` and `h3_closed_check.py`: the exhaustive checks;
  - `h3_stress.py`: the random check.
  - `make_atlas.py`: regenerates `atlas_le7.json` from networkx (byte-identical with networkx 3.7);
  - `audit_literal.py` and `boundary_cert.py`: the referee-pass checks (results in `../audit/`).
