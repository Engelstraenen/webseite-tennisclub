"""Bilder für die Club-App: schärfen und als WebP ablegen.
medien/roh/app-plaetze.png -> kreidelinie-app/img/plaetze-900.webp + plaetze-1280.webp
medien/roh/app-p-<name>.png -> kreidelinie-app/img/p-<name>.webp (768 px breit)"""
import os, glob
from PIL import Image, ImageFilter

T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROH, OUT = os.path.join(T, 'medien/roh'), os.path.join(T, 'kreidelinie-app/img')

def lap(im):
    g = im.convert('L').filter(ImageFilter.FIND_EDGES)
    px = list(g.getdata()); m = sum(px) / len(px)
    return sum((p - m) ** 2 for p in px) / len(px)

def save(im, path, w, q=82):
    h = round(im.height * w / im.width)
    x = im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    x.save(path, 'WEBP', quality=q, method=6)
    return os.path.getsize(path) // 1024, (w, h)

p = os.path.join(ROH, 'app-plaetze.png')
if os.path.exists(p):
    im = Image.open(p).convert('RGB')
    for w in (900, 1280):
        print('plaetze', w, save(im, os.path.join(OUT, f'plaetze-{w}.webp'), w))
for f in sorted(glob.glob(os.path.join(ROH, 'app-p-*.png'))):
    n = os.path.basename(f)[6:-4]
    im = Image.open(f).convert('RGB')
    print('p', n, save(im, os.path.join(OUT, f'p-{n}.webp'), 768, 80))
