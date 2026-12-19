"""SEARCH (my code, L1). For each graph G (no isolated vertices) and each subspace W of F_p^n, test the lattice
Lam_W = {x in Z^n : x mod p in W}  (= p Z^n + lift W; every lattice between pZ^n and Z^n, up to the torus scaling
that also covers Z^n + lift(W)/p). Record whether L_W has trivial F1 (F2, F3 are automatic/equal) and whether its
F_p slice-rank profile differs from n_G (=> not isomorphic to n_G(Z))."""
import itertools, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h4_screen as H
from fractions import Fraction as Fr

def rref_subspaces(n, p):
    """All subspaces of F_p^n as lists of basis rows (RREF enumeration)."""
    out = [[]]
    for k in range(1, n + 1):
        for piv in itertools.combinations(range(n), k):
            free = [(i, j) for i in range(k) for j in range(piv[i] + 1, n) if j not in piv]
            for vals in itertools.product(range(p), repeat=len(free)):
                rows = [[0] * n for _ in range(k)]
                for i in range(k): rows[i][piv[i]] = 1
                for (i, j), v in zip(free, vals): rows[i][j] = v
                out.append(rows)
    return out

def lattice_gens(n, p, W):
    gens = [[Fr(p * int(i == j)) for j in range(n)] for i in range(n)]
    gens += [[Fr(x) for x in r] for r in W]
    return H.hnf_basis(gens, n)

def screen(n, E, p=2, stop_at_first=False):
    m = len(E); T0 = H.std_T(n, E); prof0 = H.slice_profile(n, m, T0, p)
    found = []; admissible = 0
    for W in rref_subspaces(n, p):
        if len(W) in (0, n): continue          # pZ^n and Z^n: standard
        Lam = lattice_gens(n, p, W); st = H.structure(n, E, Lam)
        if st is None: continue
        Eb, T = st
        if not H.f1_ok(n, m, T)[0]: continue
        admissible += 1
        prof = H.slice_profile(n, m, T, p)
        if prof != prof0:
            found.append({'W': W, 'profile_L': prof, 'profile_G': prof0})
            if stop_at_first: break
    return admissible, found

if __name__ == '__main__':
    src = json.load(open(sys.argv[1]))          # round-2 threshold_screen.json
    mode = sys.argv[2]                          # 'disconnected' or 'threshold'
    res = []
    for g in src['graphs']:
        n, E = g['n'], [tuple(e) for e in g['edges']]
        if mode == 'disconnected' and (g['threshold'] or g['nonrigid_witness'] is not None): continue
        if mode == 'threshold' and (not g['threshold'] or n > 5): continue
        adm, found = screen(n, E, 2, stop_at_first=(mode == 'disconnected'))
        res.append({'n': n, 'edges': E, 'admissible_nonstandard_lattices': adm, 'distinguished': found[:1]})
        print(mode, n, E, 'admissible', adm, 'distinguished', len(found), found[0]['W'] if found else '', flush=True)
    json.dump(res, open(sys.argv[3], 'w'), indent=1)
