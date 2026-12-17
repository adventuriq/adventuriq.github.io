#!/usr/bin/env python3
"""Busca el texto oficial en inglés de una etiqueta de la interfaz.
Uso: python3 scripts/i18n/lookup.py "texto en español" [...]
Fuentes: es2en.json (Gamifier, assets/translation) y webapp-es2en.json (Webapp)."""
import json, io, os, re, sys
d = os.path.dirname(os.path.abspath(__file__))
G = json.load(io.open(os.path.join(d, 'es2en.json'), encoding='utf-8'))
W = json.load(io.open(os.path.join(d, 'webapp-es2en.json'), encoding='utf-8'))
norm = lambda s: re.sub(r'\s+', ' ', s).strip().lower().rstrip(':.… ').lstrip('+ ').strip()
for q in sys.argv[1:]:
    n = norm(q)
    for name, m in (('GAMIFIER', G), ('WEBAPP', W)):
        if n in m:
            print(f'{q} => [{name}] ' + ' | '.join(m[n]))
        else:
            for k in [k for k in m if n in k and len(k) < len(n) + 45][:6]:
                print(f'{q} ~ [{name}] {k} => ' + ' | '.join(m[k]))
