"""Round 5, H3 (own code, L1): Block Theorem vs the full round-1 cocycle system, on every graph with n <= 7
(networkx graph atlas: 1,253 graphs, including empty, disconnected and isolated-vertex graphs).
Full system: round-1 builder systems.ce_weight_minus2, ranks mod p for p in 2,3,5,7 and mod 1000003 (proxy for Q).
Blocks: exact over Q (Fractions) and over F_p.
Run from round-5/:  python3 code/h3_block_check.py ../round-1/code ../round-4/code code H3/atlas_le7.json H3/block_check.json"""
import sys, json
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2]); sys.path.insert(0, sys.argv[3])
from systems import ce_weight_minus2
import h4_screen as H
from h3_blocks import block_dims
src = json.load(open(sys.argv[4]))['graphs']
P = [2, 3, 5, 7]; bad = []; rows_out = []
for g in src:
    n, E = g['n'], [tuple(e) for e in g['edges']]
    full = {'Q~': 0, **{p: 0 for p in P}}
    if n:
        S = ce_weight_minus2(n, E)
        for w, ks, rows in S.blocks():
            full['Q~'] += len(ks) - (H.rank_mod(rows, 1000003) if rows else 0)
            for p in P: full[p] += len(ks) - (H.rank_mod(rows, p) if rows else 0)
    blk = {'Q': block_dims(n, E, 0) if n else 0, **{p: (block_dims(n, E, p) if n else 0) for p in P}}
    ok = blk['Q'] == full['Q~'] and all(blk[p] == full[p] for p in P)
    if not ok: bad.append({'n': n, 'edges': E, 'full': full, 'blocks': blk})
    rows_out.append({'n': n, 'edges': E, 'dims': {str(k): v for k, v in blk.items()}})
res = {'graphs': len(src), 'mismatches': len(bad), 'bad': bad[:20],
       'jump_primes_seen': sorted({p for r in rows_out for p in P if r['dims'][str(p)] != r['dims']['Q']}),
       'dims': rows_out}
json.dump(res, open(sys.argv[5], 'w'))
print('graphs', len(src), 'mismatches', len(bad), 'jump primes seen', res['jump_primes_seen'])
