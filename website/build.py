#!/usr/bin/env python3
"""Baut die Seiten der Website logic-soul.com (Entwurf) aus einem gemeinsamen Rahmen.

Aufruf: python3 website/build.py
Erzeugt index.html und je Seite <ordner>/index.html. Links sind relativ, damit die
Vorschau auch ohne Server funktioniert.
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent

CAL = "https://cal.eu/logic-soul/15min"
WS = "https://workshop.logic-soul.com/"
LIVE = "https://workshop.logic-soul.com/live/"
PDF = "https://workshop.logic-soul.com/pdf/"
APPSTORE = "#app-store-link-folgt"  # Platzhalter bis die App im Store ist
NEWSLETTER = "https://www.linkedin.com/newsletters/7533975919598964737/"

# Ziel-Domain (noch offen, Vorschlag logic-soul.com als Dach). LIVE=False hält den Entwurf aus den Suchmaschinen.
SITE = "https://logic-soul.com"
LIVE = False
LINKEDIN_YANA = "https://www.linkedin.com/in/yanathomee/"

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Logic | Soul", "url": SITE + "/",
       "logo": SITE + "/favicon.svg", "founder": {"@id": SITE + "/#yana"},
       "description": "Logic | Soul entwickelt ALMA Business, eine streng systemisch arbeitende KI-Begleitung für Führungskräfte, und Online-Workshops für Führung im Alltag.",
       "areaServed": ["DE", "AT", "CH"], "knowsLanguage": "de",
       "sameAs": [WS, NEWSLETTER]}
PERSON = {"@type": "Person", "@id": SITE + "/#yana", "name": "Yana Thomée", "worksFor": {"@id": SITE + "/#org"},
          "sameAs": [LINKEDIN_YANA], "jobTitle": "Gründerin Logic | Soul"}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Logic | Soul", "inLanguage": "de-DE", "publisher": {"@id": SITE + "/#org"}}


def faq(items, title="Fragen"):
    """Rendert Fragen als aufklappbare Liste und liefert die passenden strukturierten Daten."""
    html = f'<h2>{title}</h2>' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return html, ld


NAV = [
    ("index", "Start"),
    ("business", "ALMA Business"),
    ("workshops", "Workshops"),
    ("einblicke", "Einblicke"),
]


def href(page, depth):
    up = "../" * depth
    return f"{up}index.html" if page == "index" else f"{up}{page}/index.html"


def frame(page, title, desc, body, depth=1, ld=()):
    up = "../" * depth
    path = "/" if page == "index" else f"/{page}/"
    url = SITE + path
    graph = [ORG, PERSON, WEBSITE, {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc,
             "inLanguage": "de-DE", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}}, *ld]
    ldjson = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    robots = "index, follow, max-snippet:-1, max-image-preview:large" if LIVE else "noindex, nofollow"
    items = "".join(
        f'<li><a href="{href(p, depth)}"{" aria-current=page" if p == page else ""}>{t}</a></li>'
        for p, t in NAV if p != "index"
    )
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Entwurf der Website von Logic | Soul mit Seiten für Online-Workshops und ALMA Business für Unternehmen. Dunkelblau, Gold und Sand, Serifen-Überschriften. Jede Seite führt zu einem kostenfreien Einstieg oder einem buchbaren Gespräch.">
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Logic | Soul">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og-logic-soul.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ldjson}</script>
<link rel="icon" type="image/svg+xml" href="{up}favicon.svg">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<div class="draft">Entwurf, noch nicht live. Preise und Texte warten auf Freigabe.</div>
<header><div class="wrap nav">
<a class="logo" href="{href('index', depth)}"><b>Logic</b><i>|</i><span>Soul</span></a>
<button class="burger" aria-label="Menü öffnen" aria-expanded="false" aria-controls="menu">☰</button>
<ul class="menu" id="menu">{items}<li><a class="cta" href="{CAL}" data-ev="gespraech-nav">Gespräch buchen</a></li></ul>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<div class="cols">
<div><a class="logo" href="{href('index', depth)}"><b>Logic</b><i>|</i><span>Soul</span></a><p style="margin-top:.75rem">Führung, irgendwie logisch, oder?</p></div>
<div><h4>Für Unternehmen</h4><ul><li><a href="{href('business', depth)}">ALMA Business und Business+</a></li><li><a href="{href('fuehrungs-check', depth)}">Führungs-Check für HR</a></li><li><a href="{CAL}" data-ev="gespraech-fuss">Gespräch buchen</a></li></ul></div>
<div><h4>Für dich</h4><ul><li><a href="{href('workshops', depth)}">Workshops</a></li><li><a href="{href('check', depth)}">Meeting-Druck-Check</a></li></ul></div>
<div><h4>Einblicke</h4><ul><li><a href="{LIVE}">Live-Session</a></li><li><a href="{PDF}">PDF „Drei Sätze“</a></li><li><a href="{NEWSLETTER}">Newsletter</a></li><li><a href="{href('ratgeber/konflikt-im-team-ansprechen', depth)}">Ratgeber: Konflikt ansprechen</a></li></ul></div>
</div>
<div class="legal"><span>© 2026 Logic | Soul · Yana Thomée</span><span><a href="{href('impressum', depth)}">Impressum</a> · <a href="https://workshop.logic-soul.com/datenschutz/">Datenschutz</a> · <a href="https://logic-soul.com/widerruf/">Vertrag widerrufen</a></span></div>
</div></footer>
<script src="{up}site.js"></script>
</body>
</html>
"""


