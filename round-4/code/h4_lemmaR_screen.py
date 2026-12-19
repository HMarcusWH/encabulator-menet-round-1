"""Round 4, H4 (own exact code, L1 check of the prose and Lean statements) on every isolated-vertex-free graph with
n <= 7 (round-3/H4/graphs_le7.json):
  (1) rank formula: rank ad(x) = rho(supp x) = |N[S]| - c(G[S]) for x = 1_S and for random x with support S, over Q
      (mod a large prime), F_2, F_3; every nonempty S;
  (2) monotonicity of rho under inclusion;
  (3) Lemma R: the maximal sets S containing u with rho(S) <= deg u are exactly {down(u)};
  (4) Lemma 4 (case split): non-threshold and connected => an incomparable pair that is adjacent or has a common
      neighbour.
Run from round-4/:  python3 code/h4_lemmaR_screen.py ../round-3/H4/graphs_le7.json H4/lemmaR_screen.json"""
import json, sys, itertools, random
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
import h4_screen as H
src = json.load(open(sys.argv[1])); rng = random.Random(0)
stats = {'graphs': 0, 'rank_formula_checks': 0, 'rank_formula_fail': 0, 'monotone_fail': 0, 'lemmaR_fail': 0,
         'lemma4_checked': 0, 'lemma4_fail': 0}
for g in src['graphs']:
    n, E = g['n'], [tuple(e) for e in g['edges']]; m = len(E); stats['graphs'] += 1
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    def comps(S):
        S = set(S); seen = set(); c = 0
        for s in S:
            if s in seen: continue
            c += 1; st = [s]
            while st:
                x = st.pop()
                if x not in seen: seen.add(x); st.extend((N[x] & S) - seen)
        return c
    def rho(S):
        NS = set(S)
        for s in S: NS |= N[s]
        return len(NS) - comps(S)
    T = H.std_T(n, E)
    subsets = [frozenset(c) for k in range(1, n + 1) for c in itertools.combinations(range(n), k)]
    R = {S: rho(S) for S in subsets}
    for S in subsets:
        for p in (1000003, 2, 3):
            for x in ([1 if i in S else 0 for i in range(n)],
                      [rng.randrange(1, p) if i in S else 0 for i in range(n)]):
                cols = [[sum(x[i] * T[(i, j)][e] for i in range(n)) for e in range(m)] for j in range(n)]
                stats['rank_formula_checks'] += 1
                if H.rank_mod(cols, p) != R[S]: stats['rank_formula_fail'] += 1
        if any(R[S - {x}] > R[S] for x in S if len(S) > 1): stats['monotone_fail'] += 1
    leq = lambda w, u: (N[w] - {u}) <= N[u]
    for u in range(n):
        ok = {S for S in subsets if R[S] <= len(N[u])}
        maxi = {S for S in ok if u in S and not any((S | {x}) in ok for x in range(n) if x not in S)}
        if maxi != {frozenset(w for w in range(n) if leq(w, u))}: stats['lemmaR_fail'] += 1
    inc = [(a, b) for a in range(n) for b in range(a + 1, n) if not leq(a, b) and not leq(b, a)]
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in N[x]:
            if y not in seen: seen.add(y); st.append(y)
    if inc and len(seen) == n:
        stats['lemma4_checked'] += 1
        if not any(b in N[a] or N[a] & N[b] for a, b in inc): stats['lemma4_fail'] += 1
print(json.dumps(stats, indent=1))
json.dump(stats, open(sys.argv[2], 'w'), indent=1)
