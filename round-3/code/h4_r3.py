"""Round 3, H4: Encabulator certificates for the Theorem C witnesses.

Every tensor transform, flattening, Hermite/Smith form, inverse and determinant below is an Encabulator call
(tensors.applyTensorMode, tensors.flattenTensor, lattice_hermite, lattice_smith, exact_matrix). Python only moves
data between calls, clears denominators and compares results.

For each representative graph G and prime p:
  1. vicinal preorder: the shear v_u -> v_u + v_w is tested as in round 2 (T_G x0 g^T x1 g^T has no non-edge column);
  2. witness lattice Lam (rule P or Q of Theorem C), basis by lattice_hermite;
  3. E_L = Z-span of the brackets of Lam (fold of lattice_hermite), T_L = T_G x0 g^T x1 g^T x2 h^{-1};
     T_L integral and SNF(F1) = SNF(F2) = 1^n, SNF(F3) = 1^m by lattice_smith;
  4. Lemma L obstruction: index [Lam cap V_(D1 u D2) : (Lam cap V_D1) + (Lam cap V_D2)] via lattice_hermite
     (row echelon with the outside coordinates first) and exact_matrix determinants; must be > 1;
  5. F_p slice-rank profile of T_L and of T_G (ad(x) by applyTensorMode, rank mod p from the lattice_smith diagonal),
     when the projective space is small enough. A different profile is a self-contained non-isomorphism certificate."""
import os, sys, json, itertools
from fractions import Fraction as Fr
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
    r = r.get('value', r.get('result', r)) if isinstance(r, dict) else r
    return r.get('result', r) if isinstance(r, dict) and 'shape' not in r and 'rows' not in r else r
def MT(M): return {'shape': [len(M), len(M[0])], 'entries': [str(x) for r in M for x in r]}
def T(M): return MT([list(r) for r in zip(*M)])
def F(x): return Fr(str(x))

REPS = {  # name: (n, edges, rule expected by the proof)
    '2K2':          (4, [(0, 1), (2, 3)]),
    'P4':           (4, [(0, 1), (1, 2), (2, 3)]),
    'C4':           (4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
    'bowtie':       (5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (3, 4)]),
    'P3+K2':        (5, [(0, 1), (1, 2), (3, 4)]),
    '3K2':          (6, [(0, 1), (2, 3), (4, 5)]),
    'K3+K3':        (6, [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]),
    'G4-A(C7)':     (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (0, 6)]),
    'G4-C(P7)':     (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]),
    'G4-D':         (7, [(0, 1), (1, 2), (2, 3), (0, 3), (2, 4), (4, 5), (5, 6)]),
}
PRIMES = [2, 3]
PROFILE_MAX_POINTS = int(os.environ.get('PROFILE_MAX_POINTS', '130'))

def structure_tensor(n, edges):
    m = len(edges); ent = ['0'] * (n * n * m)
    for k, (a, b) in enumerate(edges):
        ent[(a * n + b) * m + k] = '1'; ent[(b * n + a) * m + k] = '-1'
    return {'shape': [n, n, m], 'entries': ent}

def hermite_rows(rows):
    """Encabulator HNF (row echelon) of integer rows; folds in chunks of <= 12 rows."""
    vs = [list(map(int, r)) for r in rows if any(int(x) for x in r)]; basis = []
    while vs:
        take = 12 - len(basis); chunk = basis + vs[:take]; vs = vs[take:]
        res = call('lattice_hermite', {'matrix': chunk}); assert res['verified']
        basis = [[int(x) for x in r] for r in res['certificate']['form'] if any(int(x) for x in r)]
    return basis

def smith_diag(rows):
    sm = call('lattice_smith', {'matrix': rows}); assert sm['verified']
    return [int(x) for x in sm['certificate']['diagonal']]

def lattice_basis(gens, den):
    """basis (rows) of the lattice spanned by rational gens with common denominator den."""
    H = hermite_rows([[int(F(x) * den) for x in v] for v in gens])
    return [[Fr(x, den) for x in r] for r in H]

