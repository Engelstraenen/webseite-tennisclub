#!/usr/bin/env python3
"""Startseite = Kopf + Geschichte (index_body.html) + Footer + Banner + Skript."""
import os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = f'{B}/tools'
V = open(f'{T}/version.txt').read().strip() if os.path.exists(f'{T}/version.txt') else '5'
head = open(f'{T}/teile_head.html', encoding='utf-8').read()
import re
head = re.sub(r'\?v=\d+', f'?v={V}', head)
body = open(f'{T}/index_body.html', encoding='utf-8').read()
foot = open(f'{T}/teile_footer.html', encoding='utf-8').read().replace('href="#start"', 'href="index.html"')
cons = open(f'{T}/teile_consent.html', encoding='utf-8').read()
html = head + body + '\n' + foot + '\n' + cons + f'\n<script src="assets/main.js?v={V}" defer></script>\n</body>\n</html>\n'
open(f'{B}/site/index.html', 'w', encoding='utf-8').write(html)
print('index ok', len(html), 'v', V)
