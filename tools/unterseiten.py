#!/usr/bin/env python3
"""Erzeugt alle Unterseiten mit gleicher Kopfzeile und gleichem Footer wie index.html."""
import os, re
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = f'{B}/site'
idx = open(f'{S}/index.html', encoding='utf-8').read()
footer = re.search(r'<footer class="foot">.*?</footer>', idx, re.S).group(0).replace('href="#start"', 'href="index.html"').replace('href="#bewertungen"', 'href="index.html#bewertungen"')
consent = re.search(r'<div class="consent".*?</div>\n<div class="toast"[^>]*></div>', idx, re.S).group(0)
V = '?v=15'

def head(title, desc):
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title} – TC Kreidelinie · Demo</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#2e5a44">
<meta name="robots" content="noindex">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/unbounded-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/fonts.css{V}">
<link rel="stylesheet" href="assets/style.css{V}">
</head>
<body class="sub">
<header class="top is-solid" id="top">
  <a class="brand" href="index.html" aria-label="TC Kreidelinie – Start"><img src="assets/logo.svg" alt="" width="36" height="36"><span>TC Kreidelinie</span></a>
  <button class="burger" aria-label="Menü öffnen" aria-expanded="false" aria-controls="nav"><span></span></button>
  <nav class="nav" id="nav" aria-label="Hauptmenü">
    <a href="platzbuchung.html">Platz buchen</a><a href="training.html">Training</a><a href="partner.html">Partnerbörse</a><a href="jugend.html">Jugend &amp; Familie</a><a href="mitgliedschaft.html">Mitglied werden</a><a href="spielplan.html">Spielplan</a><a href="clubhaus.html">Clubhaus</a><a href="index.html#bewertungen">Bewertungen</a><a class="btn" href="https://engelstraenen.github.io/kreidelinie-app/">Club-App</a>
  </nav>
</header>
<main>'''

def tail(nxt, pause):
    n_href, n_title, n_txt = nxt
    p_href, p_title, p_txt = pause
    return f'''
<section class="sec" style="padding-top:0">
  <div class="wrap weiter">
    <a class="weiter__card" href="{p_href}"><span class="pause__tag">Kurz ins Clubhaus</span><b>{p_title}</b><span class="small">{p_txt}</span></a>
    <a class="weiter__card weiter__card--next" href="{n_href}"><span class="eyebrow">Weiter in der Geschichte</span><b>{n_title}</b><span class="small">{n_txt}</span></a>
  </div>
</section>
</main>
{footer}
{consent}
<script src="assets/main.js{V}" defer></script>
</body>
</html>
'''

def hero(back, back_txt, eyebrow, h1, lead, img, alt):
    pic = f'''<div class="sub-img reveal"><img src="assets/img/{img}-2048.webp" srcset="assets/img/{img}-1280.webp 1280w, assets/img/{img}-2048.webp 2048w" sizes="(max-width:900px) 200vw, 92vw" alt="{alt}" width="2048" height="1136" fetchpriority="high"></div>''' if img else ''
    return f'''
<section class="sub-hero">
  <a class="back" href="{back}">← {back_txt}</a>
  <span class="eyebrow">{eyebrow}</span>
  <h1 style="font-size:clamp(40px,6vw,86px);margin-top:14px;max-width:16ch">{h1}</h1>
  <p class="lead" style="margin-top:18px">{lead}</p>
</section>
{pic}'''

BL = f'{B}/tools/bloecke'
def blk(name):
    return open(f'{BL}/{name}.html', encoding='utf-8').read()

pages = {}

pages['platzbuchung'] = (('Platzbuchung & Preise', 'Plätze online buchen – auch als Gast: Preise, Regeln, Belag und Ablauf.'),
 hero('index.html#buchen', 'Zurück zur Grundlinie', 'Grundlinie · Platzbuchung', 'Sechs Plätze. <em>Ein Klick.</em>', 'Gäste buchen ohne Mitgliedschaft, Mitglieder ohne Telefonkette. Hier steht alles, was man vor dem ersten Aufschlag wissen will.', 'belag', 'Nahaufnahme des grünen Allwetterbelags mit weißer Linie und Tennisball') + '''