def vicinal(n, edges, TG):
    m = len(edges); ed = set(edges)
    nonedge_cols = [a * n + b for a in range(n) for b in range(n) if a < b and (a, b) not in ed]
    allowed = set()
    for w in range(n):
        for u in range(n):
            if w == u: continue
            g = [[int(i == j) + int(i == w and j == u) for j in range(n)] for i in range(n)]
            T2 = tcall('applyTensorMode', tcall('applyTensorMode', TG, 0, T(g)), 1, T(g))
            Fl = tcall('flattenTensor', T2, [2]); C = Fl['columns']
            if not any(str(Fl['entries'][r * C + c]) not in ('0',) for c in nonedge_cols for r in range(m)):
                allowed.add((w, u))
    return allowed                        # (w,u) allowed  <=>  w <= u

def witness_gens(n, edges, allowed, p):
    N = {i: set() for i in range(n)}
    for a, b in edges: N[a].add(b); N[b].add(a)
    leq = lambda w, u: w == u or (w, u) in allowed
    inc = [(a, b) for a in range(n) for b in range(a + 1, n) if not leq(a, b) and not leq(b, a)]
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for a, b in inc:
        if b in N[a] or N[a] & N[b]:
            x = [Fr(0)] * n; x[a] = x[b] = Fr(1, p)
            down = lambda s: sorted({w for w in range(n) if leq(w, s)})
            return {'rule': 'P', 'pair': [a, b], 'adjacent': b in N[a]}, I + [x], down(a), down(b)
    comp, seen = [], set()
    for s in range(n):
        if s in seen: continue
        st, c = [s], set()
        while st:
            v = st.pop()
            if v not in c: c.add(v); st.extend(N[v] - c)
        seen |= c; comp.append(sorted(c))
    C1, C2 = comp[0], comp[1]; a = C1[0]; b = min(N[a]); c = C2[0]; d = min(N[c])
    x = [Fr(0)] * n; x[a] = x[d] = Fr(1, p); y = [Fr(0)] * n; y[b] = y[c] = Fr(1, p)
    return {'rule': 'Q', 'edges': [[a, b], [c, d]]}, I + [x, y], C1, sorted(set(range(n)) - set(C1))

def cap(n, Lam, D, den):
    out = [i for i in range(n) if i not in D]; order = out + list(D)
    H = hermite_rows([[int(v[i] * den) for i in order] for v in Lam])
    return [[Fr(x, den) for x in r[len(out):]] for r in H if not any(r[:len(out)])]

def detq(rows, den):
    if not rows: return Fr(1)
    r = call('exact_matrix', {'operation': 'determinant', 'matrix': [[int(x * den) for x in row] for row in rows]})
    return abs(F(r.get('value', r))) / Fr(den) ** len(rows)

def obstruction(n, Lam, D1, D2, den):
    U = sorted(set(D1) | set(D2))
    def emb(rows, D): return [[r[D.index(i)] if i in D else Fr(0) for i in U] for r in rows]
    c1, c2, cu = cap(n, Lam, D1, den), cap(n, Lam, D2, den), cap(n, Lam, U, den)
    summ = lattice_basis(emb(c1, list(D1)) + emb(c2, list(D2)), den)
    assert len(summ) == len(U) == len(cu)
    return detq(summ, den) / detq(cu, den)

def profile(n, m, TL, p):
    hist = {}
    for v in itertools.product(range(p), repeat=n):
        nz = [x for x in v if x]
        if not nz or nz[0] != 1: continue
        A = tcall('applyTensorMode', TL, 0, MT([list(v)]))          # shape [1, n, m]: ad(v) rows j
        ent = [int(F(x)) for x in A['entries']]
        rows = [ent[j * m:(j + 1) * m] for j in range(n)]
        r = sum(1 for d in smith_diag(rows) if d % p) if any(any(r) for r in rows) else 0
        hist[r] = hist.get(r, 0) + 1
    return dict(sorted(hist.items()))

