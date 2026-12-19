"""Exact rank mod p for blocks the minor-gcd test left open.
Witness SEARCH is my own F_p elimination (labelled as search); the CERTIFICATE is checked by the
Encabulator: (i) an s x s minor with det not divisible by p (exact_matrix determinant) => rank_p >= s;
(ii) c-s kernel vectors with M*K = 0 mod p (exact_matrix multiply, rows chunked by 24) whose free-row
minor is the identity (exact_matrix determinant = 1) => rank_p <= s."""
import solve

def fp_elim(M, p):
    A = [[x % p for x in r] for r in M]; c = len(M[0]); piv = []; r = 0
    rowsrc = list(range(len(A)))
    for j in range(c):
        k = next((i for i in range(r, len(A)) if A[i][j]), None)
        if k is None: continue
        A[r], A[k] = A[k], A[r]; rowsrc[r], rowsrc[k] = rowsrc[k], rowsrc[r]
        inv = pow(A[r][j], -1, p); A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][j]:
                f = A[i][j]; A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        piv.append(j); r += 1
    free = [j for j in range(c) if j not in piv]
    K = []
    for f in free:
        v = [0] * c; v[f] = 1
        for i, j in enumerate(piv): v[j] = (-A[i][f]) % p
        K.append(v)
    return r, piv, free, K

def pivot_rows(M, p, piv):
    # greedy choose original rows giving independent set mod p (search)
    chosen = []; basis = []
    for i, row in enumerate(M):
        cand = chosen + [i]
        if fp_elim([M[k] for k in cand], p)[0] == len(cand): chosen = cand
        if len(chosen) == len(piv): break
    return chosen

def certify(M, p):
    c = len(M[0])
    s, piv, free, K = fp_elim(M, p)
    R = pivot_rows(M, p, piv)
    d = solve.det(M, R, piv)
    assert d % p, 'minor not invertible mod p'
    prods = []
    if K:
        Kc = [list(col) for col in zip(*K)]  # c x (c-s)
        for st in range(0, len(M), 24):
            pr = solve.call('exact_matrix', {'operation': 'multiply', 'matrix': M[st:st + 24], 'other': Kc})
            vals = [int(x) for row in pr['matrix'] for x in row]
            assert all(v % p == 0 for v in vals)
            prods.append('ok')
        idm = solve.call('exact_matrix', {'operation': 'determinant', 'matrix': [[K[a][f] for a in range(len(K))] for f in free]})
        assert int(idm['value']) % p
    return {'p': p, 'rank_p': s, 'minor_rows': R, 'minor_cols': piv, 'minor_det': d,
            'kernel_vectors': K, 'kernel_checked_chunks': len(prods)}
