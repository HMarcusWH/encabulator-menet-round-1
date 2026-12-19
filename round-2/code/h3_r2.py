"""Round 2, H3: replay the round-1 certificates instead of searching again (learning from the previous attempt).
Per weight block:
  small (<=12x12): lattice_smith, now storing the full certificate (D = U A V) for later replay;
  large: one core_linear (Q-rank, verified), then exact_matrix determinants of the round-1 minors that were coprime
         to each prime, and for each modular jump the round-1 mod-p kernel: M*K = 0 mod p (exact_matrix multiply)
         plus its identity minor and the round-1 rank_p minor (exact_matrix determinant).
Two Encabulator workers run in parallel (catalog limit parallel_workers = 2)."""
import os, sys, json, threading, queue
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from enc import Enc
PR = (2, 3, 5, 7)
R1 = json.load(open(os.path.join(ROOT, '..', 'round-1', 'H3', 'h3_final.json')))
lock = threading.Lock(); calls = [0]

def worker_fn(E, b):
    def call(name, args):
        with lock: calls[0] += 1
        r = E.call(name, args)
        if r['isError']: raise RuntimeError((name, str(r['result'])[:200]))
        return r['result']
    M = b['matrix']; c = b['cols']; out = {'weight': b['weight'], 'cols': c, 'rows': len(M)}
    if not M:
        out.update(method='no-equations', rank={'Q': 0, **{str(p): 0 for p in PR}}); return out
    if len(M) <= 12 and c <= 12:
        s = call('lattice_smith', {'matrix': M}); assert s['verified']
        d = [int(x) for x in s['certificate']['diagonal'] if int(x)]
        out.update(method='lattice_smith', smith=d, certificate=s['certificate'],
                   rank={'Q': len(d), **{str(p): sum(1 for x in d if x % p) for p in PR}}); return out
    # large block: Q rank (fold rows if >24)
    rows = list(range(len(M))); keep = []
    while rows:
        chunk = keep + rows[:24 - len(keep)]; rows = rows[24 - len(keep):]
        res = call('core_linear', {'matrix': [M[i] for i in chunk]}); assert res['verified']
        keep = [chunk[i] for i in res['certificate']['row_indices']]
        if res['rank'] == c: break
    r = res['rank']; rank = {'Q': r}; used = []
    ex = {e['p']: e for e in b.get('exact_modp', [])}
    for p in PR:
        if p in ex:                                   # replay round-1 exact mod-p certificate
            e = ex[p]; s = e['rank_p']
            d = int(call('exact_matrix', {'operation': 'determinant', 'matrix': [[M[i][j] for j in e['minor_cols']] for i in e['minor_rows']]})['value']) if s else 1
            assert d % p
            K = e['kernel_vectors']
            if K:
                Kc = [list(col) for col in zip(*K)]
                for st in range(0, len(M), 24):
                    pr = call('exact_matrix', {'operation': 'multiply', 'matrix': M[st:st + 24], 'other': Kc})
                    assert all(int(x) % p == 0 for row in pr['matrix'] for x in row)
            assert s + len(K) == c
            rank[str(p)] = s; used.append({'p': p, 'replayed': 'round-1 exact mod-p certificate', 'minor_det': d})
            continue
        # replay the first round-1 minor whose determinant is prime to p
        for (Rr, Cc), d0 in zip(b['minors'], b['minor_dets']):
            if len(Rr) == r and d0 % p:
                d = int(call('exact_matrix', {'operation': 'determinant', 'matrix': [[M[i][j] for j in Cc] for i in Rr]})['value'])
                assert d == d0 and d % p
                rank[str(p)] = r; used.append({'p': p, 'replayed': 'round-1 minor', 'rows': Rr, 'cols': Cc, 'det': d}); break
        else:
            raise RuntimeError('no stored certificate for p=%d' % p)
    out.update(method='core_linear + replayed round-1 certificates', rank=rank, replays=used); return out

def run():
    jobs = queue.Queue(); results = {}
    for g, v in R1.items():
        for i, b in enumerate(v['blocks']): jobs.put((g, i, b))
    def loop():
        E = Enc()
        while True:
            try: g, i, b = jobs.get_nowait()
            except queue.Empty: return
            results[(g, i)] = worker_fn(E, b)
    ts = [threading.Thread(target=loop) for _ in range(2)]
    [t.start() for t in ts]; [t.join() for t in ts]
    out = {}
    for g, v in R1.items():
        blocks = [results[(g, i)] for i in range(len(v['blocks']))]
        tot = {f: sum(b['cols'] - b['rank'][f] for b in blocks) for f in ['Q', '2', '3', '5', '7']}
        out[g] = {'edges': v['edges'], 'dim_H2_minus2': tot, 'round1_dim': v['dim_H2_minus2'],
                  'agrees_with_round1': tot == {k: int(x) for k, x in v['dim_H2_minus2'].items()}, 'blocks': blocks}
        print(g, tot, 'agrees', out[g]['agrees_with_round1'], flush=True)
    out['_calls'] = calls[0]
    json.dump(out, open(os.path.join(ROOT, 'H3', 'h3_r2.json'), 'w'))
    print('calls', calls[0])
run()