<section class="sec"><div class="wrap">
  <div class="facts">
    <div class="fact reveal"><b>20 €</b>Gaststunde pro Platz (Beispielpreis), egal ob Einzel oder Doppel</div>
    <div class="fact reveal"><b>07–21 Uhr</b>buchbar, ganzjährig – Allwetterplätze brauchen keine Winterpause</div>
    <div class="fact reveal"><b>4-stellig</b>Torcode per App – das Tor öffnet zur gebuchten Stunde</div>
  </div>
  <h2 style="margin:clamp(48px,6vw,90px) 0 22px">So läuft es ab</h2>
  <ol class="steps">
    <li class="reveal"><span><b>Tag und Stunde wählen</b><br><span class="small">Die Tagesleiste zeigt sofort, wann viel los ist. Wochenende vormittags und werktags ab 17 Uhr sind die beliebtesten Zeiten.</span></span></li>
    <li class="reveal"><span><b>Platz antippen</b><br><span class="small">Plätze 1–2 liegen direkt an der Terrasse, Platz 5 neben dem Kinderfeld, Platz 6 am ruhigsten.</span></span></li>
    <li class="reveal"><span><b>Verleih dazu</b><br><span class="small">Leihschläger, Bälle oder Ballmaschine per Plus-Knopf – alles liegt bei Ankunft am Tresen bereit.</span></span></li>
    <li class="reveal"><span><b>Bezahlen und Code erhalten</b><br><span class="small">Gäste zahlen per App oder am Bistro-Tresen, der Torcode kommt sofort.</span></span></li>
    <li class="reveal"><span><b>Optional: Tisch nach dem Match</b><br><span class="small">Mit einem Haken ist der Terrassentisch für danach reserviert.</span></span></li>
  </ol>
  <h2 style="margin:clamp(48px,6vw,90px) 0 22px">Der Belag</h2>
  <div class="split"><div class="reveal"><p class="lead">Kunstrasen mit Quarzsand-Füllung: weich für die Gelenke, schnell wieder trocken nach Regen und ohne Frühjahrs-Instandsetzung. Darum kann man hier im Januar genauso spielen wie im Juli.</p><p class="small">Im Vergleich zum klassischen Sandplatz springt der Ball etwas flacher – Einsteiger kommen schneller in lange Ballwechsel.</p></div>
  <div class="calc__box reveal"><b>Belag im Vergleich</b><div class="bars" style="margin-top:14px"><div class="bar"><span>Pflege</span><i data-w="25" style="width:25%"></i><span>gering</span></div><div class="bar light"><span>Sand</span><i data-w="90" style="width:90%"></i><span>hoch</span></div><div class="bar"><span>Saison</span><i data-w="100" style="width:100%"></i><span>12 Mon.</span></div><div class="bar light"><span>Sand</span><i data-w="55" style="width:55%"></i><span>ca. 7 Mon.</span></div></div><p class="src" style="margin-top:10px">Allgemeine Erfahrungswerte für Allwetter- und Sandplätze, keine Messwerte dieses Vereins.</p></div></div>
  <h2 style="margin:clamp(48px,6vw,90px) 0 12px">Häufige Fragen</h2>
  <div class="faq">
    <details><summary>Brauche ich eine Mitgliedschaft?</summary><p>Nein. Gäste buchen online, zahlen pro Stunde und bekommen den Torcode in die App.</p></details>
    <details><summary>Kann ich Schläger leihen?</summary><p>Ja: Leihschläger (3 €), Bälle (5 € je Dose) und die Ballmaschine (8 € pro Stunde) bucht man direkt mit dem Platz und holt sie am Bistro-Tresen ab.</p></details>
    <details><summary>Was passiert bei Regen?</summary><p>Kostenlos stornieren bis 2 Stunden vorher. Bei Gewitter schreibt euch die App die Stunde gut.</p></details>
    <details><summary>Welche Schuhe?</summary><p>Sportschuhe mit glatter oder Allcourt-Sohle. Spikes und Laufschuhe mit grobem Profil bitte nicht.</p></details>
  </div>
  <p style="margin-top:28px"><a class="btn btn--solid" href="index.html#buchen">Jetzt Platz buchen <span class="arr">→</span></a></p>
  <p class="demo-note">Fiktiver Verein: alle Preise und Regeln sind Beispiele.</p>
