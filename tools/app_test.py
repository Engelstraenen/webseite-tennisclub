"""Klicktest der Club-App: alle Ansichten, Buchung, Partner, Tisch, Tor, Sync mit der Webseite.
Aufruf: python3 tools/app_test.py <app-url> <ausgabeordner> [webseiten-url-platzbuchung]"""
import sys, os, json
from playwright.sync_api import sync_playwright

url, out = sys.argv[1], sys.argv[2]
site = sys.argv[3] if len(sys.argv) > 3 else None
os.makedirs(out, exist_ok=True)
res = []

def run(p, name, ctxargs, engine='chromium'):
    br = getattr(p, engine).launch()
    ctx = br.new_context(**ctxargs)
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)))
    web_ok = None
    if site:
        pg.goto(site); pg.wait_for_timeout(800)
        pg.evaluate("""() => { const f = document.querySelector('#bookForm'); const c = [...document.querySelectorAll('.court-btn')].find(b => !b.disabled); c.click(); document.querySelector('#bName').value = 'Test'; f.requestSubmit(); }""")
        pg.wait_for_timeout(400)
        web_ok = pg.evaluate("JSON.parse(localStorage.getItem('tk-bookings')||'[]').filter(b=>b.src==='web').length")
    pg.goto(url + '#home'); pg.wait_for_timeout(1000)
    pg.screenshot(path=f'{out}/{name}-01-home.png')
    web_in_app = pg.evaluate("document.querySelectorAll('#nextBox .tag').length")
    free = pg.evaluate("[...document.querySelectorAll('.court')].filter(b=>!b.classList.contains('busy')&&!b.classList.contains('mine')).map(b=>b.dataset.c)")
    if not free:
        pg.evaluate("const r=document.querySelector('#hour'); r.value=10; r.dispatchEvent(new Event('input'))")
        free = pg.evaluate("[...document.querySelectorAll('.court')].filter(b=>!b.classList.contains('busy')&&!b.classList.contains('mine')).map(b=>b.dataset.c)")
    c = free[0]
    pg.click(f'.court[data-c="{c}"]'); pg.wait_for_timeout(800)
    pg.screenshot(path=f'{out}/{name}-02-sheet.png')
    pg.click('#addMate'); pg.fill('#gName', 'tom'); pg.click('[data-addg]')
    pg.click('.rent summary'); pg.click('.rrow[data-r="Dose Bälle"] .step button:last-child')
    pg.wait_for_timeout(200)
    pg.screenshot(path=f'{out}/{name}-03-sheet2.png')
    pg.click('#sBook'); pg.wait_for_timeout(1200)
    pg.screenshot(path=f'{out}/{name}-04-done.png')
    mine = pg.evaluate(f"document.querySelector('.court[data-c=\"{c}\"]').classList.contains('mine')")
    pg.click('#doneTable'); pg.wait_for_timeout(800)
    pg.screenshot(path=f'{out}/{name}-05-club.png')
    pg.click('#dishes li:first-child .step button:last-child'); pg.click('#drinks button:first-child')
    pg.click('#tSend'); pg.wait_for_timeout(4300)
    note = pg.evaluate("!document.querySelector('#note').hidden")
    pg.screenshot(path=f'{out}/{name}-06-note.png')
    pg.click('#nOk'); pg.wait_for_timeout(500)
    pg.click('.tabs a[data-go="buchen"]'); pg.wait_for_timeout(500)
    n_list = pg.evaluate("document.querySelectorAll('#bookList .nb').length")
    pg.screenshot(path=f'{out}/{name}-07-buchen.png', full_page=True)
    pg.click('.tabs a[data-go="spielen"]'); pg.wait_for_timeout(500)
    pg.screenshot(path=f'{out}/{name}-08-partner.png')
    pg.click('#pfYes'); pg.wait_for_timeout(3300)
    pg.screenshot(path=f'{out}/{name}-09-partner2.png', full_page=True)
    pg.click('[data-sub="spieltag"]'); pg.wait_for_timeout(600)
    pg.screenshot(path=f'{out}/{name}-10-medenspiel.png', full_page=True)
    pg.click('[data-sub="plan"]'); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{out}/{name}-11-plan.png', full_page=True)
    pg.click('.tabs a[data-go="mehr"]'); pg.wait_for_timeout(500)
    pg.screenshot(path=f'{out}/{name}-12-mehr.png', full_page=True)
    pg.click('#gateBtn'); pg.wait_for_timeout(2000)
    pg.screenshot(path=f'{out}/{name}-13-tor.png')
    pg.click('#gateClose')
    ow = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
    res.append(dict(name=name, court=c, mine=mine, note=note, bookings=n_list, web_saved=web_ok, web_in_app=web_in_app, overflow=ow, errors=errs[:8]))
    br.close()

with sync_playwright() as p:
    run(p, 'iphone', dict(p.devices['iPhone 13']), 'webkit')
    run(p, 'desk', dict(viewport={'width': 1440, 'height': 900}))
    run(p, 'laptop', dict(viewport={'width': 1081, 'height': 760}))
print(json.dumps(res, indent=1, ensure_ascii=False))
