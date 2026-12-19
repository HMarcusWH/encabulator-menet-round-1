"""Round 4, H3 (own code): full-system dims (round-1 builder) over Q, F2, F3 for every graph up to a size.
Run from round-4/:  python3 code/h3_all.py ../round-1/code code ../round-3/H4/graphs_le7.json H3/h3_all_n6.json 6"""
import sys, os, json
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
from systems import ce_weight_minus2
import h4_screen as H
src = json.load(open(sys.argv[3])); out = []
for g in src['graphs']:
    n, E = g['n'], [tuple(e) for e in g['edges']]
    if n > int(sys.argv[5]): continue
    S = ce_weight_minus2(n, E); d = {'Q': 0, 2: 0, 3: 0}
    for w, ks, rows in S.blocks():
        rq = H.rank_mod(rows, 1000003) if rows else 0; d['Q'] += len(ks) - rq
        for p in (2, 3): d[p] += len(ks) - (H.rank_mod(rows, p) if rows else 0)
    out.append({'n': n, 'edges': E, 'dims': {str(k): v for k, v in d.items()}})
json.dump(out, open(sys.argv[4], 'w'))
print(len(out))
