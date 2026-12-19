"""SEARCH (L1): test uniform witness rules on every non-threshold graph, n<=6.
 rule P (pair):   W = <e_a + e_b> for an incomparable pair a,b  (lattice Z^n + Z(v_a+v_b)/2 up to scaling)
 rule Q (quad):   W = <e_a + e_d, e_b + e_c> for edges ab, cd with a!~c? (all edge pairs tried)"""
import json, sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h4_screen as H, h4_subspace_screen as S
src = json.load(open(sys.argv[1]))
def N(n, E): return {i: {j for e in E for j in e if i in e and j != i} for i in range(n)}
def test(n, E, W):
    m = len(E); Lam = S.lattice_gens(n, 2, W); st = H.structure(n, E, Lam)
    if st is None: return 'F3?'
    Eb, T = st
    if not H.f1_ok(n, m, T)[0]: return 'F1-fails'
    return 'witness' if H.slice_profile(n, m, T, 2) != H.slice_profile(n, m, H.std_T(n, E), 2) else 'same-profile'
stats = {'P_all_incomparable_pairs_work': 0, 'P_some_pair_works': 0, 'P_none': [], 'graphs': 0, 'P_by_adjacency': {}}
detail = []
for g in src['graphs']:
    n, E = g['n'], [tuple(e) for e in g['edges']]
    if g['threshold']: continue
    stats['graphs'] += 1
    Nb = N(n, E)
    inc = [(a, b) for a in range(n) for b in range(a + 1, n)
           if not ((Nb[a] - {b}) <= Nb[b]) and not ((Nb[b] - {a}) <= Nb[a])]
    res = {}
    for a, b in inc:
        W = [[int(i in (a, b)) for i in range(n)]]
        r = test(n, E, W); res[(a, b)] = r
        key = ('adjacent' if b in Nb[a] else 'nonadjacent') + ':' + r
        stats['P_by_adjacency'][key] = stats['P_by_adjacency'].get(key, 0) + 1
    if all(v == 'witness' for v in res.values()): stats['P_all_incomparable_pairs_work'] += 1
    if any(v == 'witness' for v in res.values()): stats['P_some_pair_works'] += 1
    else: stats['P_none'].append(E)
    detail.append({'n': n, 'edges': E, 'pairs': {f'{a},{b}': v for (a, b), v in res.items()}})
print(json.dumps(stats, indent=1))
json.dump({'stats': stats, 'detail': detail}, open(sys.argv[2], 'w'), indent=1)
