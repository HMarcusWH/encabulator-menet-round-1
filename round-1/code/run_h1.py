"""H1 instances over F2: dim QCent, dim Comm (Encabulator Smith/rank per weight block, rank mod 2),
plus membership certificates for every leaf shift E_{w,u} (Encabulator exact_matrix multiply)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

import sys, json
sys.path.insert(0, HERE)
from systems import qcent_comm
import solve
G = {'K1': (1, []), '2K1': (2, []), 'K2': (2, [(0,1)]), 'K2+K1': (3, [(0,1)]), 'P3': (3, [(0,1),(1,2)]),
     'K3': (3, [(0,1),(0,2),(1,2)]), 'P4': (4, [(0,1),(1,2),(2,3)]), 'K13': (4, [(0,1),(0,2),(0,3)]),
     'C4': (4, [(0,1),(1,2),(2,3),(0,3)]), 'paw': (4, [(0,1),(0,2),(1,2),(2,3)]), '2K2': (4, [(0,1),(2,3)]),
     'K4-e': (4, [(0,1),(0,2),(1,2),(1,3),(2,3)]), 'K4': (4, [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]),
     'K3+K1': (4, [(0,1),(0,2),(1,2)]), 'P5': (5, [(0,1),(1,2),(2,3),(3,4)]), 'K14': (5, [(0,i) for i in range(1,5)]),
     'bull': (5, [(0,1),(0,2),(1,2),(1,3),(2,4)]), 'C5': (5, [(0,1),(1,2),(2,3),(3,4),(0,4)]),
     'spider': (5, [(0,1),(0,2),(2,3),(0,4)])}
out = {}
for name, (n, E) in G.items():
    leaves = [(w, [x for e in E for x in e if w in e and x != w][0]) for w in range(n)
              if sum(1 for e in E if w in e) == 1]
    r = {}
    for which in ('qcent', 'comm'):
        S = qcent_comm(n, E, which)
        blocks, tot = solve.solve_system(S)
        assert tot['2'] is not None, (name, which)
        r[which] = {'dim_F2': tot['2'], 'dim_Q': tot['Q'], 'nblocks': len(blocks)}
        if which == 'qcent': Sq, bq = S, blocks
    # leaf-shift membership in QCent (char 2): plug the vector into each block's equations
    mem = []
    for (w, u) in leaves:
        key = ('M', w, u)  # coefficient of b_w in E(b_u)
        ok = True
        for b in bq:
            if str(key[0]) == b['vars'][0][0] and [str(x) for x in key] in b['vars'] and b['matrix']:
                vec = [[1 if v == [str(x) for x in key] else 0] for v in b['vars']]
                prod = solve.call('exact_matrix', {'operation': 'multiply', 'matrix': b['matrix'], 'other': vec})
                vals = [int(x[0]) for x in prod['matrix']]
                ok = ok and vals is not None and all(v % 2 == 0 for v in vals)
        mem.append({'leaf': w, 'nbr': u, 'in_QCent_mod2': ok})
    out[name] = {'n': n, 'edges': E, **r, 'leaves': len(leaves), 'leaf_shifts': mem,
                 'H1_holds': r['qcent']['dim_F2'] - r['comm']['dim_F2'] == len(leaves)}
    print(name, 'QCent', r['qcent']['dim_F2'], 'Comm', r['comm']['dim_F2'], 'leaves', len(leaves),
          'diff ok', out[name]['H1_holds'], 'shifts', all(m['in_QCent_mod2'] for m in mem), flush=True)
json.dump(out, open(os.path.join(ROOT, 'H1', 'h1_results.json'), 'w'))
print('calls', len(solve.LOG))
