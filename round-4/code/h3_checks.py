"""Round 4, H3 (own code): Theorem Z check on all connected graphs with n <= 7 and trivial vicinal preorder, plus the
extended path and complete-graph data, both with the reduced (Support Lemma) system.
Run from round-4/:  python3 code/h3_checks.py ../round-1/code code ../round-3/H4/graphs_le7.json"""
import sys, json
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], sys.argv[3]]
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'h3_reduced.py')).read().split("full = json.load")[0])
graphs = json.load(open(sys.argv[3]))['graphs']
def nb(n, E):
    N = {i: set() for i in range(n)}
    for a, b in E: N[a].add(b); N[b].add(a)
    return N
def connected(n, N):
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for y in N[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == n
cnt = 0; bad = []
for g in graphs:
    n, E = g['n'], [tuple(e) for e in g['edges']]; N = nb(n, E)
    triv = all(not ((N[c] - {b}) <= N[b]) for b in range(n) for c in range(n) if c != b)
    if triv and connected(n, N) and n >= 3:
        cnt += 1; d = reduced_dims(n, E)
        if any(v != 0 for v in d.values()): bad.append((E, d))
print('trivial-preorder connected graphs n<=7:', cnt, 'with nonzero dim:', len(bad))
for k in range(3, 13):
    print('P%d' % k, reduced_dims(k, [(i, i + 1) for i in range(k - 1)]))
for k in range(3, 9):
    print('K%d' % k, reduced_dims(k, [(i, j) for i in range(k) for j in range(i + 1, k)], primes=(2, 3, 5)))
