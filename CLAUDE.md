# PROJEKT-MASTERFILE – TENNIS (fiktiver Club „TC Kreidelinie“)
Gilt zusätzlich zur globalen Masterfile (~/.claude/CLAUDE.md) und zum Regelwerk `../REGELWERK-UND-KONZEPTE.md`.
Ordner: BRANCHEN-WEBSEITEN/02-TENNIS (seit 01.12.2026). Inhalt ist ein ERFUNDENER Club.

## 1. Ziel und Endprodukt
Branchen-Demo Tennisverein: Webseite + Web-App (PWA) für einen fiktiven Club.
Kernproblem: Nachwuchs und Familien gewinnen, leere Plätze. Lösung: Online-Platzbuchung auch für Gäste, Trainer-Profile, Probetraining, Mitgliedschaftsrechner. App: Platzbuchung, Partnerbörse, Spielplan.

## 2. Qualitätsanspruch & Referenzen
Eigene Leitidee, hell und neutral, eine freie Farbwelt aus FARBWELTEN.md. Inspiration von motionsites + getlayers, nur als Werkzeugkasten.

## 3. Regeln für dieses Projekt
- NUR FIKTIV (Eugen 01.12.2026): kein echter Verein, keine Inhalte von netzballverein.de oder anderen echten Clubs.
- Bilder auf sjinn (GPT Image 2 / Nano Banana 2.1, Unlimited, 0 Credits), höchstens 2 sjinn-Plätze gleichzeitig. Dreamina gehört dem Golf-Projekt.
- Golf läuft in einer eigenen Sitzung, hier nie mitbearbeiten.

## 4. Skills, Plugins, MCP
| Name | wofür |
|---|---|
| motionsites, getlayers (MCP) | Inspiration vor den Storyboards |
| claude-in-chrome | sjinn.ai |

## 5. Zugänge
GitHub Engelstraenen (gh), sjinn im eingeloggten Chrome.

## 6. Workflow
Inspiration → 3 Storyboards (Bilder) → Eugens Wahl → 1:1 bauen (Seite + PWA) → mobil prüfen → GitHub Pages → Links + iframe.

## 7. Befehle
- Lokal: `cd site && python3 -m http.server 4471` → http://127.0.0.1:4471 (Port 4471 = Tennis)
- Fotos holen + umwandeln: `python3 tools/hol.py '{"TK-xx":"<url>"}'` (lädt nach medien/roh, ruft tools/assets.py: Unsharp + WebP 1280/2048, Hero/Linie/Terrasse zusätzlich Hochformat -m)
- Startseite bauen: `python3 tools/build_index.py` (Text in tools/index_body.html, Version tools/version.txt)
- Unterseiten neu erzeugen (Kopf/Footer aus index.html, Bausteine aus tools/bloecke/): `python3 tools/unterseiten.py`
- Prüfen: `python3 tools/dubletten.py` und `python3 ~/.claude/tools/mobil_check.py http://127.0.0.1:4471/ <ordner>`
- Veröffentlichen: `git push` + `zsh tools/publish.sh` (gh-pages = main:site als ein Commit)
- Repo: https://github.com/Engelstraenen/webseite-tennisclub · Pages: https://engelstraenen.github.io/webseite-tennisclub/

## 8. Offene Fragen
- Clubname: Vorschläge 1 TC Rotsand (Empfehlung), 2 TC Grundlinie 1911, 3 Netzroller e.V., 4 TC Kreidelinie, 5 Tiebreak Club am Hang.

- Demo-Bewertungen sichtbar als Beispiel markieren, keine „Redesign-Konzept“-Kennzeichnung (fiktiver Club).

## 9. Entschieden
- 08.12.2026: Projekt abgeschlossen. Zwei Fassungen live: Technik `/` und Minimal `/minimal/` (Vollbild-Hero, Build `tools/build_minimal.py`).
- 01.12.2026: Storyboard „Mix 2“ = Konzept 1 (Ball/Aufsprung-Fenster) + Konzept 2 (Linien als Navigation) auf grünem Allwetterplatz, Leinen #f1ece2 + Flaschengrün #2e5a44. NIRGENDS ROT (kein Sandplatz, keine roten Bälle/Akzente).
- 01.12.2026: Alles aus den übrigen Storyboards rein (Ein-Samstag-Tagesleiste + Heatmap, Gäste am Tor, Platzpflege, Feierabend-Doppel, Live-Ergebnisse).
- 01.12.2026: Gastro = Gastro 3 (Terrasse als Platzplan, Events mit Fotos) + aus Gastro 2 (Tisch nach dem Match mit der Platzbuchung koppeln, Vorbestellung, Push „Tisch bereit“). Gastro 1 (Anzeigetafel-Karte) verworfen.
- 01.12.2026: Gastro als Einschübe mitten in der Tennis-Geschichte (Schlägerverleih/Tisch danach, Eltern-Kaffee) – alles verknüpft, Unterseiten führen an dieselbe Stelle zurück.
- 01.12.2026 (nachm.): Startseite = Geschichte „Dein erster Samstag“ mit Spielstand-Anzeige, jede Station eigene Form, Ball/Linie nur auf den ersten 3 Stationen, Details auf Unterseiten (Eugen: „langweilig, keine Story“).
- 01.12.2026: Clubname „TC Kreidelinie“ (Rotsand passt ohne roten Sand nicht mehr).
- 01.12.2026: Fiktiver Club statt Netzballverein Velbert (Eugen).

## 10. Ablage
Code hier, Storyboards in `storyboards/`, Verlauf in `verlauf/`.
