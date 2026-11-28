# KFZ-Referat Website (Version 1, Entwurf)

Statische Seite: reines HTML/CSS/JS, keine Cookies, keine externen Schriften, keine Tracker.

- **Ansehen:** `site/index.html` im Browser öffnen (oder `python3 -m http.server -d site`).
- **Neu bauen:** `python3 build.py` (erzeugt alle Seiten in `site/`). Logos: `python3 tools/make_logo.py` (benötigt `pip install fonttools`).
- **Preise ändern:** `../10_Aufbereitet/KFZ-Referat-Daten/tarife.json`, danach neu bauen.
- **AGB:** kommen aus `../00_Inbox/KFZ-Referat AGB (Rohtext).md`.
- **Konfiguration** oben in `build.py`: WhatsApp-Nummer (`WHATSAPP`), Social-Links, Entwurfs-Banner (`DRAFT_BANNER = False` zum Livegang).
- **Platzhalter** sind gelb markiert (`<mark class="todo">`): `grep -rn 'class="todo"' site/*.html`.

## Offene Punkte vor Livegang
WhatsApp-Nummer, Stornosätze, Kaution, Selbstbeteiligung bestätigen (aktuell 1.200 €), Sprinter ja/nein, Infos A–V, Registerangaben im Impressum, Hosting im Datenschutz, geprüfte Links und Kartenkoordinaten, Fahrzeugfotos pro Größe, Rechtsprüfung aller Texte.
