"""Round 5 referee pass: Encabulator certificates on boundary instances (isolated vertices, K1, K2, small paths, K3/K4
at p = 3, m = 0 hypergraphs, hypergraphs with isolated vertices).
H3: each graph is certified twice by the Encabulator, independently:
  (i)  the FULL weight -2 cocycle system from round 1's builder (systems.ce_weight_minus2, torus blocks), and
  (ii) the round-5 local blocks (code/h3_blocks.py),
and both are compared with the closed formulas (code/h3_closed.py) and the definition-literal own-code rank
(code/audit_literal.py). H2: round 1's Der0 builder, certified by the Encabulator, against the formula.
Run from round-5/:  ENC_TRANSCRIPT=audit/calls_boundary.jsonl python3 code/boundary_cert.py ../round-1/code code audit/boundary_cert.json"""
import sys, json
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
import solve, resolve, systems
from h3_blocks import blocks
from h3_closed import closed_dim, delta2_closed, delta3_closed
from audit_literal import h3_literal, h2_literal, h2_formula
F = ['Q', 2, 3, 5, 7]

def cert_rows(M, nv):
    if not M: return {f: 0 for f in F}, 'no equations'
    b = solve.solve_block(M, nv); rk = dict(b['rank'])
    for p in b.get('unresolved', []): rk[p] = resolve.certify(M, p)['rank_p']
    return rk, b['method']

def dense(nv, rows):
    seen, M = set(), []
    for r in rows:
        v = [r.get(j, 0) for j in range(nv)]
        if not any(v): continue
        k = tuple(v); nk = tuple(-x for x in v)
        if k in seen or nk in seen: continue
        seen.add(k); M.append(v)
    return M

def full_system(S):
    tot = {str(f): 0 for f in F}
    for w, ks, rows in S.blocks():
        rk, _ = cert_rows(rows, len(ks))
        for f in F: tot[str(f)] += len(ks) - rk[f]
    return tot

def block_system(n, E):
    tot = {str(f): 0 for f in F}
    for kind, label, nv, rows in blocks(n, E):
        rk, _ = cert_rows(dense(nv, rows), nv)
        for f in F: tot[str(f)] += nv - rk[f]
    return tot

H3 = {'K1': (1, []), 'K2': (2, [(0,1)]), 'K2+K1': (3, [(0,1)]), 'K2+2K1': (4, [(0,1)]), 'P3=K1,2': (3, [(0,1),(1,2)]),
      'P4': (4, [(0,1),(1,2),(2,3)]), '2K2': (4, [(0,1),(2,3)]), 'K3': (3, [(0,1),(0,2),(1,2)]),
      'K4': (4, [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]), 'C4': (4, [(0,1),(1,2),(2,3),(3,0)]),
      'K1,3': (4, [(0,1),(0,2),(0,3)]), 'P5': (5, [(0,1),(1,2),(2,3),(3,4)]), 'C5': (5, [(0,1),(1,2),(2,3),(3,4),(4,0)]),
      'K3+K1': (4, [(0,1),(0,2),(1,2)])}
EXPECT = {'K1': [0]*5, 'K2': [3]*5, 'K2+K1': [5]*5, 'P3=K1,2': [6]*5, 'K3': [6,6,9,6,6], 'K4': [10,10,20,10,10],
          'K1,3': [12,18,12,12,12], 'P5': [4,6,4,4,4], 'C5': [0]*5}     # hand-derived in REFEREE_PASS.md
out = {'H3': {}, 'H2': {}}
for g, (n, E) in H3.items():
    full = full_system(systems.ce_weight_minus2(n, E))
    blk = block_system(n, E)
    lit = dict(zip(map(str, F), [h3_literal(n, E, 1000003)] + [h3_literal(n, E, p) for p in (2, 3, 5, 7)]))
    cl = {'Q': closed_dim(n, E)}
    rec = {'n': n, 'edges': E, 'encabulator_full_system': full, 'encabulator_blocks': blk, 'own_literal': lit,
           'closed_formula_F': cl['Q'], 'hand': dict(zip(map(str, F), EXPECT[g])) if g in EXPECT else None}
    rec['agree'] = (full == blk == lit and full['Q'] == cl['Q'] == full['5'] == full['7']
                    and (g not in EXPECT or [full[str(f)] for f in F] == EXPECT[g]))
    out['H3'][g] = rec
    print('H3', g, [full[str(f)] for f in F], 'agree', rec['agree'], 'calls', len(solve.LOG), flush=True)
H2 = {'n0': (0, []), 'n1': (1, []), 'n3,m0': (3, []), 'single edge': (3, [(0,1,2)]),
      'single edge + isolated': (4, [(0,1,2)]), 'two edges share a pair': (4, [(0,1,2),(0,1,3)]),
      'K5(3) complete': (5, [(a,b,c) for a in range(5) for b in range(a+1,5) for c in range(b+1,5)]),
      'H2-4 + isolated': (6, [(0,1,2),(2,3,4)])}
for h, (n, E) in H2.items():
    enc = full_system(systems.der0_system(n, E)) if n else {str(f): 0 for f in F}
    lit = [h2_literal(n, E, p) for p in (1000003, 2, 3, 5, 7)]
    fm = h2_formula(n, E)
    agree = [enc[str(f)] for f in F] == lit == [fm] * 5
    out['H2'][h] = {'n': n, 'edges': E, 'encabulator': enc, 'own_literal': lit, 'formula': fm, 'agree': agree}
    print('H2', h, [enc[str(f)] for f in F], 'formula', fm, 'agree', agree, flush=True)
out['_calls'] = len(solve.LOG)
json.dump(out, open(sys.argv[3], 'w'), indent=1)
print('calls', len(solve.LOG))
