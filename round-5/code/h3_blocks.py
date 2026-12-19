"""Round 5, H3 (own code): the Block Theorem. dim Z^2_{-2}(n_G) as a sum of local torus-weight blocks:
  D(u,w) for every edge uw, S(y) for every vertex y, L(c;x,y) leaf blocks, T(c;{a,b,d}) triangle blocks.
Each block is the explicit small system derived in H3/README.md (round 5); this module builds those systems
directly (NOT from the generic cocycle system), so agreement with the full system tests the derivation.
"""
import itertools
from fractions import Fraction

def rank(rows, nv, p):
    """rank of a list of sparse rows {var: coeff} over F_p (p prime) or Q (p == 0); exact."""
    if nv == 0 or not rows: return 0
    M = [[Fraction(r.get(j, 0)) if p == 0 else r.get(j, 0) % p for j in range(nv)] for r in rows]
    rk, col = 0, 0
    for col in range(nv):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = (1 / M[rk][col]) if p == 0 else pow(M[rk][col], p - 2, p)
        M[rk] = [x * inv if p == 0 else (x * inv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b if p == 0 else (a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def setup(n, E):
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    leq = lambda c, b: c == b or (N[c] - {b}) <= N[b]
    return N, leq

def block_D(n, N, leq, E, u, w):
    """weight -u-w block for the edge uw: unknowns p_d = P^d_{d,uw} (all d), q_x = P^x_{u,xw} (x in A_u),
    r_x = P^x_{w,xu} (x in A_w)."""
    Au = [x for x in range(n) if x not in (u, w) and x in N[w] and leq(x, u)]
    Aw = [x for x in range(n) if x not in (u, w) and x in N[u] and leq(x, w)]
    var = {('p', d): d for d in range(n)}
    for x in Au: var[('q', x)] = len(var)
    for x in Aw: var[('r', x)] = len(var)
    q = lambda x: var.get(('q', x)); r = lambda x: var.get(('r', x)); P = lambda d: var[('p', d)]
    rows = []
    def add(terms):
        row = {}
        for v, c in terms:
            if v is not None: row[v] = row.get(v, 0) + c
        rows.append(row)
    for d in range(n):                       # (A_d)
        if d not in (u, w): add([(P(d), 1), (q(d), -1), (r(d), 1)])
    add([(P(u), 1), (P(w), 1)])              # (alpha)
    for a, b in E:                           # (beta)
        f = {a, b}
        if f == {u, w}: continue
        if not f & {u, w}: add([(P(a), 1), (P(b), 1)])
        elif u in f: bb = (f - {u}).pop(); add([(P(u), 1), (P(bb), 1), (r(bb), -1)])
        else: bb = (f - {w}).pop(); add([(P(w), 1), (P(bb), 1), (q(bb), 1)])
    for x in N[u] - {w}:                     # (gamma)
        for y in N[w] - {u}:
            if x != y and y in N[x]: add([(q(y), 1), (r(x), -1)])
    return len(var), rows

def block_S(n, N, leq, y):
    B = [x for x in N[y] if leq(x, y)]
    var = {x: k for k, x in enumerate(B)}
    rows = []
    for x, z in itertools.combinations(sorted(N[y]), 2):
        if z in N[x]:
            row = {}
            if z in var: row[var[z]] = row.get(var[z], 0) + 1
            if x in var: row[var[x]] = row.get(var[x], 0) - 1
            rows.append(row)
    return len(var), rows

def block_L(n, N, leq, c, x, y):
    """leaf block L(c;x,y), weight c-2x-y: one unknown P^c_{x,xy}; it is killed by Alt for every z in N(x) with z ~ c."""
    rows = [{0: 1} for z in N[x] if z in N[c]]
    return 1, rows

def blocks(n, E):
    """all nonempty blocks of G as (kind, label, nvars, rows)."""
    E = [tuple(sorted(e)) for e in E]
    N, leq = setup(n, E); out = []
    for u, w in E: out.append(('D', (u, w)) + block_D(n, N, leq, E, u, w))
    for y in range(n):
        nv, rows = block_S(n, N, leq, y)
        if nv: out.append(('S', (y,), nv, rows))
    for a, b in E:
        for x, y in ((a, b), (b, a)):
            for c in range(n):
                if c not in (x, y) and leq(c, x): out.append(('L', (c, x, y)) + block_L(n, N, leq, c, x, y))
    for c in range(n):
        for T in itertools.combinations([v for v in range(n) if v != c], 3):
            nv, rows = block_T(n, N, leq, c, set(T))
            if nv: out.append(('T', (c,) + T, nv, rows))
    return out

def block_L_count(n, N, leq, E):
    """leaf blocks L(c;x,y): one unknown P^c_{x,xy} (c not in {x,y}, c <= x); free iff N(c) is a subset of {x}."""
    cnt = 0
    for a, b in E:
        for x, y in ((a, b), (b, a)):
            for c in range(n):
                if c not in (x, y) and leq(c, x) and N[c] <= {x}: cnt += 1
    return cnt

def block_T(n, N, leq, c, T):
    t = sorted(T)
    alpha = {}
    for i in range(3):
        a, b2, d = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
        if d in N[b2] and leq(c, a): alpha[i] = len(alpha)
    if not alpha: return 0, []
    rows = [{alpha[i]: 1 for i in alpha}]                    # (A)
    for i in alpha:                                           # z outside T + {c}
        if any(z not in T and z != c and z in N[t[i]] for z in N[c]): rows.append({alpha[i]: 1})
    for i in range(3):                                        # z = t_i
        a, b2, d = t[i], t[(i + 1) % 3], t[(i + 2) % 3]
        if b2 in N[a] and d in N[a] and c in N[a]:
            row = {}
            if (i + 1) % 3 in alpha: row[alpha[(i + 1) % 3]] = 1
            if (i + 2) % 3 in alpha: row[alpha[(i + 2) % 3]] = row.get(alpha[(i + 2) % 3], 0) - 1
            rows.append(row)
    return len(alpha), rows

def block_dims(n, E, p, detail=False):
    E = [tuple(sorted(e)) for e in E]
    N, leq = setup(n, E)
    out = {'D': 0, 'S': 0, 'L': 0, 'T': 0}
    for u, w in E:
        nv, rows = block_D(n, N, leq, E, u, w); out['D'] += nv - rank(rows, nv, p)
    for y in range(n):
        nv, rows = block_S(n, N, leq, y); out['S'] += nv - rank(rows, nv, p)
    out['L'] = block_L_count(n, N, leq, E)
    for c in range(n):
        for T in itertools.combinations([v for v in range(n) if v != c], 3):
            nv, rows = block_T(n, N, leq, c, set(T)); out['T'] += nv - rank(rows, nv, p)
    return out if detail else sum(out.values())
