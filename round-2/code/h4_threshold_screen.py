"""SEARCH (my code, L1): test 'flattening-SNF rigid <=> threshold' on all graphs without isolated vertices, n<=6
(one representative per isomorphism class). Threshold graphs: proof of rigidity (see README). Non-threshold graphs:
look for an index-p super/sub-lattice Lam (p=2,3) with trivial F1 and an F_2 or F_3 slice-rank profile different from n_G."""
import itertools, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h4_screen as H
from fractions import Fraction as Fr

def canon(n, E):
    best = None
    for p in itertools.permutations(range(n)):
        k = tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in E))
        if best is None or k < best: best = k
    return best

def threshold(n, E):
    N = {i: {j for e in E for j in e if i in e and j != i} for i in range(n)}
    dom = lambda w, u: (N[w] - {u}) <= N[u]
    return all(dom(a, b) or dom(b, a) for a in range(n) for b in range(a + 1, n))

def witness(n, E):
    m = len(E); T0 = H.std_T(n, E)
    prof0 = {q: H.slice_profile(n, m, T0, q) for q in (2, 3)}
    for p in (2, 3):
        for x in itertools.product(range(p), repeat=n):
            nz = [t for t in x if t]
            if len(nz) < 2 or nz[0] != 1: continue
            for kind in ('super', 'sub'):
                if kind == 'super':
                    gens = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] + [[Fr(t, p) for t in x]]
                else:
                    k = next(i for i in range(n) if x[i]); gens = []
                    for i in range(n):
                        e = [Fr(0)] * n
                        if i == k: e[k] = Fr(p)
                        else: e[i] = Fr(1); e[k] = Fr(-x[i] * pow(x[k], -1, p) % p)
                        gens.append(e)
                Lam = H.hnf_basis(gens, n); st = H.structure(n, E, Lam)
                if st is None: continue
                Eb, T = st
                if not H.f1_ok(n, m, T)[0]: continue
                for q in (2, 3):
                    if H.slice_profile(n, m, T, q) != prof0[q]:
                        return {'p': p, 'kind': kind, 'x': list(x), 'distinguishing_q': q}
    return None

res = {'graphs': [], 'summary': {}}
for n in range(2, 7):
    pairs = list(itertools.combinations(range(n), 2)); seen = set()
    for mask in range(1, 1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        if len({v for e in E for v in e}) < n: continue      # no isolated vertices
        c = canon(n, E)
        if c in seen: continue
        seen.add(c); E = list(c)
        th = threshold(n, E)
        w = None if th else witness(n, E)
        res['graphs'].append({'n': n, 'edges': E, 'threshold': th, 'nonrigid_witness': w})
    gs = [g for g in res['graphs'] if g['n'] == n]
    s = {'classes': len(gs), 'threshold': sum(g['threshold'] for g in gs),
         'nonthreshold_with_witness': sum(1 for g in gs if not g['threshold'] and g['nonrigid_witness']),
         'nonthreshold_without_witness': [g['edges'] for g in gs if not g['threshold'] and not g['nonrigid_witness']]}
    res['summary'][n] = s
    print(n, s, flush=True)
json.dump(res, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'H4', 'threshold_screen.json'), 'w'))
