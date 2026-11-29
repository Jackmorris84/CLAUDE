#!/usr/bin/env python3
"""Baut die statische KFZ-Referat-Website nach ./site/ (reines HTML/CSS/JS).

Aufruf:  python3 build.py
Inhalte: Preise aus ../10_Aufbereitet/KFZ-Referat-Daten/tarife.json,
         AGB aus ../00_Inbox/KFZ-Referat AGB (Rohtext).md
Platzhalter (gelb markiert) sind in der Seite als <mark class="todo"> gesetzt.
"""
import html, json, os, re
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(HERE, "site")

# ---------------- Konfiguration (hier anpassen) ----------------
WHATSAPP = "49XXXXXXXXXX"          # TODO: Nummer international ohne + und ohne Leerzeichen, z. B. 49171...
WHATSAPP_PLACEHOLDER = "X" in WHATSAPP
DRAFT_BANNER = True                 # gelber Hinweis "Entwurf" oben auf jeder Seite
FACEBOOK = "https://www.facebook.com/share/1eUEheSTP9/"
INSTAGRAM = "https://www.instagram.com/kfzreferat"
MAIL = "transporter@kfz-referat.de"
TEL1, TEL2, FAX = "069/70 54 69", "069/79 82 30 48", "069/70 79 00 40"
# ---------------------------------------------------------------

DATA = json.load(open(os.path.join(VAULT, "10_Aufbereitet/KFZ-Referat-Daten/tarife.json"), encoding="utf-8"))
E = html.escape


def todo(t):
    return f'<mark class="todo">{E(t)}</mark>'


def eur(x, dec=False):
    if x is None:
        return "–"
    s = f"{x:,.2f}" if dec or (isinstance(x, float) and x != int(x)) else f"{int(x)}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def tel_href(t):
    return "tel:+49" + re.sub(r"\D", "", t)[1:]


NAV = [("fahrzeuge.html", "Fahrzeuge"), ("preise.html", "Preise"), ("tipps.html", "Ablauf &amp; Tipps"),
       ("anfahrt.html", "Anfahrt"), ("a-z.html", "Infos A–Z")]

WA_ICON = ('<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round">'
           '<path d="M16 4C9.4 4 4 9.1 4 15.4c0 2.3.7 4.4 1.9 6.2L4.5 28l6.6-1.7a12.4 12.4 0 0 0 4.9 1c6.6 0 12-5.100 12-11.400S22.600 4 16 4z"/>'
           '<path d="M11.500 11.200c.4 3.700 3.600 7.300 8.200 8.800l1.700-1.900-3-1.500-1.200 1c-1.400-.7-2.600-1.900-3.300-3.300l1-1.200-1.500-3z" fill="#fff" stroke="none"/></svg>')

WA_TEXT = "Hallo KFZ-Referat, ich möchte die Verfügbarkeit eines Transporters anfragen. Fahrzeug: … Zeitraum: …"
WA_URL = f"https://wa.me/{WHATSAPP}?text={quote(WA_TEXT)}"


def hub(x, y):
    return (f'<g class="wheel"><circle cx="{x}" cy="{y}" r="9" fill="#9AA8B8"/>'
            f'<path d="M{x-9} {y}h18M{x} {y-9}v18" stroke="#14202E" stroke-width="2.4"/></g>')


def van(kind):
    H, L = {"klein": (62, 210), "gross": (78, 236), "maxi": (92, 262)}[kind]
    x0, yb = 18, 112
    top = yb - H
    body = f"{x0},{yb} {x0},{yb-0.36*H:.0f} {x0+36},{yb-0.5*H:.0f} {x0+66},{top} {x0+L},{top} {x0+L},{yb}"
    win = f"{x0+44},{yb-0.52*H:.0f} {x0+68},{top+7:.0f} {x0+92},{top+7:.0f} {x0+92},{yb-0.52*H:.0f}"
    w1, w2 = x0 + 52, x0 + L - 50
    return (f'<svg viewBox="0 0 300 140" role="img" aria-label="Ford Transit {kind}">'
            f'<ellipse cx="150" cy="130" rx="125" ry="5" fill="#14202E" opacity=".12"/>'
            f'<polygon points="{body}" fill="#D6001C"/>'
            f'<polygon points="{win}" fill="#CFE0F2"/>'
            f'<rect x="{x0+104}" y="{top+12}" width="{L-120}" height="{H*0.5:.0f}" rx="4" fill="#B80019"/>'
            f'<rect x="{x0}" y="{yb-12}" width="{L}" height="12" fill="#17325F"/>'
            f'<circle cx="{w1}" cy="{yb}" r="17" fill="#14202E"/>{hub(w1, yb)}'
            f'<circle cx="{w2}" cy="{yb}" r="17" fill="#14202E"/>{hub(w2, yb)}</svg>')


