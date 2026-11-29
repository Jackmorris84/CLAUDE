---
titel: "KFZ-Referat Website v2 – Bewegung"
typ: wissen
thema: [Webprojekt, KFZ-Referat, Animation]
quelle: "Wunsch des Auftraggebers 2026-11-29: 'Ich will, dass sich auch was bewegt' (mit Skill 'Emilkowalski'; Skill war nicht verfügbar)"
erstellt: 2026-11-29
status: roh
entscheidung: offen
tags: [website, animation, ux]
---
## Kernaussage
Die Website hat jetzt dezente, schnelle Animationen. Sie folgen gängigen Regeln für UI-Bewegung (Ease-out, unter 300 ms für Bedienelemente, nur transform/opacity, gestaffelt) und schalten sich bei „Bewegung reduzieren" im Betriebssystem ab. Der gewünschte Skill „Emilkowalski" war in dieser Sitzung nicht vorhanden.

## Details
- **Hero:** Text und Buttons gleiten beim Laden nacheinander ein; Hintergrundfoto zoomt langsam (Ken-Burns); eine gestrichelte Straße läuft, ein kleiner roter Transporter fährt alle 18 s durchs Bild (Räder drehen).
- **Scrollen:** Karten, Hinweise, Tabellen, Bilder und Überschriften blenden gestaffelt ein, wenn sie ins Bild kommen.
- **Fahrzeugkarten:** Transporter rollt beim Einblenden in die Karte; bei Maus-Hover hebt sich die Karte und die Räder drehen.
- **Bedienung:** Buttons geben beim Drücken nach (scale 0,97), heben sich beim Hover leicht; Menüpunkte bekommen eine rote Unterstreichung, die einläuft; Kopfzeile bekommt beim Scrollen einen Schatten; mobiles Menü gleitet auf.
- **Preise:** Tabs blenden weich um; im Preisrechner „springt" der Preis bei jeder Änderung kurz.
- **Sonstiges:** WhatsApp-Button pulsiert sanft; „Jetzt geöffnet" mit blinkendem grünem Punkt.
- **Barrierefreiheit:** `prefers-reduced-motion` schaltet alles ab (Straße/Transporter werden ausgeblendet, Inhalte sofort sichtbar). Ohne JavaScript bleibt alles sichtbar.
- Geprüft: keine Skriptfehler; nach dem Durchscrollen sind alle Elemente eingeblendet; mit „Bewegung reduzieren" sind Karten sofort sichtbar; Fahrtrichtung des Transporters korrigiert (fährt vorwärts).

## Offene Punkte
- ❓ unklar: Gefällt die Menge an Bewegung, oder lieber mehr/weniger (z. B. Transporter im Hero weglassen)?
- ❓ unklar: Soll der Skill „Emilkowalski" installiert werden, um die Animationen danach nochmals zu überarbeiten?

## Wann brauche ich das?
- Beim Feinschliff vor dem Livegang.

## Verknüpft mit
- [[KFZ-Referat Website v1 - Stand]]
- [[KFZ-Referat Design und Layout]]
