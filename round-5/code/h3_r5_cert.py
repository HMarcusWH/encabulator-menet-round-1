"""Round 5, H3: Encabulator certificates for the Block Theorem on the five holdout graphs.
For every nonempty block (D edge blocks, S vertex blocks, L leaf blocks, T triangle blocks) the block's integer matrix
is built from the explicit local equations (code/h3_blocks.py) and its rank over Q, F2, F3, F5, F7 is certified by the
Encabulator with round 1's pipeline (lattice_smith up to 12x12; otherwise core_linear + exact_matrix minors, and
mod-p kernel certificates for primes the minors leave open). Block dimensions are summed and compared with the
round-1 certified answers.
Run from round-5/:  ENC_TRANSCRIPT=H3/calls_h3_r5.jsonl python3 code/h3_r5_cert.py ../round-1/code code H3/h3_r5_blocks.json"""
import sys, json
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
import solve, resolve
from h3_blocks import blocks
G = {'G3-A': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0)], 'G3-B': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)],
     'G3-C': [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6)],
     'G3-D': [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(0,4),(1,5),(2,6)],
     'G3-E': [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(2,4),(3,4),(4,5),(5,6)]}
ROUND1 = {'G3-A': [0,0,0,0,0], 'G3-B': [4,6,4,4,4], 'G3-C': [42,126,42,42,42], 'G3-D': [21,30,22,21,21],
          'G3-E': [2,3,5,2,2]}   # Q, F2, F3, F5, F7 (round-1 certified)
F = ['Q', 2, 3, 5, 7]
def dense(nv, rows):
    seen, M = set(), []
    for r in rows:
        v = [r.get(j, 0) for j in range(nv)]
        if not any(v): continue
        key = tuple(v); neg = tuple(-x for x in v)
        if key in seen or neg in seen: continue
        seen.add(key); M.append(v)
    return M
out = {}
for g, E in G.items():
    recs, tot = [], {str(f): 0 for f in F}
    for kind, label, nv, rows in blocks(7, E):
        M = dense(nv, rows)
        if not M:
            rk = {f: 0 for f in F}; meth = 'no equations'
            b = {}
        else:
            b = solve.solve_block(M, nv)
            rk = dict(b['rank']); meth = b['method']
            for p in b.get('unresolved', []):
                c = resolve.certify(M, p); rk[p] = c['rank_p']; b.setdefault('kernel_certs', []).append(c)
        dims = {str(f): nv - rk[f] for f in F}
        for f in F: tot[str(f)] += dims[str(f)]
        if any(dims.values()) or kind == 'D':
            recs.append({'block': kind, 'label': label, 'vars': nv, 'matrix': M, 'method': meth, 'dims': dims,
                         **({'smith': b['smith']} if 'smith' in b else {}),
                         **({'minor_dets': b['minor_dets']} if 'minor_dets' in b else {})})
    agree = [tot[str(f)] for f in F] == ROUND1[g]
    out[g] = {'edges': E, 'total': tot, 'round1': dict(zip(map(str, F), ROUND1[g])), 'agree': agree,
              'nonzero_or_edge_blocks': recs}
    print(g, tot, 'agree with round 1:', agree, 'calls so far', len(solve.LOG), flush=True)
out['_calls'] = len(solve.LOG)
json.dump(out, open(sys.argv[3], 'w'), indent=1)
