"""Round 5 referee pass (own code, L1): rebuild H3 and H2 LITERALLY from the holdout's Definitions 3 and 4, with no
Support Lemma, no block reduction and no round-1 builder, and compare with the answers.
  H3: unknowns = all weight -2 alternating cochains: phi(v_b, e_k) in V (n*m*n coefficients) and phi(e_k, e_l) in E
      for k < l (C(m,2)*m coefficients); phi(V,V) = 0, phi(e,v) = -phi(v,e), phi(e,e) = 0. The equations are
      (d2 phi)(x,y,z) = sum_cyc ([x, phi(y,z)] - phi([x,y], z)) = 0 on every triple of distinct basis vectors, every
      output coordinate, evaluated term by term with the bracket of Definition 1.
  H2: unknowns A (n x n), B (m x m); equations D[x,y,z] = [Dx,y,z] + [x,Dy,z] + [x,y,Dz] on every triple of distinct
      vertices, with the 3-bracket of Definition 3 (sign of the sorting permutation).
Ranks mod p (p = 2, 3, 5, 7) and mod 1000003 (proxy for Q).
Run from round-5/:  python3 code/audit_literal.py code H3/atlas_le7.json audit/audit_literal.json"""
import sys, json, itertools, random

def rank_mod(rows, ncols, p):
    piv = {}                                  # pivot col -> reduced row (dict)
    r = 0
    for row in rows:
        v = {k: c % p for k, c in row.items() if c % p}
        while v:
            col = min(v)
            if col in piv:
                f = v[col]; pr = piv[col]
                for k, c in pr.items():
                    nv = (v.get(k, 0) - f * c) % p
                    if nv: v[k] = nv
                    else: v.pop(k, None)
            else:
                inv = pow(v[col], p - 2, p); piv[col] = {k: c * inv % p for k, c in v.items()}; r += 1; break
    return r

def h3_literal(n, E, p):
    E = [tuple(sorted(e)) for e in E]; m = len(E); eid = {e: k for k, e in enumerate(E)}
    # basis: ('v', a) and ('e', k); bracket of two basis vectors -> dict basis -> coeff
    def br(x, y):
        if x[0] == 'v' and y[0] == 'v':
            a, b = x[1], y[1]
            if a == b or (min(a, b), max(a, b)) not in eid: return {}
            return {('e', eid[(min(a, b), max(a, b))]): 1 if a < b else -1}
        return {}
    var = {}
    for b in range(n):
        for k in range(m):
            for c in range(n): var[('X', b, k, c)] = len(var)
    for k, l in itertools.combinations(range(m), 2):
        for g in range(m): var[('Y', k, l, g)] = len(var)
    def phi(x, y):            # returns dict: output basis -> dict(var -> coeff)
        if x[0] == 'v' and y[0] == 'v': return {}
        if x[0] == 'v' and y[0] == 'e': return {('v', c): {var[('X', x[1], y[1], c)]: 1} for c in range(n)}
        if x[0] == 'e' and y[0] == 'v': return {('v', c): {var[('X', y[1], x[1], c)]: -1} for c in range(n)}
        k, l = x[1], y[1]
        if k == l: return {}
        s = 1 if k < l else -1; k, l = min(k, l), max(k, l)
        return {('e', g): {var[('Y', k, l, g)]: s} for g in range(m)}
    def add(acc, out, coeffmap, scale):
        for v, c in coeffmap.items():
            acc.setdefault(out, {}); acc[out][v] = acc[out].get(v, 0) + scale * c
    basis = [('v', a) for a in range(n)] + [('e', k) for k in range(m)]
    rows = []
    for x, y, z in itertools.combinations(basis, 3):
        acc = {}
        for (a, b, c) in ((x, y, z), (y, z, x), (z, x, y)):
            for out, cm in phi(b, c).items():            # [a, phi(b,c)]
                for o2, s2 in br(a, out).items(): add(acc, o2, cm, s2)
            for w, s in br(a, b).items():                 # - phi([a,b], c)
                for out, cm in phi(w, c).items(): add(acc, out, cm, -s)
        rows += [r for r in acc.values() if any(r.values())]
    return len(var) - rank_mod(rows, len(var), p)

def sgn(t):
    s = 1
    for i in range(3):
        for j in range(i + 1, 3):
            if t[i] > t[j]: s = -s
    return s

