---
titel: "KFZ-Referat Übergabe an lokale Sitzung"
typ: wissen
thema: [Webprojekt, KFZ-Referat, Übergabe]
quelle: "Cloud-Sitzung 2026-11-28, Branch ccr-b5a89c5e-3q3kwx im Repo jackmorris84/claude"
erstellt: 2026-11-28
status: roh
entscheidung: offen
tags: [übergabe, website, workflow]
---
## Kernaussage
Die Website v1 ist fertig gebaut und gepusht. Die Arbeit geht in einer lokalen Sitzung weiter. Alles Wichtige steht in diesen Notizen; die Website liegt in `kfz-referat-website/`.

## Details
**Holen (lokal):**
`git clone -b ccr-b5a89c5e-3q3kwx https://github.com/Jackmorris84/claude.git` oder ZIP von GitHub. Danach:
- Website: Ordner `kfz-referat-website/` nach `Desktop/Jarvis-Claude/CLOUD/02 Projekte/KFZ Referat Website` kopieren (so gewünscht).
- Notizen: `10_Aufbereitet/` und `00_Inbox/` in den eigenen Obsidian-Vault übernehmen.

**Wichtige Dateien**
- `kfz-referat-website/build.py` (Konfiguration oben: WhatsApp-Nummer, Entwurfs-Banner), `README.md`
- `kfz-referat-website/site/` (fertige Seiten), `tools/make_logo.py` (Logo)
- `10_Aufbereitet/KFZ-Referat-Daten/tarife.json` (alle Preise)
- `10_Aufbereitet/KFZ-Referat Website v1 - Stand.md` (Stand + offene Punkte)

**Startprompt für die lokale Sitzung**
„Lies `10_Aufbereitet/KFZ-Referat Übergabe an lokale Sitzung.md` und `KFZ-Referat Website v1 - Stand.md` und mach mit der KFZ-Referat-Website weiter. Zuerst die gelben Platzhalter abarbeiten."

## Offene Punkte
- ❓ unklar: WhatsApp-Nummer, Stornosätze, Kaution, Selbstbeteiligung 1.200 € bestätigen, Sprinter ja/nein
- ❓ unklar: Infos A–V, Registerangaben Impressum, Hosting-Angabe im Datenschutz
- ❓ unklar: Link-Prüfung, Kartenkoordinaten, Foto-Zuordnung pro Fahrzeuggröße, Fotorechte
- ❓ unklar: Hosting und Domain für den Livegang, rechtliche Prüfung aller Texte

## Wann brauche ich das?
- Beim Start der lokalen Sitzung.

## Verknüpft mit
- [[KFZ-Referat Website v1 - Stand]]
