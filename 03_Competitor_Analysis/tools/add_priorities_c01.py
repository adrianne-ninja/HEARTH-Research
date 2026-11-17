"""One-off: add Priority (and, for gaps, HEARTH decision-materiality) columns to the C-01 evidence log.
Rankings were set in the 2026-11-16 quality review (evidence_log.md §7)."""
import sys

P = sys.argv[1]
CF = {'CF-01': 'Medium', 'CF-02': 'High', 'CF-03': 'Critical', 'CF-04': 'High', 'CF-05': 'Medium', 'CF-06': 'High',
      'CF-07': 'High', 'CF-08': 'Medium', 'CF-09': 'Low', 'CF-10': 'High', 'CF-11': 'High', 'CF-12': 'Medium',
      'CF-13': 'Low', 'CF-14': 'Low', 'CF-15': 'Low', 'CF-16': 'Medium', 'CF-17': 'Medium', 'CF-18': 'Low',
      'CF-19': 'Low', 'CF-20': 'Critical'}
G = {'G-01': ('Medium', 'No'), 'G-02': ('Medium', 'No'), 'G-03': ('Medium', 'No'),
     'G-04': ('High', 'Yes — OM-04 investor contract design'), 'G-05': ('High', 'Only if a token/stable-value settlement layer is considered (OM-04)'),
     'G-06': ('Low', 'No'), 'G-07': ('High', 'Yes — WS-D fee and unit-economics benchmarks'), 'G-08': ('Medium', 'Partly — fee benchmarks'),
     'G-09': ('Low', 'No'), 'G-10': ('Low', 'No'), 'G-11': ('Low', 'No'), 'G-12': ('Medium', 'No — attribution only; resolve before external citation'),
     'G-13': ('Critical', 'Yes — indirectly: frames counsel questions R-003/R-015 for OM-04'), 'G-14': ('Low', 'No'),
     'G-15': ('High', 'Yes — continuity/wind-down requirement for any path holding customer value'), 'G-16': ('Medium', 'Partly — insurance cost and risk allocation (WS-D, WS-C)'),
     'G-17': ('Medium', 'Partly — onboarding flow benchmarks (WS-E)'), 'G-18': ('Low', 'No'), 'G-19': ('Low', 'No'),
     'G-20': ('Low', 'No'), 'G-21': ('Low', 'No'), 'G-22': ('Low', 'No')}

out = []
for line in open(P, encoding='utf-8'):
    s = line.rstrip('\n')
    if s.startswith('| ID | Topic | Version A |'):
        s = s.replace('| ID | Topic |', '| ID | Priority | Topic |', 1)
    elif s.startswith('|---|---|---|---|---|---|') and out and '| Priority | Topic |' in out[-1]:
        s = '|---|---|---|---|---|---|---|'
    elif s.startswith('| ID | Gap | Why it matters |'):
        s = '| ID | Priority | HEARTH decision-material? | Gap | Why it matters | Owner | Next action |'
    elif s.startswith('|---|---|---|---|---|') and out and 'HEARTH decision-material?' in out[-1]:
        s = '|---|---|---|---|---|---|---|'
    else:
        for k, v in CF.items():
            if s.startswith('| ' + k + ' |'):
                s = s.replace('| ' + k + ' |', '| ' + k + ' | **' + v + '** |', 1)
                break
        for k, (p, m) in G.items():
            if s.startswith('| ' + k + ' |'):
                s = s.replace('| ' + k + ' |', '| ' + k + ' | **' + p + '** | ' + m + ' |', 1)
                break
    out.append(s)
open(P, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('done')
