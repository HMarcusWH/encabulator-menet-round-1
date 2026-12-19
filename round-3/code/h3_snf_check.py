"""Round 3, H3 (own code, cross-check): integer Smith normal form of every block stored in H3/h3_r3_stars.json.
Prints the non-unit elementary divisors per star; Theorem S predicts only 2s, k(k-2)(k+1)/2 of them.
Run from round-3/:  python3 code/h3_snf_check.py"""
import json, os
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def snf(M):
    A = [r[:] for r in M]; m = len(A); n = len(A[0]); diag = []; t = 0
    def bring(t):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz: return False
        _, i, j = min(nz); A[t], A[i] = A[i], A[t]
        for r in A: r[t], r[j] = r[j], r[t]
        return True
    while t < min(m, n) and bring(t):
        while True:
            for i in range(t + 1, m):
                q = A[i][t] // A[t][t]; A[i] = [a - q * b for a, b in zip(A[i], A[t])]
            for j in range(t + 1, n):
                q = A[t][j] // A[t][t]
                for r in A: r[j] -= q * r[t]
            if any(A[i][t] for i in range(t + 1, m)) or any(A[t][j] for j in range(t + 1, n)):
                cand = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j] and (i == t or j == t)]
                _, i, j = min(cand); A[t], A[i] = A[i], A[t]
                for r in A: r[t], r[j] = r[j], r[t]
                continue
            bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t]]
            if not bad: break
            A[t] = [a + b for a, b in zip(A[t], A[bad[0][0]])]
        diag.append(abs(A[t][t])); t += 1
    return diag
d = json.load(open(os.path.join(ROOT, 'H3', 'h3_r3_stars.json')))
for name, v in d.items():
    k = v['n'] - 1; c = Counter()
    for b in v['blocks']:
        if b['matrix']: c.update(x for x in snf(b['matrix']) if x != 1)
    print(name, 'non-unit elementary divisors', dict(c), 'predicted {2: %d}' % (k * (k - 2) * (k + 1) // 2))
