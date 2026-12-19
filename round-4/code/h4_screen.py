"""H4 SCREENING (my code, exact Fractions/F_p, L1 heuristic search only; winners are certified
separately with the Encabulator). A Z-form with trivial F3 is determined by a V-lattice Lam in Q^n
(E-lattice = Z-span of brackets). Candidates: Lam = Z^n + Z x/p (super) and Lam = {y: xi.y = 0 mod p} (sub)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

import itertools, sys, json
from fractions import Fraction as Fr
from math import gcd

def hnf_basis(vecs, dim):
    """Z-basis of the lattice spanned by rational vecs (via integer HNF after clearing denominators)."""
    den = 1
    for v in vecs:
        for x in v: den = den * Fr(x).denominator // gcd(den, Fr(x).denominator)
    rows = [[int(Fr(x) * den) for x in v] for v in vecs]
    # integer row-HNF
    A = [r[:] for r in rows]; piv_rows = []
    r0 = 0
    for c in range(dim):
        # bring gcd to row r0
        while True:
            nz = [i for i in range(r0, len(A)) if A[i][c] != 0]
            if not nz: break
            i = min(nz, key=lambda i: abs(A[i][c]))
            A[r0], A[i] = A[i], A[r0]
            done = True
            for k in range(r0 + 1, len(A)):
                if A[k][c]:
                    q = A[k][c] // A[r0][c]
                    A[k] = [a - q * b for a, b in zip(A[k], A[r0])]
                    if A[k][c]: done = False
            if done: break
        if any(A[i][c] for i in range(r0, len(A))):
            r0 += 1
    B = [r for r in A[:r0]]
    return [[Fr(x, den) for x in r] for r in B]

def structure(n, edges, Lam):
    """T_L for V-basis Lam (list of n vectors in Q^n); returns (E-basis, T as dict (i,j)->int vector)."""
    eidx = {e: k for k, e in enumerate(edges)}; m = len(edges)
    def br(x, y):
        out = [Fr(0)] * m
        for (a, b), k in eidx.items():
            out[k] += x[a] * y[b] - x[b] * y[a]
        return out
    brs = {(i, j): br(Lam[i], Lam[j]) for i in range(n) for j in range(n)}
    Eb = hnf_basis([v for v in brs.values() if any(v)], m)
    if len(Eb) != m: return None
    # coordinates in Eb: solve
    import copy
    M = [list(col) for col in zip(*Eb)]  # m x m, columns are basis
    def coords(v):
        A = [M[i][:] + [v[i]] for i in range(m)]
        for c in range(m):
            p = next(i for i in range(c, m) if A[i][c] != 0)
            A[c], A[p] = A[p], A[c]
            A[c] = [x / A[c][c] for x in A[c]]
            for i in range(m):
                if i != c and A[i][c]:
                    f = A[i][c]; A[i] = [a - f * b for a, b in zip(A[i], A[c])]
        return [A[i][m] for i in range(m)]
    T = {k: coords(v) for k, v in brs.items()}
    assert all(x.denominator == 1 for v in T.values() for x in v)
    return Eb, {k: [int(x) for x in v] for k, v in T.items()}

def rank_mod(rows, p):
    A = [[x % p for x in r] for r in rows]; r = 0
    if not A: return 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
    return r

def f1_ok(n, m, T, primes=(2, 3, 5, 7)):
    # F1: rows i, columns (j,e); SNF trivial iff rank mod p = n for all p dividing ... check small primes + det
    rows = [[T[(i, j)][e] for j in range(n) for e in range(m)] for i in range(n)]
    return all(rank_mod(rows, p) == n for p in primes), rows

def slice_profile(n, m, T, p):
    """histogram of rank_Fp ad(v) over projective points v of F_p^n."""
    hist = {}
    for v in itertools.product(range(p), repeat=n):
        nz = [x for x in v if x]
        if not nz or nz[0] != 1: continue
        # ad(v): column j -> sum_i v_i T(i,j)
        cols = [[sum(v[i] * T[(i, j)][e] for i in range(n)) for e in range(m)] for j in range(n)]
        r = rank_mod(cols, p)
        hist[r] = hist.get(r, 0) + 1
    return dict(sorted(hist.items()))

def std_T(n, edges):
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    return structure(n, edges, I)[1]

if __name__ == '__main__':
    G4 = {'G4-A': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6)],
          'G4-B': [(0,1),(0,2),(1,2),(1,3),(1,4),(1,6),(2,3),(2,4),(2,5),(2,6),(3,6)],
          'G4-C': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)],
          'G4-D': [(0,1),(1,2),(2,3),(0,3),(2,4),(4,5),(5,6)]}
    n = 7
    res = {}
    for name, E in G4.items():
        E = [tuple(sorted(e)) for e in E]; m = len(E)
        T0 = std_T(n, E)
        prof0 = {p: slice_profile(n, m, T0, p) for p in (2, 3)}
        found = []
        for p in (2, 3):
            seen = set()
            for x in itertools.product(range(p), repeat=n):
                nz = [t for t in x if t]
                if not nz or nz[0] != 1: continue
                for kind in ('super', 'sub'):
                    if kind == 'super':
                        gens = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] + [[Fr(t, p) for t in x]]
                    else:
                        gens = [[Fr(int(i == j)) * (1 if x[i] == 0 else 0) for j in range(n)] for i in range(n)]
                        # sublattice {y : x.y = 0 mod p}
                        gens = []
                        k = next(i for i in range(n) if x[i])
                        for i in range(n):
                            e = [Fr(0)] * n; e[i] = Fr(1)
                            if i == k: e = [Fr(0)] * n; e[k] = Fr(p)
                            else: e[k] = Fr(-x[i] * pow(x[k], -1, p) % p)
                            gens.append(e)
                    Lam = hnf_basis(gens, n)
                    st = structure(n, E, Lam)
                    if st is None: continue
                    Eb, T = st
                    ok, _ = f1_ok(n, m, T)
                    if not ok: continue
                    supp = sum(1 for t in x if t)
                    if supp < 2: continue  # coordinate lattices are torus-equivalent to Z^n
                    prof = {q: slice_profile(n, m, T, q) for q in (2, 3)}
                    diff = [q for q in (2, 3) if prof[q] != prof0[q]]
                    found.append({'p': p, 'kind': kind, 'x': list(x), 'distinguishing_q': diff})
                    if diff and len([f for f in found if f['distinguishing_q']]) >= 3: break
                if len([f for f in found if f['distinguishing_q']]) >= 3: break
        adm = len(found); dist = [f for f in found if f['distinguishing_q']]
        res[name] = {'admissible_noncoordinate_candidates': adm, 'distinguished': dist[:3],
                     'std_profile': {str(q): v for q, v in prof0.items()}}
        print(name, 'admissible', adm, 'distinguished', len(dist), dist[:2], flush=True)
    json.dump(res, open(os.path.join(ROOT, 'H4', 'h4_screen.json'), 'w'))
