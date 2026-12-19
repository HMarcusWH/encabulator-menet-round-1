"""Round 3, H3 (search, own code, L1): dim Z^2_CE(n_G, n_G)_{-2} over Q, F2, F3, F5 for graph families,
using the round-1 equation builder (systems.ce_weight_minus2), block by torus weight.
Run from round-3/:  python3 code/h3_families.py ../round-1/code H3/families.json
dim_K = #vars - rank_K; the jump at p is sum over blocks of (rank_Q - rank_p) = #invariant factors divisible by p."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, sys.argv[1])            # path to round-1/code (systems.py)
sys.path.insert(0, HERE)
from systems import ce_weight_minus2
import h4_screen as H
BIGP = 1000003
def dims(n, E, primes=(2, 3, 5)):
    S = ce_weight_minus2(n, E); out = {'Q': 0, **{p: 0 for p in primes}}; jb = {p: [] for p in primes}
    for w, ks, rows in S.blocks():
        rq = H.rank_mod(rows, BIGP) if rows else 0
        out['Q'] += len(ks) - rq
        for p in primes:
            rp = H.rank_mod(rows, p) if rows else 0
            out[p] += len(ks) - rp
            if rp != rq: jb[p].append((list(w), rq - rp, len(ks)))
    return out, jb
fam = {}
for k in range(2, 9): fam[f'K1,{k}'] = (k + 1, [(0, i) for i in range(1, k + 1)])
for n in range(3, 10): fam[f'P{n}'] = (n, [(i, i + 1) for i in range(n - 1)])
for n in range(3, 10): fam[f'C{n}'] = (n, [(i, i + 1) for i in range(n - 1)] + [(0, n - 1)])
for n in range(3, 7): fam[f'K{n}'] = (n, [(i, j) for i in range(n) for j in range(i + 1, n)])
res = {}
for name, (n, E) in fam.items():
    d, jb = dims(n, E)
    res[name] = {'n': n, 'm': len(E), 'dims': {str(k): v for k, v in d.items()},
                 'jump_blocks': {str(p): v for p, v in jb.items() if v}}
    print(name, d, {p: [(x[1]) for x in v] for p, v in jb.items() if v}, flush=True)
json.dump(res, open(sys.argv[2], 'w'), indent=1)
