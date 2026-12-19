"""Round 4, H3: Encabulator certificates for the cycle and path families (round-1 builder and solver).

Theorem Z (round-4/H3/README.md) predicts dim Z^2_{-2} = 0 over every field for C_n, n >= 5. The path data
(dim 4 over Q, F3, F5, F7 and 6 over F2 for n >= 5) is an observation that this extends to n = 8, 9.
Run from round-4/:  python3 code/h3_r4.py"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, '..', 'round-1', 'code'))
from systems import ce_weight_minus2
import solve, resolve
FAM = {f'C{n}': (n, [(i, i + 1) for i in range(n - 1)] + [(0, n - 1)]) for n in (5, 6, 8, 9)}
FAM.update({f'P{n}': (n, [(i, i + 1) for i in range(n - 1)]) for n in (8, 9)})
out = {}
for name, (n, E) in FAM.items():
    c0 = len(solve.LOG); blocks = []
    for w, vs, rows in ce_weight_minus2(n, E).blocks():
        b = solve.solve_block(rows, len(vs), tries=3)
        for p in b.get('unresolved', []) or []:
            cert = resolve.certify(rows, int(p)); b['rank'][p] = cert['rank_p']; b.setdefault('exact_modp', []).append(cert)
        b['unresolved'] = []; b['weight'] = list(w); b['matrix'] = rows
        blocks.append(b)
    dims = {str(f): sum(b['cols'] - b['rank'][f] for b in blocks) for f in ['Q', *solve.PRIMES]}
    out[name] = {'n': n, 'edges': E, 'dims': dims, 'calls': len(solve.LOG) - c0, 'blocks': blocks}
    print(name, dims, 'calls', len(solve.LOG) - c0, flush=True)
    json.dump(out, open(os.path.join(ROOT, 'H3', 'h3_r4_families.json'), 'w'))
print('calls', len(solve.LOG))