def layout(fname, title, desc, body, head_extra="", current=None, hero=False):
    nav = "".join(
        f'<li><a href="{h}"' + (' aria-current="page"' if h == (current or fname) else "") + f">{t}</a></li>"
        for h, t in NAV)
    banner = ('<div class="draft">Entwurf – <mark class="todo">gelb markierte Stellen</mark> sind noch Platzhalter und werden ersetzt.</div>'
              if DRAFT_BANNER else "")
    wa_note = ' data-placeholder="WhatsApp-Nummer fehlt"' if WHATSAPP_PLACEHOLDER else ""
    return f"""<!doctype html>
<html lang="de" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#17325F">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
{head_extra}
</head>
<body>
<a class="skip" href="#main">Zum Inhalt springen</a>
{banner}
<header class="site-header">
  <div class="container bar">
    <a class="brand" href="index.html" aria-label="KFZ-Referat Autovermietung – Startseite"><img src="assets/logo.svg" alt="KFZ-Referat Autovermietung" width="110" height="57"></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation">
      <ul>{nav}</ul>
      <a class="btn btn-red" href="anfrage.html">Anfragen</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="foot-grid">
      <div>
        <img class="logo" src="assets/logo-weiss.svg" alt="KFZ-Referat Autovermietung" width="220" height="113">
        <p>Bockenheimer Landstr. 133<br>60325 Frankfurt am Main</p>
        <p>Tel: <a href="{tel_href(TEL2)}">{TEL2}</a> oder <a href="{tel_href(TEL1)}">{TEL1}</a><br>Fax: {FAX}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
      </div>
      <div>
        <h2>Öffnungszeiten</h2>
        <p><b>Mo – Fr:</b> 8.30 – 18.00 Uhr<br><b>Sa:</b> 8.30 – 9.30 Uhr, 17.00 – 18.00 Uhr</p>
        <p><span class="status" data-open-status></span></p>
        <p>Kooperationspartner des KFZ-Referats:<br><a href="https://www.asta.uni-frankfurt.de" rel="noopener">AStA der Goethe-Universität</a></p>
      </div>
      <div>
        <h2>Mehr</h2>
        <ul class="foot-links">
          <li><a href="anfrage.html">Anfrage &amp; Bestellung</a></li>
          <li><a href="tipps.html#beachten">Bitte beachten</a></li>
          <li><a href="links.html">Links</a></li>
          <li><a href="agb.html">AGB</a></li>
          <li><a href="datenschutz.html">Datenschutz</a></li>
          <li><a href="impressum.html">Impressum</a></li>
          <li><a href="{FACEBOOK}" rel="noopener">Facebook</a> · <a href="{INSTAGRAM}" rel="noopener">Instagram</a></li>
        </ul>
      </div>
    </div>
    <p class="copy">Alle Preise inkl. 19&nbsp;% MwSt. · Wir verwenden keine Cookies und keine Tracker.</p>
  </div>
</footer>
<a class="wa-float" href="{WA_URL}" target="_blank" rel="noopener" aria-label="Per WhatsApp anfragen"{wa_note}>{WA_ICON}<span>WhatsApp</span></a>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def page_head(h, p=""):
    sub = f"<p>{p}</p>" if p else ""
    return f'<section class="page-head"><div class="container"><h1>{h}</h1>{sub}</div></section>'


# ---------- Daten ----------
VEH = [
    ("klein", "Ford Transit Custom", "Klein", "1,40 m", "1,60 m", "2,40 m", "5,4 m³", "bis 700 kg"),
    ("gross", "Ford Transit 3,1 t", "Groß", "1,80 m", "1,70 m", "3,30 m", "10,0 m³", "bis 1050 kg"),
    ("maxi", "Ford Transit 3,5 t", "Maxi", "1,95 m", "1,70 m", "4,05 m", "13,2 m³", "bis 1120 kg"),
]
NT = DATA["normaltarif"]


def min_price(k):
    return min(z["preise"][k] for z in NT["zeitraeume"] if z["preise"][k] is not None)


def cnt(value, text, dec=0):
    return f'<span class="cnt" data-count="{value}" data-dec="{dec}">{text}</span>'


def veh_card(v, cta=True):
    k, name, size, h, b, l, vol, load = v
    vnum = float(vol.split()[0].replace(",", "."))
    pct = round(vnum / 13.2 * 100, 1)
    mp = min_price(k)
    return f"""<article class="card">
  <div class="art art-{k}"><div class="lane">{van(k)}</div></div>
  <div class="body">
    <h3>{name} <span style="color:var(--red)">({size})</span></h3>
    <div class="price">ab {cnt(mp, mp)} €</div>
    <ul class="specs">
      <li><b>{cnt(vnum, vol.split()[0], 1)} m³</b>Ladevolumen</li><li><b>{load}</b>Nutzlast</li>
      <li><b>{l}</b>Ladelänge</li><li><b>{b} × {h}</b>Breite × Höhe</li>
    </ul>
    <div class="vol" title="Ladevolumen im Vergleich zum Maxi" aria-hidden="true"><span style="--w:{pct}%"></span></div>
    <a class="btn btn-line" href="preise.html">Preise ansehen</a>
  </div>
</article>"""


def normal_table():
    rows = ""
    grp = None
    for z in NT["zeitraeume"]:
        if z["gruppe"] != grp:
            grp = z["gruppe"]
            rows += f'<tr class="group"><th colspan="4">{"Montag bis Freitag" if grp == "Mo-Fr" else "Wochenende"}</th></tr>'
        p = z["preise"]
        cells = "".join(f'<td class="na">–</td>' if p[k] is None else f"<td>{eur(p[k])}</td>" for k in ("klein", "gross", "maxi"))
        rows += f"<tr><th scope='row'>{E(z['name'])}</th>{cells}</tr>"
    km = NT["kmPreis"]
    rows += ('<tr class="extra"><th scope="row">plus Kilometergeld (€/km)</th>'
             + "".join(f"<td>{eur(km[k], True)}</td>" for k in ("klein", "gross", "maxi")) + "</tr>")
    return (f'<div class="table-wrap"><table><thead><tr><th>Zeitraum</th><th>Klein</th><th>Groß</th><th>Maxi</th></tr></thead><tbody>{rows}</tbody></table></div>')


def lang_tables():
    L = DATA["langstrecke"]
    out = ""
    for b in L["bloecke"]:
        rows = "".join(f"<tr><th scope='row'>{k} km</th>" + "".join(f"<td>{eur(p[x])}</td>" for x in ("klein", "gross", "maxi")) + "</tr>"
                       for k, p in b["preise"].items())
        out += (f'<h3>{E(b["zeitraum"])}</h3><div class="table-wrap"><table><thead><tr><th>Inklusive-km</th><th>Klein</th><th>Groß</th><th>Maxi</th></tr></thead><tbody>{rows}</tbody></table></div>')
    ex = ('<tr class="extra"><th scope="row">zusätzliche km (€/km)</th>' + "".join(f"<td>{eur(L['kmPreisZusatz'][k], True)}</td>" for k in ("klein", "gross", "maxi")) + "</tr>"
          '<tr class="extra"><th scope="row">Zusatztag</th>' + "".join(f"<td>{eur(L['zusatztag'][k])}</td>" for k in ("klein", "gross", "maxi")) + "</tr>")
    out += f'<h3>Zusatzkilometer und Zusatztage</h3><div class="table-wrap"><table><thead><tr><th></th><th>Klein</th><th>Groß</th><th>Maxi</th></tr></thead><tbody>{ex}</tbody></table></div>'
    return out


def zubehoer_html():
    Z = DATA["zubehoer"]
    def tbl(head, rows):
        r = "".join(f"<tr><th scope='row'>{E(n)}" + (f"<br><small>{E(s)}</small>" if s else "") + f"</th><td>{eur(p, True)}</td></tr>" for n, s, p in rows)
        return f'<div class="table-wrap"><table style="min-width:0"><thead><tr><th>{head}</th><th>Preis/Stück</th></tr></thead><tbody>{r}</tbody></table></div>'
    kauf = tbl("Zum Kaufen", [(k["name"], k.get("beschreibung", ""), k["preis"]) for k in Z["kaufen"]])
    miet = tbl("Zum Mieten", [(k["name"], "", k["preis"]) for k in Z["mieten"]])
    return f"""<div class="grid c2">
