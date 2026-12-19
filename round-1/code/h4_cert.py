"""H4 certificates for non-rigid witnesses. Inputs (Lam, T_L) built by h4_screen helpers;
all checks are Encabulator calls:
 (a) Q-iso: det(g) != 0, det(h) != 0; h * T_L(i,j) == [g_i, g_j]_G   (exact_matrix multiply/determinant)
 (b) SNF(F1)=SNF(F2)=1^7, SNF(F3)=1^m: column lattice folded with lattice_hermite (<=12 rows per call),
     final lattice_smith on the folded basis
 (c) non-iso over Z: histogram of rank_F2 ad(v) over the 127 points of P^6(F2), each rank from
     lattice_smith (odd invariant factors), for L and for n_G(Z)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

import sys, json, itertools
from fractions import Fraction as Fr
sys.path.insert(0, HERE)
import h4_screen as H, solve

def fold_span(vectors, dim):
    """Encabulator-certified Z-basis of span(vectors) in Z^dim; returns Smith diagonal of it."""
    vs = []
    seen = set()
    for v in vectors:
        t = tuple(v)
        if any(t) and t not in seen and tuple(-x for x in t) not in seen: seen.add(t); vs.append(list(v))
    basis = []
    while vs:
        take = 12 - len(basis)
        chunk = basis + vs[:take]; vs = vs[take:]
        res = solve.call('lattice_hermite', {'matrix': chunk})
        assert res['verified']; Hm = res['certificate']['form']
        if Hm is None: raise RuntimeError(list(res.keys()))
        basis = [[int(x) for x in r] for r in Hm if any(int(x) for x in r)]
    sm = solve.call('lattice_smith', {'matrix': basis})
    assert sm['verified']
    return [int(x) for x in sm['certificate']['diagonal']], len(basis)

def profile(n, m, T, p=2):
    hist = {}
    for v in itertools.product(range(p), repeat=n):
        nz = [x for x in v if x]
        if not nz or nz[0] != 1: continue
        ad = [[sum(v[i] * T[(i, j)][e] for i in range(n)) for j in range(n)] for e in range(m)]
        if not any(any(r) for r in ad): r = 0
        else:
            sm = solve.call('lattice_smith', {'matrix': ad})
            r = sum(1 for d in sm['certificate']['diagonal'] if int(d) % p)
        hist[r] = hist.get(r, 0) + 1
    return dict(sorted(hist.items()))

WIT = {'G4-A': ([(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6)], [0,0,0,0,0,1,1]),
       'G4-C': ([(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)], [0,0,0,0,1,1,0]),
       'G4-D': ([(0,1),(1,2),(2,3),(0,3),(2,4),(4,5),(5,6)], [0,0,0,0,1,1,0])}
n = 7; out = {}
for name, (E, x) in WIT.items():
    E = [tuple(sorted(e)) for e in E]; m = len(E)
    gens = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] + [[Fr(t, 2) for t in x]]
    Lam = H.hnf_basis(gens, n)
    Eb, T = H.structure(n, E, Lam)
    s = lambda q: str(q) if q.denominator != 1 else int(q)
    g = [[s(Lam[j][i]) for j in range(n)] for i in range(n)]       # columns = basis vectors
    h = [[s(Eb[j][i]) for j in range(m)] for i in range(m)]
    dg = solve.call('exact_matrix', {'operation': 'determinant', 'matrix': g})['value']
    dh = solve.call('exact_matrix', {'operation': 'determinant', 'matrix': h})['value']
    pairs = [(i, j) for i in range(n) for j in range(n)]
    ok_iso = True
    eidx = {e: k for k, e in enumerate(E)}
    for st in range(0, len(pairs), 24):
        ch = pairs[st:st + 24]
        TL = [[T[pq][e] for pq in ch] for e in range(m)]
        prod = solve.call('exact_matrix', {'operation': 'multiply', 'matrix': h, 'other': TL})['matrix']
        for c, (i, j) in enumerate(ch):
            tgt = [Lam[i][a] * Lam[j][b] - Lam[i][b] * Lam[j][a] for (a, b) in E]
            ok_iso &= all(Fr(prod[e][c]) == tgt[e] for e in range(m))
    F1cols = [[T[(i, j)][e] for i in range(n)] for j in range(n) for e in range(m)]
    F2cols = [[T[(j, i)][e] for i in range(n)] for j in range(n) for e in range(m)]
    F3cols = [T[pq] for pq in pairs]
    snf = {k: fold_span(c, d) for k, c, d in (('F1', F1cols, n), ('F2', F2cols, n), ('F3', F3cols, m))}
    T0 = H.std_T(n, E)
    pL, p0 = profile(n, m, T), profile(n, m, T0)
    out[name] = {'edges': E, 'x_over_2': x, 'Lambda_basis_columns': g, 'E_basis_columns': h,
                 'det_g': dg, 'det_h': dh, 'Q_iso_verified': ok_iso,
                 'T_L': {f'{i},{j}': T[(i, j)] for (i, j) in pairs if any(T[(i, j)]) and i < j},
                 'snf': {k: v[0] for k, v in snf.items()}, 'F2_slice_profile_L': pL, 'F2_slice_profile_std': p0,
                 'non_iso_certified': pL != p0}
    print(name, 'det', dg, dh, 'iso', ok_iso, 'snf', {k: v[0] for k, v in snf.items()}, '\n  profile L', pL, '\n  profile G', p0, flush=True)
json.dump(out, open(os.path.join(ROOT, 'H4', 'h4_cert.json'), 'w'))
print('calls', len(solve.LOG))
