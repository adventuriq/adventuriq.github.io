#!/usr/bin/env python3
"""Lista las etiquetas de interfaz (**negrita** y «comillas») de uno o varios .md
con su texto oficial en inglés cuando existe.
Uso: python3 scripts/i18n/labels.py docs/retos/subir-foto.md [...]"""
import json, io, os, re, sys
d = os.path.dirname(os.path.abspath(__file__))
G = json.load(io.open(os.path.join(d, 'es2en.json'), encoding='utf-8'))
W = json.load(io.open(os.path.join(d, 'webapp-es2en.json'), encoding='utf-8'))
norm = lambda s: re.sub(r'\s+', ' ', s).strip().lower().rstrip(':.… ').lstrip('+ ').strip()
for f in sys.argv[1:]:
    s = io.open(f, encoding='utf-8').read()
    labs = set(re.findall(r'\*\*([^*\n]{2,90})\*\*', s)) | set(re.findall(r'«([^»\n]{2,120})»', s)) | set(re.findall(r'"([^"\n]{3,60})"', s))
    print('#', f)
    for l in sorted(labs):
        n = norm(l.strip('"“”'))
        out = []
        if n in G: out.append('GAMIFIER: ' + ' | '.join(G[n]))
        if n in W: out.append('WEBAPP: ' + ' | '.join(W[n]))
        if out: print(f'  {l}  =>  ' + '  ;  '.join(out))