<div><figure><img src="assets/img/zubehoer-kartons.jpg" alt="Roter Transporter mit zwei bedruckten Umzugskartons und einer Sackkarre" width="892" height="667" loading="lazy"><figcaption>Stabile, zweiwellige Kisten zum Falten – Kleben nicht nötig.</figcaption></figure></div>
<div><h3>Umzugskartons</h3>{kauf}<div class="note"><b>Gebrauchte Kartons kaufen wir für 1,– € zurück</b>, wenn sie nicht beschädigt sind.</div></div>
</div>
<h3>Umzugshelferchen</h3>{miet}
<div class="note"><b>Für umsonst – kostet nur, wenn’s nicht zurückkommt:</b> Decken (bitte wieder zusammenlegen).<br>{todo("Gelten die Mietpreise pro Miete oder pro Tag?")}</div>"""


def write(fname, content):
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(content)


# ---------- Seiten ----------
TICKER_ITEMS = ["Vollkasko inklusive", "10 % Rabatt für Studierende", "ab 45 € für 4 Stunden", "Nacht- &amp; Wochenendtarif",
                "Langstrecke bis 1.200 km inklusive", "Kartons, Sackkarre &amp; Gurte", "Bockenheimer Landstr. 133"]
TICK = "".join(f"<span>{t}</span>" for t in TICKER_ITEMS)


def p_index():
    cards = "".join(veh_card(v) for v in VEH)
    lang = DATA["langstrecke"]["bloecke"][0]["preise"]["300"]
    ld = {"@context": "https://schema.org", "@type": "AutoRental", "name": "KFZ-Referat Autovermietung",
          "telephone": ["+4969705469", "+496979823048"], "email": MAIL,
          "address": {"@type": "PostalAddress", "streetAddress": "Bockenheimer Landstr. 133", "postalCode": "60325", "addressLocality": "Frankfurt am Main", "addressCountry": "DE"},
          "openingHoursSpecification": [
              {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:30", "closes": "18:00"},
              {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "08:30", "closes": "09:30"},
              {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "17:00", "closes": "18:00"}]}
    body = f"""
<section class="hero">
  <img class="bg" src="assets/img/fuhrpark-reihe.jpg" alt="" width="996" height="747">
  <div class="container">
    <span class="kicker">Kleine Laster in Frankfurt</span>
    <h1>Transporter mieten an der Uni Frankfurt</h1>
    <p class="rotline">Für Ihren <span class="rot" aria-hidden="true"><span class="stack"><span>Umzug</span><span>IKEA-Einkauf</span><span>Möbeltransport</span><span>Wochenend-Trip</span><span>Umzug</span></span></span><span class="sr-only">Umzug, IKEA-Einkauf, Möbeltransport oder Wochenend-Trip</span></p>
    <p>Ford Transit in drei Größen – mit Vollkasko, ab {eur(min_price("klein"))} für vier Stunden. Mitten in Bockenheim.</p>
    <div class="btn-row">
      <a class="btn btn-red" href="anfrage.html">Verfügbarkeit anfragen</a>
      <a class="btn btn-ghost" href="{tel_href(TEL1)}">Anrufen: {TEL1}</a>
    </div>
  </div>
  <div class="road" aria-hidden="true"><div class="roadvan v1"><div class="bob">{van("klein")}</div></div><div class="roadvan v2"><div class="bob">{van("gross")}</div></div><div class="roadvan v3"><div class="bob">{van("maxi")}</div></div></div>
</section>
<div class="container"><div class="usps">
  <div class="usp"><strong>Vollkasko inklusive</strong><span>mit max. {cnt(1200, "1.200")} € Selbstbeteiligung</span></div>
  <div class="usp"><strong>{cnt(10, "10")} % Rabatt für Studierende</strong><span>Goethe-Uni &amp; FH Frankfurt (Normaltarif)</span></div>
  <div class="usp"><strong>Ab 4 Stunden</strong><span>auch Nacht-, Wochenend- und Langstreckentarif</span></div>
  <div class="usp"><strong>Direkt an der Uni</strong><span>Bockenheimer Landstr. 133</span></div>
</div></div>
<div class="ticker" aria-label="Unsere Vorteile"><div class="ticker-track">{TICK}<span class="tcopy" aria-hidden="true">{TICK}</span></div></div>

<section class="section">
  <div class="container">
    <h2>Unsere Transporter</h2>
    <p class="lead">Vom Kleintransporter bis zum Maxi mit 13,2&nbsp;m³ Ladevolumen.</p>
    <div class="grid c3">{cards}</div>
    <div class="btn-row"><a class="btn btn-blue" href="fahrzeuge.html">Alle Fahrzeuge</a><a class="btn btn-line" href="preise.html">Preise &amp; Rechner</a></div>
  </div>
</section>

<section class="section soft">
  <div class="container">
    <h2>So funktioniert’s</h2>
    <div class="steps-track" aria-hidden="true"><span class="line"></span><span class="fill"></span><span class="tvan">{van("klein")}</span></div>
    <ol class="steps">
      <li><strong>Anfragen</strong>Auto und Zeitraum wählen und telefonisch, per Mail oder WhatsApp nach der Verfügbarkeit fragen.</li>
      <li><strong>Termin wird geblockt</strong>Ihren Wunschtermin blocken wir – soweit verfügbar.</li>
      <li><strong>Stichtag</strong>Wir nennen Ihnen einen zeitnahen Stichtag, bis zu dem Sie in unser Büro kommen.</li>
      <li><strong>Vertrag im Büro</strong>Bitte Ausweis/Reisepass, Führerscheine, Grundgebühr und Kaution in bar mitbringen.</li>
    </ol>
    <p style="margin-top:20px"><a href="tipps.html">Mehr Tipps und Infos →</a></p>
  </div>
</section>

<section class="section">
  <div class="container grid c2">
    <div>
      <h2>Auch für weite Strecken</h2>
      <p class="lead">Im Langstreckentarif sind die vereinbarten Kilometer inklusive – z.&nbsp;B. 300&nbsp;km an einem Werktag (24&nbsp;Std.) ab {eur(lang["klein"])}.</p>
      <div class="btn-row"><a class="btn btn-blue" href="preise.html#langstrecke">Langstreckenpreise</a></div>
    </div>
    <div>
      <h2>Kartons, Sackkarre &amp; Gurte</h2>
      <p class="lead">Umzugskartons ab 2,50 €, Sackkarre 7 € zum Mieten, Decken gratis.</p>
      <div class="btn-row"><a class="btn btn-line" href="preise.html#zubehoer">Umzugszubehör</a></div>
    </div>
  </div>
</section>

