#!/usr/bin/env python3
"""Handy-Befunde beheben: Schrift >= 14 px, Tipp-Flächen >= 44 px, Bildquellen, Hochformat-Quellen."""
import os, re
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = f'{B}/site/assets/style.css'
s = open(css, encoding='utf-8').read()
# 1) alle festen Schriftgrößen unter 14 px auf 14 px anheben
s = re.sub(r'font-size:(1[0-3](?:\.\d+)?|[0-9](?:\.\d+)?)px', lambda m: 'font-size:14px' if float(m.group(1)) > 0 else m.group(0), s)
s = s.replace('font:800 14px var(--f-ui);fill:var(--or)', 'font:800 16px var(--f-ui);fill:var(--or)')
# 2) Zusatzregeln anhängen (einmalig)
EXTRA = '''
/* ---------- Handy-Prüfung: Tipp-Flächen & Lesbarkeit ---------- */
.more{min-height:44px}
.foot ul a{min-height:44px;display:inline-flex;align-items:center}
.portal{min-height:44px}
.hp{font-size:16px}
.check{display:grid;grid-template-columns:auto 1fr;align-items:center}
.check input{width:26px;height:26px}
.event{grid-template-columns:84px 1fr}
.today__bar,.heat{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;padding-bottom:4px}
.today__bar a,.heat button{flex:0 0 46px;min-height:46px;font-size:14px}
.heat button span{position:static;display:block;color:inherit;font-size:14px}
.heat-legend{margin-top:10px}
.today__hint{font-size:14px;color:var(--muted)}
@media (max-width:640px){
  .today__bar a,.heat button{font-size:14px}
  .heat button span,.heat button:nth-child(even) span{display:block;font-size:14px}
}
@media (orientation:landscape) and (max-height:500px){
  .kids2{display:block;min-height:auto;padding:0}
  .kids2__bg{position:relative;inset:auto;height:auto;aspect-ratio:16/9;z-index:0}
  .kids2__card{max-width:none;border-radius:0}
  .terr2{display:block;min-height:auto;padding:0}
  .terr2 picture,.terr2__bg{position:relative;inset:auto;height:auto;aspect-ratio:16/9;z-index:0;transform:none!important}
  .terr2__card{max-width:none;border-radius:0}
  .ch--first{height:auto}
  .first__stick{position:relative;height:auto}
  .first__stick img{position:relative;height:auto;aspect-ratio:16/9}
  .first__b{display:none}
  .first__txt{position:relative;left:0;right:0;bottom:0;height:auto;padding:20px var(--pad);background:var(--or)}
  .step{position:static;opacity:1;transform:none;display:none}.step--big{display:block}
  .hawk{display:none}
}
'''
if '/* ---------- Handy-Prüfung' not in s:
    s += EXTRA
open(css, 'w', encoding='utf-8').write(s)

# 3) größere Bildquellen auf dem Handy erzwingen (Bilder in Kästen mit object-fit:cover)
def sizes_fix(path):
    h = open(path, encoding='utf-8').read()
    h = re.sub(r'sizes="\(max-width:(\d+)px\) 9\dvw', r'sizes="(max-width:\1px) 200vw', h)
    h = h.replace('sizes="(max-width:900px) 100vw, 60vw"', 'sizes="(max-width:900px) 200vw, 60vw"')
    h = h.replace('sizes="(max-width:900px) 100vw, 55vw"', 'sizes="(max-width:900px) 200vw, 55vw"')
    h = h.replace('sizes="(max-width:900px) 100vw, 45vw"', 'sizes="(max-width:900px) 200vw, 45vw"')
    h = h.replace('sizes="92vw"', 'sizes="(max-width:900px) 200vw, 92vw"')
    open(path, 'w', encoding='utf-8').write(h)
for f in ['tools/index_body.html'] + [f'tools/bloecke/{x}' for x in os.listdir(f'{B}/tools/bloecke')]:
    sizes_fix(f'{B}/{f}')
u = f'{B}/tools/unterseiten.py'
t = open(u, encoding='utf-8').read()
t = t.replace('sizes="92vw" alt="{alt}"', 'sizes="(max-width:900px) 200vw, 92vw" alt="{alt}"')
t = t.replace('<circle cx="${x}" cy="${y}" r="26"/>', '<circle cx="${x}" cy="${y}" r="34"/>')
open(u, 'w', encoding='utf-8').write(t)

# 4) Hochformat-Quellen (eigene 9:16-Fotos) für die Vollbild-Szenen auf dem Handy
b = open(f'{B}/tools/index_body.html', encoding='utf-8').read()
def portrait(img_cls_or_src, name):
    global b
    # <img class="X" src="assets/img/NAME-2048.webp" ...> in <picture> mit Hochformat-Quelle packen (einmalig)
    pat = re.compile(r'(<img class="%s" src="assets/img/%s-2048\.webp"[^>]*>)' % (img_cls_or_src, name))
    if f'srcset="assets/img/{name}-m.webp"' in b: return
    b = pat.sub(r'<picture class="pic-\g<0>' if False else lambda m: f'<picture><source media="(max-width:700px) and (orientation:portrait)" srcset="assets/img/{name}-m.webp">{m.group(1)}</picture>', b, count=1)
portrait('first__a', 'linie'); portrait('first__b', 'aufsprung'); portrait('kids2__bg', 'kinder')
b = b.replace('<source media="(max-width:700px)" srcset="assets/img/terrasse-m.webp">', '<source media="(max-width:700px) and (orientation:portrait)" srcset="assets/img/terrasse-m.webp">')
b = b.replace('<source media="(max-width:700px)" srcset="assets/img/hero-m.webp">', '<source media="(max-width:700px) and (orientation:portrait)" srcset="assets/img/hero-m.webp">')
open(f'{B}/tools/index_body.html', 'w', encoding='utf-8').write(b)

# 5) Klappbare Erklärung: Heatmap-Legende für die neue Wisch-Leiste
print('fix ok')
