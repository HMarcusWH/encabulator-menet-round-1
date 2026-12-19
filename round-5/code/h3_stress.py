"""Round 5, H3 (own code, L1): randomized stress test of the closed forms (Theorems F, B2, B3) against the block
systems on larger graphs with rich vicinal preorders (twin blow-ups, threshold graphs, random graphs), n = 8..12;
plus the Block Theorem against the full round-1 cocycle system on a sample of n = 8 graphs.
Run from round-5/:  python3 code/h3_stress.py ../round-1/code ../round-4/code code H3/stress.json"""
import sys, json, random, itertools
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2]); sys.path.insert(0, sys.argv[3])
from h3_blocks import setup, block_D, rank, block_dims
from h3_closed import closed_dim, delta2_closed, delta3_closed
rng = random.Random(20261219)
def blowup():
    k = rng.randint(3, 5); base = [(a, b) for a, b in itertools.combinations(range(k), 2) if rng.random() < 0.6]
    sizes = [rng.randint(1, 3) for _ in range(k)]; clique = [rng.random() < 0.5 for _ in range(k)]
    vid = []; 
    for i in range(k): vid.append(list(range(len(sum(vid, [])), len(sum(vid, [])) + sizes[i])))
    E = set()
    for i in range(k):
        if clique[i]: E |= {tuple(sorted(p)) for p in itertools.combinations(vid[i], 2)}
    for a, b in base: E |= {tuple(sorted((x, y))) for x in vid[a] for y in vid[b]}
    n = sum(sizes)
    for _ in range(rng.randint(0, 2)):                          # sprinkle a few pendant leaves
        x = rng.randrange(n); E.add((x, n)); n += 1
    return n, sorted(E)
def threshold():
    n = rng.randint(8, 11); E = []
    for v in range(1, n):
        if rng.random() < 0.5: E += [(u, v) for u in range(v)]
    return n, E
def randg():
    n = rng.randint(8, 11); pr = rng.choice([0.2, 0.35, 0.5, 0.7])
    return n, [e for e in itertools.combinations(range(n), 2) if rng.random() < pr]
res = {'graphs': 0, 'edge_blocks': 0, 'mismatch_F': 0, 'mismatch_B2': 0, 'mismatch_B3': 0, 'kinds': {}}
for it in range(450):
    kind = ['blowup', 'threshold', 'random'][it % 3]
    n, E = {'blowup': blowup, 'threshold': threshold, 'random': randg}[kind]()
    if n > 12 or not E: continue
    res['graphs'] += 1; res['kinds'][kind] = res['kinds'].get(kind, 0) + 1
    if closed_dim(n, E) != block_dims(n, E, 0): res['mismatch_F'] += 1
    N, leq = setup(n, [tuple(sorted(e)) for e in E])
    for u, w in E:
        nv, rows = block_D(n, N, leq, [tuple(sorted(e)) for e in E], u, w); res['edge_blocks'] += 1
        if nv - rank(rows, nv, 2) != delta2_closed(n, E, u, w): res['mismatch_B2'] += 1
        if nv - rank(rows, nv, 3) != delta3_closed(n, E, u, w): res['mismatch_B3'] += 1
# Block Theorem vs full system on n = 8 samples
from systems import ce_weight_minus2
import h4_screen as H
full_bad = 0; full_n = 0
for it in range(24):
    n = 8; kind = it % 3
    if kind == 0:
        n0, E = blowup()
        if n0 != 8: continue
    elif kind == 1:
        E = [(u, v) for v in range(1, 8) for u in range(v) if rng.random() < 0.5]
    else:
        E = [e for e in itertools.combinations(range(8), 2) if rng.random() < 0.4]
    if not E: continue
    S = ce_weight_minus2(8, [tuple(e) for e in E]); d = {p: 0 for p in (2, 3, 5)}
    for w, ks, rows in S.blocks():
        for p in d: d[p] += len(ks) - (H.rank_mod(rows, p) if rows else 0)
    full_n += 1
    if any(d[p] != block_dims(8, E, p) for p in d): full_bad += 1
res['full_system_n8'] = {'graphs': full_n, 'mismatches': full_bad}
json.dump(res, open(sys.argv[4], 'w'), indent=1); print(json.dumps(res))