def h2_literal(n, H, p):
    H = [tuple(sorted(e)) for e in H]; m = len(H); hid = {e: k for k, e in enumerate(H)}
    def br3(a, b, c):        # [v_a, v_b, v_c] -> (edge index, sign) or None
        t = tuple(sorted((a, b, c)))
        if len(set(t)) < 3 or t not in hid: return None
        return hid[t], sgn((a, b, c))
    var = {('A', i, j): i * n + j for i in range(n) for j in range(n)}   # D v_j = sum_i A_ij v_i
    for f in range(m):
        for e in range(m): var[('B', f, e)] = len(var)                     # D e = sum_f B_fe e_f
    rows = []
    for a, b, c in itertools.combinations(range(n), 3):
        acc = {}
        x = br3(a, b, c)
        if x:
            e, s = x
            for f in range(m): acc.setdefault(f, {}); acc[f][var[('B', f, e)]] = acc[f].get(var[('B', f, e)], 0) + s
        for pos in range(3):
            trip = [a, b, c]; j = trip[pos]
            for i in range(n):
                t2 = trip[:]; t2[pos] = i; y = br3(*t2)
                if y:
                    f, s = y; acc.setdefault(f, {}); acc[f][var[('A', i, j)]] = acc[f].get(var[('A', i, j)], 0) - s
        rows += [r for r in acc.values() if any(r.values())]
    return len(var) - rank_mod(rows, len(var), p)

def h2_formula(n, H):
    S = {frozenset(e) for e in H}
    ge = lambda i, j: all(((e - {j}) | {i}) in S for e in S if j in e and i not in e)
    return n + sum(1 for i in range(n) for j in range(n) if i != j and ge(j, i))

def main():
    sys.path.insert(0, sys.argv[1])
    from h3_blocks import block_dims
    P = [2, 3, 5, 7, 1000003]
    out = {'h3_holdout': {}, 'h3_small': {}, 'h2_holdout': {}, 'h2_small': {}}
    G3 = {'G3-A': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0)], 'G3-B': [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)],
          'G3-C': [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6)], 'G3-D': [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(0,4),(1,5),(2,6)],
          'G3-E': [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(2,4),(3,4),(4,5),(5,6)]}
    ANS = {'G3-A': [0,0,0,0,0], 'G3-B': [6,4,4,4,4], 'G3-C': [126,42,42,42,42], 'G3-D': [30,22,21,21,21], 'G3-E': [3,5,2,2,2]}
    for g, E in G3.items():
        d = [h3_literal(7, E, p) for p in P]
        out['h3_holdout'][g] = {'literal_F2_F3_F5_F7_Qproxy': d, 'answer': ANS[g], 'agree': d == ANS[g]}
        print(g, d, d == ANS[g], flush=True)
    atlas = json.load(open(sys.argv[2]))['graphs']
    bad = 0; cnt = 0
    for gr in atlas:
        if gr['n'] == 0 or gr['n'] > 5: continue
        cnt += 1
        for p in P:
            if h3_literal(gr['n'], gr['edges'], p) != block_dims(gr['n'], gr['edges'], 0 if p == 1000003 else p): bad += 1
    out['h3_small'] = {'graphs_n_le_5': cnt, 'mismatches_vs_block_theorem': bad}
    print('h3 small', cnt, bad, flush=True)
    H2 = {'H2-1': (4, [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]), 'H2-2': (4, [(0,1,2),(0,1,3),(0,2,3)]),
          'H2-3': (5, [(0,1,2),(1,2,3),(2,3,4)]), 'H2-4': (5, [(0,1,2),(2,3,4)]), 'H2-5': (6, [(0,1,2),(3,4,5)]),
          'H2-6': (6, [(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1)]), 'H2-7': (6, [(0,1,2),(2,3,4),(4,5,0)])}
    for h, (n, Hh) in H2.items():
        d = [h2_literal(n, Hh, p) for p in P]
        out['h2_holdout'][h] = {'literal_F2_F3_F5_F7_Qproxy': d, 'formula': h2_formula(n, Hh), 'agree': len(set(d)) == 1 and d[0] == h2_formula(n, Hh)}
        print(h, d, h2_formula(n, Hh), flush=True)
    rng = random.Random(5); bad = 0; cnt = 0
    for n in range(0, 7):
        trip = list(itertools.combinations(range(n), 3))
        for _ in range(60 if n >= 4 else 4):
            Hh = [t for t in trip if rng.random() < rng.choice([0.2, 0.5, 0.8])]
            cnt += 1
            f = h2_formula(n, Hh)
            if any(h2_literal(n, Hh, p) != f for p in P): bad += 1
    out['h2_small'] = {'hypergraphs_n_le_6': cnt, 'mismatches_vs_formula': bad}
    print('h2 small', cnt, bad)
    json.dump(out, open(sys.argv[3], 'w'), indent=1)

if __name__ == '__main__':
    main()