def write(page, html):
    out = ROOT / ("index.html" if page == "index" else f"{page}/index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("geschrieben:", out.relative_to(ROOT))


# Strichfiguren im Workshop-Stil: Creme-Linien auf Navy, Führungskraft mit goldenem Halstuch
BOARDS = {
 "start": {"k1": "Du stehst gerade da:", "k2": "Was zu dir passt:", "strike": False, "pick": "Wähl aus, was auf dich zutrifft:", "notes": [["Ich verantworte mehrere Führungskräfte und will, dass sie vor schwierigen Gesprächen nicht allein sind.", "ALMA Business. Ein geschützter Ort zum Vorbereiten, Üben und Nachdenken, mit anonymem Quartalsbericht für HR.", "business/index.html", "Ich verantworte Führungskräfte", "ALMA Business ansehen →"], ["Ich will Begleitung im Alltag und Workshops für mein ganzes Führungsteam, in einem.", "ALMA Business+. Alles aus ALMA Business, dazu alle drei Workshops für jede Führungskraft.", "business/index.html#pakete", "Ich will beides in einem", "ALMA Business+ ansehen →"], ["Ich führe ein Team und will merken, wie das, was ich sage, wirklich ankommt.", "Die Workshops. Zehn Tage online, mit kurzen Videos, Arbeitsbuch und einer kleinen Aufgabe für deinen Alltag.", "workshops/index.html", "Ich führe ein Team", "Workshops ansehen →"]]},
 "ws": {
  "k1": "Du sagst:",
  "k2": "Was daraus werden kann:",
  "strike": True,
  "pick": "Wähl einen Satz:",
  "notes": [
   [
    "Macht euch keine Sorgen.",
    "Es gibt einen Grund zur Sorge. Und keiner spricht ihn aus.",
    "Tag 8 in „Was dein Team wirklich hört“"
   ],
   [
    "Ich halte mich da raus.",
    "Am Ende setzt sich durch, wer lauter ist.",
    "Tag 3 in „Bevor es knallt“"
   ],
   [
    "Jetzt vertragt euch mal wieder.",
    "Es wird ruhig. Gelöst ist nichts.",
    "Tag 9 in „Bevor es knallt“"
   ],
   [
    "Ich sehe das genauso wie ihr.",
    "Oben sagst du dann wieder etwas anderes.",
    "aus „Zwischen den Stühlen“"
   ]
  ]
 },
 "biz": {
  "k1": "Im Kopf, kurz vorher:",
  "k2": "Mit ALMA vorher:",
  "strike": False,
  "pick": "Wähl eine Situation:",
  "notes": [
   [
    "Das Kündigungsgespräch ist in zwei Stunden. Die Fakten habe ich. Die Ruhe nicht.",
    "ALMA spielt das Gegenüber. Du hörst, wie dein erster Satz ankommt, bevor es zählt.",
    "Raum: Üben",
    "Kündigungsgespräch"
   ],
   [
    "Ich soll die Umstrukturierung erklären und stehe selbst nicht ganz dahinter.",
    "Im Sparring trennst du, was entschieden ist und wo du selbst stehst. Beides darf vorkommen.",
    "Raum: Sparring",
    "Umstrukturierung"
   ],
   [
    "Zwei im Team reden nicht mehr miteinander. Das klären die schon.",
    "Auf dem Systembrett siehst du, wer noch dazugehört und wo du selbst stehst.",
    "Werkzeug: Systembrett",
    "Streit im Team"
   ],
   [
    "Gestern Kollegin, heute Chefin. Und morgen das erste Feedbackgespräch.",
    "In der Vorbereitung klärst du, was nach dem Gespräch anders sein soll.",
    "Raum: Vorbereiten",
    "Neu in der Rolle"
   ]
  ]
 }
}


def board(key):
    """Pinnwand mit Notizzetteln wie auf der Workshop-Seite; Daten für site.js."""
    data = json.dumps(BOARDS[key], ensure_ascii=False)
    return (f'<div class="pinwrap"><div class="pinboard" id="board-{key}" aria-live="polite"></div>'
            f'<p class="pick-h">{BOARDS[key]["pick"]}</p><div class="chips" id="chips-{key}"></div></div>'
            f'<script>window.BOARDS=window.BOARDS||{{}};BOARDS["{key}"]={data};</script>')


def yes(key, title, hint, items, results, cta, depth=0):
    """Ja-Straße: Aussagen antippen, die man kennt. Zähler zeigt die Antwort, darunter der nächste Schritt."""
    btns = "".join(f'<button type="button" class="yes-i" aria-pressed="false"><span class="yes-box" aria-hidden="true"></span>{t}</button>' for t in items)
    data = json.dumps(results, ensure_ascii=False)
    return (f'<section class="band sand"><div class="wrap"><h2>{title}</h2>'
            f'<div class="yes" id="yes-{key}" data-r=\'{data}\'>{btns}</div>'
            f'<p class="yes-out" id="yes-out-{key}" aria-live="polite">{hint}</p>'
            f'<div class="btns yes-cta" id="yes-cta-{key}" hidden>{cta}</div></div></section>')


def final(title, text, key, extra="", href=CAL, label="Erstgespräch buchen"):
    """Abschluss-Band: noch einmal der eine nächste Schritt."""
    return (f'<section class="band navy final"><div class="wrap narrow" style="text-align:center">'
            f'<h2>{title}</h2><p class="lead">{text}</p>'
            f'<div class="btns" style="justify-content:center;margin-top:1.75rem"><a class="btn" href="{href}" data-ev="final-{key}">{label}</a>{extra}</div>'
            f'</div></section>')

STICKY = f'<div class="sticky" aria-hidden="false"><span>15 Minuten, kein Pitch.</span><a class="btn" href="{CAL}" data-ev="sticky">Erstgespräch buchen</a></div>'

# Die App nur klein, als Zusatz für Einzelne
APP_HINT = """
<section class="band hint-band"><div class="wrap"><div class="card hint">
<p style="max-width:44em;color:var(--mid)"><b style="font-weight:500;color:var(--navy)">Du bist Führungskraft und willst ALMA erst für dich privat testen?</b> Für deinen täglichen Führungsalltag gibt es ALMA auch als App, mit Systembrett und Reflexionscheck. 14 Tage kostenfrei, danach 39,90 € im Monat.</p>
<a class="btn ghost" href="#app-store-link-folgt" data-ev="app-hinweis">ALMA App ansehen</a>
</div></div></section>
"""

# ---------------------------------------------------------------- Start
START_FAQ = faq([
    ("Was macht Logic | Soul?", "Logic | Soul unterstützt Führungskräfte und Unternehmen mit ALMA Business, einer streng systemisch arbeitenden KI-Begleitung, und mit Online-Workshops zu Kommunikation, Konflikten und Führung zwischen den Stühlen."),
    ("Wie bereite ich ein schwieriges Gespräch mit einem Mitarbeiter vor?", "Schau zuerst auf das ganze Bild: Wer gehört zur Situation, welche Rollen, Erwartungen und Absprachen spielen mit, und was ist beobachtet, was nur vermutet? Dann klär, was das Gespräch erreichen soll, und übe den Einstieg laut. Der kostenfreie Meeting-Druck-Check zeigt in drei Minuten, wo der Druck sitzt."),
    ("Was ist ein Systembrett?", "Ein Systembrett ist ein Werkzeug aus der systemischen Beratung. Man stellt die Beteiligten einer Situation als Figuren auf. Nähe, Abstand und Blickrichtung machen sichtbar, was zwischen den Menschen steht. In ALMA Business gibt es das Systembrett digital, und ALMA liest es mit."),
    ("Was ist systemische Führung?", "Systemisch führen heißt, nicht nur auf einzelne Personen zu schauen, sondern auf das ganze System: Rollen, Beziehungen, Erwartungen, Abläufe und Druck. Probleme werden dort gesucht, wo sie entstehen, und nicht bei der Person, an der sie sichtbar werden."),
])

start = f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Alle erwarten Klarheit von dir. <em>Hier darfst du vorher zweifeln.</em></h1>
<p>Für Führungskräfte, die vor schwierigen Gesprächen nicht allein sein wollen. Und für Unternehmen, die ihren Führungskräften genau diesen Ort geben.</p>
</div>
<h2 style="margin:3rem 0 0;color:#fff">Wo stehst du gerade?</h2>
{board("start")}
<p class="small" style="margin-top:1.5rem;color:#9aa5b1">Oder erst mal schauen, wie viel Druck in deinem nächsten Termin steckt: <a href="check/index.html" data-ev="start-check" style="color:var(--gold)">Meeting-Druck-Check, 3 Minuten</a></p>
</div></section>

{yes("start", "Was davon kennst du aus deinem Alltag?", "Wähl aus, was auf dich zutrifft.", [
 "Du gehst ein Gespräch im Kopf dreimal durch, bevor es überhaupt stattfindet.",
 "Du hast etwas gut gemeint, und im Team kam etwas ganz anderes an.",
 "Du musst eine Entscheidung vertreten, hinter der du selbst nicht ganz stehst.",
 "Du hast niemanden, mit dem du vorher in Ruhe denken kannst.",
], ["Wähl aus, was auf dich zutrifft.", "Das kennen viele Führungskräfte. Gesprochen wird darüber selten.", "Damit geht es dir wie den meisten, die Verantwortung für ein Team tragen.", "Das ist kein Einzelfall, sondern Teil deiner Rolle.", "Dann lohnt es sich, dafür einen festen Ort zu haben."],
 '<a class="btn" href="business/index.html" data-ev="ja-start-business">So hilft ALMA Business</a><a class="btn ghost" href="workshops/index.html" data-ev="ja-start-ws">Zu den Workshops</a>')}

<section class="band navy"><div class="wrap split" style="align-items:start">
<div>
<h2>Es liegt nicht an dir. Es fehlt der Ort davor.</h2>
<p>Coaching braucht einen Termin. Der Druckmoment nicht. Und eine fertige Antwort aus dem Internet geht genau dann verloren, wenn es zählt.</p>
<p>Deshalb arbeitet hier alles systemisch: Du kommst selbst auf deinen Weg, und was du selbst herausfindest, wendest du auch an.</p>
</div>
<ol class="steps" style="margin-top:0">
<li><b>Verstehen</b><span>In den Workshops lernst du, wie das, was du sagst, im Team ankommt, und wie du Spannungen früh erkennst.</span></li>
<li><b>Vorbereiten</b><span>Mit ALMA Business bereitest du dich vor jedem schwierigen Gespräch vor, so oft du willst.</span></li>
<li><b>Verankern</b><span>Mit ALMA Business+ bekommt dein ganzes Führungsteam beides, und HR sieht anonym, was gerade gebraucht wird.</span></li>
</ol>
</div></section>

<section class="band"><div class="wrap">
<h2>Probier es aus, bevor du dich entscheidest</h2>
<p class="lead narrow">Du musst nichts kaufen, um zu merken, ob dir diese Art zu denken liegt.</p>
<div class="feature">
<div class="feature-main"><p class="meta">3 Minuten, ohne Anmeldung</p><h3>Meeting-Druck-Check</h3><p>Acht Fragen zu deinem nächsten schwierigen Termin. Du siehst, wo der Druck sitzt und was du vorher klären kannst.</p><div class="meter" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i><i></i></div><a class="btn" href="check/index.html" data-ev="gratis-check">Check starten</a></div>
<div class="rows">
<a class="row" href="{LIVE}" data-ev="gratis-live"><span class="row-t">Live-Session</span><span class="row-d">Einmal im Monat 30 Minuten zu einer Situation aus dem Führungsalltag. Nächster Termin: 07.01.2027, 12:30 Uhr.</span><span class="row-go">Platz sichern →</span></a>
<a class="row" href="{PDF}" data-ev="gratis-pdf"><span class="row-t">PDF „Drei Sätze“</span><span class="row-d">Drei Sätze, die im Team anders ankommen, als sie gemeint sind, und was du stattdessen sagen kannst.</span><span class="row-go">PDF holen →</span></a>
<a class="row" href="fuehrungs-check/index.html" data-ev="gratis-hr"><span class="row-t">Führungs-Check für HR</span><span class="row-d">Für HR und Geschäftsführung: eine anonyme Umfrage unter euren Führungskräften, mit Auswertung.</span><span class="row-go">Anfragen →</span></a>
</div>
</div>
</div></section>

<section class="band sand"><div class="wrap split">
<div><img class="photo" src="img/yana-thomee.jpg" alt="Yana Thomée" loading="lazy"></div>
<div>
<h2>Der Blick von da, wo Führung ankommt.</h2>
<p>Ich bin Yana Thomée und keine klassische Führungskraft. Ich kenne Führung vor allem von der Seite, auf der sie ankommt.</p>
<p>Mein Schwerpunkt liegt im Vertrieb. Nebenbei arbeite ich im Service in der Gastronomie, und ich hatte bereits eine eigene Personalberatung. An jeder dieser Stationen fällt eines besonders auf: Wenn Führungskräfte übersehen, was ihre Worte auslösen, steht das Team schnell nicht mehr hinter ihnen.</p>
<p>Daraus sind die Workshops und ALMA entstanden.</p>
<img class="sig" src="img/unterschrift-yana.png" alt="Yana Thomée" width="150" height="64" loading="lazy">
</div>
</div></section>

<section class="band"><div class="wrap narrow">
{START_FAQ[0]}
</div></section>

{final("Dein nächstes schwieriges Gespräch kommt bestimmt.", "Geh vorbereitet hinein. In 15 Minuten schauen wir, was zu dir oder zu euch passt. Kein Pitch, ein echtes Gespräch.", "start")}

{APP_HINT}
<section class="band"><div class="wrap narrow" style="text-align:center">
<h3>Irgendwie logisch, oder?</h3>
<p style="color:var(--mid)">Mein Newsletter kommt einmal im Monat: über Führungsmythen und darüber, was zwischen Führung und Team wirklich passiert.</p>
<div class="btns" style="margin-top:1rem;justify-content:center"><a class="btn ghost" href="{NEWSLETTER}" data-ev="newsletter">Newsletter abonnieren</a></div>
</div></section>
"""

# ---------------------------------------------------------------- Workshops
WSLIST = [
    ("Was dein Team wirklich hört", "<b>Für dich, wenn</b> du schon mal gedacht hast: Das habe ich doch gar nicht so gemeint. Du meinst es gut, und trotzdem kommt etwas anderes an. In zehn Tagen lernst du, früher zu merken, wenn ein Satz anders ankommt, und wie du es offen ansprichst.",
     "490 €", "10 Tage · Start 11.01.2027", "Bis 10.01. gilt der Startpreis von 390 €.", WS, "Zur Anmeldung", "ws-team-hoert"),
    ("Bevor es knallt", "<b>Für dich, wenn</b> es in deinem Team gerade knistert und du nicht weißt, wann du eingreifen sollst. Spannungen im Team erkennen, bevor sie eskalieren. Mit Systembrett, klaren Gesprächsschritten und einer Aufgabe pro Tag für deinen Alltag.",
     "490 €", "10 Tage · Start 22.02.2027", "Warteliste offen, Anmeldung folgt.", WS + "#konflikt", "Auf die Warteliste", "ws-knallt"),
    ("Zwischen den Stühlen", "<b>Für dich, wenn</b> du oben etwas vertreten musst, das unten keiner hören will. Druck von oben, Erwartungen von unten, und du in der Mitte. Wie du Entscheidungen vertrittst, ohne dich selbst zu verlieren, und welche Führungsmythen dir dabei im Weg stehen.",
     "890 €", "20 Tage · Start im Frühjahr 2027", "Termin folgt. Trag dich ein, dann erfährst du ihn zuerst.", "#warteliste-stuehle", "Interesse melden", "ws-stuehle"),
]
WS_FAQ = faq([
    ("Wie laufen die Workshops ab?", "Die Workshops laufen online. Du bekommst jeden Tag eine kurze Einheit und eine Aufgabe für deinen Führungsalltag. „Was dein Team wirklich hört“ und „Bevor es knallt“ dauern zehn Tage, „Zwischen den Stühlen“ zwanzig Tage."),
    ("Was kosten die Workshops?", "„Was dein Team wirklich hört“ und „Bevor es knallt“ kosten je 490 €, „Zwischen den Stühlen“ 890 €, jeweils zzgl. USt."),
    ("Kann ich mein Geld zurückbekommen?", "Ja. Wenn der Workshop nach dem zweiten Tag nicht zu dir passt, bekommst du dein Geld zurück."),
    ("Für wen sind die Workshops?", "Für Führungskräfte, die merken, dass im Team etwas anders ankommt als gemeint, dass Spannungen wachsen oder dass sie zwischen Erwartungen von oben und unten stehen."),
], "Fragen zu den Workshops")
WS_LD = [WS_FAQ[1]] + [{
    "@type": "Course", "name": t, "description": d.replace("<b>", "").replace("</b>", ""), "inLanguage": "de",
    "provider": {"@id": SITE + "/#org"},
    "offers": {"@type": "Offer", "price": p.replace(" €", "").replace(".", ""), "priceCurrency": "EUR", "category": "Paid"},
    "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "P10D" if "10 Tage" in m else "P20D"}}
    for (t, d, p, m, n, h, c, ev) in WSLIST]
ws_cards = "".join(
    f'<div class="card{" hl" if i == 0 else ""}"><h3>{t}</h3><p>{d}</p><div class="price">{p} <small>zzgl. USt.</small></div><p class="meta">{m}<br>{n}</p><a class="btn{"" if i == 0 else " ghost"}" href="{h}" data-ev="{ev}">{c}</a></div>'
    for i, (t, d, p, m, n, h, c, ev) in enumerate(WSLIST)
)
workshops = f"""
<section class="hero"><div class="wrap narrow">
<h1>Drei Workshops für die Momente, in denen Führung schwer wird.</h1>
<p>Online und im eigenen Tempo: jeden Tag ein kurzes Video, eine Seite im Arbeitsbuch und eine kleine Aufgabe für deinen Alltag. Für Führungskräfte und die, die es werden wollen.</p>
{board("ws")}
</div></section>

<section class="band sand"><div class="wrap">
<h2>Welcher passt gerade zu dir?</h2>
<div class="cards">{ws_cards}</div>
</div></section>

<section class="band navy"><div class="wrap narrow" style="text-align:center">
<h2>Du gehst kein Risiko ein.</h2>
<p class="lead">Wenn du nach Tag 2 merkst, dass der Workshop nicht zu dir passt, bekommst du den vollen Betrag zurück. Ohne Begründung.</p>
</div></section>

<section class="band"><div class="wrap">
<h2>So läuft ein Workshop</h2>
<ol class="steps">
<li><b>Jeden Tag ein Video</b><span>10 bis 20 Minuten, mit Szenen aus dem Führungsalltag.</span></li>
<li><b>Arbeitsbuch</b><span>Du schreibst für dich. Was du über dein Team notierst, bleibt bei dir.</span></li>
<li><b>Teamaufgabe</b><span>Eine kleine Aufgabe, die in deinem normalen Arbeitstag passiert.</span></li>
<li><b>Danach</b><span>Einen Monat ALMA Business kostenfrei, damit du das Gelernte vor echten Gesprächen anwendest. Ab „Bevor es knallt“.</span></li>
</ol>
</div></section>

<section class="band navy"><div class="wrap split">
<div>
<h2>Für mehrere Führungskräfte</h2>
<p>Nach dem Workshop nutzt du einen Monat ALMA Business kostenfrei. Wenn du willst, dass deine Kolleginnen und Kollegen das auch bekommen, leite die <a href="../empfehlung/index.html" style="color:var(--gold)">Empfehlung an HR</a> weiter.</p><p>Bis zu vier Plätze buchst du einfach einzeln, mit Rechnung auf dein Unternehmen. Ab fünf Führungskräften lohnt sich ALMA Business Plus: alle drei Workshops sind dort enthalten, dazu ALMA für das ganze Jahr.</p>
</div>
<div class="btns"><a class="btn" href="../business/index.html#pakete" data-ev="ws-zu-business">ALMA Business Plus ansehen</a><a class="btn ghost" href="{CAL}" data-ev="gespraech-workshops">Gespräch buchen</a></div>
</div></section>

<section class="band" id="warteliste-stuehle"><div class="wrap narrow">
<h2>Zwischen den Stühlen: als Erste erfahren, wann es losgeht</h2>
<form class="f" data-form="warteliste-stuehle" data-ev="form-stuehle">
<div class="row"><label>Vorname<input name="vorname" autocomplete="given-name" required></label><label>E-Mail<input type="email" name="email" autocomplete="email" required></label></div>
<button class="btn" type="submit">Auf die Liste</button>
<p class="ok">Danke! Im Entwurf wird noch nichts verschickt. Live geht das an eine eigene Brevo-Liste.</p>
</form>
</div></section>

<section class="band sand"><div class="wrap narrow">
{WS_FAQ[0]}
</div></section>

{final("Noch unsicher, ob ein Workshop passt?", "Komm zur kostenfreien Live-Session. 30 Minuten, eine Situation aus dem Alltag, und du merkst, ob dir die Art zu arbeiten liegt.", "ws", f'<a class="btn ghost" href="{WS}" data-ev="final-ws-anmelden">Direkt anmelden</a>', LIVE, "Zur Live-Session")}
"""

# ---------------------------------------------------------------- Business
BIZ_FAQ = faq([
    ("Was ist ALMA Business?", "ALMA Business ist eine KI-Begleitung für Führungskräfte, die streng systemisch arbeitet. Führungskräfte bereiten schwierige Gespräche vor, üben sie mit ALMA als Gegenüber, besprechen sie nach und stellen Situationen auf einem digitalen Systembrett auf. HR bekommt einen anonymen Quartalsbericht ab fünf Personen."),
    ("Was unterscheidet ALMA von ChatGPT oder Copilot?", "ALMA gibt keine fertigen Antworten vor. ALMA schaut zuerst auf das ganze System: Rollen, Erwartungen, Absprachen und Druck. ALMA trennt, was beobachtet wurde, von dem, was vermutet wird, und bewertet nie Personen. Mit dem Systembrett liest ALMA Nähe, Abstand und Blickrichtung mit."),
    ("Sieht HR, was einzelne Führungskräfte eingeben?", "Nein. HR sieht nur einen anonymen Bericht, und nur, wenn mindestens fünf Personen ALMA nutzen."),
    ("Wo werden die Daten verarbeitet?", "Die Daten liegen verschlüsselt in Frankfurt, die KI läuft in der EU. Jedes Unternehmen bekommt einen Vertrag zur Auftragsverarbeitung."),
    ("Braucht ihr für den Bericht die Zustimmung des Betriebsrats?", "Nicht pauschal. Je nach Betriebsvereinbarung kann es sinnvoll oder nötig sein, ihn zu informieren. Klärt das am besten früh, das Datenschutz-Paket hilft dabei."),
    ("Was bringt ALMA für Seminare, die wir schon gebucht haben?", "Daran arbeiten wir gerade, geplant ist der Start im zweiten Quartal 2027. HR soll dann die Unterlagen eines Seminars oder Workshops hochladen können, nach Absprache mit dem jeweiligen Seminaranbieter. Die Führungskraft beantwortet drei bis fünf Fragen dazu, und ALMA bindet die Inhalte zwei bis drei Monate lang im Alltag mit ein, damit das Gelernte angewendet wird."),
    ("Eignet sich ALMA auch für neue Führungskräfte?", "Gerade für sie. ALMA ist da, wenn die ersten schwierigen Gespräche anstehen und noch niemand da ist, mit dem man vorher reden kann."),
    ("Für welche Unternehmen passt ALMA Business?", "Für Unternehmen mit etwa 50 bis 500 Mitarbeitenden und mindestens fünf Führungskräften, besonders bei neuen Führungskräften, Wachstum oder Umstrukturierung."),
    ("Was kostet ALMA Business?", "ALMA Business kostet 1.190 € pro Lizenz und Jahr, ab 20 Lizenzen 990 €. ALMA Business+ mit allen drei Workshops kostet 1.890 € pro Lizenz und Jahr. Dazu kommt eine einmalige Einrichtung von 990 €. Alle Preise zzgl. USt. Ein Firmentest kostet 99 € pro Lizenz und Monat und wird voll angerechnet."),
    ("Was ist der Unterschied zwischen Business und Business+?", "Business+ enthält zusätzlich alle drei Workshops für jede Führungskraft. Ab fünf Führungskräften lohnt sich das mehr, als die Workshops einzeln zu buchen."),
])
BIZ_LD = [BIZ_FAQ[1], {
    "@type": "SoftwareApplication", "@id": SITE + "/business/#alma", "name": "ALMA Business",
    "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
    "description": "Streng systemisch arbeitende KI-Begleitung für Führungskräfte: Gespräche vorbereiten, üben und nachbereiten, Systembrett, Konfliktkompass und Meeting-Druck-Check. Anonymer Quartalsbericht für HR, Daten in der EU.",
    "provider": {"@id": SITE + "/#org"}, "inLanguage": "de",
    "featureList": ["Systembrett, das ALMA mitliest", "Konfliktkompass", "Meeting-Druck-Check", "Gespräche üben mit Nachbesprechung", "Anonymer Quartalsbericht für HR ab 5 Personen", "Datenverarbeitung in der EU"],
    "offers": [
        {"@type": "Offer", "name": "ALMA Business", "price": "1190", "priceCurrency": "EUR", "description": "pro Lizenz und Jahr, zzgl. USt."},
        {"@type": "Offer", "name": "ALMA Business+", "price": "1890", "priceCurrency": "EUR", "description": "pro Lizenz und Jahr inkl. drei Workshops, zzgl. USt."},
        {"@type": "Offer", "name": "Firmentest", "price": "99", "priceCurrency": "EUR", "description": "pro Lizenz und Monat, ab 5 Lizenzen, zzgl. USt."}]}]

business = f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Deine Führungskräfte stehen nicht mehr allein vor ihrem Team.</h1>
<p>ALMA Business zeigt Führungskräften erst das ganze Bild: wer zu einer Situation gehört, was dahinter steckt und wo sie selbst stehen. Dann bereiten sie sich vor und üben, bevor es im Team zählt. HR sieht anonym, wo Unterstützung fehlt, nie wer. Mit ALMA Business+ sind alle drei Workshops dabei.</p>
<div class="btns"><a class="btn" href="{CAL}" data-ev="business-gespraech">Erstgespräch buchen</a><a class="btn ghost" href="#pakete">Pakete ansehen</a></div>
</div>
{board("biz")}
</div></section>

{yes("biz", "Was davon kennt ihr?", "Wählt aus, was bei euch gerade zutrifft.", [
 "Neue Führungskräfte stehen vor ihrem ersten schwierigen Gespräch allein da.",
 "Eine Veränderung muss erklärt werden, und jede Führungskraft erklärt sie anders.",
 "Gute Leute gehen, und im Austrittsgespräch geht es um die Führung, nicht ums Gehalt.",
 "Coaching bekommen ein paar wenige. Die meisten bekommen nichts.",
], ["Wählt aus, was bei euch gerade zutrifft.", "Damit seid ihr nicht allein. Das beschäftigt viele Unternehmen.", "Dann lohnt sich ein Blick darauf, was eure Führungskräfte vor solchen Momenten brauchen.", "Genau für diese Situationen ist ALMA Business gebaut.", "Dann lohnt sich ein kurzes Gespräch darüber, was euch entlasten würde."],
 f'<a class="btn" href="{CAL}" data-ev="ja-biz-gespraech">Erstgespräch buchen</a><a class="btn ghost" href="#werkzeuge" data-ev="ja-biz-werkzeuge">Erst die Werkzeuge ansehen</a>')}

<section class="band navy"><div class="wrap">
<p class="quote">„Coaching braucht einen Termin. Der Druckmoment nicht.“</p>
</div></section>

<section class="band navy" style="padding-top:0"><div class="wrap split" style="align-items:start">
<div>
<h2>Erst das ganze Bild. Dann das Gespräch.</h2>
<p>Ein schwieriges Gespräch ist selten nur ein Gespräch. Dahinter stehen Rollen, Erwartungen, Absprachen und Druck, und die Führungskraft steht mittendrin. ALMA arbeitet streng systemisch und schaut zuerst auf dieses Bild. Erst danach geht es um die richtigen Worte.</p>
<p>Dabei sagt dir ALMA nicht, was du tun sollst. Worauf du selbst kommst, das wendest du auch an. Vorgegebene Antworten gehen im Druckmoment schnell verloren.</p>
<p>ALMA ist kein Ersatz für Coaching oder Workshops. ALMA ist die Begleitung dazwischen.</p>
</div>
<div class="vs">
<div class="vs-h"><span>Allgemeine KI</span><span>ALMA</span></div>
<div class="vs-r"><span>gibt dir eine fertige Antwort</span><span>stellt die Frage, die dich weiterbringt</span></div>
<div class="vs-r"><span>nimmt deine Sicht als Tatsache</span><span>trennt, was du beobachtet hast, von dem, was du vermutest</span></div>
<div class="vs-r"><span>sucht den Fehler bei einer Person</span><span>schaut auf Rollen, Absprachen und Druck im System</span></div>
<div class="vs-r"><span>versteht nur deinen Text</span><span>liest dein Systembrett mit: Nähe, Abstand, Blickrichtung</span></div>
<div class="vs-r"><span>weiß es besser</span><span>traut dir zu, es selbst herauszufinden</span></div>
</div>
</div></section>

<section class="band sand" id="transfer"><div class="wrap">
<div class="split-head">
<div><p class="soon">Kommt voraussichtlich im zweiten Quartal 2027</p>
<h2>Damit vom Seminar mehr bleibt als die Unterlagen</h2></div>
<p class="lead">Nach einem Seminar ist der Kopf voll. Drei Wochen später ist der Alltag voller. Daran arbeiten wir gerade: ALMA soll dafür sorgen, dass das Gelernte dort ankommt, wo es gebraucht wird, im nächsten schwierigen Gespräch.</p>
</div>
<ol class="steps">
<li><b>HR lädt die Unterlagen hoch</b><span>Aus Seminaren oder Workshops, die eure Führungskräfte besucht haben, nach Absprache mit dem Seminaranbieter.</span></li>
<li><b>Drei bis fünf Fragen an die Führungskraft</b><span>Was hat sie mitgenommen, was will sie ausprobieren, wo hakt es noch?</span></li>
<li><b>ALMA bindet es zwei bis drei Monate ein</b><span>Ganz nebenbei, wenn es passt: beim Vorbereiten, beim Üben, beim Nachdenken. So soll aus Wissen Anwendung werden.</span></li>
</ol>
<p class="small" style="margin-top:1.5rem">Die Workshops von Yana Thomée sind schon heute Bestandteil von ALMA Business+. Seminarinhalte anderer Anbieter können ab dem zweiten Quartal 2027 nach Absprache mit dem jeweiligen Seminaranbieter in ALMA Business hochgeladen werden.</p>
</div></section>

<section class="band"><div class="wrap">
<div class="split-head">
<h2>Sechs Räume, je nachdem, was gerade gebraucht wird</h2>
<p class="lead">Vor dem Gespräch, mittendrin im Kopf oder danach: Du gehst in den Raum, der zu deinem Moment passt.</p>
</div>
<ol class="rooms">
<li><b>Vorbereiten</b><span>ALMA denkt mit und fragt nach, bis klar ist, was das Gespräch eigentlich erreichen soll.</span></li>
<li><b>Üben</b><span>ALMA spielt das Gegenüber. Danach gibt es eine Nachbesprechung: Was kam wie an?</span></li>
<li><b>Sparring</b><span>Gedanken ordnen und sich herausfordern lassen, wenn man jemanden zum Denken braucht.</span></li>
<li><b>Nachbereiten</b><span>Ein ehrlicher Blick zurück, damit das nächste Gespräch leichter wird.</span></li>
<li><b>Teamdynamik</b><span>Erkennen, was zwischen Menschen im Team passiert, und wo die Führungskraft selbst steht.</span></li>
<li><b>Entwicklung</b><span>Der eigene Weg als Führungskraft, mit Reflexionscheck und einem Impuls pro Quartal.</span></li>
</ol>
</div></section>

<section class="band sand" id="werkzeuge"><div class="wrap">
<h2>Drei Werkzeuge, zum Ausprobieren</h2>
<p class="lead narrow">Dazu kommt für HR die Lizenzverwaltung und ein anonymer Quartalsbericht ab fünf Personen, mit Empfehlungen, welcher Workshop gerade hilft.</p>
<div class="tabs" role="tablist" aria-label="Werkzeuge">
<button role="tab" aria-selected="true" aria-controls="t-brett" id="tab-brett">Systembrett</button>
<button role="tab" aria-selected="false" aria-controls="t-kompass" id="tab-kompass" tabindex="-1">Konfliktkompass</button>
<button role="tab" aria-selected="false" aria-controls="t-druck" id="tab-druck" tabindex="-1">Meeting-Druck-Check</button>
</div>

<div class="tool" role="tabpanel" id="t-brett" aria-labelledby="tab-brett">
<div class="tool-txt">
<h3>Systembrett</h3>
<p>Stell auf, wer zu der Situation gehört. Nähe, Abstand und Blickrichtung zeigen, was zwischen euch steht, und wo du selbst stehst. Was beim Grübeln im Kreis läuft, siehst du hier von außen.</p>
<p>ALMA liest das Brett mit und sagt dir, was auffällt.</p>
<p class="small">Probier es aus: Zieh die Figuren an ihren Platz. Tipp eine Figur an und dreh sie, damit sie dorthin schaut, wohin sie im echten Leben schaut. Dann zeig dir das Ergebnis.</p>
<div class="btns" style="margin-top:1rem"><button type="button" class="btn" id="brett-go">Ergebnis zeigen</button><button type="button" class="btn ghost" id="brett-reset">Neu aufstellen</button></div>
</div>
<div class="brett-wrap">
<div class="brett" id="brett" aria-label="Systembrett zum Ausprobieren"></div>
<div class="brett-tools" id="brett-tools" aria-live="polite"></div>
<div class="brett-out" id="brett-out" aria-live="polite" hidden></div>
</div>
</div>

<div class="tool" role="tabpanel" id="t-kompass" aria-labelledby="tab-kompass" hidden>
<div class="tool-txt">
<h3>Konfliktkompass</h3>
<p>Ein Konflikt sieht aus wie ein Streit zwischen Menschen. Meistens hakt es aber an einer von vier Stellen: an den Rollen, an den Erwartungen, an den Absprachen oder an der Kapazität.</p>
<p>Der Kompass trennt, was du beobachtet hast, von dem, was du vermutest. Dann wird klar, welches Gespräch du wirklich führen musst.</p>
<p class="small">Probier es aus: Woran könnte es bei Toms Satz haken?</p>
</div>
<div class="kk" id="kompass">
<div class="kk-said"><span class="kk-who">Tom, im Teammeeting:</span>„Immer bleibt die Arbeit an mir hängen.“</div>
<p class="kk-ask">Woran könnte es haken?</p>
<div class="kk-opts">
<button type="button" aria-pressed="false" data-a="Niemand hat festgelegt, wer was übernimmt." data-q="Wer entscheidet bei euch, wer welche Aufgabe bekommt, und weiß das Team das?" data-g="Dann geht es nicht um Tom, sondern um eine fehlende Entscheidung. Die liegt bei dir."><b>Die Rollen</b><span>Wer entscheidet was?</span></button>
<button type="button" aria-pressed="false" data-a="Tom und die anderen verstehen unter „fertig“ etwas anderes." data-q="Was erwartet Tom, was erwarten die anderen, und wurde das je ausgesprochen?" data-g="Dann hilft ein Gespräch darüber, was „gut genug“ bei euch heißt."><b>Die Erwartungen</b><span>Was soll erreicht werden?</span></button>
<button type="button" aria-pressed="false" data-a="Es gab eine Absprache, die nicht alle gleich verstanden haben." data-q="Welche Absprache gibt es, und woran merkst du, dass die anderen sie anders verstanden haben?" data-g="Dann liegt das Problem in der Absprache, nicht bei einzelnen Menschen."><b>Die Absprachen</b><span>Was wurde wie vereinbart?</span></button>
<button type="button" aria-pressed="false" data-a="Das Team ist seit Monaten unterbesetzt." data-q="Was davon kann im Team niemand ändern, und wer muss es trotzdem wissen?" data-g="Dann ist niemand im Team schuld. Das Gespräch gehört nach oben."><b>Die Kapazität</b><span>Reichen Zeit und Leute?</span></button>
</div>
<div class="kk-out" id="kompass-q" aria-live="polite"><p class="kk-hint">Wähl eine Antwort. Es gibt kein Richtig oder Falsch.</p></div>
</div>
</div>

<div class="tool" role="tabpanel" id="t-druck" aria-labelledby="tab-druck" hidden>
<div class="tool-txt">
<h3>Meeting-Druck-Check</h3>
<p>Vor einem schwierigen Termin zeigt der Check in wenigen Minuten, wo der Druck sitzt: beim Ziel, bei der Botschaft, beim Gegenüber oder bei dem, was man selbst vertreten muss. Danach weiß man, was man vorher noch klären sollte.</p>
<a class="btn" href="../check/index.html" data-ev="business-check">Kurze Version kostenfrei testen</a>
</div>
<div class="druck">
<p class="small">Beispiel einer Auswertung</p>
<div class="druck-r"><span>Ziel</span><b style="width:25%"></b></div>
<div class="druck-r"><span>Botschaft</span><b style="width:45%"></b></div>
<div class="druck-r"><span>Gegenüber</span><b style="width:80%"></b></div>
<div class="druck-r"><span>Druck von oben</span><b style="width:90%"></b></div>
<p style="margin-top:1rem">Vorher klären: Was ist entschieden, und wo stehst du selbst?</p>
</div>
</div>
</div></section>

<section class="band" id="datenschutz"><div class="wrap split" style="align-items:start">
<div>
<h2>Datenschutz, an dem der Betriebsrat nichts aussetzen muss</h2>
<p class="lead">Wer sich vor einem schwierigen Gespräch unsicher zeigt, muss sicher sein, dass das niemand mitliest. Auch HR nicht.</p>
</div>
<dl class="facts">
<div><dt>Daten in Frankfurt</dt><dd>Verschlüsselt gespeichert, die KI läuft in der EU.</dd></div>
<div><dt>HR sieht keine Inhalte</dt><dd>Nur anonyme Werte ab fünf Personen. Was eine Führungskraft bespricht, gehört ihr.</dd></div>
<div><dt>AVV inklusive</dt><dd>Ein Vertrag zur Auftragsverarbeitung mit jedem Unternehmen.</dd></div>
<div><dt>Löschfristen im System</dt><dd>Daten lassen sich exportieren und vollständig löschen.</dd></div>
</dl>
</div></section>

<section class="band sand" id="pakete"><div class="wrap">
<h2>ALMA Business oder ALMA Business+</h2>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))">
<div class="card"><h3>ALMA Business</h3><div class="price">1.190 € <small>pro Lizenz und Jahr</small></div><ul class="check"><li>alle sechs Räume und drei Werkzeuge</li><li>Reflexionscheck und Quartalsimpuls</li><li>anonymer Quartalsbericht für HR ab 5 Personen</li><li>Video-Schulung im ersten Jahr</li><li>ab 20 Lizenzen 990 €</li></ul><p class="meta">Gründungspreis bis 31.03.2027: 990 € pro Lizenz</p><a class="btn ghost" href="{CAL}" data-ev="preis-business">Gespräch buchen</a></div>
<div class="card hl"><h3>ALMA Business+</h3><div class="price">1.890 € <small>pro Lizenz und Jahr</small></div><ul class="check"><li>alles aus ALMA Business</li><li>alle drei Workshops für jede Führungskraft: „Was dein Team wirklich hört“, „Bevor es knallt“ und „Zwischen den Stühlen“</li><li>der Quartalsbericht schlägt vor, welcher Workshop gerade dran ist</li><li>ab dem zweiten Quartal 2027</li></ul><p class="meta">Die Workshops allein kosten zusammen 1.870 €.</p><a class="btn" href="{CAL}" data-ev="preis-plus">Gespräch buchen</a></div>
</div>
<p class="small" style="margin-top:1.25rem">Alle Preise zzgl. USt. Einrichtung einmalig 990 € pro Unternehmen. Alle Lizenzen laufen zum gleichen Datum, auch später hinzugekommene: eine Rechnung, ein Datum. Live-Schulung für euer Führungsteam auf Anfrage.</p>
<h3 style="margin-top:3rem">Erst testen, ohne Risiko</h3>
<p style="color:var(--mid)">Was ihr im Test bezahlt, wird voll auf die Jahreslizenz angerechnet. Wenn es nicht passt, endet er einfach.</p>
<div class="card test"><div><h3>Firmentest</h3><p>Ab 5 Lizenzen für 2 bis 3 Monate, mit allen Räumen und Werkzeugen. Wird voll auf die Jahreslizenz angerechnet.</p></div><div class="price">99 € <small>pro Lizenz und Monat</small></div><a class="btn" href="{CAL}" data-ev="preis-firmentest">Firmentest anfragen</a></div>
</div></section>

<section class="band navy" id="ablauf"><div class="wrap">
<h2>Kein Tool-Rollout. Eine echte Einführung.</h2>
<ol class="steps">
<li><b>Erstgespräch, 15 Minuten</b><span>Was ist bei euch gerade los, und passt ALMA dazu?</span></li>
<li><b>Vorführung, 45 Minuten</b><span>Eine echte Situation aus eurem Alltag, mit Übung, Systembrett und Beispielbericht.</span></li>
<li><b>Firmentest</b><span>Mindestens fünf Führungskräfte testen zwei bis drei Monate.</span></li>
<li><b>Jahresvertrag</b><span>Business oder Business+. Der Test wird angerechnet.</span></li>
</ol>
<p style="margin-top:2.5rem">In 15 Minuten zeigen wir dir den Unterschied. Kein Pitch, ein echtes Gespräch darüber, was zu euch passt.</p>
<div class="btns" style="margin-top:1.25rem"><a class="btn" href="{CAL}" data-ev="business-gespraech-ablauf">Erstgespräch buchen</a></div>
</div></section>

<section class="band sand" id="datenschutz-paket"><div class="wrap split">
<div>
<h2>Datenschutz-Paket zum Weitergeben</h2>
<p class="lead">AVV, Hosting, Löschfristen und eine Seite für den Betriebsrat, als PDF.</p>
<p class="small" style="margin-top:1rem">Oder erst sehen, wo euer Führungsteam steht: mit dem kostenfreien <a href="../fuehrungs-check/index.html">Führungs-Check</a>.</p>
</div>
<form class="f" data-form="datenschutz-paket" data-ev="form-datenschutz">
<div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Unternehmen<input name="firma" autocomplete="organization" required></label></div>
<label>E-Mail<input type="email" name="email" autocomplete="email" required></label>
<button class="btn" type="submit">Paket anfordern</button>
<p class="ok">Danke! Im Entwurf wird noch nichts verschickt. Live geht das an Brevo und an dein CRM.</p>
</form>
</div></section>

<section class="band"><div class="wrap narrow">
{BIZ_FAQ[0]}
</div></section>
{final("Eure Führungskräfte müssen da nicht allein durch.", "In 15 Minuten zeigen wir dir den Unterschied. Kein Pitch, ein echtes Gespräch darüber, was zu euch passt.", "biz")}
{APP_HINT}
{STICKY}
"""

# ---------------------------------------------------------------- Kostenfrei
kostenfrei = f"""
<section class="hero"><div class="wrap narrow">
<h1>Einblicke, die im Alltag wirken.</h1>
<p>Hier findest du alles, was du ohne Kauf nutzen kannst. Such dir aus, was zu deiner Situation passt.</p>
</div></section>
<section class="band sand"><div class="wrap">
<div class="feature">
<div class="feature-main"><p class="meta">3 Minuten · für Führungskräfte</p><h3>Meeting-Druck-Check</h3><p>Acht Fragen zu deinem nächsten schwierigen Termin. Du siehst, wo der Druck sitzt und was du vorher klären kannst.</p><div class="meter" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i><i></i></div><a class="btn" href="../check/index.html" data-ev="k-check">Check starten</a></div>
<div class="rows">
<a class="row" href="{LIVE}" data-ev="k-live"><span class="row-t">Live-Session</span><span class="row-d">Einmal im Monat 30 Minuten zu einer Situation aus dem Führungsalltag. Nächster Termin: 07.01.2027, 12:30 Uhr.</span><span class="row-go">Platz sichern →</span></a>
<a class="row" href="{PDF}" data-ev="k-pdf"><span class="row-t">PDF „Drei Sätze“</span><span class="row-d">Drei Sätze, die im Team anders ankommen, und was du stattdessen sagen kannst. Kommt per Mail.</span><span class="row-go">PDF holen →</span></a>
<a class="row" href="../ratgeber/konflikt-im-team-ansprechen/index.html" data-ev="k-ratgeber"><span class="row-t">Ratgeber: Konflikt im Team ansprechen</span><span class="row-d">Woran du einen stillen Konflikt erkennst, woran er hakt und wie du ihn in fünf Schritten ansprichst.</span><span class="row-go">Lesen →</span></a>
<a class="row" href="{NEWSLETTER}" data-ev="k-newsletter"><span class="row-t">Newsletter</span><span class="row-d">„Irgendwie logisch, oder?“ kommt einmal im Monat, über Führungsmythen und das, was zwischen Führung und Team passiert.</span><span class="row-go">Abonnieren →</span></a>
</div>
</div>
<h2 style="margin-top:4rem">Für HR, Verbände und Netzwerke</h2>
<div class="rows rows-wide">
<a class="row" href="../fuehrungs-check/index.html" data-ev="k-fuehrungscheck"><span class="row-t">Führungs-Check für HR</span><span class="row-d">Eine kurze anonyme Umfrage unter euren Führungskräften, mit Auswertung und einem Gespräch darüber. Ab 5 Führungskräften.</span><span class="row-go">Anfragen →</span></a>
<a class="row" href="{CAL}" data-ev="k-vortrag"><span class="row-t">Impulsvortrag</span><span class="row-d">45 Minuten für euer Netzwerk, euren Verband oder euer Führungsteam: was zwischen Führung und Team wirklich passiert.</span><span class="row-go">Anfragen →</span></a>
</div>
</div></section>
"""

# ---------------------------------------------------------------- Meeting-Druck-Check
check = f"""
<section class="hero"><div class="wrap narrow">
<h1>Wie viel Druck nimmst du in deinen nächsten Termin mit?</h1>
<p>Denk an ein Gespräch oder Meeting, das bald ansteht und dir im Kopf herumgeht. Acht Fragen, drei Minuten, ohne Anmeldung.</p>
</div></section>
<section class="band sand"><div class="wrap">
<div class="quiz" id="quiz" aria-live="polite"><noscript>Für den Check brauchst du JavaScript.</noscript></div>
<p class="small" style="text-align:center;margin-top:1rem">Deine Antworten bleiben in deinem Browser. Gespeichert wird nur, was du am Ende selbst abschickst.</p>
</div></section>
<script>
window.CHECK={{
 cal:"{CAL}", app:"#app-store-link-folgt", ws:"../workshops/index.html", biz:"../business/index.html",
 role:{{q:"Wer bist du gerade?",o:["Ich führe ein Team","Ich führe Führungskräfte oder arbeite in HR","Ich will bald führen"]}},
 qs:[
  ["Weißt du, was nach dem Termin anders sein soll?",["Ja, ganz klar","Ungefähr","Ehrlich gesagt nicht"]],
  ["Kannst du deine wichtigste Botschaft in einem Satz sagen?",["Ja","Mit Mühe","Nein"]],
  ["Wie sicher bist du, wie dieser Satz bei den anderen ankommt?",["Ziemlich sicher","Ich hoffe, gut","Keine Ahnung"]],
  ["Musst du etwas vertreten, hinter dem du selbst nicht ganz stehst?",["Nein","Teilweise","Ja"]],
  ["Wie lief der letzte Termin mit diesen Menschen?",["Ruhig","Angespannt","Es hat geknallt"]],
  ["Weißt du, was du tust, wenn jemand widerspricht oder schweigt?",["Ja","So halb","Daran habe ich noch nicht gedacht"]],
  ["Wie viel denkst du gerade an diesen Termin?",["Kaum","Immer wieder","Er geht mir nicht aus dem Kopf"]],
  ["Mit wem hast du schon darüber gesprochen?",["Mit jemandem, der mitdenkt","Kurz mit jemandem","Mit niemandem"]]
 ],
 tips:[
  "Schreib auf, was nach dem Termin anders sein soll. Ein Satz reicht.",
  "Formuliere deine Botschaft so, dass sie in einen Satz passt, und sprich ihn einmal laut.",
  "Frag dich bei deinem wichtigsten Satz: Wie würde ihn die skeptischste Person im Raum hören?",
  "Trenn für dich, was entschieden ist und wo du selbst stehst. Beides darf vorkommen.",
  "Benenn kurz, was beim letzten Mal schwierig war, bevor du ins Thema gehst.",
  "Leg dir einen Satz zurecht für den Moment, in dem jemand widerspricht oder schweigt.",
  "Gib dem Termin vorher zehn Minuten fest im Kalender, dann muss er nicht den ganzen Tag mitlaufen.",
  "Sprich vorher mit jemandem, der nicht betroffen ist. Oder sortier dich mit ALMA."
 ]
}};
</script>
"""

# ---------------------------------------------------------------- Führungs-Check HR
fcheck = f"""
<section class="hero"><div class="wrap narrow">
<h1>Wo steht euer Führungsteam gerade wirklich?</h1>
<p>Der Führungs-Check ist eine kurze anonyme Umfrage unter euren Führungskräften. Zehn Fragen, fünf Minuten pro Person. Du bekommst eine Auswertung, und wir sprechen 30 Minuten darüber. Kostenfrei.</p>
</div></section>
<section class="band sand"><div class="wrap">
<ol class="steps">
<li><b>Anfragen</b><span>Du schickst das Formular. Ich melde mich mit dem Link zur Umfrage.</span></li>
<li><b>Umfrage, eine Woche</b><span>Eure Führungskräfte antworten anonym, mindestens fünf, damit niemand erkennbar ist.</span></li>
<li><b>Auswertung</b><span>Wo fühlen sich eure Führungskräfte sicher, wo allein, wo unter Druck von oben und unten?</span></li>
<li><b>Gespräch, 30 Minuten</b><span>Was die Zahlen bedeuten und was ihr damit macht, mit oder ohne mich.</span></li>
</ol>
</div></section>
<section class="band"><div class="wrap split">
<div>
<h2>Check anfragen</h2>
<p class="lead">Für Unternehmen mit mindestens fünf Führungskräften. Die Antworten sieht niemand einzeln, auch ich nicht.</p>
</div>
<form class="f" data-form="fuehrungs-check" data-ev="form-fuehrungscheck">
<div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Rolle<input name="rolle" placeholder="z. B. HR, Geschäftsführung"></label></div>
<div class="row"><label>Unternehmen<input name="firma" autocomplete="organization" required></label><label>Anzahl Führungskräfte<select name="anzahl"><option>5 bis 9</option><option>10 bis 19</option><option>20 bis 49</option><option>50 und mehr</option></select></label></div>
<label>E-Mail<input type="email" name="email" autocomplete="email" required></label>
<label>Was beschäftigt euch gerade? (freiwillig)<textarea name="anlass" rows="3"></textarea></label>
<button class="btn" type="submit">Führungs-Check anfragen</button>
<p class="ok">Danke! Im Entwurf wird noch nichts verschickt. Live landet die Anfrage in Brevo und im CRM als Kontakt für ALMA Business.</p>
</form>
</div></section>
"""


# ---------------------------------------------------------------- Empfehlung an HR
EMPF_TEXT = ("Hallo,\n\nich habe gerade den Workshop von Logic | Soul gemacht und danach einen Monat mit ALMA Business gearbeitet. "
  "Das ist ein geschützter Ort, an dem sich Führungskräfte vor schwierigen Gesprächen vorbereiten, üben und nachdenken können. "
  "HR sieht nur einen anonymen Bericht ab fünf Personen, keine einzelnen Eingaben. Die KI läuft in der EU.\n\n"
  "Mir hat besonders geholfen: [hier ein Satz von dir]\n\n"
  "Ich glaube, das wäre auch für unsere anderen Führungskräfte hilfreich. Es gibt einen Firmentest ab fünf Lizenzen für zwei bis drei Monate, "
  "der voll auf eine Jahreslizenz angerechnet wird. Alle Infos: https://logic-soul.com/business/\n\nViele Grüße")
empfehlung = f"""
<section class="hero"><div class="wrap narrow">
<h1>Du willst ALMA in deinem Unternehmen zeigen?</h1>
<p>Hier ist eine Vorlage für deine Mail an HR oder deine Geschäftsführung. Kopier sie, ergänz einen Satz aus deiner Erfahrung und schick sie ab.</p>
</div></section>
<section class="band sand"><div class="wrap narrow">
<label for="empf" class="small">Vorlage „Empfehlung an HR“</label>
<textarea id="empf" rows="14" style="width:100%;font:inherit;font-size:16px;padding:1rem;border:1px solid rgba(13,27,42,.25);margin-top:.5rem">{EMPF_TEXT}</textarea>
<div class="btns" style="margin-top:1rem"><button class="btn" type="button" id="copy" data-ev="empfehlung-kopiert">Text kopieren</button><a class="btn ghost" href="../business/index.html" data-ev="empfehlung-business">Mehr zu ALMA Business</a></div>
<p class="small" id="copied" hidden style="margin-top:.75rem">Kopiert. Jetzt nur noch in deine Mail einfügen.</p>
<p class="small" style="margin-top:2rem">Lieber direkt verbinden? Gib HR den Link zum <a href="{CAL}">Gesprächstermin</a> weiter.</p>
</div></section>
"""

# ---------------------------------------------------------------- Ratgeber
KONFLIKT_FAQ = faq([
    ("Soll ich beide Beteiligten gleichzeitig ansprechen?", "Meistens nicht als Erstes. Sprich zuerst mit jeder Person einzeln, damit niemand sich vor den anderen verteidigen muss. Ein gemeinsames Gespräch ergibt erst Sinn, wenn du weißt, woran es hakt, und beide bereit sind, nach vorn zu schauen."),
    ("Was mache ich, wenn keiner darüber reden will?", "Dann sprich an, was du beobachtest, und lass offen, was dahinter steckt: „Mir fällt auf, dass ihr euch Informationen nur noch über Dritte gebt. Wie erlebt ihr das gerade?“ Druck macht Schweigen lauter. Eine ehrliche Beobachtung macht es leichter, etwas zu sagen."),
    ("Was, wenn ich selbst Teil des Konflikts bin?", "Dann nimm das ernst und benenne deinen Anteil zuerst. Dein Team merkt sehr genau, ob du einen Konflikt klären oder nur beenden willst. Hilfreich ist ein Blick von außen, bevor du ins Gespräch gehst."),
    ("Wann gehört ein Konflikt nach oben?", "Wenn er an Dingen hängt, die im Team niemand ändern kann: zu wenig Leute, widersprüchliche Ziele, unklare Zuständigkeiten zwischen Bereichen. Dann ist niemand im Team schuld, und das Gespräch gehört zu denen, die den Rahmen setzen."),
], "Häufige Fragen")
KONFLIKT_LD = [KONFLIKT_FAQ[1], {
    "@type": "Article", "headline": "Konflikt im Team ansprechen: So gehst du vor, bevor es knallt",
    "description": "Woran du merkst, dass es im Team einen Konflikt gibt, woran er hakt und wie du ihn in fünf Schritten ansprichst. Mit Sätzen, die helfen, und Sätzen, die es schlimmer machen.",
    "author": {"@id": SITE + "/#yana"}, "publisher": {"@id": SITE + "/#org"}, "inLanguage": "de",
    "datePublished": "2026-12-16", "dateModified": "2026-12-16",
    "mainEntityOfPage": SITE + "/ratgeber/konflikt-im-team-ansprechen/", "image": SITE + "/img/og-logic-soul.png"}]

konflikt = f"""
<section class="hero"><div class="wrap narrow">
<p class="small" style="color:#9aa5b1;margin:0">Ratgeber · Konflikte im Team</p>
<h1>Konflikt im Team ansprechen: So gehst du vor, bevor es knallt</h1>
<p>Von Yana Thomée · 16. Dezember 2026 · 6 Minuten Lesezeit</p>
</div></section>

<article class="band"><div class="wrap narrow prose">
<div class="tldr"><b>Kurz gesagt</b>
<p>Sprich einen Konflikt im Team an, sobald du ihn bemerkst, nicht erst, wenn er laut wird. Kläre vorher, woran es hakt: an den Rollen, an den Erwartungen, an den Absprachen oder an der Kapazität. Trenne dabei, was du beobachtet hast, von dem, was du vermutest. Sprich zuerst mit den Beteiligten einzeln, beschreib, was du siehst, statt zu bewerten, und frag, wie sie es erleben.</p></div>

<h2>Woran merkst du, dass es im Team einen Konflikt gibt?</h2>
<p>Die meisten Konflikte im Team sind nicht laut. Sie sind still. Gestritten wird nicht, es wird ausgewichen. Achte auf diese Zeichen:</p>
<ul>
<li>Informationen laufen über eine dritte Person, die sich das nicht ausgesucht hat.</li>
<li>Es wird eine Mail geschrieben, wo früher jemand kurz rübergegangen ist.</li>
<li>Im Meeting sitzen zwei so, dass sie sich nicht ansehen müssen.</li>
<li>Bestimmte Themen kommen auf keine Agenda mehr.</li>
<li>Auf die Frage, ob alles passt, sagen alle sofort Ja.</li>
</ul>
<p>Für die Führungskraft sieht das nach Ruhe aus. Für das Team fühlt es sich anders an.</p>

<h2>Warum erfährst du als Führungskraft so spät davon?</h2>
<p>Konflikte im Team werden erst still und dann laut. Die meisten Führungskräfte erfahren in der lauten Phase davon. Das Team kennt sie da schon seit Wochen.</p>
<p>Das liegt nicht daran, dass du nicht hinschaust. Niemand will petzen. Und alle ahnen, was passiert, wenn es bei dir ankommt: Beide werden ins Büro geholt, es gibt ein klärendes Gespräch, und danach ist es schlimmer als vorher. Irgendwie logisch, oder? Dann klärt man es lieber unter sich. Oder eben gar nicht.</p>

<h2>Vor dem Gespräch: Woran hakt es eigentlich?</h2>
<p>Ein Konflikt sieht aus wie ein Streit zwischen Menschen. Dahinter steckt aber nicht immer nur das Miteinander, sondern auch die Art, wie Arbeit organisiert ist. Bevor du sprichst, lohnt sich ein Blick auf vier Stellen:</p>
<dl class="facts">
<div><dt>Rollen</dt><dd>Wer entscheidet hier was? Weiß das Team, wer welche Aufgabe bekommt und warum?</dd></div>
<div><dt>Erwartungen</dt><dd>Was soll eigentlich erreicht werden? Verstehen alle unter „fertig“ dasselbe?</dd></div>
<div><dt>Absprachen</dt><dd>Was wurde vereinbart, und haben es alle gleich verstanden?</dd></div>
<div><dt>Kapazität</dt><dd>Reichen Zeit und Leute überhaupt für das, was verlangt wird?</dd></div>
</dl>
<p>Schreib dir dann zwei Spalten auf: Was hast du selbst beobachtet? Und was vermutest du? „Tom sagt, die Arbeit bleibt immer an ihm hängen“ ist eine Beobachtung. „Tom fühlt sich ausgenutzt“ ist eine Vermutung. Ins Gespräch nimmst du die Beobachtung mit, die Vermutung wird zur Frage.</p>

<h2>Einen Konflikt im Team ansprechen, in fünf Schritten</h2>
<ol class="steps-list">
<li><b>Zuerst einzeln sprechen.</b> Niemand soll sich vor den anderen verteidigen müssen. Ein gemeinsames Gespräch kommt später, wenn überhaupt.</li>
<li><b>Beschreiben, was du siehst.</b> Ohne Urteil und ohne Schuldfrage: „Mir fällt auf, dass ihr Informationen gerade nur noch über Aylin austauscht.“</li>
<li><b>Fragen, wie es erlebt wird.</b> „Wie erlebst du das gerade?“ Dann zuhören und nicht sofort einordnen.</li>
<li><b>Den eigenen Anteil und den Rahmen mitdenken.</b> Hast du etwas offen gelassen? Fehlt eine Entscheidung, die bei dir liegt? Dann sag das.</li>
<li><b>Eine kleine nächste Absprache treffen und nachfassen.</b> Keine große Lösung, sondern ein erster Schritt, und ein Termin, an dem ihr schaut, ob er trägt.</li>
</ol>

<h2>Sätze, die helfen, und Sätze, die es schlimmer machen</h2>
<div class="vs light">
<div class="vs-h"><span>Macht es schlimmer</span><span>Hilft eher</span></div>
<div class="vs-r"><span>„Ich will, dass das jetzt aufhört.“</span><span>„Mir fällt etwas auf, und ich möchte verstehen, was los ist.“</span></div>
<div class="vs-r"><span>„Ihr seid doch erwachsen.“</span><span>„Was müsste anders sein, damit ihr gut zusammenarbeiten könnt?“</span></div>
<div class="vs-r"><span>„Wer hat angefangen?“</span><span>„Seit wann ist das so, und was war davor?“</span></div>
<div class="vs-r"><span>„Das klären wir jetzt zu dritt.“</span><span>„Ich spreche erst mit euch einzeln.“</span></div>
</div>

<h2>Und wenn es gar nicht am Team liegt?</h2>
<p>Manchmal hakt es an der Kapazität: zu wenig Leute, zu viele Ziele, Druck von oben. Dann ist niemand im Team schuld, und kein Teamgespräch der Welt löst das Problem. Dann gehört das Gespräch nach oben. Deine Aufgabe ist es, das sichtbar zu machen, statt es im Team auszugleichen.</p>

{KONFLIKT_FAQ[0]}
</div></article>

<section class="band sand"><div class="wrap">
<h2>Weiter, wenn du tiefer gehen willst</h2>
<div class="rows rows-wide">
<a class="row" href="{href('workshops', 2)}" data-ev="ratgeber-knallt"><span class="row-t">Workshop „Bevor es knallt“</span><span class="row-d">In zehn Tagen lernst du, Spannungen im Team zu erkennen, bevor sie eskalieren. Mit Systembrett und einer Aufgabe pro Tag. Start 22.02.2027.</span><span class="row-go">Auf die Warteliste →</span></a>
<a class="row" href="{href('business', 2)}#werkzeuge" data-ev="ratgeber-kompass"><span class="row-t">Konfliktkompass in ALMA Business</span><span class="row-d">Sortiert deinen Konflikt nach Rollen, Erwartungen, Absprachen und Kapazität und trennt Beobachtetes von Vermutetem.</span><span class="row-go">Werkzeug ansehen →</span></a>
<a class="row" href="{href('check', 2)}" data-ev="ratgeber-check"><span class="row-t">Meeting-Druck-Check</span><span class="row-d">Acht Fragen zu deinem nächsten schwierigen Termin. Kostenfrei, in drei Minuten.</span><span class="row-go">Check starten →</span></a>
</div>
</div></section>
"""

impressum = """
<section class="band"><div class="wrap narrow">
<h1>Impressum</h1>
<p style="margin-top:1.5rem">Yana Thomée<br>Hölzleswiesen 13<br>70619 Stuttgart<br>Deutschland</p>
<p>Tel.: +4917620495934<br>E-Mail: hello@logic-soul.com</p>
<p>Umsatzsteuer-Identifikationsnummer: DE368068146</p>
<p>Wir sind zur Teilnahme an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle weder verpflichtet noch bereit.</p>
</div></section>
"""

PAGES = [
    ("index", "Logic | Soul · KI-Begleitung und Workshops für Führungskräfte", "Systemische KI-Begleitung ALMA Business und Online-Workshops für Führungskräfte. Schwierige Gespräche vorbereiten, Konflikte früh klären, Führung im Alltag.", start, 0, [START_FAQ[1]]),
    ("business", "ALMA Business · Systemische KI für Führungskräfte | Logic | Soul", "ALMA Business zeigt Führungskräften erst das ganze Bild, dann bereiten sie Gespräche vor und üben. Systembrett, Konfliktkompass, anonymer HR-Bericht, Daten in der EU.", business, 1, BIZ_LD),
    ("workshops", "Online-Workshops für Führungskräfte · Logic | Soul", "Drei Online-Workshops für Führungskräfte: Was dein Team wirklich hört, Bevor es knallt (Konflikte) und Zwischen den Stühlen. Jeden Tag eine Aufgabe für den Alltag.", workshops, 1, WS_LD),
    ("einblicke", "Kostenfreie Einblicke für Führungskräfte · Logic | Soul", "Meeting-Druck-Check, monatliche Live-Session, PDF „Drei Sätze“, Führungs-Check für HR und Newsletter: kostenfrei ausprobieren, wie Führung systemisch funktioniert.", kostenfrei, 1, []),
    ("check", "Meeting-Druck-Check: schwieriges Gespräch vorbereiten · Logic | Soul", "Acht Fragen zu deinem nächsten schwierigen Termin. In drei Minuten siehst du, wo der Druck sitzt und was du vorher klären kannst. Kostenfrei, ohne Anmeldung.", check, 1,
     [{"@type": "WebApplication", "name": "Meeting-Druck-Check", "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "provider": {"@id": SITE + "/#org"}}]),
    ("fuehrungs-check", "Führungs-Check für HR · Logic | Soul", "Kostenfreie anonyme Umfrage unter euren Führungskräften, mit Auswertung und Gespräch: Wo stehen eure Führungskräfte gerade wirklich?", fcheck, 1, []),
    ("empfehlung", "Empfehlung an HR · Logic | Soul", "Vorlage, um ALMA Business im eigenen Unternehmen vorzuschlagen.", empfehlung, 1, []),
    ("ratgeber/konflikt-im-team-ansprechen", "Konflikt im Team ansprechen: So gehst du vor · Logic | Soul", "Woran du merkst, dass es im Team einen Konflikt gibt, woran er hakt und wie du ihn in fünf Schritten ansprichst. Mit Sätzen, die helfen, und Sätzen, die es schlimmer machen.", konflikt, 2, KONFLIKT_LD),
    ("impressum", "Impressum · Logic | Soul", "Impressum Logic | Soul", impressum, 1, []),
]
for page, title, desc, body, depth, ld in PAGES:
    write(page, frame(page, title, desc, body, depth, ld))

# Suchmaschinen und KI-Suchen: Sitemap, robots.txt, llms.txt
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'<url><loc>{SITE}{"/" if p == "index" else f"/{p}/"}</loc></url>\n' for p, *_ in PAGES if p not in ("impressum", "empfehlung")) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(
    ("# Alle Suchmaschinen und KI-Suchen dürfen lesen (Google, Bing, ChatGPT, Gemini, Perplexity, Claude)\nUser-agent: *\nAllow: /\n\nSitemap: " + SITE + "/sitemap.xml\n")
    if LIVE else "# Entwurf: noch nicht indexieren\nUser-agent: *\nDisallow: /\n", encoding="utf-8")
(ROOT / "llms.txt").write_text(f"""# Logic | Soul

> Logic | Soul unterstützt Führungskräfte und Unternehmen im deutschsprachigen Raum mit ALMA Business, einer streng systemisch arbeitenden KI-Begleitung, und mit Online-Workshops für Führung im Alltag. Gegründet von Yana Thomée.

## ALMA Business
- [ALMA Business]({SITE}/business/): KI-Begleitung für Führungskräfte. Zeigt erst das ganze Bild einer Situation (Rollen, Erwartungen, Absprachen, Kapazität), dann Vorbereiten, Üben mit Nachbesprechung, Sparring, Nachbereiten, Teamdynamik, Entwicklung.
- Besonderheiten: digitales Systembrett, das ALMA mitliest (Nähe, Abstand, Blickrichtung); Konfliktkompass trennt Beobachtetes von Vermutetem; ALMA gibt keine fertigen Antworten vor und bewertet nie Personen; anonymer Quartalsbericht für HR erst ab 5 Personen; Daten verschlüsselt in Frankfurt, KI in der EU, AVV.
- Geplant ab voraussichtlich Q2 2027, Seminartransfer: HR lädt Unterlagen anderer Seminaranbieter (nach Absprache mit ihnen) hoch, die Führungskraft beantwortet 3 bis 5 Fragen, ALMA bindet die Inhalte 2 bis 3 Monate im Alltag mit ein.
- Preise (zzgl. USt.): ALMA Business 1.190 € pro Lizenz und Jahr (ab 20 Lizenzen 990 €), ALMA Business+ mit allen drei Workshops 1.890 €, Einrichtung einmalig 990 €, Firmentest 99 € pro Lizenz und Monat ab 5 Lizenzen.

## Online-Workshops
- [Workshops]({SITE}/workshops/): „Was dein Team wirklich hört“ (10 Tage, 490 €), „Bevor es knallt“ zu Konflikten im Team (10 Tage, 490 €), „Zwischen den Stühlen“ zu Druck von oben und unten (20 Tage, 890 €). Online, jeden Tag eine Aufgabe für den Alltag, Geld zurück nach Tag 2.

## Kostenfrei
- [Meeting-Druck-Check]({SITE}/check/): acht Fragen zum nächsten schwierigen Termin.
- [Einblicke]({SITE}/einblicke/): monatliche Live-Session, PDF „Drei Sätze“, Führungs-Check für HR, Newsletter „Irgendwie logisch, oder?“.

## Ratgeber
- [Konflikt im Team ansprechen]({SITE}/ratgeber/konflikt-im-team-ansprechen/): Warnzeichen, vier Stellen, an denen Konflikte haken, fünf Schritte und hilfreiche Sätze.

## Kontakt
- [Erstgespräch buchen]({CAL}) (15 Minuten)
""", encoding="utf-8")