</div></section>''',
 ('index.html#training', 'Aufschlaglinie: Probetraining', 'Die erste Stunde schenken wir dir.'), ('clubhaus.html', 'Schläger leihen & Tisch danach', 'Am Bistro-Tresen gibt es Leihschläger und Bälle.'))

pages['training'] = (('Training & Probetraining', 'Probetraining kostenlos, Kurse für Einsteiger, Wiedereinsteiger und Medenspieler, Trainerteam.'),
 hero('index.html#training', 'Zurück zur Aufschlaglinie', 'Aufschlaglinie · Training', 'Besser werden, <em>ohne Druck.</em>', 'Vom ersten Ball bis zum Medenspiel: drei Trainer, feste Gruppen, kostenloses Probetraining.', 'aufschlag', 'Trainer zeigt einem Spieler den Ballwurf beim Aufschlag') + '''
<section class="sec"><div class="wrap">
  <div class="facts">
    <div class="fact reveal"><b>0 €</b>Probetraining, 60 Minuten, Schläger inklusive</div>
    <div class="fact reveal"><b>4 Pers.</b>maximal pro Gruppe – viel Spielzeit für jeden</div>
    <div class="fact reveal"><b>LK 25 → 1</b>Training für jede Leistungsklasse</div>
  </div>
  <h2 style="margin:clamp(48px,6vw,90px) 0 22px">Kurse</h2>
  <div class="menu">
    <article class="dish reveal"><div class="dish__b"><div class="row"><strong>Einsteiger</strong><span>8 × 60 min</span></div><p class="small">Vorhand, Rückhand, Aufschlag von Grund auf. Danach spielst du dein erstes Match.</p><p><b>Beispielpreis 120 €</b></p></div></article>
    <article class="dish reveal"><div class="dish__b"><div class="row"><strong>Wiedereinstieg</strong><span>6 × 60 min</span></div><p class="small">Für alle, die früher gespielt haben: Technik auffrischen, Kondition aufbauen.</p><p><b>Beispielpreis 95 €</b></p></div></article>
    <article class="dish reveal"><div class="dish__b"><div class="row"><strong>Match &amp; Taktik</strong><span>10 × 90 min</span></div><p class="small">Doppel-Stellungen, Return, Matchpraxis – Vorbereitung aufs Medenspiel.</p><p><b>Beispielpreis 220 €</b></p></div></article>
  </div>
  <h2 style="margin:clamp(48px,6vw,90px) 0 22px">Die Leistungsklasse (LK)</h2>
  <div class="split"><p class="lead reveal">Seit 2020 misst der Deutsche Tennis Bund die Spielstärke in Leistungsklassen von LK 25 bis LK 1. Jedes gewertete Match verändert deine LK – wer regelmäßig spielt, sieht seinen Fortschritt schwarz auf weiß.</p>
  <ol class="steps reveal"><li><span><b>LK 25–20</b><br><span class="small">Einstieg und Hobby – hier fängt jeder an.</span></span></li><li><span><b>LK 19–12</b><br><span class="small">Solide Vereinsspieler, viele Mannschaften spielen hier.</span></span></li><li><span><b>LK 11–1</b><br><span class="small">Leistungsbereich bis zur Spitze.</span></span></li></ol></div>
  <p style="margin-top:28px"><a class="btn btn--solid" href="index.html#training">Probetraining wählen <span class="arr">→</span></a></p>
  <p class="demo-note">Trainer, Kurse und Preise sind Beispiele eines fiktiven Vereins.</p>
