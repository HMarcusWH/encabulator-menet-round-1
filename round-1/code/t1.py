"""Track 1 counter-audit battery: every call is a real Encabulator tools/call; results to siege/t1_results.json."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

import sys, json, time
sys.path.insert(0, HERE)
from enc import Enc
E = Enc(); out = []
def call(tag, name, args):
    t = time.time()
    try:
        r = E.call(name, args); ok = not r.get('isError')
    except Exception as x:
        r = {'exception': str(x)}; ok = False
    out.append({'tag': tag, 'tool': name, 'args': args, 'ok': ok, 'seconds': round(time.time()-t, 1), 'response': r})
    print(tag, name, ok, round(time.time()-t, 1), json.dumps(r)[:300], flush=True)
    json.dump(out, open(os.path.join(ROOT, 'Track1', 't1_results.json'), 'w'), indent=1)
call('status', 'engine_status', {})
# CNV-1: Claim 8 finite cutoff, on Linux
call('C8-finite', 'replay_stability', {'rule': 35, 'width': 4, 'mode': 'anchored', 'scope': 'finite'})
call('C8-cert-finite', 'stability_certificate', {'rule': 35, 'width': 4, 'mode': 'anchored', 'scope': 'finite'})
call('C8-all', 'replay_stability', {'rule': 35, 'width': 4, 'mode': 'anchored', 'scope': 'all'})
call('C8-all-best', 'replay_stability', {'rule': 35, 'width': 4, 'mode': 'best', 'scope': 'all'})
call('C8-kit', 'replay_study', {'suite': 'finite'})
# Claim 1
call('C1-1860', 'prefix_continuations', {'prefix': [2,6,19,45,110,282,730], 'taps': [-4,-2,0,-2,1], 'target': 1860})
call('C1-2091', 'prefix_continuations', {'prefix': [2,6,19,45,110,282,730], 'taps': [-4,-2,0,-2,1], 'target': 2091})
call('C1-1861', 'prefix_continuations', {'prefix': [2,6,19,45,110,282,730], 'taps': [-4,-2,0,-2,1], 'target': 1861})
# Claims 2-4
call('C2-15-23-27', 'rule90_intersection', {'times': [15, 23, 27]})
for m in (5, 21, 85, 73, 7, 6):
    call(f'C3C4-m{m}', 'rule90_spectrum', {'multiplier': m})
# Claim 5
for z in (2, 1, 0, 3, -1):
    call(f'C5-k3-z{z}', 'stern_moments', {'order': 3, 'depth': 6, 'weight': z})
# Claim 6
call('C6-w11', 'graph_stack', {'width': 11, 'masks': [5, 199, 341]})
# Claim 7
call('C7-original', 'spectral_tail_rank', {'n': 4, 'p': 1, 'signal_cap': '3', 'trace_floor': '12', 'budget': '84', 'tail': '0'})
call('C7-tail-0.343145', 'spectral_tail_rank', {'n': 4, 'p': 1, 'signal_cap': '3', 'trace_floor': '12', 'budget': '84', 'tail': '343145/1000000'})
call('C7-tail-0.343146', 'spectral_tail_rank', {'n': 4, 'p': 1, 'signal_cap': '3', 'trace_floor': '12', 'budget': '84', 'tail': '171573/500000'})
call('C7-billion', 'hidden_rank', {'n': 1000000000, 'p': 100, 'a': '100', 'T': '100', 'F': '1/100'})
# Claims 9-10
for rule, w, mode in ((43, 2, 'anchored'), (43, 3, 'best'), (14, 5, 'anchored'), (35, 4, 'best')):
    call(f'C10-{rule}-{w}-{mode}', 'replay_stability', {'rule': rule, 'width': w, 'mode': mode, 'scope': 'all'})
call('C10-kit', 'replay_study', {'suite': 'stability'})
call('kits-all', 'replay_study', {'suite': 'kits'})
E.close()
