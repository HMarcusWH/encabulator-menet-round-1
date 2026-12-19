import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
import sys, json
sys.path.insert(0, HERE)
from systems import ce_weight_minus2
import solve
G3 = {'G3-A': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0)], 'G3-B': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)],
      'G3-C': [(0,i) for i in range(1,7)], 'G3-D': [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(0,4),(1,5),(2,6)],
      'G3-E': [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(2,4),(3,4),(4,5),(5,6)]}
out = {}
for k, E in G3.items():
    blocks, tot = solve.solve_system(ce_weight_minus2(7, E))
    unres = [(b['weight'], b['unresolved'], b['gcd_of_minor_dets']) for b in blocks if b.get('unresolved')]
    jumps = [(b['weight'], b['cols'], b['rank']) for b in blocks if b['rank']['Q'] is not None and
             any(b['rank'][p] is not None and b['rank'][p] < b['rank']['Q'] for p in solve.PRIMES)]
    out[k] = {'edges': E, 'dim_H2_minus2': tot, 'unresolved_blocks': unres, 'jump_blocks': jumps, 'blocks': blocks}
    print(k, tot, 'unresolved', unres, 'jumps', jumps, 'calls so far', len(solve.LOG), flush=True)
    json.dump(out, open(os.path.join(ROOT, 'H3', 'h3_results.json'), 'w'))
