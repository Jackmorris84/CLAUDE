---
titel: "KFZ-Referat Langstreckentarif"
typ: wissen
thema: [Webprojekt, KFZ-Referat, Preise]
quelle: "00_Inbox/KFZ-Referat-Screenshots/langstreckenpreise-1.png und -2.png (Seite /preise/langstrecke)"
erstellt: 2026-11-28
status: roh
entscheidung: offen
tags: [preise, tarif, website]
---
## Kernaussage
Beim Langstreckentarif sind vorher vereinbarte Kilometer inklusive, Zusatzkilometer kosten extra. Alle Preise sind jetzt strukturiert in `10_Aufbereitet/KFZ-Referat-Daten/tarife.json` (Normal- und Langstreckentarif), damit die Website daraus Tabellen und einen Preisrechner bauen kann.

## Details
Preise in EUR, Spalten: Klein / Groß / Maxi. Inklusive Kilometer in der ersten Spalte.

**Werktags 24 Std:** 300 km 110/140/170 · 500 km 140/180/220 · 700 km 170/220/260 · 900 km 195/250/300 · 1200 km 240/300/360
**Werktags 48 Std:** 300 km 180/220/260 · 500 km 210/260/310 · 700 km 240/300/350 · 900 km 265/330/390 · 1200 km 310/380/450
**Wochenende Fr 17:30 – Sa 17:00 (24 Std):** 300 km 150/180/210 · 500 km 180/220/260 · 700 km 210/260/300 · 900 km 240/290/340 · 1200 km 260/310/360
**Wochenende Sa 17:30 – Mo 8:30 (36 Std):** 300 km 140/170/200 · 500 km 170/210/250 · 700 km 200/250/290 · 900 km 230/280/330 · 1200 km 280/340/390
**Wochenende Sa 9:00 – Mo 8:30 (48 Std):** 300 km 190/220/260 · 500 km 220/260/310 · 700 km 250/300/350 · 900 km 280/330/390 · 1200 km 330/390/450

**Extras:** zusätzliche km 0,25 / 0,30 / 0,30 €. Zusatztag 70 / 80 / 90 €.
Inklusive Vollkasko (max. 1200 € Selbstbeteiligung) und 19 % MwSt. Wagen vollgetankt übergeben und zurück.

## Plan für die neue Seite
- Preisseite mit Umschalter „Normaltarif / Langstrecke", Fahrzeugwahl und Zeitraum; Tabelle bleibt als Fallback.
- Optional Preisrechner: Fahrzeug, Zeitraum, geschätzte km → Richtpreis (unverbindlich).

## Offene Punkte
- ❓ unklar: Selbstbeteiligung: Preisseiten (Normal + Langstrecke) sagen „maximal 1200 €", „Bitte beachten" sagt 1000 €. Zweimal 1200 € spricht eher für 1200, aber Bestätigung nötig.
- ❓ unklar: Studentenrabatt 10 % gilt laut Bestand nur im Normaltarif; im Langstreckentarif nicht erwähnt. Annahme: gilt dort nicht (bitte bestätigen).
- ❓ unklar: Mehrere Preise sind zwischen Zeilen gleich (z. B. 48-Std. Werktags 300 km und Wochenende Sa 9–Mo 8:30 mit 300 km sind je Fahrzeug nicht identisch). Unplausible Werte vor Livegang gegenprüfen (Screenshots wurden von Hand übertragen).
- ❓ unklar: Maxi-Preis für 4 Stunden im Normaltarif ist „-,-" (nicht buchbar).

## Wann brauche ich das?
- Preisseite, Preisrechner, Bestellformular (Tarif wählen).

## Verknüpft mit
- [[KFZ-Referat Website - Bestandsaufnahme und Seitenplan]]
- [[KFZ-Referat A-Z Infos (W-Z)]]