<section class="section soft">
  <div class="container contact">
    <div>
      <h2>Kontakt &amp; Öffnungszeiten</h2>
      <p><span class="status" data-open-status></span></p>
      <dl class="hours"><dt>Mo – Fr</dt><dd>8.30 – 18.00 Uhr</dd><dt>Sa</dt><dd>8.30 – 9.30 Uhr und 17.00 – 18.00 Uhr</dd></dl>
      <p>Tel: <a href="{tel_href(TEL1)}">{TEL1}</a> oder <a href="{tel_href(TEL2)}">{TEL2}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
      <div class="btn-row"><a class="btn btn-wa" href="{WA_URL}" target="_blank" rel="noopener">Per WhatsApp anfragen</a><a class="btn btn-line" href="anfahrt.html">So finden Sie uns</a></div>
    </div>
    <figure><img src="assets/img/transit-weiss.jpg" alt="Weißer Ford Transit mit KFZ-Referat-Beschriftung" width="1080" height="519" loading="lazy"><figcaption>Unser Fuhrpark wird laufend erneuert.</figcaption></figure>
  </div>
</section>"""
    write("index.html", layout("index.html", "KFZ-Referat Autovermietung – Transporter mieten an der Uni Frankfurt",
                               "Transporter mieten in Frankfurt: Ford Transit in drei Größen, Vollkasko inklusive, Studentenrabatt. Bockenheimer Landstr. 133.",
                               body, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'))


def p_fahrzeuge():
    cards = "".join(veh_card(v) for v in VEH)
    body = page_head("Unser Wagenangebot", "Drei Größen – alle Ford Transit, alle vollkaskoversichert.") + f"""
<section class="section"><div class="container">
  <div class="grid c3">{cards}</div>
  <div class="note">Die Fahrzeugabbildungen sind schematisch. {todo("Fahrzeugfotos pro Größe fehlen noch")}</div>
</div></section>
<section class="section soft"><div class="container">
  <h2>Ein Blick in den Fuhrpark</h2>
  <div class="grid c3">
    <figure><img src="assets/img/fuhrpark-reihe.jpg" alt="Mehrere rote Transporter nebeneinander" width="996" height="747" loading="lazy"><figcaption>Unsere roten Transporter</figcaption></figure>
    <figure><img src="assets/img/transit-rot.jpg" alt="Roter Ford Transit von vorn" width="710" height="440" loading="lazy"><figcaption>Ford Transit (rot)</figcaption></figure>
    <figure><img src="assets/img/transit-weiss.jpg" alt="Weißer Ford Transit" width="1080" height="519" loading="lazy"><figcaption>Neu: Ford Transit (weiß)</figcaption></figure>
  </div>
  <div class="btn-row"><a class="btn btn-red" href="anfrage.html">Verfügbarkeit anfragen</a></div>
</div></section>"""
    write("fahrzeuge.html", layout("fahrzeuge.html", "Fahrzeuge – KFZ-Referat Autovermietung", "Ford Transit Klein, Groß und Maxi: Ladevolumen, Nutzlast und Maße im Überblick.", body))


def p_preise():
    opts_f = "".join(f'<option value="{k}">{n} ({s})</option>' for k, n, s, *_ in VEH)
    body = page_head("Unsere Preise", "Alle Preise inkl. Vollkaskoversicherung (max. 1.200 € Selbstbeteiligung) und 19 % MwSt.") + f"""
<section class="section"><div class="container">
  <div class="tabs" role="tablist" aria-label="Preisarten">
    <button class="tab" role="tab" id="t1" aria-controls="normaltarif" aria-selected="true">Normaltarif</button>
    <button class="tab" role="tab" id="t2" aria-controls="langstrecke" aria-selected="false">Langstrecke</button>
    <button class="tab" role="tab" id="t3" aria-controls="zubehoer" aria-selected="false">Zubehör</button>
  </div>

  <div id="normaltarif" class="panel" role="tabpanel" aria-labelledby="t1">
    <h2>Normaltarif</h2>
    <p>Sie zahlen eine Grundgebühr für den gewünschten Zeitraum, zusätzlich wird jeder gefahrene Kilometer berechnet (keine Kilometer inklusive). Die Wagen sind vollgetankt und müssen vollgetankt wieder abgegeben werden.</p>
    <div class="note"><b>Studierende</b> der Goethe-Uni und der FH Frankfurt erhalten im Normaltarif <b>10&nbsp;% Rabatt</b> auf den Gesamtpreis.</div>
    {normal_table()}
  </div>

  <div id="langstrecke" class="panel" role="tabpanel" aria-labelledby="t2">
    <h2>Langstreckentarif</h2>
    <p>Wenn Sie eine längere Strecke fahren, bieten wir einen günstigen Langstreckentarif an. Die vereinbarten Kilometer sind dann inklusive, Zusatzkilometer werden extra berechnet. Die Wagen sind vollgetankt und müssen vollgetankt wieder abgegeben werden.</p>
    {lang_tables()}
  </div>

  <div id="zubehoer" class="panel" role="tabpanel" aria-labelledby="t3">
    <h2>Umzugskartons, Sackkarren, Gurte</h2>
    {zubehoer_html()}
  </div>

  <div class="note warn"><b>Nicht vollgetankt zurückgegeben?</b> Dann berechnen wir zusätzlich 0,12 – 0,16 € pro gefahrenem Kilometer. Bitte mit Tankquittung belegen.</div>
</div></section>

<section class="section soft"><div class="container">
  <h2>Preisrechner</h2>
  <p class="lead">Ungefähren Preis berechnen – unverbindlich.</p>
  <form id="calc" onsubmit="return false">
    <label for="c-tarif">Tarif</label>
    <select id="c-tarif" name="tarif"><option value="normal">Normaltarif</option><option value="lang">Langstreckentarif</option></select>
    <label for="c-fz">Fahrzeug</label>
    <select id="c-fz" name="fz">{opts_f}</select>
    <label for="c-zeit">Zeitraum</label>
    <select id="c-zeit" name="zeit"></select>
    <label for="c-km">Geschätzte Kilometer</label>
    <input id="c-km" name="km" type="number" min="0" step="10" value="50" inputmode="numeric">
    <label class="check" data-student><input type="checkbox" name="student"> Ich studiere an der Goethe-Uni oder FH Frankfurt (−10&nbsp;%)</label>
    <div class="result" id="calc-out" aria-live="polite"></div>
  </form>
  <noscript><p>Für den Preisrechner wird JavaScript benötigt. Die Preistabellen oben funktionieren ohne.</p></noscript>