</div></section>''',
 ('index.html#partner', 'Netz: Partnerbörse', 'Kein Partner? Gibt’s nicht mehr.'), ('clubhaus.html', 'Nach dem Training: Bowl & Eistee', 'Die Match-Bowl ist das beliebteste Gericht nach dem Kurs.'))

pages['partner'] = (('Partnerbörse', 'Spielpartner nach Leistungsklasse, Spielform und Zeit finden.'),
 hero('index.html#partner', 'Zurück zum Netz', 'Netz · Partnerbörse', 'Das passende Match <em>ist schon im Club.</em>', 'Die Börse bringt Menschen zusammen, die ungefähr gleich stark spielen und zur selben Zeit können.', 'seitenwechsel', 'Vier Doppelspieler sitzen beim Seitenwechsel auf der Bank') + '''
<section class="sec"><div class="wrap">
  <ol class="steps">
    <li class="reveal"><span><b>Profil in 30 Sekunden</b><br><span class="small">Leistungsklasse, Einzel oder Doppel, bevorzugte Zeiten. Mehr nicht.</span></span></li>
    <li class="reveal"><span><b>Vorschläge ± 3 LK</b><br><span class="small">Die Börse zeigt nur Partner, mit denen ein ausgeglichenes Match wahrscheinlich ist.</span></span></li>
    <li class="reveal"><span><b>Anfragen, Platz direkt mitbuchen</b><br><span class="small">Sagt jemand zu, schlägt die App gleich einen freien Platz vor.</span></span></li>
    <li class="reveal"><span><b>Feste Runden</b><br><span class="small">Aus einzelnen Matches werden Doppelrunden – die beliebteste Funktion der Börse.</span></span></li>
  </ol>
  <h2 style="margin:clamp(48px,6vw,90px) 0 12px">Häufige Fragen</h2>
  <div class="faq">
    <details><summary>Können auch Gäste mitmachen?</summary><p>Ja, nach einer kostenlosen Registrierung in der Club-App.</p></details>
    <details><summary>Wer sieht mein Profil?</summary><p>Nur angemeldete Mitglieder und registrierte Gäste, mit Vorname und LK – keine Telefonnummer.</p></details>
    <details><summary>Und wenn mir keiner passt?</summary><p>Das Feierabend-Doppel am Samstag lost Paarungen aus – da ist jeder dabei.</p></details>
  </div>
  <p style="margin-top:28px"><a class="btn btn--solid" href="index.html#partner">Partner suchen <span class="arr">→</span></a></p>
  <p class="demo-note">Demo-Funktion eines fiktiven Vereins, keine echten Profile.</p>
</div></section>''',
 ('index.html#jugend', 'Einzel-Seitenlinie: Jugend & Familie', 'Der Platz wächst mit deinem Kind.'), ('clubhaus.html', 'Nach dem Doppel: Tisch 1–4', 'Am Geländer mit Blick auf Platz 1.'))

pages['jugend'] = (('Jugend & Familie', 'Ballschule, Kleinfeld, Jugendteams und Feriencamps für Kinder von 4 bis 18.'),
 hero('index.html#jugend', 'Zurück zur Einzel-Seitenlinie', 'Einzel-Seitenlinie · Jugend', 'Erst spielen. <em>Dann Tennis.</em>', 'Kinder lernen bei uns auf Feldern in ihrer Größe – mit langsamen Bällen, vielen Treffern und viel Lachen.', 'camp', 'Kinder sitzen beim Feriencamp mit ihren Trainern in einer Reihe auf dem Platz') + '''
