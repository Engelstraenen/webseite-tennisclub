#!/usr/bin/env python3
"""JSON {TK-xx: url} -> medien/roh/TK-xx.png (nur fehlende), dann assets.py."""
import json, os, sys, subprocess, urllib.request
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
urls = json.loads(sys.argv[1])
for k, u in urls.items():
    f = f'{B}/medien/roh/{k}.png'
    if os.path.exists(f) and os.path.getsize(f) > 10000: continue
    if not u.startswith('https://edit.comfyonline.app/result/'): print('skip', k); continue
    subprocess.run(['curl', '-s', '-o', f, u], check=True); print('neu', k, os.path.getsize(f))
subprocess.run([sys.executable, f'{B}/tools/assets.py'])