</div></section>
<script>window.TARIFE={json.dumps({k: DATA[k] for k in ("normaltarif", "langstrecke")}, ensure_ascii=False)};</script>"""
    write("preise.html", layout("preise.html", "Preise – KFZ-Referat Autovermietung", "Normaltarif, Langstreckentarif und Umzugszubehör: alle Preise inkl. Vollkasko und MwSt. Mit Preisrechner.", body))


def p_anfrage():
    times = "".join(f"<option>{h:02d}:{m:02d}</option>" for h in range(8, 19) for m in (0, 30) if (h, m) >= (8, 30) and (h, m) <= (18, 0))
    body = page_head("Anfrage &amp; Bestellung", "Erst Verfügbarkeit erfragen – dann bestellen.") + f"""
<section class="section"><div class="container grid c2">
  <div>
    <h2>Anfrage</h2>
    <p>Falls Sie Fragen zu Preisen, Konditionen oder Verfügbarkeit haben, können Sie sich jederzeit bei uns melden:</p>
    <div class="btn-row" style="margin-top:8px">
      <a class="btn btn-red" href="{tel_href(TEL1)}">{TEL1}</a>
      <a class="btn btn-red" href="{tel_href(TEL2)}">{TEL2}</a>
      <a class="btn btn-wa" href="{WA_URL}" target="_blank" rel="noopener">WhatsApp</a>
      <a class="btn btn-line" href="mailto:{MAIL}">{MAIL}</a>
    </div>
    <p style="margin-top:16px"><b>Tipp:</b> Wochenenden sind früh ausgebucht. Am besten Wochenend-Termine etwa 2 Wochen, werktags 3–4 Tage im Voraus reservieren.</p>
    <p>Telefonisch erreichen Sie uns während der Öffnungszeiten: Mo–Fr 8.30–18.00 Uhr, Sa 8.30–9.30 und 17.00–18.00 Uhr. <span class="status" data-open-status></span></p>
    <p><small>Hinweis zu WhatsApp: Beim Klick öffnet sich WhatsApp (Meta). Nachrichten verarbeitet dann WhatsApp. {todo("Antwortzeiten festlegen")}</small></p>
  </div>
  <div>
    <h2>Das Wichtigste in Kürze</h2>
    <div class="note"><ul>
      <li>Nur private Nutzung, keine Weitervermietung, keine Renn- oder Sportfahrten.</li>
      <li>Verbindlich reserviert wird beim Vertragsabschluss: Ausweis oder Meldebestätigung, Führerschein, Zahlung der Grundgebühr in bar und Kaution (mindestens 50 €, wird nach Rückgabe zurückgezahlt bzw. mit den gefahrenen Kilometern verrechnet).</li>
      <li>Kostenloser Rücktritt bis 7 Tage vor Fahrtantritt, danach Stornogebühr ({todo("Stornosätze")}). Unter 24 Std.: volle Grundgebühr.</li>
      <li>Rückgabe vollgetankt in Frankfurt, mit Tankquittung.</li>
      <li>Vollkasko mit Selbstbeteiligung (max. 1.200 €).</li>
    </ul><p style="margin:.6em 0 0"><a href="agb.html">Vollständige AGB lesen</a></p></div>
  </div>
</div></section>

<section class="section soft" id="bestellung-formular"><div class="container">
  <h2>Bestellung</h2>
  <div class="note warn"><b>Füllen Sie das Formular erst aus, wenn Sie sich vorher über die Verfügbarkeit erkundigt haben. Das Formular ist NICHT für Anfragen.</b></div>
  <p class="lead" style="margin-top:20px">Hiermit bestelle ich verbindlich</p>
  <form id="bestellung" action="mailto:{MAIL}" method="post" enctype="text/plain">
    <label for="fahrzeug">einen</label>
    <select id="fahrzeug" name="fahrzeug" required><option value="" disabled selected>Bitte auswählen</option>
      {"".join(f'<option value="{k}">{n} ({s})</option>' for k, n, s, *_ in VEH)}</select>
    <div class="row2"><div><label for="von">vom</label><input id="von" name="von" type="date" required></div>
    <div><label for="von_zeit">um</label><select id="von_zeit" name="von_zeit" required><option value="" disabled selected>Bitte Uhrzeit auswählen</option>{times}</select></div></div>
    <div class="row2"><div><label for="bis">bis zum</label><input id="bis" name="bis" type="date" required></div>
    <div><label for="bis_zeit">um</label><select id="bis_zeit" name="bis_zeit" required><option value="" disabled selected>Bitte Uhrzeit auswählen</option>{times}</select></div></div>
    <label for="name">Vorname Name</label><input id="name" name="name" type="text" autocomplete="name" required>
    <label for="strasse">Straße</label><input id="strasse" name="strasse" type="text" autocomplete="street-address" required>
    <label for="ort">PLZ Ort</label><input id="ort" name="ort" type="text" autocomplete="postal-code" required>
    <label for="tel">Telefon</label><input id="tel" name="tel" type="tel" autocomplete="tel" required>
    <label for="mail">E-Mail</label><input id="mail" name="mail" type="email" autocomplete="email" required>
    <label for="zubehoer">Zubehör (optional)</label><input id="zubehoer" name="zubehoer" type="text" placeholder="z. B. 20 Umzugskartons, 1 Sackkarre">
    <label class="check"><input type="checkbox" required> <span>Ich bestätige die <a href="agb.html" target="_blank">AGB</a> gelesen zu haben und erkenne die Stornosätze an.</span></label>
    <label class="check"><input type="checkbox" required> <span>Ich bestätige die <a href="datenschutz.html" target="_blank">Datenschutzerklärung</a> gelesen zu haben.</span></label>
    <p>Achten Sie bitte auf die Richtigkeit und Vollständigkeit Ihrer Einträge.</p>
    <p style="color:var(--red);font-weight:700">Die Bestellung wird nur versendet, wenn alle Felder ausgefüllt wurden.</p>
    <button class="btn btn-red" type="submit">Abschicken</button>
    <p class="form-msg" id="form-msg" aria-live="polite"></p>
    <p><small>Beim Abschicken öffnet sich Ihr Mailprogramm mit der fertigen Nachricht an {MAIL}. Es werden keine Daten auf dieser Website gespeichert.</small></p>
  </form>
