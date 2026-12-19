"""Round 2, H4. Every tensor transform, flattening, inverse, determinant and Smith form is an Encabulator call.
Part 1: domination relation. For each ordered pair (w,u) the shear g = I + E_{w,u} (v_u -> v_u + v_w) is the V-part of a
        graded automorphism iff the transformed bracket tensor T_G x0 g^T x1 g^T vanishes on every non-edge column.
Part 2: round-1 witnesses replayed from their stored (g, h) -- no search: T_L = T_G x0 g^T x1 g^T x2 h^{-1}, flattenings and
        SNFs all computed by the Encabulator."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from enc import Enc
E = Enc(); NCALLS = [0]
def call(name, args):
    NCALLS[0] += 1
    r = E.call(name, args)
    if r['isError']: raise RuntimeError((name, str(r['result'])[:300]))
    return r['result']
def tcall(op, *args):
    r = call('domain_call', {'domain': 'tensors', 'operation': op, 'args': list(args)})
    return r.get('value', r.get('result', r)) if isinstance(r, dict) else r

G4 = {'G4-A': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(0,6)],
      'G4-B': [(0,1),(0,2),(1,2),(1,3),(1,4),(1,6),(2,3),(2,4),(2,5),(2,6),(3,6)],
      'G4-C': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)],
      'G4-D': [(0,1),(1,2),(2,3),(0,3),(2,4),(4,5),(5,6)]}
n = 7
def structure_tensor(edges):            # definition input: [v_a, v_b] = e_ab (a<b), skew
    m = len(edges); ent = ['0'] * (n * n * m)
    for k, (a, b) in enumerate(edges):
        ent[(a * n + b) * m + k] = '1'; ent[(b * n + a) * m + k] = '-1'
    return {'shape': [n, n, m], 'entries': ent}
def T(M):
    Mt = [list(r) for r in zip(*M)]
    return {'shape': [len(Mt), len(Mt[0])], 'entries': [str(x) for r in Mt for x in r]}
def MT(M):
    return {'shape': [len(M), len(M[0])], 'entries': [str(x) for r in M for x in r]}
def S(x): return str(x)

probe = tcall('reshapeTensor', {'shape': [1], 'entries': ['0']}, [1])
print('probe', probe)
out = {}
for name, edges in G4.items():
    edges = [tuple(sorted(e)) for e in edges]; m = len(edges); TG = structure_tensor(edges)
    nonedge_cols = [a * n + b for a in range(n) for b in range(n) if a < b and (a, b) not in edges]
    rel = {}
    for w in range(n):
        for u in range(n):
            if w == u: continue
            g = [[S(int(i == j) + int(i == w and j == u)) for j in range(n)] for i in range(n)]
            T1 = tcall('applyTensorMode', TG, 0, T(g))
            T2 = tcall('applyTensorMode', T1, 1, T(g))
            F = tcall('flattenTensor', T2, [2])          # rows: edge coordinate; columns: (i,j)
            cols = F['columns']; ent = F['entries']
            bad = [(c, r) for c in nonedge_cols for r in range(m) if ent[r * cols + c] not in ('0', 0)]
            rel[f'{w},{u}'] = {'automorphism': not bad, 'witness_nonzero_at_nonedge': bad[:1]}
    allowed = {tuple(map(int, k.split(','))) for k, v in rel.items() if v['automorphism']}
    incomparable = [(a, b) for a in range(n) for b in range(a + 1, n) if (a, b) not in allowed and (b, a) not in allowed]
    out[name] = {'edges': edges, 'shear_allowed': rel, 'incomparable_pairs': incomparable, 'total': not incomparable}
    print(name, 'allowed shears', len(allowed), 'incomparable pairs', incomparable, flush=True)

# Part 2: replay round-1 witnesses from stored g, h
r1 = json.load(open(os.path.join(ROOT, '..', 'round-1', 'H4', 'h4_cert.json')))
def fold_span(vectors):
    vs, seen = [], set()
    for v in vectors:
        t = tuple(v)
        if any(t) and t not in seen and tuple(-x for x in t) not in seen: seen.add(t); vs.append(list(v))
    basis = []
    while vs:
        take = 12 - len(basis); chunk = basis + vs[:take]; vs = vs[take:]
        res = call('lattice_hermite', {'matrix': chunk}); assert res['verified']
        basis = [[int(x) for x in r] for r in res['certificate']['form'] if any(int(x) for x in r)]
    sm = call('lattice_smith', {'matrix': basis}); assert sm['verified']
    return [int(x) for x in sm['certificate']['diagonal']]
for name in ('G4-A', 'G4-C', 'G4-D'):
    edges = [tuple(e) for e in r1[name]['edges']]; m = len(edges); TG = structure_tensor(edges)
    g = r1[name]['Lambda_basis_columns']; h = r1[name]['E_basis_columns']
    hinv = call('exact_matrix', {'operation': 'inverse', 'matrix': h})
    hinv = hinv.get('matrix', hinv.get('value'))
    TL = tcall('applyTensorMode', tcall('applyTensorMode', tcall('applyTensorMode', TG, 0, T(g)), 1, T(g)), 2, MT(hinv))
    integral = all('/' not in str(x) for x in TL['entries'])
    TLi = {'shape': TL['shape'], 'entries': [str(x) for x in TL['entries']]}
    snf = {}
    for lab, axes in (('F1', [0]), ('F2', [1]), ('F3', [2])):
        F = tcall('flattenTensor', TLi, axes)
        R, C = F['rows'], F['columns']; ent = [int(x) for x in F['entries']]
        colvecs = [[ent[r * C + c] for r in range(R)] for c in range(C)]
        snf[lab] = fold_span(colvecs)
    out[name]['round1_witness_replay'] = {'T_L_integral': integral, 'snf': snf,
                                          'T_L_tensor_from_encabulator': TLi}
    print(name, 'replay: integral', integral, 'SNF', snf, flush=True)
out['_calls'] = NCALLS[0]
json.dump(out, open(os.path.join(ROOT, 'H4', 'h4_r2.json'), 'w'), indent=1)
print('calls', NCALLS[0])
