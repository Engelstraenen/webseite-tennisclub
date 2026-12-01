#!/usr/bin/env python3
"""Rohbilder (medien/roh/TK-xx.png) -> geschärfte WebP in site/assets/img. Cache: nur Neues/Geändertes."""
import json, os, sys
from PIL import Image, ImageFilter
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROH, OUT = f'{B}/medien/roh', f'{B}/site/assets/img'
os.makedirs(OUT, exist_ok=True)
MAP = {'TK-01':'hero','TK-02':'linie','TK-03':'aufsprung','TK-05':'training','TK-06':'netz','TK-07':'kinder','TK-08':'familie',
 'TK-09':'medenspiel','TK-10':'terrasse','TK-11':'gaeste','TK-12':'pflege','TK-13':'feierabend','TK-14':'flammkuchen','TK-15':'bowl',
 'TK-16':'schnitzel','TK-17':'bistro','TK-45':'eltern-kaffee','TK-46':'schlaeger','TK-41':'saisonstart','TK-42':'brunch','TK-35':'grillabend',
 'TK-31':'belag','TK-32':'aufschlag','TK-33':'seitenwechsel','TK-34':'camp','TK-36':'team','TK-37':'kueche','TK-44':'mitglieder',
 'TK-21':'coach-lena','TK-22':'coach-marco','TK-23':'coach-jonas'}
cf = f'{OUT}/.cache.json'; cache = json.load(open(cf)) if os.path.exists(cf) else {}
def save(im, name, w, q=82):
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(f'{OUT}/{name}.webp', 'WEBP', quality=q, method=6)
for tk, name in MAP.items():
    src = f'{ROH}/{tk}.png'
    if not os.path.exists(src): continue
    key = f'{os.path.getmtime(src)}-v3'
    if cache.get(tk) == key: continue
    im = Image.open(src).convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
    if name.startswith('coach-'):
        save(im, f'{name}-800', 800)
    elif name in ('flammkuchen', 'bowl', 'schnitzel'):
        save(im, f'{name}-800', 800); save(im, f'{name}-1280', 1280)
    else:
        save(im, f'{name}-1280', 1280); save(im, f'{name}-2048', 2048)
        if name == 'hero':
            save(im, 'hero-1920', 1920, 84)
            h = im.height; w = round(h * 3 / 4); x = round(im.width * 0.5 - w / 2)
            save(im.crop((x, 0, x + w, h)), 'hero-m', 900, 80)
        if name in ('linie', 'terrasse'):
            h = im.height; w = round(h * 3 / 4); x = round(im.width * 0.5 - w / 2)
            save(im.crop((x, 0, x + w, h)), f'{name}-m', 900, 80)
    cache[tk] = key; print('ok', tk, name, im.size)
json.dump(cache, open(cf, 'w'))