</div></section>"""
    write("anfrage.html", layout("anfrage.html", "Anfrage & Bestellung – KFZ-Referat Autovermietung", "Verfügbarkeit erfragen und Transporter bestellen: telefonisch, per WhatsApp, E-Mail oder Formular.", body))


BEACHTEN = [
    ("Der Start", ["Beim Starten müssen die MB Sprinter vorgeglüht werden. Das heißt, mit dem Zündschlüssel auf Zündung drehen und warten, bis das gelbe Licht in der Armaturenanzeige erlischt. Dann erst den Schlüssel ganz umdrehen und starten (gilt nicht für den Ford Transit).",
                   "Immer die Handbremse kontrollieren und lösen, dann erst losfahren."]),
    ("Während der Fahrt", ["Denken Sie daran, dass das Fahrzeug wesentlich länger und höher ist als ein normaler PKW. Vor allem beim Abbiegen, in Kurven, Ein- und Ausfahrten, etc. immer Höhe und Breite sowie den Seitenabstand beachten.",
                           "Beim beladenen Fahrzeug an die Sicherung der Ladung denken, so dass bei eventueller abrupter Bremsung keine Schäden entstehen."]),
    ("Beim Parken", ["Hier gilt: Sind Sie zu Zweit, lassen Sie sich immer einwinken. Sind Sie allein, seien Sie äußerst vorsichtig und holen Sie sich zur Not Hilfe. Pfosten, Blumenkübel, Straßenschilder, Laternen und Lichtreklamen sind Ihre oftmals unsichtbaren Gegner."]),
    ("Das Tanken", ["Sie bekommen das Fahrzeug von uns vollgetankt und bringen es deshalb bitte auch wieder vollgetankt zurück. Bitte belegen Sie dies mit der Tankquittung. Falls der Wagen nicht vollgetankt ist, berechnen wir zusätzlich 0,12 - 0,16 € pro gefahrenen Kilometer."]),
    ("Unfall", ["Unsere Fahrzeuge sind zwar vollkaskoversichert, aber: Bei einem schuldhaften Unfall und einem Schaden am Mietfahrzeug und/oder am gegnerischen Fahrzeug oder einer anderen Sache wird eine Selbstbeteiligung von maximal 1.200 € fällig. <mark class=\"todo\">Betrag bitte bestätigen (Bestandsseiten nannten 700 €, 1.000 € und 1.200 €)</mark>",
                "Unfälle oder Beschädigungen an dem Mietfahrzeug oder Beschädigungen, die mittels des gemieteten Fahrzeugs an anderen Fahrzeugen, Gegenständen oder Personen verursacht wurden, müssen umgehend dem KFZ-REFERAT gemeldet werden.",
                "Bei nicht gemeldeten Unfällen und Schäden kann der Versicherungsschutz entfallen."]),
]


def p_tipps():
    ch = "".join(f'<section class="az-entry" style="border-left-color:var(--blue)"><h3>{t}</h3>' + "".join(f"<p>{p}</p>" for p in ps) + "</section>" for t, ps in BEACHTEN)
    body = page_head("Ablauf &amp; Tipps", "Von der Anfrage bis zur Rückgabe – und worauf Sie beim Fahren achten sollten.") + f"""
<section class="section"><div class="container">
  <h2>Tipps und Infos</h2>
  <p>Wenn Sie wissen, welches Auto Sie wie lange haben möchten, können Sie sich telefonisch über die Verfügbarkeit informieren. Der gewünschte Termin wird (soweit verfügbar) von uns geblockt. Wir teilen Ihnen einen zeitnahen Stichtag mit, bis zu dem Sie in unser Büro kommen müssen, um den Vertrag abzuschließen.</p>
  <ol class="steps">
    <li><strong>Anfragen</strong>Telefon, E-Mail oder WhatsApp.</li>
    <li><strong>Termin geblockt</strong>soweit verfügbar.</li>
    <li><strong>Stichtag</strong>zeitnah, bis dahin Vertrag im Büro.</li>
    <li><strong>Vertrag</strong>Ausweis/Reisepass, Führerscheine, Grundgebühr und Kaution in bar.</li>
  </ol>
  <div class="note"><b>Zum Vertragsabschluss bitte mitbringen:</b> Personalausweis oder Reisepass, Führerscheine (im Original), die Grundgebühr und die Kaution in bar. Bezahlt wird grundsätzlich vor der Anmietung in bar und in Euro. Die Kaution beträgt mindestens 50 €; sie wird nach Abgabe des Fahrzeugs zurückgezahlt bzw. mit den gefahrenen Kilometern verrechnet.</div>
  <div class="btn-row"><a class="btn btn-red" href="anfrage.html">Verfügbarkeit anfragen</a></div>
</div></section>
<section class="section soft" id="beachten"><div class="container">
  <h2>Bitte beachten</h2>
  <p class="lead">Worauf Sie beim Führen unserer Transporter unbedingt achten sollten.</p>
  {ch}
  <p>Weitere Infos finden Sie unter <a href="a-z.html">Infos A–Z</a> und in den <a href="agb.html">AGB</a>.</p>
