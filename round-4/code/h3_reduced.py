"""H3 reduced system (Support Lemma): unknowns P[c][b][e] (coefficient of v_c in phi(v_b, e)) only for c <= b in the
vicinal preorder; chi is eliminated through (B); remaining equations: (A) cyclic identity, chi alternating.
Compare dims with the full round-1 system for every graph in a list.
Run from round-4/:  python3 code/h3_reduced.py ../round-1/code code H3/h3_all_n6.json"""
import sys, os, json, itertools
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
from systems import ce_weight_minus2
import h4_screen as H
def reduced_dims(n, E, primes=(2, 3)):
    E = [tuple(sorted(e)) for e in E]; eid = {e: k for k, e in enumerate(E)}; m = len(E)
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    leq = lambda c, b: (N[c] - {b}) <= N[b]
    var = {}
    for b in range(n):
        for c in range(n):
            if leq(c, b):
                for e in range(m): var[(c, b, e)] = len(var)
    def edge(a, b):  # oriented edge vector: e_ab = +e_k if (a,b) sorted else -e_k
        if (min(a, b), max(a, b)) not in eid: return None
        return (eid[(min(a, b), max(a, b))], 1 if a < b else -1)
    rows = []
    # (A): for distinct a,b,c: psi(c; [a,b]) + psi(a; [b,c]) + psi(b; [c,a]) = 0  (coefficient of each v_t)
    for a, b, c in itertools.combinations(range(n), 3):
        for t in range(n):
            row = {}
            for (x, y, z) in ((a, b, c), (b, c, a), (c, a, b)):
                ed = edge(x, y)            # psi(z; e_xy) = sign * psi(z; e_k)
                if ed is None: continue
                k, s = ed
                if (t, z, k) in var: row[var[(t, z, k)]] = row.get(var[(t, z, k)], 0) + s
            if any(row.values()): rows.append(row)
    # chi(e_ab, e) = sum_{c in N(a)} P[c][b][e] e_ac - sum_{c in N(b)} P[c][a][e] e_bc, for a<b edge; as dict edge->row
    def chi(f, e):
        a, b = E[f]; out = {}
        for c in N[a]:
            if (c, b, e) in var:
                k, s = edge(a, c); out.setdefault(k, {}); out[k][var[(c, b, e)]] = out[k].get(var[(c, b, e)], 0) + s
        for c in N[b]:
            if (c, a, e) in var:
                k, s = edge(b, c); out.setdefault(k, {}); out[k][var[(c, a, e)]] = out[k].get(var[(c, a, e)], 0) - s
        return out
    for f in range(m):
        for e in range(f, m):
            X = chi(f, e); Y = chi(e, f) if e != f else {}
            for k in set(X) | set(Y):
                row = dict(X.get(k, {}))
                for v, cf in Y.get(k, {}).items(): row[v] = row.get(v, 0) + cf
                if any(row.values()): rows.append(row)
    nv = len(var)
    M = [[r.get(i, 0) for i in range(nv)] for r in rows]
    d = {'Q': nv - (H.rank_mod(M, 1000003) if M else 0)}
    for p in primes: d[str(p)] = nv - (H.rank_mod(M, p) if M else 0)
    return d
full = json.load(open(sys.argv[3])); bad = 0
for g in full:
    d = reduced_dims(g['n'], g['edges'])
    if d != g['dims']: bad += 1; print('MISMATCH', g['edges'], d, g['dims'])
print('graphs', len(full), 'mismatches', bad)
