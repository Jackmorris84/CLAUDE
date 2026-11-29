/* KFZ-Referat – kleines Skript ohne Abhängigkeiten, ohne Cookies, ohne Tracking. */
(function () {
  "use strict";
  var d = document;
  d.documentElement.classList.remove("no-js");
  d.documentElement.classList.add("js");


  /* Bewegung: Einblenden beim Scrollen, Kopfzeile, Rechner-Puls */
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hdr = d.querySelector(".site-header");
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle("scrolled", window.scrollY > 8); };
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }
  if (!reduce && "IntersectionObserver" in window) {
    var groups = d.querySelectorAll(".usps,.grid,.steps,.contact,.container");
    var sel = ".card,.usp,.steps li,.note,.table-wrap,figure,.section h2,.section .lead,.az-entry,.chips li";
    var targets = [];
    d.querySelectorAll("main " + sel.split(",").join(", main ")).forEach(function (el) {
      if (el.closest("form")) return;
      var sibs = el.parentElement ? Array.prototype.filter.call(el.parentElement.children, function (c) { return c.matches(sel); }) : [el];
      el.style.setProperty("--i", Math.min(sibs.indexOf(el), 5));
      el.classList.add("rv"); targets.push(el);
    });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    targets.forEach(function (el) { io.observe(el); });
  }

  /* Zähler: zählen hoch, sobald sichtbar */
  var cnts = d.querySelectorAll(".cnt[data-count]");
  var fmt = function (v, dec) { return v.toLocaleString("de-DE", { minimumFractionDigits: dec, maximumFractionDigits: dec }); };
  if (cnts.length && !reduce && "IntersectionObserver" in window) {
    var cio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        cio.unobserve(e.target);
        var el = e.target, end = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), t0 = null;
        (function f(ts) {
          if (!t0) t0 = ts;
          var k = Math.min(1, (ts - t0) / 700), v = end * (1 - Math.pow(1 - k, 3));
          el.textContent = fmt(k < 1 ? v : end, dec);
          if (k < 1) requestAnimationFrame(f);
        })(performance.now());
      });
    }, { threshold: 0.6 });
    cnts.forEach(function (el) { el.textContent = fmt(0, +(el.dataset.dec || 0)); cio.observe(el); });
  }

  /* Schritte: Strecke füllt sich beim Scrollen, Transporter fährt mit */
  var track = d.querySelector(".steps-track");
  if (track) {
    var fill = track.querySelector(".fill"), tvan = track.querySelector(".tvan"), steps = track.parentElement.querySelectorAll(".steps li");
    var wheels = tvan.querySelectorAll(".wheel"), ticking = false;
    var upd = function () {
      ticking = false;
      var r = track.parentElement.getBoundingClientRect(), vh = window.innerHeight;
      var p = reduce ? 1 : Math.max(0, Math.min(1, (vh * 0.85 - r.top) / (r.height + vh * 0.25)));
      var x = p * (track.clientWidth - tvan.offsetWidth);
      fill.style.transform = "scaleX(" + p + ")";
      tvan.style.transform = "translateX(" + x + "px)";
      wheels.forEach(function (w) { w.style.transform = "rotate(" + (-x * 3) + "deg)"; });
      steps.forEach(function (li, i) { li.classList.toggle("done", p >= (i + 0.5) / steps.length); });
    };
    var req = function () { if (!ticking) { ticking = true; requestAnimationFrame(upd); } };
    window.addEventListener("scroll", req, { passive: true });
    window.addEventListener("resize", req);
    upd();
  }

  /* Hero-Foto: leichter Parallax */
  var hbg = d.querySelector(".hero img.bg");
  if (hbg && !reduce) {
    var hp = false;
    window.addEventListener("scroll", function () {
      if (hp) return; hp = true;
      requestAnimationFrame(function () { hp = false; var y = window.scrollY; if (y < 900) hbg.style.setProperty("--py", (y * 0.25) + "px"); });
    }, { passive: true });
  }

  /* Mobile Navigation */
  var tg = d.querySelector(".nav-toggle"), nav = d.getElementById("nav");
  if (tg && nav) {
    var setOpen = function (o) { nav.classList.toggle("open", o); tg.setAttribute("aria-expanded", o ? "true" : "false"); };
    tg.addEventListener("click", function (e) { e.stopPropagation(); setOpen(!nav.classList.contains("open")); });
    // Schließen: Klick irgendwo außerhalb, Klick auf einen Menüpunkt, Escape, Scrollen, breiter Bildschirm
    d.addEventListener("click", function (e) { if (nav.classList.contains("open") && !nav.contains(e.target)) setOpen(false); });
    nav.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setOpen(false); tg.focus(); } });
    window.addEventListener("scroll", function () { if (nav.classList.contains("open") && window.scrollY > 120) setOpen(false); }, { passive: true });
    window.addEventListener("resize", function () { if (window.innerWidth >= 900) setOpen(false); });
  }

  /* Tabs (Preise) */
  var tabs = d.querySelectorAll('[role="tab"]');
  function showTab(id) {
    tabs.forEach(function (t) {
      var on = t.getAttribute("aria-controls") === id;
      t.setAttribute("aria-selected", on ? "true" : "false");
      var p = d.getElementById(t.getAttribute("aria-controls"));
      if (p) {
        p.hidden = !on;
        if (on) {
          p.querySelectorAll("tbody").forEach(function (tb) { Array.prototype.forEach.call(tb.rows, function (r, i) { r.style.setProperty("--r", i); }); });
          p.classList.remove("rows-in"); void p.offsetWidth; p.classList.add("rows-in");
        }
      }
    });
  }
  if (tabs.length) {
    tabs.forEach(function (t) {
      t.addEventListener("click", function () {
        showTab(t.getAttribute("aria-controls"));
        history.replaceState(null, "", "#" + t.getAttribute("aria-controls"));
      });
    });
    var h = location.hash.replace("#", "");
    showTab(d.getElementById(h) && d.getElementById(h).getAttribute("role") === "tabpanel" ? h : tabs[0].getAttribute("aria-controls"));
  }

  /* Öffnungsstatus (Zeit in Frankfurt) */
  var st = d.querySelectorAll("[data-open-status]");
  if (st.length) {
    var parts = new Intl.DateTimeFormat("de-DE", { timeZone: "Europe/Berlin", weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date());
    var g = function (t) { return (parts.find(function (p) { return p.type === t; }) || {}).value; };
    var wd = g("weekday").replace(".", ""), m = parseInt(g("hour"), 10) * 60 + parseInt(g("minute"), 10);
    var win = { Mo: [[510, 1080]], Di: [[510, 1080]], Mi: [[510, 1080]], Do: [[510, 1080]], Fr: [[510, 1080]], Sa: [[510, 570], [1020, 1080]], So: [] }[wd] || [];
    var open = win.some(function (w) { return m >= w[0] && m < w[1]; });
    st.forEach(function (el) {
      el.textContent = open ? "Jetzt geöffnet" : "Jetzt geschlossen";
      el.classList.add(open ? "open" : "closed");
    });
  }

  /* A–Z Suche */
  var q = d.getElementById("az-search");
  if (q) {
    q.addEventListener("input", function () {
      var v = q.value.trim().toLowerCase();
      d.querySelectorAll(".az-entry").forEach(function (e) {
        e.hidden = v && e.textContent.toLowerCase().indexOf(v) === -1;
      });
    });
  }

  /* Preisrechner */
  var T = window.TARIFE, f = d.getElementById("calc");
  if (T && f) {
    var el = function (n) { return f.elements[n]; };
    var eur = function (x) { return x.toLocaleString("de-DE", { style: "currency", currency: "EUR" }); };
    var out = d.getElementById("calc-out");
    function fill(sel, items) {
      sel.innerHTML = "";
      items.forEach(function (it) {
        var o = d.createElement("option"); o.value = it.v; o.textContent = it.t; if (it.dis) o.disabled = true; sel.appendChild(o);
      });
    }
    function sync() {
      var lang = el("tarif").value === "lang", veh = el("fz").value;
      f.querySelector("[data-student]").hidden = lang;
      var cur = el("zeit").value;
      if (lang) fill(el("zeit"), T.langstrecke.bloecke.map(function (b, i) { return { v: i, t: b.zeitraum }; }));
      else fill(el("zeit"), T.normaltarif.zeitraeume.map(function (z, i) { return { v: i, t: z.gruppe + ": " + z.name, dis: z.preise[veh] == null }; }));
      if (cur && el("zeit").querySelector('option[value="' + cur + '"]:not([disabled])')) el("zeit").value = cur;
      else { var first = el("zeit").querySelector("option:not([disabled])"); if (first) el("zeit").value = first.value; }
      calc();
    }
    function calc() {
      var lang = el("tarif").value === "lang", veh = el("fz").value, km = Math.max(0, parseInt(el("km").value, 10) || 0), z = parseInt(el("zeit").value, 10);
      var html = "";
      if (lang) {
        var b = T.langstrecke.bloecke[z], keys = Object.keys(b.preise).map(Number).sort(function (a, c) { return a - c; });
        var pick = keys.filter(function (k) { return k >= km; })[0] || keys[keys.length - 1];
        var base = b.preise[pick][veh], extra = km > pick ? (km - pick) * T.langstrecke.kmPreisZusatz[veh] : 0;
        html = '<div class="sum">' + eur(base + extra) + '</div><small>Paket „' + pick + ' km“ ' + eur(base) + (extra ? " + " + (km - pick) + " Zusatz-km (" + eur(extra) + ")" : "") + ", inkl. MwSt. und Vollkasko</small>";
      } else {
        var zz = T.normaltarif.zeitraeume[z], g = zz.preise[veh];
        if (g == null) { out.innerHTML = "<small>Für diese Kombination gibt es keinen Preis.</small>"; return; }
        var kmc = km * T.normaltarif.kmPreis[veh], tot = g + kmc, rab = el("student").checked ? tot * T.normaltarif.studentenrabattProzent / 100 : 0;
        html = '<div class="sum">' + eur(tot - rab) + '</div><small>Grundgebühr ' + eur(g) + " + " + km + " km à " + eur(T.normaltarif.kmPreis[veh]) + (rab ? " − 10 % Studierendenrabatt" : "") + ", inkl. MwSt. und Vollkasko</small>";
      }
      out.innerHTML = html + "<br><small>Richtpreis, unverbindlich. Verbindlich ist der Vertrag im Büro.</small>";
      var sm = out.querySelector(".sum"); if (sm && !reduce) { sm.classList.remove("bump"); void sm.offsetWidth; sm.classList.add("bump"); }
    }
    ["tarif", "fz"].forEach(function (n) { el(n).addEventListener("change", sync); });
    ["zeit", "student"].forEach(function (n) { el(n).addEventListener("change", calc); });
    el("km").addEventListener("input", calc);
    sync();
  }

  /* Bestellformular -> E-Mail im Mailprogramm (kein Server nötig) */
  var bf = d.getElementById("bestellung");
  if (bf) {
    bf.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (n) { return (bf.elements[n].value || "").trim(); };
      var fz = bf.elements.fahrzeug.options[bf.elements.fahrzeug.selectedIndex].text;
      var body = [
        "Bestellung (verbindlich)", "",
        "Fahrzeug: " + fz,
        "Von: " + v("von") + " um " + v("von_zeit") + " Uhr",
        "Bis: " + v("bis") + " um " + v("bis_zeit") + " Uhr", "",
        "Name: " + v("name"), "Straße: " + v("strasse"), "PLZ/Ort: " + v("ort"),
        "Telefon: " + v("tel"), "E-Mail: " + v("mail"), "",
        "Zubehör: " + (v("zubehoer") || "–"), "",
        "AGB gelesen, Stornosätze anerkannt: ja", "Datenschutzerklärung gelesen: ja"
      ].join("\n");
      var href = "mailto:transporter@kfz-referat.de?subject=" + encodeURIComponent("Bestellung " + fz + " " + v("von")) + "&body=" + encodeURIComponent(body);
      d.getElementById("form-msg").textContent = "Ihr Mailprogramm öffnet sich mit der fertigen Nachricht. Bitte dort auf „Senden“ klicken.";
      location.href = href;
    });
  }
})();
