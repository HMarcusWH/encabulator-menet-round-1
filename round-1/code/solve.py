"""Block solver: every rank / Smith form / determinant is an Encabulator call.
My code only slices matrices, parses results and does gcd/divisibility bookkeeping."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

import sys, json, random, math
sys.path.insert(0, HERE)
from enc import Enc

PRIMES = (2, 3, 5, 7)
_E = None
LOG = []
def call(name, args):
    global _E
    if _E is None: _E = Enc()
    r = _E.call(name, args)
    LOG.append(name)
    if r['isError']: raise RuntimeError((name, r['result']))
    return r['result']

def q_rank_pivots(M):
    """core_linear (<=24x24); fold rows if more than 24."""
    rows = list(range(len(M)))
    keep = []
    while rows:
        chunk = keep + rows[:24 - len(keep)]
        rows = rows[24 - len(keep):]
        res = call('core_linear', {'matrix': [M[i] for i in chunk]})
        assert res['verified']
        cert = res['certificate']
        keep = [chunk[i] for i in cert['row_indices']]
        cols = cert['column_indices']
        if res['rank'] == len(M[0]): break   # full column rank: remaining rows cannot raise it
    return res['rank'], keep, cols

def det(M, R, C):
    if not R: return 1
    return int(call('exact_matrix', {'operation': 'determinant',
                                     'matrix': [[M[i][j] for j in C] for i in R]})['value'])

def solve_block(M, ncols, tries=12, seed=0):
    out = {'cols': ncols, 'rows': len(M)}
    if not M:
        out.update(method='no-equations', rank={'Q': 0, **{p: 0 for p in PRIMES}}); return out
    if len(M) <= 12 and ncols <= 12:
        res = call('lattice_smith', {'matrix': M})
        assert res['verified']
        d = [int(x) for x in res['certificate']['diagonal']]
        nz = [x for x in d if x]
        out.update(method='lattice_smith', smith=nz,
                   rank={'Q': len(nz), **{p: sum(1 for x in nz if x % p) for p in PRIMES}})
        return out
    r, R, C = q_rank_pivots(M)
    dets = [det(M, R, C)]
    minors = [(R, C)]
    rng = random.Random(seed)
    g = abs(dets[0])
    t = 0
    while any(g % p == 0 for p in PRIMES) and t < tries and r > 0:
        t += 1
        rp = list(range(len(M))); rng.shuffle(rp)
        cp = list(range(ncols)); rng.shuffle(cp)
        Mp = [[M[i][j] for j in cp] for i in rp]
        r2, R2, C2 = q_rank_pivots(Mp)
        assert r2 == r
        R2 = [rp[i] for i in R2]; C2 = [cp[j] for j in C2]
        d2 = det(M, sorted(R2), sorted(C2))
        dets.append(d2); minors.append((sorted(R2), sorted(C2)))
        g = math.gcd(g, abs(d2))
    rank = {'Q': r}
    unresolved = []
    for p in PRIMES:
        if g % p: rank[p] = r
        else: rank[p] = None; unresolved.append(p)
    out.update(method='core_linear+minors', rank=rank, minors=minors, minor_dets=dets,
               gcd_of_minor_dets=g, unresolved=unresolved)
    return out

def solve_system(S):
    blocks = S.blocks()
    res = []
    for w, ks, rows in blocks:
        b = solve_block(rows, len(ks))
        b['weight'] = list(w); b['vars'] = [list(map(str, k)) for k in ks]; b['matrix'] = rows
        res.append(b)
    tot = {}
    for f in ['Q', *PRIMES]:
        if any(b['rank'][f] is None for b in res): tot[str(f)] = None
        else: tot[str(f)] = sum(b['cols'] - b['rank'][f] for b in res)
    return res, tot
