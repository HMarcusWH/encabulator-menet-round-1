"""Round 4, H2 (own code, L1 check of the written-out proof in H2/README.md):
dim Der_0 = n + #{(i,j): i != j, i >= j} over Q, F2, F3, with i >= j  <=>  every edge e containing j but not i has
(e - {j}) + {i} in E. Checked on every 3-uniform hypergraph (labelled) with n <= 5 and on random ones with n = 6, 7.
Run from round-4/:  python3 code/h2_formula_check.py ../round-1/code code H2/formula_check.json"""
import sys, os, json, itertools, random
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
from systems import der0_system
import h4_screen as H
def formula(n, E):
    Es = {frozenset(e) for e in E}
    ge = lambda i, j: all((e - {j}) | {i} in Es for e in Es if j in e and i not in e)
    return n + sum(1 for i in range(n) for j in range(n) if i != j and ge(i, j))
def dims(n, E):
    S = der0_system(n, E); d = {'Q': 0, '2': 0, '3': 0}
    for w, ks, rows in S.blocks():
        for key, p in (('Q', 1000003), ('2', 2), ('3', 3)):
            d[key] += len(ks) - (H.rank_mod(rows, p) if rows else 0)
    return d
rng = random.Random(1); stats = {'checked': 0, 'fail': 0, 'by_n': {}}; fails = []
cases = []
for n in range(3, 6):
    trip = list(itertools.combinations(range(n), 3))
    for mask in range(1, 1 << len(trip)):
        cases.append((n, [trip[k] for k in range(len(trip)) if mask >> k & 1]))
for n, count in ((6, 1500), (7, 300)):
    trip = list(itertools.combinations(range(n), 3))
    for _ in range(count):
        E = [t for t in trip if rng.random() < rng.choice((0.2, 0.4, 0.6, 0.8))]
        if E: cases.append((n, E))
for n, E in cases:
    f = formula(n, E); d = dims(n, E); stats['checked'] += 1
    stats['by_n'][str(n)] = stats['by_n'].get(str(n), 0) + 1
    if any(v != f for v in d.values()): stats['fail'] += 1; fails.append({'n': n, 'edges': E, 'dims': d, 'formula': f})
stats['failures'] = fails[:20]
print(json.dumps({k: v for k, v in stats.items() if k != 'failures'}), len(fails))
json.dump(stats, open(sys.argv[3], 'w'), indent=1)