</div></section>"""
    write("tipps.html", layout("tipps.html", "Ablauf & Tipps – KFZ-Referat Autovermietung", "So läuft die Anmietung ab und worauf Sie beim Fahren, Parken, Tanken und bei Unfällen achten sollten.", body))


AZ_WZ = [
    ("Warnweste", "Fahrzeugen liegt jeweils eine Weste bei."),
    ("Waschmaschine", "Sauschwer, sollte man den starken Jungs überlassen, die Sackkarre benutzen oder lieber gleich in den Waschsalon gehen."),
    ("Winter", "Kalte Jahreszeit. Bricht plötzlich auch über Frankfurt herein. Die Folgen sind Schnee, Glatteis und zugefrorene Fensterscheiben. Deshalb bitte zusätzliche Zeit einberechnen fürs Freikratzen und vorsichtige Langsamfahren."),
    ("Wochenende", "Fast immer ausgebucht, siehe Reservierung."),
    ("Xanten", "BAB Frankfurt – Köln – Oberhausen – Emmerich, Ausfahrt Wesel, B 58/B 57. Die einfache Fahrt beträgt 296 Kilometer, dafür gibt es schon einen preiswerten Langstreckentarif."),
    ("Zzzzzzz…", "Irgendwann wollen wir auch mal schlafen gehen. Deshalb machen wir um 18 Uhr Feierabend."),
]
# Werte, die auf den Preisseiten anders stehen: (alt, neu, Hinweis)
AZ_FIX = {
    "Bücherkartons": [("Für 2,- €", "Für 2,50 €", "Bestandstext nannte 2,- € und Maße 44 × 35 × 50 cm; Preisseite: 2,50 € und 35 × 50 × 45 cm")],
    "Umzugskartons": [("(Rauminhalt: 115 Liter)", "(Rauminhalt: 120 Liter)", "Bestandstext nannte 115 Liter, Preisseite 120 Liter")],
    "Sackkarre": [("5,- €", "7,- €", "Bestandstext nannte 5,- €, Preisseite 7,- €")],
    "Tragegurte": [("für 5,- €", "für 3,- €", "Bestandstext nannte 5,- €, Preisseite 3,- €")],
    "Selbstbeteiligung": [("max. 700,- €", "max. 1.200,- €", "Bestandstext nannte 700,- €, andere Seiten 1.000 € und 1.200 €")],
    "Versicherung": [("max. 700,- €", "max. 1.200,- €", "Bestandstext nannte 700,- €, andere Seiten 1.000 € und 1.200 €")],
}
AZ_LINKS = {"Reservierung": None, "Wochenende": ("Reservierung", "anfrage.html"), "Samstag": ("Reservierung", "anfrage.html"),
            "Xanten": ("Langstreckentarif", "preise.html#langstrecke")}


def az_key(t):
    return t.casefold().replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("ß", "ss")


def az_entries():
    raw = open(os.path.join(VAULT, "00_Inbox/KFZ-Referat A-Z Teil A-V (Rohtext).md"), encoding="utf-8").read().split("\n", 2)[2]
    items = []
    for blk in re.split(r"\n\s*\n", raw):
        lines = [l.strip() for l in blk.strip().splitlines() if l.strip()]
        if not lines:
            continue
        title, text = lines[0], " ".join(lines[1:])
        if len(title) > 2 and title[0] == title[1] and title[0].isupper():
            title = title[1:]  # "BBiodiesel" -> "Biodiesel" (Buchstabenkopf im Original)
        items.append((title, text))
    items += AZ_WZ
    return items


def p_az():
    entries = az_entries()
    for t, _ in entries:
        pass
    entries.sort(key=lambda e: az_key(e[0]))
    letters = sorted({az_key(t)[0].upper() for t, _ in entries})
    nav = "".join(f'<a href="#b{c}">{c}</a>' if c in letters else f"<span>{c}</span>" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    out, last = "", None
    for t, x in entries:
        l = az_key(t)[0].upper()
        if l != last:
            out += f'<h2 class="az-letter" id="b{l}">{l}</h2>'
            last = l
        body_txt = E(x)
        for old, new, note in AZ_FIX.get(t, []):
            body_txt = body_txt.replace(E(old), E(new)) + f" {todo(note)}"
        lk = AZ_LINKS.get(t)
        if lk:
            body_txt = body_txt.replace(E(lk[0]), f'<a href="{lk[1]}">{lk[0]}</a>', 1)
        out += f'<div class="az-entry"><h3>{E(t)}</h3><p>{body_txt}</p></div>'
    body = page_head("Infos von A bis Z", "Kurz, knapp und mit einem Augenzwinkern.") + f"""
<section class="section"><div class="container prose" style="max-width:800px">
  <p class="note">{todo("Texte stammen aus der Bestandsseite. Einige Einträge wirken veraltet (z. B. Stein am Bockenheimer Depot, Parkplatz Gräfstraße/Heizkraftwerk, Studentischer Schnelldienst, Telefonbuch) und nennen Mercedes Sprinter, die Fahrzeugseite aber nur Ford Transit. Bitte prüfen.")}</p>
  <label for="az-search">Suchen</label>
  <input id="az-search" type="search" placeholder="z. B. Winter" style="width:100%;font:inherit;padding:12px 14px;border:1px solid #9FB1C7;border-radius:10px">
  <div class="az-nav" aria-label="Buchstaben">{nav}</div>
  {out}
</div></section>"""
    write("a-z.html", layout("a-z.html", "Infos A–Z – KFZ-Referat Autovermietung", "Praktische Infos rund um die Transportermiete – von Anhänger bis Zzzz.", body))


def p_anfahrt():
    body = page_head("So finden Sie uns", "KFZ-Referat Autovermietung · Bockenheimer Landstr. 133 · 60325 Frankfurt am Main") + f"""
<section class="section"><div class="container grid c2">
  <div>
    <h2>Anfahrt</h2>
    <p>Da Parkplätze um die Universität generell dünn gesät sind, erreichen Sie uns am besten mit öffentlichen Verkehrsmitteln oder zu Fuß.</p>
    <ul class="chips" aria-label="Haltestellen">
      <li class="chip s">S3 S4 S5 S6 · Frankfurt-West</li>
      <li class="chip u">U4 U6 U7 · Bockenheimer Warte</li>
    </ul>
    <div class="btn-row">
      <a class="btn btn-blue" href="https://www.openstreetmap.org/search?query=Bockenheimer%20Landstra%C3%9Fe%20133%2C%2060325%20Frankfurt%20am%20Main" target="_blank" rel="noopener">Auf OpenStreetMap öffnen</a>
      <a class="btn btn-line" href="{tel_href(TEL1)}">Anrufen</a>
    </div>
    <p style="margin-top:16px"><small>Der Link öffnet OpenStreetMap in einem neuen Tab. Auf dieser Seite werden keine Karten von Drittanbietern geladen. {todo("Interaktive Karte mit geprüften Koordinaten folgt")}</small></p>
  </div>
  <figure><div class="map"><span class="pin" style="left:66.3%;top:58.3%" aria-hidden="true"></span><img src="assets/img/lageplan.jpg" alt="Lageplan: Standort an der Uni Bockenheim zwischen Bockenheimer Landstraße und Senckenberganlage, nahe Westbahnhof" width="1000" height="925" loading="lazy"></div><figcaption>Lageplan (schematisch)</figcaption></figure>
