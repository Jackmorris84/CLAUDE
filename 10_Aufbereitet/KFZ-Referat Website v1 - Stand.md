---
titel: "KFZ-Referat Website v1 – Stand"
typ: wissen
thema: [Webprojekt, KFZ-Referat, Umsetzung]
quelle: "Bau der ersten Version am 2026-11-28 auf Basis aller Notizen in 10_Aufbereitet"
erstellt: 2026-11-28
status: roh
entscheidung: offen
tags: [website, umsetzung, v1]
---
## Kernaussage
Die erste Version der neuen Website liegt als statische Seite in `kfz-referat-website/` (Ordner im Repo, Ausgabe in `site/`). 11 Seiten, mobil-first, Weiß/Rot/Blau, Logo in Marineblau/Rot, WhatsApp-Button, Preisrechner, kein Cookie/Tracking.

## Details
- Seiten: Start, Fahrzeuge, Preise (Normal, Langstrecke, Zubehör, Rechner), Anfrage & Bestellung, Ablauf & Tipps (inkl. „Bitte beachten"), Infos A–Z, Anfahrt, Links, AGB, Datenschutz, Impressum.
- Bestellformular: öffnet das Mailprogramm mit fertiger Mail an transporter@kfz-referat.de (kein Server nötig, passt zur Datenschutzerklärung). Der alte Spam-Schutz (Rechenfrage) entfällt, weil kein Server speichert.
- WhatsApp: schwebender Button + Buttons auf Start und Anfrage, Link `wa.me/<Nummer>` mit vorbelegtem Text.
- Fotos: Kennzeichen verwischt, drei Fahrzeugfotos + Zubehörfoto + Lageplan als Bilder; Fahrzeugkarten nutzen schematische Zeichnungen.
- Selbstbeteiligung: ⚠ Annahme **max. 1.200 €** (Bestandstexte nennen 700, 1.000 und 1.200 €; siehe [[KFZ-Referat A-Z Infos (A-V) und Widersprüche]]) (Auftraggeber: „ich glaube 1200"), auf der Seite bei „Unfall" als Platzhalter zur Bestätigung markiert.
- Logo: Entwurf in Marineblau (#17325F) und Rot (#D6001C), Text als Pfade, Dateien `site/assets/logo.svg`, `logo-weiss.svg`, `favicon.svg`.
- Technisch geprüft: Seiten rendern auf Handy und Desktop, Preisrechner rechnet korrekt (Normal: 45 € + 50 km × 0,25 € = 57,50 €; Langstrecke 350 km → 500-km-Paket), Formularvalidierung ok, keine Konsolenfehler.

## Offene Punkte (gelb markiert auf der Seite)
- ❓ unklar: WhatsApp-Nummer und Antwortzeiten.
- ✅ Kaution (mind. 50 €) und Barzahlung sind jetzt geklärt (aus A–Z). ❓ unklar: Stornosätze (Zahlen fehlen).
- ❓ unklar: Selbstbeteiligung 1.200 € (bestätigen) und MB Sprinter ja/nein.
- ✅ Infos A–V sind eingebaut (77 Einträge). ❓ unklar: Registerangaben im Impressum, Hosting-Angabe im Datenschutz.
- ❓ unklar: Link-Prüfung, Kartenkoordinaten, Fahrzeugfoto-Zuordnung, Rechte an Fotos.
- ❓ unklar: Formular heißt „Bestellung" und sagt „verbindlich" (wie im Bestand), obwohl der Vertrag im Büro zustande kommt.

## Wann brauche ich das?
- Beim Weiterarbeiten an der Seite und vor dem Livegang.

## Verknüpft mit
- [[KFZ-Referat Design und Layout]]
- [[KFZ-Referat Buchungsablauf]]
- [[KFZ-Referat Langstreckentarif]]
