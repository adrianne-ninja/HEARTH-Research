"""Check that every quoted excerpt in an evidence log appears in the saved source text.

usage: python3 -I verify_excerpts.py <evidence_log.md> <sources_map.tsv> <claim_prefix e.g. E-C01->

sources_map.tsv: one line per source, tab-separated:  SRC-###<TAB>path[<TAB>path ...]
Paths are relative to the map file. Excerpts are the "quoted" segments in the 'Excerpt' column
(separated by ' ; '; '…' marks omissions). Rows without quotes are listed for manual review.
"""
import html, os, re, sys

log, mapf, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
base = os.path.dirname(os.path.abspath(mapf))
M = {}
for line in open(mapf, encoding='utf-8'):
    parts = line.rstrip('\n').split('\t')
    if len(parts) >= 2 and parts[0].startswith('SRC-'):
        M[parts[0]] = [os.path.join(base, p) for p in parts[1:] if p]


def norm(t):
    t = html.unescape(t).replace('\\"', '"').replace('\\n', ' ')
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"'), (' ', ' ')):
        t = t.replace(a, b)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)


cache = {}
def text(s):
    if s not in cache:
        cache[s] = ' '.join(norm(open(f, encoding='utf-8', errors='replace').read()) for f in M.get(s, []) if os.path.exists(f))
    return cache[s]


ok = bad = skip = 0
for line in open(log, encoding='utf-8'):
    if not line.startswith('| ' + prefix):
        continue
    cols = [c.strip() for c in line.split('|')]
    if len(cols) < 11:  # not a claim row (e.g., audit/corrections tables)
        continue
    cid, src, exc = cols[1], cols[4], cols[5]
    srcs = re.findall(r'SRC-\d{3}', src)
    quotes = []
    for p in (x.strip() for x in exc.split(' ; ')):
        p = re.sub(r'^page data:\s*', '', p)
        if len(p) >= 2 and p[0] == '"' and p[-1] == '"':
            quotes.append(p[1:-1])
    if not quotes:
        skip += 1
        print('MANUAL', cid, '::', exc[:80])
        continue
    hay = ' '.join(text(s) for s in srcs)
    compact = re.sub(r'\s', '', hay).lower()
    for q in quotes:
        # '…', '...' and bracketed redactions such as '[name redacted]' mark omitted text
        for part in (x.strip().strip('"') for x in re.split(r'…|\.\.\.|\[[^\]]*\]', q) if x.strip().strip('"')):
            pn = norm(part)
            if pn.lower() in hay.lower() or re.sub(r'\s', '', pn).lower() in compact:
                ok += 1
            else:
                bad += 1
                print('MISS', cid, srcs, '::', part[:120])
print(f'matched {ok}  missing {bad}  manual-review rows {skip}')
