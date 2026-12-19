"""H2 part 1 + 3: flattening SNF instance certificates (Encabulator lattice_smith),
and comparison of Encabulator Der_0 dims with the conjectured closed form
dim Der_0 = n + #{(i,j), i!=j : for every edge e with j in e, i not in e, (e-j)+i is an edge}.
Also brute-force check of transitivity of that relation on all 3-uniform hypergraphs, n<=6 (my code, L1)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

import sys, json, itertools
sys.path.insert(0, HERE)
from systems import hyper_T
import solve
R = json.load(open(os.path.join(ROOT, 'H2', 'h2_results.json')))

def rel(n, E):
    E = {frozenset(e) for e in E}
    return {(i, j) for i in range(n) for j in range(n) if i != j and
            all((e - {j}) | {i} in E for e in E if j in e and i not in e)}

def flattenings(n, edges):
    T = hyper_T(n, [tuple(sorted(e)) for e in edges]); m = len(edges)
    idx3 = list(itertools.product(range(n), repeat=3))
    F = {}
    # F1: row a, col (b,c,e); F2: row b; F3: row c; F4: row e, col (a,b,c)
    for mode in (0, 1, 2):
        cols = []
        for (x, y) in itertools.product(range(n), repeat=2):
            for e in range(m):
                col = [0]*n
                for a in range(n):
                    t = [x, y]; t.insert(mode, a); t = tuple(t)
                    if t in T and T[t][0] == e: col[a] = T[t][1]
                cols.append(col)
        F[f'F{mode+1}'] = cols
    F['F4'] = [[(T[t][1] if t in T and T[t][0] == e else 0) for e in range(m)] for t in idx3]
    return F

def collapse(cols):
    """Remove zero columns and columns equal up to sign to an earlier one (SNF-preserving
    column operations). Returns matrix with rows = original rows."""
    seen, keep = set(), []
    for c in cols:
        t = tuple(c)
        if not any(t) or t in seen or tuple(-x for x in t) in seen: continue
        seen.add(t); keep.append(c)
    return [list(r) for r in zip(*keep)] if keep else []

out = {}
for k, v in R.items():
    n, E = v['n'], v['edges']
    F = flattenings(n, E)
    snf = {}
    for name, cols in F.items():
        M = collapse(cols)
        nrows = n if name != 'F4' else len(E)
        res = solve.call('lattice_smith', {'matrix': M})
        assert res['verified']
        d = [int(x) for x in res['certificate']['diagonal']]
        snf[name] = {'full_shape': [nrows, len(cols)], 'collapsed_shape': [len(M), len(M[0])],
                     'diagonal': d, 'rank': res['rank']}
    nge1 = len({x for e in E for x in e})
    pred = n + len(rel(n, E))
    out[k] = {'snf': snf, 'n_ge1': nge1, 'pred_dim': pred, 'enc_dim': v['dim_Der0']}
    print(k, {nm: (s['diagonal'], s['full_shape']) for nm, s in snf.items()}, 'n>=1', nge1,
          '| pred', pred, 'enc', v['dim_Der0']['Q'])
# transitivity brute force
bad = 0; tested = 0
for n in range(3, 7):
    trip = list(itertools.combinations(range(n), 3))
    for mask in range(1 << len(trip)):
        if n == 6 and mask % 7: continue  # subsample n=6 (2^20)
        E = [trip[i] for i in range(len(trip)) if mask >> i & 1]
        r = rel(n, E); tested += 1
        for (i, j) in r:
            for (j2, k) in r:
                if j2 == j and i != k and (i, k) not in r: bad += 1
out['_transitivity'] = {'hypergraphs_tested': tested, 'violations': bad}
print('transitivity tested', tested, 'violations', bad)
json.dump(out, open(os.path.join(ROOT, 'H2', 'h2b_results.json'), 'w'))
