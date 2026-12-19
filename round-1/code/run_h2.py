import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
import sys, json
sys.path.insert(0, HERE)
from systems import der0_system
import solve
H2 = {'H2-1': (4, [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]), 'H2-2': (4, [(0,1,2),(0,1,3),(0,2,3)]),
      'H2-3': (5, [(0,1,2),(1,2,3),(2,3,4)]), 'H2-4': (5, [(0,1,2),(2,3,4)]),
      'H2-5': (6, [(0,1,2),(3,4,5)]), 'H2-6': (6, [(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1)]),
      'H2-7': (6, [(0,1,2),(2,3,4),(4,5,0)])}
out = {}
for k, (n, E) in H2.items():
    blocks, tot = solve.solve_system(der0_system(n, E))
    tors = sorted({x for b in blocks for x in b.get('smith', []) if abs(x) > 1})
    out[k] = {'n': n, 'edges': E, 'dim_Der0': tot, 'nontrivial_smith_entries': tors, 'blocks': blocks}
    print(k, tot, 'torsion entries', tors, flush=True)
json.dump(out, open(os.path.join(ROOT, 'H2', 'h2_results.json'), 'w'))
print('calls', len(solve.LOG))
