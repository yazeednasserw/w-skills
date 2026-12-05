"""Add the Arabic wording of each Quick Diagnostic item as the first column of its table."""
import json, os, re

CK = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'checks-ar.json')))


def with_arabic(slug, table):
    lines = table.split('\n')
    out, i = [], 0
    rows = [l for l in lines if l.startswith('|') and not re.match(r'^\|\s*-', l)][1:]
    ar = CK.get(slug)
    if not ar:
        raise SystemExit(f'checks-ar.json: no Arabic items for {slug}')
    if len(ar) != len(rows):
        raise SystemExit(f'checks-ar.json: {slug} has {len(ar)} Arabic items, source has {len(rows)}')
    seen_head = False
    for l in lines:
        if not l.startswith('|'):
            out.append(l); continue
        if re.match(r'^\|\s*-', l):
            out.append('|---|---' + l); continue
        if not seen_head:
            out.append('| # | البند | ' + l.lstrip('| ').rstrip()); seen_head = True; continue
        out.append(f'| {i + 1} | {ar[i]} ' + l.rstrip()); i += 1
    return '\n'.join(out)