<section class="sec"><div class="wrap">
  <div class="facts">
    <div class="fact reveal"><b>ab 4</b>Ballschule mit Schaumstoffbällen</div>
    <div class="fact reveal"><b>11 → 23,77 m</b>das Spielfeld wächst mit dem Alter</div>
    <div class="fact reveal"><b>3 Camps</b>Oster-, Sommer- und Herbstferien (Beispiel)</div>
  </div>
  <h2 style="margin:clamp(48px,6vw,90px) 0 22px">Der Weg</h2>
  <ol class="steps">
    <li class="reveal"><span><b>Ballschule (4–5 Jahre)</b><br><span class="small">Werfen, Fangen, Balance – Tennis als Spiel, ohne festes Feld.</span></span></li>
    <li class="reveal"><span><b>Kleinfeld (6–8 Jahre)</b><br><span class="small">Ca. 11 m langes Feld, niedriges Netz, sehr langsame Bälle.</span></span></li>
    <li class="reveal"><span><b>Midcourt (9–10 Jahre)</b><br><span class="small">Ca. 18 m, erste Spiele gegen andere Vereine.</span></span></li>
    <li class="reveal"><span><b>Großfeld (ab 11 Jahren)</b><br><span class="small">23,77 m, normale Bälle, Jugendmannschaften im Medenspiel.</span></span></li>
  </ol>
  <h2 style="margin:clamp(48px,6vw,90px) 0 12px">Für Eltern</h2>
  <div class="faq">
    <details><summary>Was braucht mein Kind?</summary><p>Turnschuhe und bequeme Kleidung. Kinderschläger leihen wir in vier Größen.</p></details>
    <details><summary>Was kostet das?</summary><p>Das Probetraining ist kostenlos. Kinder zahlen im Beispiel 90 € Jahresbeitrag, Familien den gedeckelten Familienbeitrag.</p></details>
    <details><summary>Wo warte ich?</summary><p>Auf der Terrasse direkt am Kinderplatz – mit Eltern-Kaffee zum Clubpreis.</p></details>
  </div>
  <p style="margin-top:28px"><a class="btn btn--solid" href="index.html#jugend">Alter wählen &amp; Probetraining <span class="arr">→</span></a></p>
  <p class="demo-note">Camps, Gruppen und Preise sind Beispiele eines fiktiven Vereins.</p>
</div></section>''',
 ('index.html#mitglied', 'Doppel-Seitenlinie: Mitglied werden', 'Was kostet ein Jahr Tennis für euch?'), ('index.html#clubhaus', 'Eltern-Kaffee an Tisch 2 und 3', 'Direkt neben dem Kinderplatz.'))

pages['mitgliedschaft'] = (('Mitgliedschaft', 'Beiträge, Familienbeitrag, Schnupperjahr und Anmeldung.'),
 hero('index.html#mitglied', 'Zurück zur Doppel-Seitenlinie', 'Doppel-Seitenlinie · Mitglied werden', 'Ein Jahr Tennis. <em>Ohne Kleingedrucktes.</em>', 'Klare Beiträge, Familienpreis, Schnupperjahr zum halben Preis – und keine Arbeitsstunden-Pflicht.', 'mitglieder', 'Mitglieder aller Altersgruppen lachen am Eingang des Clubhauses') + '''
<section class="sec"><div class="wrap">
  <div class="menu">
    <article class="dish reveal"><div class="dish__b"><div class="row"><strong>Erwachsene</strong><span>240 €/Jahr</span></div><p class="small">Spielen ohne Platzgebühr, Partnerbörse, Mannschaften.</p></div></article>
    <article class="dish reveal"><div class="dish__b"><div class="row"><strong>Kinder &amp; Jugend</strong><span>90 €/Jahr</span></div><p class="small">Bis 18 Jahre, Ballschule und Teams inklusive Platznutzung.</p></div></article>
    <article class="dish reveal"><div class="dish__b"><div class="row"><strong>Familie</strong><span>460 €/Jahr</span></div><p class="small">Gedeckelt ab 3 Personen, egal wie viele Kinder.</p></div></article>
  </div>
  <h2 style="margin:clamp(48px,6vw,90px) 0 22px">Anfrage in drei Schritten</h2>
  <form class="calc__box reveal" id="memForm" novalidate style="max-width:640px">
    <div class="field"><label for="mName">Name</label><input id="mName" autocomplete="name" required></div>
    <div class="field"><label for="mMail">E-Mail</label><input id="mMail" type="email" autocomplete="email" required></div>
    <div class="field"><label for="mTarif">Tarif</label><select id="mTarif"><option>Schnupperjahr</option><option>Erwachsene</option><option>Familie</option><option>Kinder &amp; Jugend</option></select></div>
    <label class="check"><input type="checkbox" required id="mDs"> Ich habe die <a href="datenschutz.html">Datenschutzhinweise</a> gelesen.</label>
    <input class="hp" tabindex="-1" autocomplete="off" name="website" aria-hidden="true">
    <button class="btn btn--solid" type="submit">Anfrage senden (Demo) <span class="arr">→</span></button>
  </form>
  <p class="demo-note">Fiktiver Verein: Beiträge sind Beispielwerte, das Formular sendet nichts.</p>
