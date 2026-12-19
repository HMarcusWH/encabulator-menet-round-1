"""Round 5, H3 (own code, L1): Theorem F (pure counting) vs exact block ranks over Q, and the B2 / B3 closed forms
vs edge-block ranks over F2 / F3, on every graph with n <= 7 (networkx atlas, 1,253 graphs).
Run from round-5/:  python3 code/h3_closed_check.py code H3/atlas_le7.json H3/closed_check.json"""
import sys, json
sys.path.insert(0, sys.argv[1])
from h3_blocks import setup, block_D, rank, block_dims
from h3_closed import closed_dim, delta2_closed, delta3_closed
gs = json.load(open(sys.argv[2]))['graphs']
res = {'graphs': 0, 'mismatch_F': 0, 'edge_blocks': 0, 'mismatch_B2': 0, 'mismatch_B3': 0}
for g in gs:
    n, E = g['n'], [tuple(e) for e in g['edges']]
    if not n: continue
    res['graphs'] += 1
    if closed_dim(n, E) != block_dims(n, E, 0): res['mismatch_F'] += 1
    N, leq = setup(n, E)
    for u, w in E:
        nv, rows = block_D(n, N, leq, E, u, w); res['edge_blocks'] += 1
        if nv - rank(rows, nv, 2) != delta2_closed(n, E, u, w): res['mismatch_B2'] += 1
        if nv - rank(rows, nv, 3) != delta3_closed(n, E, u, w): res['mismatch_B3'] += 1
json.dump(res, open(sys.argv[3], 'w'), indent=1); print(json.dumps(res))