out = {}
only = sys.argv[1:] if len(sys.argv) > 1 else list(REPS)
# whole run -> H4/h4_r3.json; a subset (for running in parallel) -> H4/h4_r3_part_<first name>.json
dst = os.path.join(ROOT, 'H4', 'h4_r3.json' if len(sys.argv) == 1 else f'h4_r3_part_{only[0]}.json')
for name in only:
    n, edges = REPS[name]; edges = [tuple(sorted(e)) for e in edges]; m = len(edges)
    TG = structure_tensor(n, edges)
    c0 = NCALLS[0]
    allowed = vicinal(n, edges, TG)
    total = all((a, b) in allowed or (b, a) in allowed for a in range(n) for b in range(a + 1, n))
    rec = {'n': n, 'edges': edges, 'allowed_shears': sorted(allowed), 'threshold': total, 'per_prime': {}}
    for p in PRIMES:
        meta, gens, D1, D2 = witness_gens(n, edges, allowed, p)
        den = p
        Lam = lattice_basis(gens, den)                               # rows; g = columns
        g = [list(col) for col in zip(*Lam)]                         # n x n, columns = basis
        T2 = tcall('applyTensorMode', tcall('applyTensorMode', TG, 0, T(g)), 1, T(g))
        Fl = tcall('flattenTensor', T2, [2]); R, C = Fl['rows'], Fl['columns']
        ent = [F(x) for x in Fl['entries']]
        brk = [[ent[r * C + c] for r in range(R)] for c in range(C)]
        Eb = lattice_basis(brk, p * p)                               # basis of E_L (rows)
        assert len(Eb) == m
        h = [list(col) for col in zip(*Eb)]
        hinv = call('exact_matrix', {'operation': 'inverse', 'matrix': [[str(x) for x in r] for r in h]})
        hinv = hinv.get('matrix', hinv.get('value'))
        TL = tcall('applyTensorMode', T2, 2, MT(hinv))
        integral = all(F(x).denominator == 1 for x in TL['entries'])
        TLi = {'shape': TL['shape'], 'entries': [str(F(x)) for x in TL['entries']]}
        snf = {}
        for lab, axes in (('F1', [0]), ('F2', [1]), ('F3', [2])):
            Fq = tcall('flattenTensor', TLi, axes); RR, CC = Fq['rows'], Fq['columns']
            e2 = [int(F(x)) for x in Fq['entries']]
            cols = [[e2[r * CC + c] for r in range(RR)] for c in range(CC)]
            snf[lab] = smith_diag(hermite_rows(cols))
        trivial = snf['F1'] == [1] * n and snf['F2'] == [1] * n and snf['F3'] == [1] * m
        idx = obstruction(n, Lam, D1, D2, p)
        rec_p = {'witness': meta, 'Lambda_basis_rows': [[str(x) for x in r] for r in Lam],
                 'E_basis_rows': [[str(x) for x in r] for r in Eb], 'T_L_integral': integral, 'snf': snf,
                 'flattening_snf_trivial': trivial, 'D1': D1, 'D2': D2, 'obstruction_index': str(idx)}
        npts = (p ** n - 1) // (p - 1)
        if npts <= PROFILE_MAX_POINTS:
            pl, ps = profile(n, m, TLi, p), profile(n, m, TG, p)
            rec_p['profile_L'] = pl; rec_p['profile_std'] = ps; rec_p['profile_differs'] = pl != ps
        rec['per_prime'][str(p)] = rec_p
        print(name, 'p', p, meta['rule'], 'integral', integral, 'trivial', trivial, 'index', idx,
              'profile_differs', rec_p.get('profile_differs'), flush=True)
    rec['calls'] = NCALLS[0] - c0
    out[name] = rec
    out['_calls'] = NCALLS[0]
    json.dump(out, open(dst, 'w'), indent=1)          # written after every graph
print('calls', NCALLS[0])