</div></section>"""
    write("anfahrt.html", layout("anfahrt.html", "Anfahrt – KFZ-Referat Autovermietung", "Bockenheimer Landstr. 133, Frankfurt: mit S-Bahn (Frankfurt-West) oder U-Bahn (Bockenheimer Warte) am besten erreichbar.", body))


def p_links():
    G = [("Hochschulen Frankfurt", [("J.W.-Goethe-Universität", "https://www.uni-frankfurt.de"), ("AStA Goethe-Universität", "https://www.asta.uni-frankfurt.de"), ("AStA Fachhochschule Frankfurt", "https://www.asta-fh-frankfurt.de/asta/")]),
         ("Lagerräume", [("Rollsrein", "https://www.rollsrein.de"), ("Lagerbox", "https://www.lagerbox.com")]),
         ("Kultur in Frankfurt", [("Stalburg Theater", None), ("Ensemble 9. November", "https://www.e9n.de"), ("Pupille (Kino der Uni FFM)", "https://www.pupille.org"),
                                  ("The Forsythe Company", "https://www.dresdenfrankfurtdancecompany.com/"), ("Radio X", "https://www.radiox.de/")])]
    out = ""
    for g, items in G:
        li = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' if u else f"<li>{n} {todo('Link fehlt')}</li>" for n, u in items)
        out += f"<h2>{g}</h2><ul>{li}</ul>"
    body = page_head("Links") + f'<section class="section"><div class="container prose"><p class="note">{todo("Links sind noch nicht auf Aktualität geprüft")}</p>{out}</div></section>'
    write("links.html", layout("links.html", "Links – KFZ-Referat Autovermietung", "Nützliche Links: Hochschulen, Lagerräume und Kultur in Frankfurt.", body))


def p_agb():
    raw = open(os.path.join(VAULT, "00_Inbox/KFZ-Referat AGB (Rohtext).md"), encoding="utf-8").read().splitlines()
    out, toc, ul = "", "", []
    def flush():
        nonlocal out, ul
        if ul:
            out += "<ul>" + "".join(f"<li>{E(x)}</li>" for x in ul) + "</ul>"
            ul = []
    for line in raw[2:]:
        s = line.strip()
        if s.startswith("Fußbereich"):
            break
        if not s:
            continue
        m2 = re.match(r"^(\d+\.\d+)\.\s+(.*)$", s)
        m1 = re.match(r"^(\d)\.\s+(.*)$", s)
        if m2:
            flush(); out += f'<p><span class="n">{m2.group(1)}</span>{E(m2.group(2))}</p>'
        elif m1:
            flush(); out += f'<h2 id="s{m1.group(1)}">{m1.group(1)}. {E(m1.group(2))}</h2>'
            toc += f'<li><a href="#s{m1.group(1)}">{m1.group(1)}. {E(m1.group(2))}</a></li>'
        elif s.startswith("- "):
            ul.append(s[2:])
        else:
            flush(); out += f"<p>{E(s)}</p>"
    flush()
    body = page_head("Allgemeine Geschäftsbedingungen") + f'<section class="section"><div class="container prose"><ul class="toc">{toc}</ul>{out}<p class="note">{todo("Stornosätze, Selbstbeteiligung und Tarife werden laut AGB durch Aushang bekannt gemacht – Zahlen hier ergänzen?")}</p></div></section>'
    write("agb.html", layout("agb.html", "AGB – KFZ-Referat Autovermietung", "Allgemeine Geschäftsbedingungen der KFZ-Referat Autovermietung.", body))


def p_datenschutz():
    body = page_head("Datenschutzerklärung") + f"""
<section class="section"><div class="container prose">
<p>Beim Besuch der Website werden keine personenbezogenen Daten gespeichert oder sog. Cookies verwendet.</p>
<p>Die Daten Ihrer Bestellungen werden ausschließlich als E-Mail an {MAIL} versendet.</p>
<p>Diese Daten werden unmittelbar nach Beendigung des Mietverhältnisses gelöscht.</p>
<p>Sie können jederzeit Auskunft darüber verlangen, was das KFZ-Referat über Sie gespeichert hat.</p>
<p>Eine Weitergabe von personenbezogenen Daten des Mieters erfolgt nur im Rahmen der Bearbeitung von Schäden, Straftaten und Ordnungswidrigkeiten.</p>
<p>Der Mieter erklärt dem KFZ-Referat sein Einverständnis, seine persönlichen Daten aus Personalausweis/Pass und Führerschein für Wiederaufnahme von Geschäftsbeziehungen im Rahmen von gesetzlichen Fristen zu speichern. Dieser Verwendung kann der Mieter jederzeit widersprechen.</p>
<div class="note">{todo("Ergänzungsvorschlag – rechtlich prüfen:")}
<ul><li>Hosting: Der Hoster kann beim Aufruf technisch notwendige Server-Logdateien (z. B. IP-Adresse) speichern. {todo("Hosting-Anbieter nennen")}</li>
<li>WhatsApp-Button: Beim Klick wird WhatsApp (Meta) geöffnet; ab dann gilt dessen Datenschutz.</li>
<li>Links zu Facebook, Instagram, OpenStreetMap und weiteren Seiten: Beim Anklicken verlassen Sie diese Website.</li>
<li>Verantwortlicher mit Adresse, Rechtsgrundlagen, Beschwerderecht bei der Aufsichtsbehörde.</li></ul></div>
</div></section>"""
    write("datenschutz.html", layout("datenschutz.html", "Datenschutz – KFZ-Referat Autovermietung", "Datenschutzerklärung der KFZ-Referat Autovermietung.", body))


def p_impressum():
    body = page_head("Impressum") + f"""
<section class="section"><div class="container prose">
<p>Dieser Internet-Auftritt wird betrieben von:<br><b>KFZ-Referat Autovermietung</b><br>Bockenheimer Landstr. 133<br>D-60325 Frankfurt am Main</p>
<p>Tel.: 069-70 54 69<br>Tel.: 069-798 230 48<br>Fax: 069-707 900 40<br>Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<p>Geschäftsführer: Nuh Göze, Mustapha Rhaimi</p>
<p>Umsatzsteuer-Identifikationsnummer: DE451786177</p>
<p>Inhaltlich Verantwortlicher: RHS Solutions GmbH</p>
<p>{todo("Rechtsform, Handelsregister und Registernummer ergänzen")}</p>
<h2>Bitte beachten Sie auch folgende Hinweise</h2>
<p>Das KFZ-Referat bemüht sich auf dieser Webseite nur richtige und vollständige Informationen und Texte zur Verfügung zu stellen, übernimmt jedoch keinerlei Haftung und Garantie auf Vollständigkeit und Richtigkeit dieser Informationen. Dies betrifft insbesondere die Aktualität der angegebenen Preise, Fahrzeugtypen und Fahrzeugausstattungen, diese können von den tatsächlichen Gegebenheiten abweichen.</p>
<p>Das KFZ-Referat übernimmt keinerlei Garantie oder Haftung für Inhalte von anderen Webseiten, auf die von dieser Webseite direkt oder indirekt, zum Beispiel per Link, hingewiesen wird.</p>
<p>Das KFZ-Referat haftet nicht für direkte oder indirekte Schäden, einschließlich entgangenen Gewinns, die aufgrund von Fehlern, technischen Ausfällen und Fehlinformationen in Verbindung mit dieser Webseite entstehen.</p>
</div></section>"""
    write("impressum.html", layout("impressum.html", "Impressum – KFZ-Referat Autovermietung", "Impressum der KFZ-Referat Autovermietung, Frankfurt am Main.", body))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for fn in (p_index, p_fahrzeuge, p_preise, p_anfrage, p_tipps, p_az, p_anfahrt, p_links, p_agb, p_datenschutz, p_impressum):
        fn()
    print("Seiten gebaut nach", OUT)
