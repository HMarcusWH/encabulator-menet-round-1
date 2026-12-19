"""Input builders for Track 2. These only BUILD integer linear systems from the
benchmark definitions; all ranks / Smith forms are computed by the Encabulator.
Systems are split by the torus (Z^n vertex-weight) grading, which every equation
respects, so each block is an independent system."""
from itertools import combinations, permutations
from collections import defaultdict

def wt_v(n, i):
    w = [0]*n; w[i] = 1; return tuple(w)
def wt_add(*ws):
    return tuple(sum(x) for x in zip(*ws))
def wt_neg(w): return tuple(-x for x in w)

class System:
    """Equations as dict var->int coeff; vars carry a weight."""
    def __init__(self): self.vars = {}; self.eqs = []
    def var(self, key, weight):
        if key not in self.vars: self.vars[key] = weight
        return key
    def add(self, eq):
        eq = {k: c for k, c in eq.items() if c}
        if eq: self.eqs.append(eq)
    def blocks(self):
        byw = defaultdict(list)
        for k, w in self.vars.items(): byw[w].append(k)
        eqw = defaultdict(list)
        for e in self.eqs:
            ws = {self.vars[k] for k in e}
            assert len(ws) == 1, ws
            eqw[ws.pop()].append(e)
        out = []
        for w, ks in byw.items():
            ks = sorted(ks, key=str)
            idx = {k: i for i, k in enumerate(ks)}
            rows = []
            seen = set()
            for e in eqw.get(w, []):
                r = [0]*len(ks)
                for k, c in e.items(): r[idx[k]] = c
                # drop duplicate rows up to sign (preserves row lattice)
                key = tuple(r); neg = tuple(-x for x in r)
                if key in seen or neg in seen: continue
                seen.add(key); rows.append(r)
            out.append((w, ks, rows))
        return out

# ---------- H2: 3-Lie Der_0 ----------
def hyper_T(n, edges):
    """T[(a,b,c)] = (edge index, sign) for distinct a,b,c forming an edge."""
    eidx = {tuple(sorted(e)): i for i, e in enumerate(edges)}
    T = {}
    for a, b, c in permutations(range(n), 3):
        s = tuple(sorted((a, b, c)))
        if s in eidx:
            perm = [s.index(x) for x in (a, b, c)]
            inv = sum(1 for i in range(3) for j in range(i+1, 3) if perm[i] > perm[j])
            T[(a, b, c)] = (eidx[s], -1 if inv % 2 else 1)
    return T

def der0_system(n, edges):
    edges = [tuple(sorted(e)) for e in edges]
    m = len(edges)
    ew = [wt_add(*(wt_v(n, x) for x in e)) for e in edges]
    S = System()
    A = lambda i, j: S.var(('A', i, j), wt_add(wt_v(n, i), wt_neg(wt_v(n, j))))  # D v_j = sum_i A[i,j] v_i
    B = lambda f, e: S.var(('B', f, e), wt_add(ew[f], wt_neg(ew[e])))             # D e_e = sum_f B[f,e] e_f
    for i in range(n):
        for j in range(n): A(i, j)
    for f in range(m):
        for e in range(m): B(f, e)
    T = hyper_T(n, edges)
    for a, b, c in combinations(range(n), 3):
        for f in range(m):
            eq = defaultdict(int)
            if (a, b, c) in T:
                e, s = T[(a, b, c)]
                eq[B(f, e)] += s
            for pos in range(3):
                trip = [a, b, c]
                for i in range(n):
                    t2 = trip.copy(); t2[pos] = i
                    t2 = tuple(t2)
                    if t2 in T and T[t2][0] == f:
                        eq[A(i, trip[pos])] -= T[t2][1]
            S.add(eq)
    return S

# ---------- graph Lie algebra n_G ----------
def graph_basis(n, edges):
    edges = [tuple(sorted(e)) for e in edges]
    N = n + len(edges)
    wt = [wt_v(n, i) for i in range(n)] + [wt_add(wt_v(n, u), wt_v(n, v)) for u, v in edges]
    deg = [1]*n + [2]*len(edges)
    br = {}
    for k, (u, v) in enumerate(edges):
        br[(u, v)] = {n+k: 1}; br[(v, u)] = {n+k: -1}
    return N, wt, deg, br, edges

def bracket(br, x, y):
    """x,y: dict basis->coeff (linear in unknowns, coeffs may be dicts var->int)."""
    out = defaultdict(lambda: defaultdict(int))
    for a, ca in x.items():
        for b, cb in y.items():
            for c, s in br.get((a, b), {}).items():
                # ca, cb : dict var->int  or int ; exactly one of them is a dict
                if isinstance(ca, dict):
                    for k, v in ca.items(): out[c][k] += s*v*cb
                elif isinstance(cb, dict):
                    for k, v in cb.items(): out[c][k] += s*v*ca
                else:
                    out[c][None] += s*ca*cb
    return out

def ce_weight_minus2(n, edges):
    """Z^2_CE(n_G,n_G)_{-2}: phi1: V x E -> V, phi2: L2 E -> E."""
    N, wt, deg, br, edges = graph_basis(n, edges)
    S = System()
    def phi(a, b):
        """phi(b_a, b_b) as dict out-basis -> {var: coeff}."""
        if a == b: return {}
        s = 1
        if a > b: a, b = b, a; s = -1
        if deg[a] + deg[b] < 3: return {}
        tdeg = deg[a] + deg[b] - 2
        res = {}
        for c in range(N):
            if deg[c] == tdeg:
                k = S.var(('phi', a, b, c), wt_add(wt[c], wt_neg(wt[a]), wt_neg(wt[b])))
                res[c] = {k: s}
        return res
    for a in range(N):
        for b in range(a+1, N):
            phi(a, b)
    for x, y, z in combinations(range(N), 3):
        if deg[x] + deg[y] + deg[z] > 4: continue
        tot = defaultdict(lambda: defaultdict(int))
        for (p, q, r) in ((x, y, z), (y, z, x), (z, x, y)):
            t1 = bracket(br, {p: 1}, phi(q, r))
            for c, d in t1.items():
                for k, v in d.items(): tot[c][k] += v
            pq = br.get((p, q), {})
            for c0, s0 in pq.items():
                for c, d in phi(c0, r).items():
                    for k, v in d.items(): tot[c][k] -= s0*v
        for c, d in tot.items():
            S.add(dict(d))
    return S

def qcent_comm(n, edges, which):
    """Full End(n_G) (ungraded). which='qcent' or 'comm'."""
    N, wt, deg, br, edges = graph_basis(n, edges)
    S = System()
    def phi(j):
        return {i: {S.var(('M', i, j), wt_add(wt[i], wt_neg(wt[j]))): 1} for i in range(N)}
    for j in range(N): phi(j)
    for i in range(N):
        for j in range(i, N):
            if i == j:
                if which == 'comm':
                    t = bracket(br, phi(i), {i: 1})
                    for c, d in t.items(): S.add(dict(d))
                continue
            t = defaultdict(lambda: defaultdict(int))
            for part in (bracket(br, phi(i), {j: 1}), bracket(br, phi(j), {i: 1})):
                for c, d in part.items():
                    for k, v in d.items(): t[c][k] += v
            for c, d in t.items(): S.add(dict(d))
    return S
