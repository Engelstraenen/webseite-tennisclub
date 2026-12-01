#!/usr/bin/env python3
"""Jedes Foto nur einmal auf der ganzen Seite (inkl. Unterseiten, -m/-1280/-2048-Varianten = gleiche Quelle)."""
import re, glob, os, collections, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
seen = collections.defaultdict(list)
for f in sorted(glob.glob(f'{B}/site/*.html')):
    s = open(f, encoding='utf-8').read()
    imgs = re.findall(r'<img\b[^>]*>', s)
    base = set()
    for tag in imgs:
        srcs = re.findall(r'assets/img/([a-z0-9-]+?)(?:-m|-\d{3,4})?\.webp', tag)
        if srcs: seen[srcs[0]].append(os.path.basename(f)); 
        if srcs and srcs[0] in base: print('DOPPELT IN SEITE', os.path.basename(f), srcs[0])
        if srcs: base.add(srcs[0])
bad = {k: v for k, v in seen.items() if len(v) > 1}
for k, v in bad.items(): print('DOPPELT', k, v)
print('Bilder:', len(seen), 'Dubletten:', len(bad))
sys.exit(1 if bad else 0)
