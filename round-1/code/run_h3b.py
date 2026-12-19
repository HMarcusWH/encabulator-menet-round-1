import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
import sys, json
sys.path.insert(0, HERE)
from systems import ce_weight_minus2
import solve, resolve
F = os.path.join(ROOT, 'H3', 'h3_results.json')
out = json.load(open(F))
if 'G3-E' not in out:
    E = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(2,4),(3,4),(4,5),(5,6)]
    S = ce_weight_minus2(7, E)
    blocks = []
    for w, ks, rows in S.blocks():
        b = solve.solve_block(rows, len(ks), tries=3)
        b['weight'] = list(w); b['vars'] = [list(map(str, k)) for k in ks]; b['matrix'] = rows
        blocks.append(b)
    out['G3-E'] = {'edges': E, 'blocks': blocks}
    print('G3-E blocks done', len(solve.LOG), flush=True)
for k, v in out.items():
    for b in v['blocks']:
        for p in b.get('unresolved', []) or []:
            p = int(p)
            cert = resolve.certify(b['matrix'], p)
            b['rank'][str(p)] = cert['rank_p']; b['rank'].pop(p, None)
            b.setdefault('exact_modp', []).append(cert)
        b['unresolved'] = []
    tot = {}
    for f in ['Q', '2', '3', '5', '7']:
        tot[f] = sum(b['cols'] - (b['rank'][f] if f in b['rank'] else b['rank'][int(f)]) for b in v['blocks'])
    v['dim_H2_minus2'] = tot
    jumps = []
    for b in v['blocks']:
        rq = b['rank']['Q']
        for f in ['2', '3', '5', '7']:
            rp = b['rank'][f] if f in b['rank'] else b['rank'][int(f)]
            if rp < rq: jumps.append({'weight': b['weight'], 'p': int(f), 'rank_Q': rq, 'rank_p': rp, 'cols': b['cols'], 'method': b['method']})
    v['jumps'] = jumps
    print(k, tot, 'jump blocks', len(jumps), sorted({j['p'] for j in jumps}), flush=True)
json.dump(out, open(os.path.join(ROOT, 'H3', 'h3_final.json'), 'w'))
print('calls', len(solve.LOG))
