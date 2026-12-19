"""Round 3, H3: Encabulator certificates for the star family K_{1,k}, k = 3..8.

Conjecture S (from code/h3_families.py, own search code):
    dim_Q  Z^2_CE(n_G, n_G)_{-2} = k(k+1),      dim_F2 = k^2 (k+1) / 2,   no jump at p = 3, 5, 7.
Here G3-C of the holdout is K_{1,6}: 42 and 126.

The equation builder is round-1's systems.ce_weight_minus2. Each torus-weight block is solved by round-1's
Encabulator pipeline (solve.solve_block, then resolve.certify for the primes the minor gcds leave open):
lattice_smith for blocks up to 12x12; core_linear + exact_matrix minors otherwise; mod-p kernels checked by
exact_matrix multiply. Run from round-3/:  python3 code/h3_r3.py [k ...]"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
R1 = os.path.join(ROOT, '..', 'round-1', 'code')
sys.path.insert(0, R1)
from systems import ce_weight_minus2
import solve, resolve

ks = [int(x) for x in sys.argv[1:]] or [3, 4, 5, 6, 7, 8]
out = {}
for k in ks:
    n = k + 1; E = [(0, i) for i in range(1, k + 1)]
    c0 = len(solve.LOG); blocks = []
    for w, vs, rows in ce_weight_minus2(n, E).blocks():
        b = solve.solve_block(rows, len(vs), tries=3)
        for p in b.get('unresolved', []) or []:
            cert = resolve.certify(rows, int(p))
            b['rank'][p] = cert['rank_p']; b.setdefault('exact_modp', []).append(cert)
        b['unresolved'] = []
        b['weight'] = list(w); b['vars'] = [list(map(str, v)) for v in vs]; b['matrix'] = rows
        blocks.append(b)
    dims = {str(f): sum(b['cols'] - b['rank'][f] for b in blocks) for f in ['Q', *solve.PRIMES]}
    jumps = {}
    for b in blocks:
        for p in solve.PRIMES:
            d = b['rank']['Q'] - b['rank'][p]
            if d: jumps.setdefault(str(p), {}).setdefault(f"{d} (block {b['cols']} vars)", 0)
            if d: jumps[str(p)][f"{d} (block {b['cols']} vars)"] += 1
    pred = {'Q': k * (k + 1), '2': k * k * (k + 1) // 2}
    ok = dims['Q'] == pred['Q'] and dims['2'] == pred['2'] and all(dims[str(p)] == pred['Q'] for p in (3, 5, 7))
    out[f'K1,{k}'] = {'n': n, 'dims': dims, 'predicted': pred, 'matches_conjecture_S': ok,
                      'jump_blocks': jumps, 'calls': len(solve.LOG) - c0, 'blocks': blocks}
    print(f'K1,{k}', dims, 'conjecture S', ok, 'calls', len(solve.LOG) - c0, flush=True)
json.dump(out, open(os.path.join(ROOT, 'H3', 'h3_r3_stars.json'), 'w'))
print('calls', len(solve.LOG))
