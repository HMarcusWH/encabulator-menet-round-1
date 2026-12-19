"""Round 3, H4: exhaustive check of the Theorem C construction (own exact code, L1; certificates for
representatives are produced separately by h4_r3.py through the Encabulator).

For every isolated-vertex-free graph G on <= 7 vertices (graphs_le7.json) and every prime p in PRIMES:
  * vicinal preorder w <= u  <=>  N(w) minus {u} is a subset of N(u); threshold <=> preorder total;
  * if G is not threshold, build the witness lattice of the proof:
      rule P: Lam = Z^n + Z (v_a + v_b)/p for an incomparable pair (a,b) that is adjacent or has a common neighbour;
      rule Q: Lam = Z^n + Z (v_a + v_d)/p + Z (v_b + v_c)/p for edges ab, cd in different components
              (used only when no rule-P pair exists, which the proof says forces all components threshold);
  * check: T_L integral, F1 (= F2 by skew-symmetry) SNF trivial, F3 trivial by construction;
  * check the obstruction of Lemma L: for the down-sets D1, D2 of the proof,
      (Lam cap V_D1) + (Lam cap V_D2)  is a proper sublattice of  Lam cap V_(D1 u D2)
      (index p for rule P, p^2 for rule Q);
  * compare the F_p slice-rank profile of T_L with that of the standard form (independent invariant).
Usage: python3 -I h4_theoremC_screen.py graphs_le7.json out.json [maxn] [primes comma list]"""
import json, sys, os, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h4_screen as H

def nbrs(n, E):
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    return N

def leq(N, w, u):                      # w <= u in the vicinal preorder
    return (N[w] - {u}) <= N[u]

def components(n, N):
    comp, seen = [], set()
    for s in range(n):
        if s in seen: continue
        st, c = [s], set()
        while st:
            x = st.pop()
            if x in c: continue
            c.add(x); st.extend(N[x] - c)
        seen |= c; comp.append(sorted(c))
    return comp

def downset(n, N, S):
    return sorted({w for w in range(n) for u in S if leq(N, w, u)})

