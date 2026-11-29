---
titel: "KFZ-Referat Website v3 – Animationen Review"
typ: wissen
thema: [Webprojekt, KFZ-Referat, Animation]
quelle: "Auftrag 2026-11-29: '/review-animations – es soll sich was bewegen' (Befehl nicht installiert, Review selbst gemacht); Wunsch: Wagen fahren von rechts nach links im Loop"
erstellt: 2026-11-29
status: roh
entscheidung: offen
tags: [website, animation, review]
---
## Kernaussage
v3 bringt deutlich mehr Bewegung, auch auf dem Handy. Wichtigster Wunsch umgesetzt: In den Fahrzeugkarten fahren die Transporter vorwärts von rechts nach links, verschwinden links im Rahmen und kommen rechts wieder (Endlos-Loop, versetzt je Karte).

## Details
**Review-Befunde v2 → Fix**
1. Hero-Foto zoomte nur einmal → jetzt endloser langsamer Zoom + leichter Parallax beim Scrollen.
2. Nur ein Transporter alle 18 s → drei Transporter (Klein/Groß/Maxi) in gleichem Tempo versetzt, sofort sichtbar, federn leicht.
3. Mobil passierte nach dem Einblenden nichts → scroll-ausgelöste Bewegung (Zähler, Balken, Schritte-Strecke), Loop in den Karten.
4. A–Z-Einträge ohne Einblendung → jetzt gestaffelt.
5. Tabellen erschienen im Tab auf einmal → Zeilen gestaffelt.

**Neu**
- Fahrzeugkarten: Loop rechts→links (Klein 6 s, Groß 7 s, Maxi 8 s, versetzte Starts), Räder drehen passend, Karosserie federt, Straßenlinie.
- Hero: wechselndes Wort „Für Ihren Umzug / IKEA-Einkauf / Möbeltransport / Wochenend-Trip".
- Laufband unter den Vorteilen (pausiert bei Hover).
- Zähler: 1.200 €, 10 %, ab 45/55/80 €, 5,4/10,0/13,2 m³.
- Volumen-Balken pro Fahrzeug im Verhältnis zum Maxi.
- „So funktioniert's": rote Strecke füllt sich beim Scrollen, Transporter fährt mit, Schritt-Nummern werden rot.
- Überschriften: rote Linie zeichnet sich.
- Anfahrt: pulsierender Pin auf dem X im Lageplan; Haltestellen springen ein.
- WhatsApp wackelt einmal nach 6 s; weiche Seitenwechsel (wo der Browser es kann).

**Geprüft (Playwright):** keine Fehler; Karten-Wagen wandern nach links und kommen rechts wieder (z. B. 7 % → −25 % → −57 % → 100 %); Wort wechselt; Zähler enden auf richtigen Werten; nach Durchscrollen alles eingeblendet; kein seitlicher Überlauf mobil; mit „Bewegung reduzieren" steht alles still und ist sichtbar; ohne JavaScript alles sichtbar mit Endwerten.

## Offene Punkte
- ✅ Entscheidung Auftraggeber (2026-11-29): Hero-Transporter fahren jetzt ebenfalls vorwärts von rechts nach links (einheitlich mit den Karten). Nur der Transporter über „So funktioniert's" fährt beim Scrollen nach rechts (folgt dem Fortschritt 1→4).
- ❓ unklar: Ist die Menge an Bewegung jetzt richtig, zu viel oder zu wenig?
- Abweichung vom Plan: Die Schritte-Strecke läuft auf dem Handy waagerecht (nicht senkrecht), wirkt dort genauso. Die Straße in den Karten steht still, weil der Wagen durchs Bild fährt (realistischer).

## Wann brauche ich das?
- Feinschliff vor Livegang.

## Verknüpft mit
- [[KFZ-Referat Website v2 - Bewegung]]
- [[KFZ-Referat Website v1 - Stand]]

## Nachtrag 2026-11-29: Fahrzeugbilder und „eigener Kasten"
- Wunsch Auftraggeber: Transporter sollen in ihrem eigenen Kasten fahren, nicht scheinbar durch die Nachbarkarten, und so aussehen wie auf dem Screenshot „Unser Wagenangebot".
- Umsetzung: Die drei roten Ford-Transit-Seitenansichten wurden aus dem Screenshot `00_Inbox/KFZ-Referat-Screenshots/84d323ba-image.png` ausgeschnitten, freigestellt und gespiegelt (Kabine nach links = Fahrtrichtung). Skript: `kfz-referat-website/tools/extract_vans.py`, Dateien: `site/assets/img/van-klein.png`, `van-gross.png`, `van-maxi.png`. Verwendet in Fahrzeugkarten, Hero-Straße und Schritte-Strecke; die gezeichneten SVG-Transporter sind entfernt.
- „Eigener Kasten": Jeder Wagen blendet am rechten Rand seiner Karte weich ein und am linken weich aus (Maske). Gemessen: Am Schleifenanfang steht er vollständig rechts außerhalb, am Ende vollständig links außerhalb seines Kastens, er springt also nie. Größen im Verhältnis (Klein 64 %, Groß 72 %, Maxi 76 % der Kartenbreite).
- Geprüft: alle 11 Seiten ohne Fehler und ohne seitlichen Überlauf am Handy; Bilder laden auch ohne JavaScript; mit „Bewegung reduzieren" steht alles still.
- ❓ unklar: Die Bilder stammen aus dem Bestands-Screenshot und sind nur mittel aufgelöst. Originaldateien wären schärfer. Die Räder drehen nicht mehr (Fotos statt Zeichnung); die Wagen federn leicht.

## Nachtrag 2 (2026-11-29): saubere Fahrzeuge, drehende Räder, Laufband, Menü
- **Fahrzeuge sauber freigestellt:** Weiß zwischen den Reifen, alles unter den Reifen (roter/grauer Bodenstreifen) und helle Säume entfernt; lose Sprenkel gelöscht. **Kein Schatten** mehr (Schlagschatten und Strichlinie unter den Autos in den Karten entfernt). Priorität des Auftraggebers: das Weiße komplett weg, wichtiger als drehende Räder.
- **Räder drehen:** Räder sind vom Wagenbild getrennt (`wheel-*.png`), aus der sauberen oberen Radhälfte gespiegelt gebaut (kein Boden im Rad), und drehen passend zur Fahrt nach links. Karosserie: `vanbody-*.png`, Positionen: `van-geo.json`. Alles erzeugt durch `tools/extract_vans.py` (gemessene Radkreise und Unterkante pro Fahrzeug im Skript).
- **Laufband steht still** (Wunsch: „Begriffe sollen sich nicht drehen über den Autos"); Begriffe stehen zentriert nebeneinander.
- **Menü schließt sich** bei Klick irgendwo auf die Seite, Klick auf einen Menüpunkt, Escape, Scrollen oder breitem Bildschirm. Ohne JavaScript (z. B. Datei-Vorschau, in der Skripte blockiert sind) wird das Menü jetzt kompakt als Zeile angezeigt statt dauerhaft aufgeklappt.
- Geprüft: Menü auf/zu (Klick daneben, Escape), Laufband ohne Animation, Räder drehen, keine Fehler.
