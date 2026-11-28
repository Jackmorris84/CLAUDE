---
titel: "KFZ-Referat Design und Layout"
typ: wissen
thema: [Webprojekt, KFZ-Referat, Design]
quelle: "Vorgabe des Auftraggebers im Chat 2026-11-28: Layout Weiß, Rot, Blau; Bestandsseite (roter Akzent, blauer Navigationsbalken)"
erstellt: 2026-11-28
status: roh
entscheidung: offen
tags: [design, farben, layout, website]
---
## Kernaussage
Die neue Website nutzt drei Farben: **Weiß** als Fläche, **Rot** als Markenakzent (aus dem Logo), **Blau** für Navigation und Struktur (aus dem Bestands-Navigationsbalken). Mobil-first, viel Weißraum, klare Kontraste.

## Details (Vorschlag, noch nicht freigegeben)
| Rolle | Farbe | Verwendung |
|---|---|---|
| Weiß | #FFFFFF, Flächen #F4F7FB | Hintergrund, Karten |
| Rot | #D6001C | Buttons (Primär), Preise, Links-Hover, Logo-Akzent |
| Blau dunkel | #1F4E8C | Header/Navigation, Überschriften, Footer |
| Blau mittel | #3B6EA8 | Sekundär-Buttons, Hervorhebungen, Icons |
| Text | #14202E (dunkles Marineblau statt Schwarz) | Fließtext |

- Kontrast: Rot #D6001C und Blau #1F4E8C auf Weiß sind ausreichend lesbar (Richtwert WCAG AA); wird beim Bau mit dem Prüfer gemessen.
- Schrift: Eine serifenlose Systemschrift (lokal, keine Google Fonts wegen Datenschutz), Überschriften fett.
- Header: Logo links, Navigation (Fahrzeuge, Preise, Zubehör, Anfahrt, Tipps, Kontakt), Button „Anfragen" in Rot.
- Startseite: Hero mit Claim und Telefonnummer, 3 Fahrzeugkarten, „So funktioniert's" in 4 Schritten (blau), Preis-Teaser, Öffnungszeiten, Anfahrt.
- Footer: Blau dunkel mit Kontakt, Öffnungszeiten, AStA-Partnerlogo, Links zu Impressum, Datenschutz, AGB.
- Logo: Entwurf 1 ist Schwarz/Rot. Auf der Website bietet sich eine Variante in Marineblau/Rot an (statt Schwarz), damit alles zu Weiß-Rot-Blau passt.

## Offene Punkte
- ❓ unklar: Genaue Blau- und Rottöne: Hex-Werte sind Vorschläge, kein Originalwert der Marke.
- ❓ unklar: Soll das Logo Schwarz/Rot bleiben oder Blau/Rot werden?
- ❓ unklar: Dunkelmodus gewünscht? (Standard: nein, nur hell.)

## Wann brauche ich das?
- Beim Bau der Website (CSS-Variablen), Logo-Feinschliff.

## Verknüpft mit
- [[KFZ-Referat Logo - Entwurf 1]]
- [[KFZ-Referat Website - Bestandsaufnahme und Seitenplan]]