</div></section>''',
 ('index.html#samstag', 'Mittellinie: Ein Samstag im Club', 'Von der Platzpflege bis zum Feierabend-Doppel.'), ('clubhaus.html', 'Mitglieder-Grillabend', 'An jedem Heimspieltag auf der Wiese.'))

pages['spielplan'] = (('Spielplan & Mannschaften', 'Alle Mannschaften, Heimspiele und Live-Ergebnisse.'),
 hero('index.html#samstag', 'Zurück zur Mittellinie', 'Mittellinie · Spielplan', 'Samstags wird <em>es ernst.</em>', 'Neun Mannschaften von U12 bis Herren 50 – Heimspiele mit Zuschauerbank und Grill.', 'team', 'Damenmannschaft im Kreis vor dem Medenspiel') + '''
<section class="sec"><div class="wrap">
  <div class="calc__box reveal">
    <div class="seg" role="group" aria-label="Mannschaft filtern" id="teamSeg"><button type="button" aria-pressed="true" data-t="alle">Alle</button><button type="button" aria-pressed="false" data-t="Damen">Damen</button><button type="button" aria-pressed="false" data-t="Herren">Herren</button><button type="button" aria-pressed="false" data-t="Jugend">Jugend</button></div>
    <div class="fixtures" id="fixtures" style="margin-top:16px"></div>
  </div>
  <p class="demo-note">Fiktive Mannschaften und Gegner. Im Livebetrieb kommen Termine und Ergebnisse aus der Ergebnis-Datenbank des Landesverbands.</p>
</div></section>
<script>
(()=>{const F=[['Damen','Damen 30','Sa 14:00','TC Am Wald','H'],['Herren','Herren 40','Sa 10:00','TV Lindenhof','A'],['Jugend','U12 gemischt','So 10:00','TC Fliederweg','H'],['Herren','Herren 50','So 10:00','SV Grünau','H'],['Damen','Damen','Sa 14:00','TC Seeblick','A'],['Jugend','U15 Junioren','Sa 10:00','TV Lindenhof','H'],['Herren','Herren 30','So 13:00','TC Birkenhain','A']];
const box=document.getElementById('fixtures');const draw=t=>{box.innerHTML=F.filter(f=>t==='alle'||f[0]===t).map(f=>`<div class="event"><span class="d">${f[2].split(' ')[0]}<small>${f[2].split(' ')[1]}</small></span><span><b>${f[1]}</b> ${f[4]==='H'?'gegen':'bei'} ${f[3]}<br><span class="small">${f[4]==='H'?'Heimspiel · danach Grill auf der Wiese':'Auswärtsspiel'}</span></span></div>`).join('');};
document.querySelectorAll('#teamSeg button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#teamSeg button').forEach(x=>x.setAttribute('aria-pressed',x===b));draw(b.dataset.t);}));draw('alle');})();
</script>''',
 ('index.html#clubhaus', 'Gegenüber: Clubhaus & Terrasse', 'Nach dem Match auf die Terrasse.'), ('clubhaus.html', 'Grillabend nach dem Heimspiel', 'Gäste und Gegner willkommen.'))

pages['clubhaus'] = (('Clubhaus & Bistro', 'Ganze Karte, Allergene, Öffnungszeiten, Feiern im Clubhaus.'),
 blk('clubhaus_story') + '''
