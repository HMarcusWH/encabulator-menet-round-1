"""Round 2, H2. (1) The Encabulator builds the four mode flattenings of T_H itself (tensors.flattenTensor) and
their Smith forms (lattice_hermite folding + lattice_smith). (2) Every round-1 Der_0 weight block is replayed with
lattice_smith, now keeping the full certificate D = U A V. Two workers in parallel."""
import os, sys, json, threading, queue, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from enc import Enc
R1 = json.load(open(os.path.join(ROOT, '..', 'round-1', 'H2', 'h2_results.json')))
calls = [0]; lock = threading.Lock()
def mk(E):
    def call(name, args):
        with lock: calls[0] += 1
        r = E.call(name, args)
        if r['isError']: raise RuntimeError((name, str(r['result'])[:200]))
        return r['result']
    return call

def tensor(n, edges):     # definition input: alternating 3-bracket [v_a,v_b,v_c] = sgn * e
    m = len(edges); ent = ['0'] * (n ** 3 * m)
    for k, e in enumerate(edges):
        e = tuple(sorted(e))
        for perm in itertools.permutations(range(3)):
            a, b, c = (e[i] for i in perm)
            inv = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
            ent[((a * n + b) * n + c) * m + k] = '-1' if inv % 2 else '1'
    return {'shape': [n, n, n, m], 'entries': ent}

def fold_smith(call, colvecs):
    vs, seen = [], set()
    for v in colvecs:
        t = tuple(v)
        if any(t) and t not in seen and tuple(-x for x in t) not in seen: seen.add(t); vs.append(list(v))
    basis = []
    while vs:
        take = 12 - len(basis); chunk = basis + vs[:take]; vs = vs[take:]
        res = call('lattice_hermite', {'matrix': chunk}); assert res['verified']
        basis = [[int(x) for x in r] for r in res['certificate']['form'] if any(int(x) for x in r)]
    sm = call('lattice_smith', {'matrix': basis}); assert sm['verified']
    return [int(x) for x in sm['certificate']['diagonal']]

jobs = queue.Queue(); res = {}
for k, v in R1.items():
    jobs.put(('flat', k, None))
    for i, b in enumerate(v['blocks']): jobs.put(('block', k, i))
def loop():
    call = mk(Enc())
    while True:
        try: kind, k, i = jobs.get_nowait()
        except queue.Empty: return
        v = R1[k]
        if kind == 'flat':
            T = tensor(v['n'], v['edges']); out = {}
            for lab, ax in (('F1', [0]), ('F2', [1]), ('F3', [2]), ('F4', [3])):
                F = call('domain_call', {'domain': 'tensors', 'operation': 'flattenTensor', 'args': [T, ax]})
                F = F.get('result', F); R, C = F['rows'], F['columns']; ent = [int(x) for x in F['entries']]
                out[lab] = {'shape': [R, C], 'smith': fold_smith(call, [[ent[r * C + c] for r in range(R)] for c in range(C)])}
            res[('flat', k)] = out
        else:
            b = v['blocks'][i]; M = b['matrix']
            if not M: res[('block', k, i)] = {'cols': b['cols'], 'rank': 0, 'smith': []}; continue
            s = call('lattice_smith', {'matrix': M}); assert s['verified']
            d = [int(x) for x in s['certificate']['diagonal'] if int(x)]
            res[('block', k, i)] = {'weight': b['weight'], 'cols': b['cols'], 'rank': len(d), 'smith': d, 'certificate': s['certificate']}
ts = [threading.Thread(target=loop) for _ in range(2)]; [t.start() for t in ts]; [t.join() for t in ts]
out = {}
for k, v in R1.items():
    blocks = [res[('block', k, i)] for i in range(len(v['blocks']))]
    dimQ = sum(b['cols'] - b['rank'] for b in blocks)
    tors = sorted({x for b in blocks for x in b['smith'] if abs(x) > 1})
    out[k] = {'n': v['n'], 'edges': v['edges'], 'flattenings': res[('flat', k)], 'dim_Der0_all_fields': dimQ,
              'torsion_entries': tors, 'agrees_with_round1': dimQ == v['dim_Der0']['Q'], 'blocks': blocks}
    print(k, 'dim', dimQ, 'torsion', tors, 'agrees', out[k]['agrees_with_round1'],
          {l: (f['shape'], f['smith']) for l, f in res[('flat', k)].items()}, flush=True)
out['_calls'] = calls[0]
json.dump(out, open(os.path.join(ROOT, 'H2', 'h2_r2.json'), 'w'))
print('calls', calls[0])
