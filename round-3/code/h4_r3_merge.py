"""Merge the per-subset outputs of h4_r3.py (H4/h4_r3_part_*.json) into H4/h4_r3.json and print a summary table.
Run from round-3/:  python3 code/h4_r3_merge.py"""
import json, os, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out, calls = {}, 0
for f in sorted(glob.glob(os.path.join(ROOT, 'H4', 'h4_r3_part_*.json'))):
    d = json.load(open(f)); calls += d.pop('_calls'); out.update(d)
out['_calls'] = calls
json.dump(out, open(os.path.join(ROOT, 'H4', 'h4_r3.json'), 'w'), indent=1)
print('| Graph | threshold | p | rule | T_L integral | SNF F1/F2/F3 trivial | Lemma-3 index | F_p profile L vs standard |')
print('|---|---|---|---|---|---|---|---|')
for name, r in out.items():
    if name.startswith('_'): continue
    for p, q in r['per_prime'].items():
        prof = (f"{q['profile_L']} vs {q['profile_std']}" if 'profile_L' in q else 'not computed (too many points)')
        print(f"| {name} | {r['threshold']} | {p} | {q['witness']['rule']} | {q['T_L_integral']} | "
              f"{q['flattening_snf_trivial']} | {q['obstruction_index']} | {prof} |")
print('calls', calls)