<section class="sec"><div class="wrap">
  <div class="split">
    <div class="reveal"><h2 style="font-size:clamp(30px,3.4vw,48px)">Karte</h2>
      <div class="events">
        <div class="event"><span class="d">11,50<small>€</small></span><span><b>Flammkuchen</b><br><span class="small">Crème fraîche, Zwiebeln, Speck · Allergene: A, G</span></span></div>
        <div class="event"><span class="d">13,90<small>€</small></span><span><b>Match-Bowl</b><br><span class="small">Hähnchen, Avocado, Gurke, Kerne · Allergene: K, M</span></span></div>
        <div class="event"><span class="d">16,50<small>€</small></span><span><b>Clubschnitzel</b><br><span class="small">mit Kartoffelsalat · Allergene: A, C, G, M</span></span></div>
        <div class="event"><span class="d">9,80<small>€</small></span><span><b>Ofenkartoffel</b><br><span class="small">mit Kräuterquark, vegetarisch · Allergene: G</span></span></div>
        <div class="event"><span class="d">4,50<small>€</small></span><span><b>Kuchen vom Blech</b><br><span class="small">täglich wechselnd · Allergene: A, C, G</span></span></div>
      </div>
      <p class="small" style="margin-top:12px">Allergenkennzeichnung nach LMIV (Beispiel): A Gluten, C Ei, G Milch, K Sesam, M Senf.</p>
    </div>
    <div class="reveal"><h2 style="font-size:clamp(30px,3.4vw,48px)">Öffnungszeiten</h2>
      <div class="events"><div class="event"><span class="d">Mo–Fr</span><span><b>15–22 Uhr</b><br><span class="small">Küche bis 21 Uhr</span></span></div><div class="event"><span class="d">Sa/So</span><span><b>9–22 Uhr</b><br><span class="small">Sonntags Brunch 10–13 Uhr</span></span></div></div>
      <h2 style="font-size:clamp(30px,3.4vw,48px);margin-top:36px">Feiern im Clubhaus</h2>
      <p class="lead">Geburtstage, Firmenturniere, Saisonabschluss: bis 60 Gäste innen, 40 auf der Terrasse – auf Wunsch mit Schnuppertennis für alle.</p>
      <a class="btn btn--solid" href="#plan">Tisch im Plan wählen <span class="arr">→</span></a>
    </div>
  </div>
  <p class="demo-note">Fiktives Bistro: Karte, Preise und Allergene sind Beispiele.</p>
</div></section>''',
 ('index.html#app', 'Die Club-App', 'Der Club in der Hosentasche.'), ('index.html#buchen', 'Platz für vor dem Essen', 'Erst spielen, dann essen – Platz und Tisch in einem Schritt.'))

legal = {
 'impressum': ('Impressum', '''<section class="sec"><div class="wrap prose">
<h2>Angaben gemäß § 5 DDG</h2><p><b>Demo-Webseite eines fiktiven Vereins.</b> „TC Kreidelinie“ existiert nicht. Alle Namen, Personen, Preise und Adressen auf dieser Seite sind erfunden und dienen nur der Vorführung eines Webseiten-Konzepts.</p>
<p>Musterweg 1 · 00000 Musterstadt<br>Vertreten durch den Vorstand (fiktiv)<br>E-Mail: info@example.org</p>
<h2>Verantwortlich für den Inhalt</h2><p>Im Livebetrieb steht hier der vertretungsberechtigte Vorstand mit ladungsfähiger Anschrift sowie die Vereinsregister-Nummer.</p>
<h2>Bildnachweis</h2><p>Alle Fotos sind KI-generierte Beispielbilder, keine echten Personen.</p>
</div></section>'''),
 'datenschutz': ('Datenschutz', '''<section class="sec"><div class="wrap prose">
