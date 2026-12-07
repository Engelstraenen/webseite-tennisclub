#!/usr/bin/env python3
"""Startseite (Bühne) = Kopf + story_body + Footer + Banner + Skripte."""
import os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T=f'{B}/tools'; V='16'
head=f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>TC Kreidelinie – Tennisclub im Grünen · Demo</title>
<meta name="description" content="Demo eines fiktiven Tennisvereins: Plätze online buchen – auch als Gast –, Probetraining, Verleih, Clubhaus und Club-App.">
<meta name="theme-color" content="#2e5a44"><meta name="robots" content="noindex">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="manifest" href="https://engelstraenen.github.io/kreidelinie-app/manifest.webmanifest">
<link rel="preload" href="assets/fonts/unbounded-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" as="image" href="assets/img/aufschlag-v1-2048.webp" media="(min-width:760px)" fetchpriority="high">
<link rel="preload" as="image" href="assets/img/aufschlag-poster-m.webp?v=17" media="(max-width:759px)" fetchpriority="high">
<link rel="stylesheet" href="assets/fonts2.css?v={V}">
<link rel="stylesheet" href="assets/style.css?v={V}">
<link rel="stylesheet" href="assets/story.css?v={V}">
</head>
'''
body=open(f'{T}/story_body.html',encoding='utf-8').read()
foot=open(f'{T}/teile_footer.html',encoding='utf-8').read().replace('href="#start"','href="index.html"')
cons=open(f'{T}/teile_consent.html',encoding='utf-8').read()
html=head+body+'\n'+foot+'\n'+cons+f'\n<script src="assets/story.js?v={V}" defer></script>\n<script src="assets/main.js?v={V}" defer></script>\n</body>\n</html>\n'
open(f'{B}/site/index.html','w',encoding='utf-8').write(html); print('ok',len(html))
