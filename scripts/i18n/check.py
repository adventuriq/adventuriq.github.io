#!/usr/bin/env python3
"""Compara la estructura de cada .md en inglés con su original en español.
Uso: python3 scripts/i18n/check.py [ruta relativa a docs/ ...]   (sin argumentos: todos)"""
import io, os, re, sys, glob
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ES = os.path.join(ROOT, 'docs'); EN = os.path.join(ROOT, 'i18n/en/docusaurus-plugin-content-docs/current')
def feats(s):
    s = s.replace('\r\n', '\n')
    fm = re.match(r'---\n(.*?)\n---\n', s, re.S)
    keys = sorted(re.findall(r'^([A-Za-z_]+):', fm.group(1), re.M)) if fm else []
    fmv = dict(re.findall(r'^(slug|sidebar_position|sidebar_label_x|id):\s*(.*)$', fm.group(1), re.M)) if fm else {}
    body = s[fm.end():] if fm else s
    nocode = re.sub(r'```.*?```', '', body, flags=re.S)
    return {
        'fm_keys': keys, 'fm_fixed': fmv,
        'headings': [len(h) for h in re.findall(r'^(#{1,6})\s', nocode, re.M)],
        'imgs': sorted(re.findall(r'!\[[^\]]*\]\(([^)\s]+)', body) + re.findall(r'src="([^"]+)"', body)),
        # las anclas (#...) no se comparan: cambian al traducir los títulos (fix_anchors.mjs)
        'links': sorted(l.split('#')[0] for l in re.findall(r'(?<!!)\[[^\]]*\]\(([^)\s]+)', nocode)),
        'admon': sorted(re.findall(r'^:::(\w+)', body, re.M)),
        'fences': len(re.findall(r'^```', body, re.M)),
        'table_rows': len(re.findall(r'^\|', nocode, re.M)),
        'size': len(s),
    }
args = sys.argv[1:] or sorted(os.path.relpath(f, ES) for f in glob.glob(ES + '/**/*.md*', recursive=True))
bad = 0; missing = []
for rel in args:
    e, n = os.path.join(ES, rel), os.path.join(EN, rel)
    if not os.path.exists(n): missing.append(rel); continue
    a, b = feats(io.open(e, encoding='utf-8').read()), feats(io.open(n, encoding='utf-8').read())
    diffs = [k for k in ('fm_keys', 'fm_fixed', 'headings', 'imgs', 'links', 'admon', 'fences', 'table_rows') if a[k] != b[k]]
    ratio = b['size'] / max(1, a['size'])
    if ratio < 0.75 or ratio > 1.15: diffs.append(f'size x{ratio:.2f}')
    txt = io.open(n, encoding='utf-8').read()
    sp = re.findall(r'\b(?:Aventuras?|Misi[oó]n(?:es)?|Retos?|Bit[aá]cora|Ba[uú]l|que|para|está|según|también|puede|cuando)\b', re.sub(r'\]\([^)]*\)|src="[^"]*"|^keywords:.*$', '', txt, flags=re.M))
    if len(sp) > 3: diffs.append(f'spanish-words:{len(sp)} {sorted(set(sp))[:6]}')
    if diffs:
        bad += 1; print('DIFF', rel)
        for k in diffs:
            if k in a: print('   ', k, '\n      ES:', a[k] if len(str(a[k])) < 400 else str(a[k])[:400], '\n      EN:', b[k] if len(str(b[k])) < 400 else str(b[k])[:400])
            else: print('   ', k)
    else: print('OK  ', rel)
print(f'\n{len(args)-len(missing)-bad} OK, {bad} con diferencias, {len(missing)} sin traducir')
for m in missing: print('  falta:', m)
