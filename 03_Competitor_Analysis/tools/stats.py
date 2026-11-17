import re, sys, collections
L = collections.Counter(); T = collections.Counter(); SC = collections.Counter(); n = 0
cf = gaps = srcs = 0
P = collections.Counter()
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('| E-C') and len(line.split('|')) >= 11:
        c = [x.strip() for x in line.split('|')]
        n += 1
        L[c[6]] += 1
        T[c[7].split(' (')[0]] += 1
        s = c[8]
        k = 'Reg' if s.startswith('Reg') else ('Property' if s.startswith('Prop') else ('Platform' if s.startswith('P') else 'Other'))
        SC[k] += 1
    elif re.match(r'\| CF-\d+ \| \*\*', line): cf += 1; P[('CF', re.search(r'\*\*(\w+)\*\*', line).group(1))] += 1
    elif re.match(r'\| G-\d+ \| \*\*', line): gaps += 1; P[('G', re.search(r'\*\*(\w+)\*\*', line).group(1))] += 1
    elif re.match(r'\| SRC-\d+ \| T', line) or re.match(r'\| SRC-\d+ \| — ', line): srcs += 1
print('claims', n); print('labels', dict(L)); print('types', dict(T)); print('scope', dict(SC))
print('ranked conflicts', cf, 'ranked gaps', gaps, 'source register rows', srcs)
print('priorities', dict(P))