def det(M):
    M = [r[:] for r in M]; k = len(M); d = Fr(1)
    for c in range(k):
        p = next((i for i in range(c, k) if M[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, k):
            if M[i][c]:
                f = M[i][c] / M[c][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d

def cap(n, Lam, D):
    """Z-basis of Lam cap V_D (vectors supported on D): echelon form with the coordinates outside D first."""
    out = [i for i in range(n) if i not in D]; order = out + list(D)
    B = H.hnf_basis([[v[i] for i in order] for v in Lam], n)
    rows = [r for r in B if not any(r[:len(out)])]
    return [r[len(out):] for r in rows]          # coordinates in D (in the order of D)

def covol(rows):                                   # |det| of a full-rank square basis
    return abs(det(rows)) if rows else Fr(1)

def obstruction(n, Lam, D1, D2):
    U = sorted(set(D1) | set(D2))
    def embed(rows, D): return [[r[D.index(i)] if i in D else Fr(0) for i in U] for r in rows]
    c1, c2, cu = cap(n, Lam, D1), cap(n, Lam, D2), cap(n, Lam, U)
    summ = H.hnf_basis(embed(c1, list(D1)) + embed(c2, list(D2)), len(U))
    assert len(cu) == len(U) and len(summ) == len(U)
    return covol(summ) / covol(cu)                 # = index [cap(U) : cap(D1)+cap(D2)]

def witness(n, E, p):
    N = nbrs(n, E)
    inc = [(a, b) for a in range(n) for b in range(a + 1, n) if not leq(N, a, b) and not leq(N, b, a)]
    if not inc: return None
    for a, b in inc:
        if b in N[a] or (N[a] & N[b]):
            x = [Fr(0)] * n; x[a] = x[b] = Fr(1, p)
            gens = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] + [x]
            return {'rule': 'P', 'pair': [a, b], 'adjacent': b in N[a],
                    'Lam': H.hnf_basis(gens, n), 'D1': downset(n, N, [a]), 'D2': downset(n, N, [b])}
    comps = components(n, N)
    assert len(comps) >= 2, 'proof claim violated: connected graph without a rule-P pair'
    for c in comps:                                # proof claim: every component threshold
        assert all(leq(N, a, b) or leq(N, b, a) for a in c for b in c), 'non-threshold component without rule-P pair'
    C1, C2 = comps[0], comps[1]
    a = C1[0]; b = min(N[a]); c = C2[0]; d = min(N[c])
    x = [Fr(0)] * n; x[a] = x[d] = Fr(1, p)
    y = [Fr(0)] * n; y[b] = y[c] = Fr(1, p)
    gens = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] + [x, y]
    rest = sorted(set(range(n)) - set(C1))
    return {'rule': 'Q', 'edges': [[a, b], [c, d]], 'Lam': H.hnf_basis(gens, n), 'D1': C1, 'D2': rest}

if __name__ == '__main__':
    src = json.load(open(sys.argv[1]))
    maxn = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    primes = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [2, 3, 5]
    prof_limit = int(os.environ.get('PROFILE_POINTS', '1200'))
    stats = {'graphs': 0, 'threshold': 0, 'non_threshold': 0, 'rule_P_adjacent': 0, 'rule_P_common_nbr': 0,
             'rule_Q': 0, 'checks': {}, 'failures': []}
    detail = []
    for g in src['graphs']:
        n, E = g['n'], [tuple(e) for e in g['edges']]
        if n > maxn: continue
        stats['graphs'] += 1; m = len(E); N = nbrs(n, E)
        total = all(leq(N, a, b) or leq(N, b, a) for a in range(n) for b in range(n))
        if total: stats['threshold'] += 1; continue
        stats['non_threshold'] += 1
        rec = {'n': n, 'edges': E, 'per_prime': {}}
        T0 = H.std_T(n, E)
        for p in primes:
            w = witness(n, E, p)
            if p == primes[0]:
                rec['rule'] = w['rule']; rec['data'] = {k: v for k, v in w.items() if k not in ('Lam',)}
                key = 'rule_Q' if w['rule'] == 'Q' else ('rule_P_adjacent' if w['adjacent'] else 'rule_P_common_nbr')
                stats[key] += 1
            st = H.structure(n, E, w['Lam'])
            f1 = st is not None and H.f1_ok(n, m, st[1])[0]
            idx = obstruction(n, w['Lam'], w['D1'], w['D2'])
            npts = (p ** n - 1) // (p - 1)
            prof = None
            if f1 and npts <= prof_limit:
                prof = H.slice_profile(n, m, st[1], p) != H.slice_profile(n, m, T0, p)
            rec['per_prime'][p] = {'F1_trivial': f1, 'obstruction_index': str(idx), 'profile_differs': prof}
            k = f'p={p}'; s = stats['checks'].setdefault(k, {'F1_trivial': 0, 'obstruction_index_as_predicted': 0,
                                                             'profile_differs': 0, 'profile_same': 0, 'profile_skipped': 0})
            want = p if w['rule'] == 'P' else p * p
            s['F1_trivial'] += f1; s['obstruction_index_as_predicted'] += (idx == want)
            if prof is None: s['profile_skipped'] += 1
            elif prof: s['profile_differs'] += 1
            else: s['profile_same'] += 1
            if not f1 or idx != want: stats['failures'].append({'n': n, 'edges': E, 'p': p, 'F1': f1, 'idx': str(idx)})
        detail.append(rec)
        if stats['non_threshold'] % 100 == 0: print('...', stats['non_threshold'], flush=True)
    print(json.dumps(stats, indent=1))
    json.dump({'stats': stats, 'detail': detail}, open(sys.argv[2], 'w'), indent=1, default=str)
