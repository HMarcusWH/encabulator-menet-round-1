"""Round 4, H4: Encabulator certificates that close the round-3 gaps.

  python3 code/h4_r4.py lemmaR <graph> [<graph> ...]
      Lemma R (intrinsic down-sets), per vertex u of each graph, with x_S = sum of v_s over s in S:
        rank_Q ad(x_{down(u)}) = deg u, and rank_Q ad(x_{{u,w}}) > deg u for every w outside down(u).
      Here down(u) = {w : w <= u} comes from the Encabulator shear test (round 2 method). ad(x) is the contraction
      T_G x0 x (tensors.applyTensorMode), and its rank is core_linear (verified). By the monotonicity of rho, this shows
      that V_{down(u)} is the unique component of the rank locus X_{deg u} that contains v_u. Output:
      H4/lemmaR_<first graph>.json.

  python3 code/h4_r4.py profile <p> <graph>
      The F_p slice-rank profile of the Theorem C witness and of the standard form, for the pairs that round 3 skipped
      (n >= 6 at p = 3). T_L is rebuilt exactly as in round 3. ad(x) for up to 16 points (the tensors extent cap) is obtained in one
      applyTensorMode call, and the rank mod p of each point comes from the lattice_smith diagonal. Output:
      H4/profile_p<p>_<graph>.json.

Graph names are the keys of REPS in h4_lib.py (the round-3 representatives)."""
import os, sys, json, itertools
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import h4_lib as L

def rank_q(M):
    if not any(any(x for x in r) for r in M): return 0
    res = L.call('core_linear', {'matrix': [[str(x) for x in r] for r in M]}); assert res['verified']
    return int(res['rank'])

def ad_matrix(TG, n, m, S):
    x = [[1 if i in S else 0 for i in range(n)]]
    A = L.tcall('applyTensorMode', TG, 0, L.MT(x))                 # shape [1, n, m]
    ent = [int(L.F(v)) for v in A['entries']]
    return [ent[j * m:(j + 1) * m] for j in range(n)]

def lemma_r(name):
    n, edges = L.REPS[name]; edges = [tuple(sorted(e)) for e in edges]; m = len(edges)
    TG = L.structure_tensor(n, edges); c0 = L.NCALLS[0]
    allowed = L.vicinal(n, edges, TG)
    down = {u: sorted({w for w in range(n) if w == u or (w, u) in allowed}) for u in range(n)}
    rec = {'n': n, 'edges': edges, 'down_sets': {str(u): d for u, d in down.items()}, 'vertices': {}}
    ok_all = True
    for u in range(n):
        deg = rank_q(ad_matrix(TG, n, m, {u}))
        rd = rank_q(ad_matrix(TG, n, m, set(down[u])))
        outside = {}
        for w in range(n):
            if w in down[u]: continue
            outside[str(w)] = rank_q(ad_matrix(TG, n, m, {u, w}))
        ok = rd == deg and all(r > deg for r in outside.values())
        ok_all &= ok
        rec['vertices'][str(u)] = {'deg_from_rank': deg, 'rank_down_u': rd, 'rank_u_w_for_w_outside': outside,
                                   'lemma_R_holds': ok}
    rec['lemma_R_holds_all'] = ok_all; rec['calls'] = L.NCALLS[0] - c0
    print(name, 'Lemma R', ok_all, 'calls', rec['calls'], flush=True)
    return rec

def witness_tensor(name, p):
    n, edges = L.REPS[name]; edges = [tuple(sorted(e)) for e in edges]; m = len(edges)
    TG = L.structure_tensor(n, edges)
    allowed = L.vicinal(n, edges, TG)
    meta, gens, D1, D2 = L.witness_gens(n, edges, allowed, p)
    Lam = L.lattice_basis(gens, p); g = [list(col) for col in zip(*Lam)]
    T2 = L.tcall('applyTensorMode', L.tcall('applyTensorMode', TG, 0, L.T(g)), 1, L.T(g))
    Fl = L.tcall('flattenTensor', T2, [2]); R, C = Fl['rows'], Fl['columns']
    ent = [L.F(x) for x in Fl['entries']]
    Eb = L.lattice_basis([[ent[r * C + c] for r in range(R)] for c in range(C)], p * p); assert len(Eb) == m
    h = [list(col) for col in zip(*Eb)]
    hinv = L.call('exact_matrix', {'operation': 'inverse', 'matrix': [[str(x) for x in r] for r in h]})
    hinv = hinv.get('matrix', hinv.get('value'))
    TL = L.tcall('applyTensorMode', T2, 2, L.MT(hinv))
    assert all(L.F(x).denominator == 1 for x in TL['entries'])
    return n, m, meta, TG, {'shape': TL['shape'], 'entries': [str(L.F(x)) for x in TL['entries']]}

def profile_batched(n, m, Ten, p):
    pts = [v for v in itertools.product(range(p), repeat=n) if any(v) and next(x for x in v if x) == 1]
    B = max(1, min(16, 4096 // (n * m))); hist = {}          # the tensors domain caps each extent at 16
    for i in range(0, len(pts), B):
        chunk = pts[i:i + B]
        A = L.tcall('applyTensorMode', Ten, 0, L.MT([list(v) for v in chunk]))   # shape [len, n, m]
        ent = [int(L.F(x)) for x in A['entries']]
        for k in range(len(chunk)):
            rows = [ent[(k * n + j) * m:(k * n + j + 1) * m] for j in range(n)]
            r = sum(1 for d in L.smith_diag(rows) if d % p) if any(any(x for x in r) for r in rows) else 0
            hist[r] = hist.get(r, 0) + 1
    return {str(k): v for k, v in sorted(hist.items())}

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'lemmaR':
        names = sys.argv[2:]; out = {}
        dst = os.path.join(ROOT, 'H4', f'lemmaR_{names[0]}.json')
        for nm in names:
            out[nm] = lemma_r(nm); out['_calls'] = L.NCALLS[0]
            json.dump(out, open(dst, 'w'), indent=1)
    elif mode == 'profile':
        p = int(sys.argv[2]); nm = sys.argv[3]
        n, m, meta, TG, TL = witness_tensor(nm, p)
        pl = profile_batched(n, m, TL, p); ps = profile_batched(n, m, TG, p)
        out = {'graph': nm, 'p': p, 'witness': meta, 'profile_L': pl, 'profile_std': ps, 'profile_differs': pl != ps,
               '_calls': L.NCALLS[0]}
        json.dump(out, open(os.path.join(ROOT, 'H4', f'profile_p{p}_{nm}.json'), 'w'), indent=1)
        print(nm, 'p', p, 'differs', pl != ps, pl, ps, 'calls', L.NCALLS[0], flush=True)
