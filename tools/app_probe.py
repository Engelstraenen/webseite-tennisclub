import sys, json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br = p.webkit.launch(); pg = br.new_context(**p.devices['iPhone 13']).new_page()
    pg.goto(sys.argv[1] + '#home'); pg.wait_for_timeout(1200)
    print(pg.evaluate("({y:scrollY, h1:document.querySelector('#hH').getBoundingClientRect().top, main:getComputedStyle(document.querySelector('main')).paddingTop, top:document.querySelector('.top').getBoundingClientRect().height, ih:innerHeight})"))
    br.close()