<h2>Kurz gesagt</h2><p>Diese Demo setzt keine Tracking-Cookies, lädt keine Schriften, Karten oder Skripte von Dritten und sendet keine Formulardaten. Im lokalen Speicher deines Browsers wird nur vermerkt, dass du den Hinweis geschlossen hast (Schlüssel <code>tk-consent</code>).</p>
<h2>Schriften</h2><p>Die Schriften Unbounded und DM Sans liegen auf demselben Server wie die Seite. Es findet keine Verbindung zu Google statt.</p>
<h2>Externe Inhalte</h2><p>Im Livebetrieb würden Bewertungs-Widgets oder Karten erst nach ausdrücklicher Zustimmung (2-Klick-Lösung) geladen.</p>
<h2>Formulare</h2><p>Buchungs-, Tisch- und Mitgliedschaftsformulare sind Demos. Im Livebetrieb würden nur die nötigen Angaben (Name, Kontakt, Termin) zur Abwicklung verarbeitet (Art. 6 Abs. 1 lit. b DSGVO) und Spam über ein unsichtbares Feld statt über Google reCAPTCHA abgewehrt.</p>
<h2>Hosting</h2><p>Die Demo liegt auf GitHub Pages. Beim Aufruf verarbeitet GitHub technisch notwendige Verbindungsdaten (z. B. IP-Adresse).</p>
</div></section>''')}

# --- Ausführliche Bausteine (früher auf der Startseite) je Unterseite ---
BL = f'{B}/tools/bloecke'
def blk(name):
    return open(f'{BL}/{name}.html', encoding='utf-8').read()
def strip_div(html, cls_start):
    """entfernt das erste <div class="{cls_start}..."> … </div> (ein Element ohne verschachtelte divs)"""
    i = html.find(f'<div class="{cls_start}')
    if i < 0: return html
    j = html.find('</div>', i) + len('</div>')
    return html[:i] + html[j:]
BLOCKS = {}
b = blk('buchen')
b = strip_div(b, 'window'); b = strip_div(b, 'photo reveal')
BLOCKS['platzbuchung'] = b
b = blk('training'); b = re.sub(r'<div class="split">.*?</div>\s*</div>', '', b, count=1, flags=re.S)
BLOCKS['training'] = b
b = blk('partner'); b = strip_div(b, 'photo reveal')
BLOCKS['partner'] = b
b = blk('jugend').replace('assets/img/kinder-1280.webp" srcset="assets/img/kinder-1280.webp 1280w, assets/img/kinder-2048.webp 2048w"', 'assets/img/eltern-kaffee-1280.webp" srcset="assets/img/eltern-kaffee-1280.webp 1280w, assets/img/eltern-kaffee-2048.webp 2048w"').replace('alt="Kindertraining mit Minifeldern und weichen Bällen"', 'alt="Eltern mit Cappuccino auf der Terrasse schauen dem Kindertraining zu"')
BLOCKS['jugend'] = b
BLOCKS['mitgliedschaft'] = blk('mitglied')
BLOCKS['spielplan'] = blk('samstag')
b = blk('clubhaus')
b = re.sub(r'<picture><source media="\(max-width:700px\)" srcset="assets/img/terrasse-m.webp">.*?</picture>', '<img src="assets/img/kueche-2048.webp" srcset="assets/img/kueche-1280.webp 1280w, assets/img/kueche-2048.webp 2048w" sizes="92vw" alt="Koch richtet in der hellen Clubhaus-Küche einen Salat an" loading="lazy" width="2048" height="1136">', b, count=1, flags=re.S)
BLOCKS['clubhaus'] = b

for name, ((title, desc), body, nxt, pause) in pages.items():
    if name in BLOCKS and name != 'clubhaus':
        body = body.replace('\n<section class="sec">', '\n' + BLOCKS[name] + '\n<section class="sec">', 1)
    h, t = head(title, desc), tail(nxt, pause)
    if name == 'clubhaus':
        h = h.replace('</head>', f'<link rel="stylesheet" href="assets/clubhaus.css{V}">\n<link rel="preload" as="image" href="assets/img/cl-weg-1280.webp" fetchpriority="high">\n</head>').replace('<header class="top is-solid"', '<header class="top"')
        t = t.replace('<script src="assets/main.js', f'<script src="assets/clubhaus.js{V}" defer></script>\n<script src="assets/main.js')
    open(f'{S}/{name}.html', 'w', encoding='utf-8').write(h + body + t)
for name, (title, body) in legal.items():
    html = head(title, title) + f'<section class="sub-hero"><a class="back" href="index.html">← Zur Startseite</a><h1 style="font-size:clamp(40px,6vw,80px)">{title}</h1></section>' + body + f'</main>\n{footer}\n{consent}\n<script src="assets/main.js{V}" defer></script>\n</body>\n</html>\n'
    open(f'{S}/{name}.html', 'w', encoding='utf-8').write(html)
print('ok', len(pages) + len(legal))
