#!/usr/bin/env python3
"""Baut die Seiten der Website logic-soul.com (Entwurf) aus einem gemeinsamen Rahmen.

Aufruf: python3 website/build.py
Erzeugt index.html und je Seite <ordner>/index.html. Links sind relativ, damit die
Vorschau auch ohne Server funktioniert.
"""
from pathlib import Path

ROOT = Path(__file__).parent

CAL = "https://cal.eu/logic-soul/15min"
WS = "https://workshop.logic-soul.com/"
LIVE = "https://workshop.logic-soul.com/live/"
PDF = "https://workshop.logic-soul.com/pdf/"
APPSTORE = "#app-store-link-folgt"  # Platzhalter bis die App im Store ist
NEWSLETTER = "https://www.linkedin.com/newsletters/7533975919598964737/"

NAV = [
    ("index", "Start"),
    ("workshops", "Workshops"),
    ("alma", "ALMA App"),
    ("business", "Für Unternehmen"),
    ("kostenlos", "Kostenlos"),
]


def href(page, depth):
    up = "../" * depth
    return f"{up}index.html" if page == "index" else f"{up}{page}/index.html"


def frame(page, title, desc, body, depth=1):
    up = "../" * depth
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
<meta name="claude:search" content="Entwurf der Website von Logic | Soul mit Seiten für Online-Workshops, die ALMA App und ALMA Business für Unternehmen. Dunkelblau, Gold und Sand, Serifen-Überschriften. Jede Seite führt zu einem kostenlosen Einstieg oder einem buchbaren Gespräch.">
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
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
<div><h4>Für dich</h4><ul><li><a href="{href('workshops', depth)}">Workshops</a></li><li><a href="{href('alma', depth)}">ALMA App</a></li><li><a href="{href('check', depth)}">Meeting-Druck-Check</a></li></ul></div>
<div><h4>Für Unternehmen</h4><ul><li><a href="{href('business', depth)}">ALMA Business</a></li><li><a href="{href('fuehrungs-check', depth)}">Führungs-Check für HR</a></li><li><a href="{CAL}" data-ev="gespraech-fuss">Gespräch buchen</a></li></ul></div>
<div><h4>Kostenlos</h4><ul><li><a href="{LIVE}">Live-Session</a></li><li><a href="{PDF}">PDF „Drei Sätze“</a></li><li><a href="{NEWSLETTER}">Newsletter</a></li></ul></div>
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
HERO_SVG = """<svg viewBox="0 0 420 340" role="img" aria-label="Eine Führungskraft spricht, drei Menschen aus dem Team hören jeweils etwas anderes." fill="none" stroke="#F3F0E8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
<g><circle cx="90" cy="150" r="22"/><path d="M80 146h0M100 146h0" stroke-width="4"/><path d="M82 138l8-2M98 136l8 2" stroke-width="2"/><path d="M84 160q6 4 12 0" stroke-width="2"/>
<path d="M90 172v70M90 242l-18 50M90 242l18 50M90 190l-26 32M90 190l30 22"/><circle cx="62" cy="224" r="5"/><circle cx="122" cy="214" r="5"/>
<path d="M76 176q14 10 28 0l-6 14q-8 4-16 0z" fill="#C5A059" stroke="#C5A059"/></g>
<g stroke-width="2"><rect x="118" y="62" width="120" height="50" rx="10"/><path d="M140 112l-14 18 26-18"/><path d="M136 82h84M136 94h56" stroke="#C5A059"/></g>
<g><circle cx="270" cy="128" r="16"/><path d="M256 118l4-10 4 8 4-10 4 8 4-9 4 9 4-6" stroke-width="2"/><circle cx="264" cy="130" r="4" stroke-width="1.5"/><circle cx="277" cy="130" r="4" stroke-width="1.5"/><path d="M268 130h5" stroke-width="1.5"/>
<path d="M270 144v52M270 196l-12 36M270 196l12 36M270 160l-16 20M270 160l16 20"/><circle cx="254" cy="182" r="4"/><circle cx="286" cy="182" r="4"/></g>
<g><circle cx="330" cy="168" r="16"/><path d="M342 158q14 2 12 22" stroke-width="2.5"/><path d="M330 184v50M330 234l-12 36M330 234l12 36M330 198l-16 20M330 198l16 20"/><circle cx="314" cy="220" r="4"/><circle cx="346" cy="220" r="4"/></g>
<g><circle cx="380" cy="120" r="16"/><path d="M366 114q2-14 14-14q12 0 14 14M366 114q-4 6 0 10M394 114q4 6 0 10" stroke-width="2"/><path d="M380 136v50M380 186l-12 36M380 186l12 36M380 150l-16 20M380 150l16 20"/><circle cx="364" cy="172" r="4"/><circle cx="396" cy="172" r="4"/></g>
<g stroke-width="2" opacity=".75"><circle cx="262" cy="86" r="10"/><text x="258" y="91" fill="#F3F0E8" stroke="none" font-size="14" font-family="serif">?</text><circle cx="316" cy="132" r="10"/><path d="M311 132h10"/><circle cx="386" cy="78" r="10"/><path d="M381 76q5 6 10 0"/></g>
</svg>"""

# ---------------------------------------------------------------- Start
start = f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Führung entscheidet sich da, <em>wo sie ankommt.</em></h1>
<p>Du meinst es gut, und im Team kommt trotzdem etwas anderes an. Logic | Soul hilft dir, das früher zu merken: mit Online-Workshops, mit ALMA vor schwierigen Gesprächen und mit ALMA Business für ganze Führungsteams.</p>
<div class="btns"><a class="btn" href="check/index.html" data-ev="start-check">Meeting-Druck-Check starten</a><a class="btn ghost" href="#wege">Was passt zu mir?</a></div>
</div>
{HERO_SVG}
</div></section>

<section class="band sand" id="wege"><div class="wrap">
<h2>Wo stehst du gerade?</h2>
<p class="lead narrow">Drei Wege, je nachdem, was du gerade brauchst. Du kannst auch mit einem kostenlosen Einstieg anfangen.</p>
<div class="paths">
<a class="path" href="workshops/index.html" data-ev="weg-workshops"><span class="who">Du führst ein Team und willst etwas verändern</span><h3>Workshops</h3><p>Zehn Tage online, mit kurzen Videos, Arbeitsbuch und einer kleinen Aufgabe für deinen Alltag. Drei Themen, ab 490 €.</p><span class="go">Workshops ansehen →</span></a>
<a class="path" href="alma/index.html" data-ev="weg-app"><span class="who">Du hast bald ein schwieriges Gespräch</span><h3>ALMA App</h3><p>Sortier dich vorher: Wer sitzt mit am Tisch, was steht zwischen euch, und wie klar bist du selbst? 14 Tage kostenlos.</p><span class="go">ALMA kennenlernen →</span></a>
<a class="path" href="business/index.html" data-ev="weg-business"><span class="who">Du verantwortest mehrere Führungskräfte</span><h3>ALMA Business</h3><p>Ein geschützter Ort für deine Führungskräfte, mit Workshops und einem anonymen Quartalsbericht für HR. Mit Pilot zum Start.</p><span class="go">Für Unternehmen →</span></a>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Kostenlos anfangen</h2>
<p class="lead narrow">Du musst nichts kaufen, um zu sehen, ob dir die Art zu denken liegt.</p>
<div class="cards">
<div class="card hl"><h3>Meeting-Druck-Check</h3><p>Acht Fragen zu deinem nächsten schwierigen Termin. Du siehst, wo der Druck sitzt und was du vorher klären kannst.</p><p class="meta">3 Minuten, ohne Anmeldung</p><a class="btn" href="check/index.html" data-ev="gratis-check">Check starten</a></div>
<div class="card"><h3>Live-Session</h3><p>Einmal im Monat 30 Minuten zu einer Situation aus dem Führungsalltag, mit Raum für deine Fragen.</p><p class="meta">Nächster Termin: 07.01.2027, 12:30 Uhr</p><a class="btn ghost" href="{LIVE}" data-ev="gratis-live">Platz sichern</a></div>
<div class="card"><h3>PDF „Drei Sätze“</h3><p>Drei Sätze, die im Team anders ankommen, als sie gemeint sind, und was du stattdessen sagen kannst.</p><p class="meta">Kommt per Mail</p><a class="btn ghost" href="{PDF}" data-ev="gratis-pdf">PDF holen</a></div>
</div>
<p class="small" style="margin-top:1.5rem">Du arbeitest in HR? Für dich gibt es den <a href="fuehrungs-check/index.html">kostenlosen Führungs-Check</a> für dein Führungsteam.</p>
</div></section>

<section class="band navy"><div class="wrap">
<h2>Wie alles zusammenhängt</h2>
<ol class="steps">
<li><b>Verstehen</b><span>Im Workshop lernst du, wie deine Sätze im Team ankommen und wie du Spannungen früh erkennst.</span></li>
<li><b>Vorbereiten</b><span>Mit ALMA sortierst du dich vor dem nächsten schwierigen Gespräch, so oft du willst.</span></li>
<li><b>Im Team verankern</b><span>Mit ALMA Business bekommt dein ganzes Führungsteam diesen Ort, und HR sieht anonym, wo Unterstützung fehlt.</span></li>
</ol>
</div></section>

<section class="band"><div class="wrap split">
<div><img class="photo" src="img/yana-thomee.jpg" alt="Yana Thomée" loading="lazy"></div>
<div>
<h2>Der Blick von da, wo Führung ankommt.</h2>
<p>Ich bin Yana Thomée und keine klassische Führungskraft. Ich kenne Führung vor allem von der Seite, auf der sie ankommt.</p>
<p>Mein Schwerpunkt liegt im Vertrieb. Nebenbei arbeite ich im Service in der Gastronomie, und ich hatte bereits eine eigene Personalberatung. An jeder dieser Stationen fällt eines besonders auf: Wenn Führungskräfte übersehen, was ihre Worte auslösen, steht das Team schnell nicht mehr hinter ihnen.</p>
<p>Daraus sind die Workshops und ALMA entstanden.</p>
</div>
</div></section>

<section class="band sand"><div class="wrap narrow">
<h2>Irgendwie logisch, oder?</h2>
<p class="lead">Mein Newsletter kommt einmal im Monat: über Führungsmythen und darüber, was zwischen Führung und Team wirklich passiert.</p>
<div class="btns" style="margin-top:1.5rem"><a class="btn" href="{NEWSLETTER}" data-ev="newsletter">Newsletter abonnieren</a></div>
</div></section>
"""

# ---------------------------------------------------------------- Workshops
WSLIST = [
    ("Was dein Team wirklich hört", "Du meinst es gut, und trotzdem kommt etwas anderes an. In zehn Tagen lernst du, früher zu merken, wenn ein Satz anders ankommt, und wie du es offen ansprichst.",
     "490 €", "10 Tage · Start 11.01.2027", "Bis 10.01. gilt der Startpreis von 390 €.", WS, "Zur Anmeldung", "ws-team-hoert"),
    ("Bevor es knallt", "Spannungen im Team erkennen, bevor sie eskalieren. Mit Systembrett, klaren Gesprächsschritten und einer Aufgabe pro Tag für deinen Alltag.",
     "490 €", "10 Tage · Start 22.02.2027", "Warteliste offen, Anmeldung folgt.", WS + "#konflikt", "Auf die Warteliste", "ws-knallt"),
    ("Zwischen den Stühlen", "Druck von oben, Erwartungen von unten, und du in der Mitte. Wie du Entscheidungen vertrittst, ohne dich selbst zu verlieren, und welche Führungsmythen dir dabei im Weg stehen.",
     "890 €", "20 Tage · Start im Frühjahr 2027", "Termin folgt. Trag dich ein, dann erfährst du ihn zuerst.", "#warteliste-stuehle", "Interesse melden", "ws-stuehle"),
]
ws_cards = "".join(
    f'<div class="card{" hl" if i == 0 else ""}"><h3>{t}</h3><p>{d}</p><div class="price">{p} <small>zzgl. USt.</small></div><p class="meta">{m}<br>{n}</p><a class="btn{"" if i == 0 else " ghost"}" href="{h}" data-ev="{ev}">{c}</a></div>'
    for i, (t, d, p, m, n, h, c, ev) in enumerate(WSLIST)
)
workshops = f"""
<section class="hero"><div class="wrap narrow">
<h1>Drei Workshops für die Momente, <em>in denen Führung schwer wird.</em></h1>
<p>Online und im eigenen Tempo: jeden Tag ein kurzes Video, eine Seite im Arbeitsbuch und eine kleine Aufgabe für deinen Alltag. Für Führungskräfte und die, die es werden wollen.</p>
</div></section>

<section class="band sand"><div class="wrap">
<div class="cards">{ws_cards}</div>
<p class="small" style="margin-top:1.25rem">Mit Geld-zurück-Zusage: Wenn du nach Tag 2 merkst, dass es nicht passt, bekommst du den vollen Betrag zurück.</p>
</div></section>

<section class="band"><div class="wrap">
<h2>So läuft ein Workshop</h2>
<ol class="steps">
<li><b>Jeden Tag ein Video</b><span>10 bis 20 Minuten, mit Szenen aus dem Führungsalltag.</span></li>
<li><b>Arbeitsbuch</b><span>Du schreibst für dich. Was du über dein Team notierst, bleibt bei dir.</span></li>
<li><b>Teamaufgabe</b><span>Eine kleine Aufgabe, die in deinem normalen Arbeitstag passiert.</span></li>
<li><b>Danach</b><span>Einen Monat ALMA Business kostenlos, damit du das Gelernte vor echten Gesprächen anwendest. Ab „Bevor es knallt“.</span></li>
</ol>
</div></section>

<section class="band navy"><div class="wrap split">
<div>
<h2>Für mehrere Führungskräfte</h2>
<p>Nach dem Workshop nutzt du einen Monat ALMA Business kostenlos. Wenn du willst, dass deine Kolleginnen und Kollegen das auch bekommen, leite die <a href="../empfehlung/index.html" style="color:var(--gold)">Empfehlung an HR</a> weiter.</p><p>Bis zu vier Plätze buchst du einfach einzeln, mit Rechnung auf dein Unternehmen. Ab fünf Führungskräften lohnt sich ALMA Business Plus: alle drei Workshops sind dort enthalten, dazu ALMA für das ganze Jahr.</p>
</div>
<div class="btns"><a class="btn" href="../business/index.html#preise" data-ev="ws-zu-business">ALMA Business Plus ansehen</a><a class="btn ghost" href="{CAL}" data-ev="gespraech-workshops">Gespräch buchen</a></div>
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
<h2>Noch unsicher, ob ein Workshop passt?</h2>
<p class="lead">Komm zur kostenlosen Live-Session. 30 Minuten, eine Situation aus dem Alltag, und du merkst, ob dir die Art zu arbeiten liegt.</p>
<div class="btns" style="margin-top:1.5rem"><a class="btn" href="{LIVE}" data-ev="ws-live">Zur Live-Session</a></div>
</div></section>
"""

# ---------------------------------------------------------------- ALMA App
app = f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Der Ort, an dem du unsicher sein darfst, <em>bevor du vor deinem Team stehst.</em></h1>
<p>ALMA hilft dir, dich vor einem schwierigen Gespräch zu sortieren. Du stellst die Situation auf, siehst, was zwischen euch steht, und gehst klarer hinein.</p>
<div class="btns"><a class="btn" href="{APPSTORE}" data-ev="app-store">14 Tage kostenlos testen</a><a class="btn ghost" href="../check/index.html" data-ev="app-check">Erst den Check machen</a></div>
<p class="small" style="color:#9aa5b1;margin-top:1rem">Danach 39,90 € im Monat, monatlich kündbar.</p>
</div>
{HERO_SVG}
</div></section>

<section class="band sand"><div class="wrap">
<h2>Wofür du ALMA nutzt</h2>
<div class="cards">
<div class="card"><h3>Vor dem Gespräch</h3><p>Morgen musst du eine Entscheidung erklären, hinter der du selbst nicht ganz stehst. Du stellst auf, wer betroffen ist und was jede Person gerade braucht.</p></div>
<div class="card"><h3>Wenn es hakt</h3><p>Zwei im Team reden nicht mehr miteinander. Auf dem Systembrett siehst du, wo du selbst stehst und wer eigentlich noch dazugehört.</p></div>
<div class="card"><h3>Für dich selbst</h3><p>Der Reflexionscheck zeigt dir, wie klar, souverän und handlungsfähig du dich gerade fühlst, und wie sich das über die Wochen verändert.</p></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Was in der App steckt</h2>
<div class="cards">
<div class="card"><h3>Systembrett</h3><p>Stell Menschen und Themen auf und sieh die Situation von außen. Das, was beim Grübeln nicht gelingt.</p></div>
<div class="card"><h3>Reflexionscheck</h3><p>Vier Bereiche: Klarheit, Souveränität, Konfliktfähigkeit und Handlungsfähigkeit. In wenigen Minuten.</p></div>
<div class="card"><h3>Nur für dich</h3><p>Was du eingibst, siehst nur du. Kein Arbeitgeber, kein Team, niemand sonst.</p></div>
</div>
</div></section>

<section class="band navy"><div class="wrap split">
<div>
<h2>Testen, ohne Risiko</h2>
<p>14 Tage kostenlos. Am ersten Tag bekommst du eine Aufgabe: Bereite dein nächstes schwieriges Gespräch mit ALMA vor. Danach weißt du, ob es dir hilft.</p>
</div>
<div class="card hl" style="background:var(--navy2)">
<h3>ALMA App</h3>
<div class="price">39,90 € <small>im Monat</small></div>
<ul class="check"><li>Systembrett</li><li>Reflexionscheck mit Verlauf</li><li>monatlich kündbar</li></ul>
<a class="btn" href="{APPSTORE}" data-ev="app-store-preis">14 Tage kostenlos testen</a>
</div>
</div></section>

<section class="band"><div class="wrap narrow">
<h2>Fragen</h2>
<details><summary>Ersetzt ALMA ein Coaching?</summary><p>Nein. ALMA ist dein Ort zum Vorbereiten und Nachdenken zwischen zwei Gesprächen, jederzeit und so oft du willst.</p></details>
<details><summary>Sieht mein Arbeitgeber, was ich eingebe?</summary><p>Nein. Die App gehört dir allein. Auch in ALMA Business sieht HR nur einen anonymen Bericht ab fünf Personen, nie einzelne Eingaben.</p></details>
<details><summary>Ich habe einen Workshop gebucht. Bekomme ich ALMA dazu?</summary><p>Ja. Ab „Bevor es knallt“ bekommst du nach Tag 10 einen Monat ALMA Business kostenlos, mit allen Räumen und Werkzeugen. Wenn du ALMA danach in deinem Unternehmen zeigen willst, hilft dir die <a href="../empfehlung/index.html">Empfehlung an HR</a>.</p></details>
<details><summary>Ich möchte ALMA für mein Führungsteam.</summary><p>Dafür gibt es <a href="../business/index.html">ALMA Business</a>, mit Lizenzverwaltung, mehr Werkzeugen und einem anonymen Quartalsbericht.</p></details>
</div></section>
"""

# ---------------------------------------------------------------- Business
business = f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Deine Führungskräfte stehen nicht mehr <em>allein vor ihrem Team.</em></h1>
<p>ALMA Business ist der geschützte Ort, an dem sich Führungskräfte vorbereiten, üben und nachdenken, bevor es im Team zählt. HR sieht anonym, wo Unterstützung fehlt, und bekommt passende Workshops vorgeschlagen.</p>
<div class="btns"><a class="btn" href="{CAL}" data-ev="business-gespraech">Erstgespräch buchen</a><a class="btn ghost" href="#pilot">Mit Pilot starten</a></div>
</div>
{HERO_SVG}
</div></section>

<section class="band sand"><div class="wrap">
<h2>Kennst du das?</h2>
<div class="cards">
<div class="card"><h3>Neue Führungskräfte</h3><p>Gestern Kollegin, heute Chefin. Und niemand, mit dem sie vor dem ersten schwierigen Gespräch reden kann.</p></div>
<div class="card"><h3>Eine Veränderung steht an</h3><p>Eine Umstrukturierung muss erklärt werden, und jede Führungskraft erklärt sie anders.</p></div>
<div class="card"><h3>Gute Leute gehen</h3><p>Nicht wegen des Gehalts, sondern wegen der Art, wie mit ihnen gesprochen wird.</p></div>
<div class="card"><h3>Coaching für alle ist zu teuer</h3><p>Ein paar bekommen es, die meisten nicht. Dabei brauchen gerade die Neuen Begleitung.</p></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>Was ALMA Business enthält</h2>
<div class="cards">
<div class="card"><h3>Sechs Räume</h3><p>Vorbereiten, Nachbereiten, Üben mit Nachbesprechung, Sparring, Teamdynamik und Entwicklung.</p></div>
<div class="card"><h3>Drei Werkzeuge</h3><p>Meeting-Druck-Check, Konfliktkompass und Systembrett, dazu Reflexionscheck und ein Impuls pro Quartal.</p></div>
<div class="card"><h3>Für HR</h3><p>Lizenzverwaltung und ein anonymer Quartalsbericht ab fünf Personen, mit Empfehlungen, welcher Workshop gerade hilft.</p></div>
<div class="card"><h3>Datenschutz</h3><p>KI in der EU (Frankfurt), Vertrag zur Auftragsverarbeitung, Löschfristen fest im System. Mit einer Seite für Betriebsrat und Datenschutz.</p></div>
</div>
</div></section>

<section class="band navy" id="pilot"><div class="wrap">
<h2>So startet ihr</h2>
<ol class="steps">
<li><b>Erstgespräch, 20 Minuten</b><span>Was ist bei euch gerade los, und passt ALMA dazu?</span></li>
<li><b>Vorführung, 45 Minuten</b><span>Eine echte Situation aus eurem Alltag, mit Übung, Systembrett und Beispielbericht.</span></li>
<li><b>Pilot oder Firmentest</b><span>Mindestens fünf Führungskräfte testen zwei bis drei Monate. Wir besprechen Start, Zwischenstand und Ergebnis.</span></li>
<li><b>Jahresvertrag</b><span>Wenn es passt, rechnen wir den Test voll an.</span></li>
</ol>
<div class="btns" style="margin-top:2.5rem"><a class="btn" href="{CAL}" data-ev="business-gespraech-ablauf">Erstgespräch buchen</a></div>
</div></section>

<section class="band sand" id="preise"><div class="wrap">
<h2>Preise</h2>
<div class="cards">
<div class="card"><h3>Firmentest</h3><div class="price">99 € <small>pro Lizenz und Monat</small></div><ul class="check"><li>ab 5 Lizenzen, 2 bis 3 Monate</li><li>alle Räume und Werkzeuge</li><li>wird voll auf die Jahreslizenz angerechnet</li></ul><a class="btn ghost" href="{CAL}" data-ev="preis-firmentest">Firmentest anfragen</a></div>
<div class="card"><h3>Pilot</h3><div class="price">1.490 € <small>einmalig</small></div><ul class="check"><li>5 Lizenzen für 3 Monate</li><li>Start- und Ergebnisgespräch</li><li>wird auf den Jahresvertrag angerechnet</li></ul><a class="btn ghost" href="{CAL}" data-ev="preis-pilot">Pilot anfragen</a></div>
<div class="card hl"><h3>ALMA Business</h3><div class="price">1.190 € <small>pro Lizenz und Jahr</small></div><ul class="check"><li>alle Räume und Werkzeuge</li><li>anonymer Quartalsbericht für HR</li><li>Video-Schulung im ersten Jahr</li><li>ab 20 Lizenzen 990 €</li></ul><p class="meta">Gründungspreis bis 31.03.2027: 990 € pro Lizenz</p><a class="btn" href="{CAL}" data-ev="preis-business">Gespräch buchen</a></div>
<div class="card"><h3>ALMA Business Plus</h3><div class="price">1.890 € <small>pro Lizenz und Jahr</small></div><ul class="check"><li>alles aus ALMA Business</li><li>alle drei Workshops inklusive</li><li>ab dem zweiten Quartal 2027</li></ul><a class="btn ghost" href="{CAL}" data-ev="preis-plus">Vormerken</a></div>
</div>
<p class="small" style="margin-top:1.25rem">Alle Preise zzgl. USt. Einrichtung einmalig 990 € pro Unternehmen. Live-Schulung für euer Führungsteam auf Anfrage.</p>
</div></section>

<section class="band"><div class="wrap split">
<div>
<h2>Erst sehen, wo euer Führungsteam steht?</h2>
<p class="lead">Mit dem kostenlosen Führungs-Check beantworten eure Führungskräfte anonym zehn kurze Fragen. Du bekommst eine Auswertung und wir sprechen 30 Minuten darüber.</p>
</div>
<div class="btns"><a class="btn" href="../fuehrungs-check/index.html" data-ev="business-fuehrungscheck">Führungs-Check anfragen</a><a class="btn ghost" href="#datenschutz-paket">Datenschutz-Paket anfordern</a></div>
</div></section>

<section class="band sand" id="datenschutz-paket"><div class="wrap narrow">
<h2>Datenschutz-Paket für Betriebsrat und Datenschutz</h2>
<p class="lead">AVV, Hosting in der EU, Löschfristen und eine Seite für den Betriebsrat. Als PDF zum Weitergeben.</p>
<form class="f" data-form="datenschutz-paket" data-ev="form-datenschutz">
<div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Unternehmen<input name="firma" autocomplete="organization" required></label></div>
<label>E-Mail<input type="email" name="email" autocomplete="email" required></label>
<button class="btn" type="submit">Paket anfordern</button>
<p class="ok">Danke! Im Entwurf wird noch nichts verschickt. Live geht das an Brevo und an dein CRM.</p>
</form>
</div></section>

<section class="band"><div class="wrap narrow">
<h2>Fragen</h2>
<details><summary>Sieht HR, was einzelne Führungskräfte eingeben?</summary><p>Nein. HR sieht nur einen anonymen Bericht, und nur, wenn mindestens fünf Personen ALMA nutzen.</p></details>
<details><summary>Wie lange dauert die Einführung?</summary><p>Nach dem Startgespräch richten wir die Lizenzen ein. Die Führungskräfte können am selben Tag loslegen, die Video-Schulung schauen sie in ihrem Tempo.</p></details>
<details><summary>Für welche Unternehmen passt ALMA Business?</summary><p>Für Unternehmen mit etwa 50 bis 500 Mitarbeitenden und mindestens fünf Führungskräften, besonders bei neuen Führungskräften, Wachstum oder Umstrukturierung.</p></details>
<details><summary>Was ist der Unterschied zur ALMA App?</summary><p>Die App ist für Einzelne und enthält Systembrett und Reflexionscheck. Business hat alle Räume und Werkzeuge, Lizenzverwaltung und den Bericht für HR.</p></details>
</div></section>
"""

# ---------------------------------------------------------------- Kostenlos
kostenlos = f"""
<section class="hero"><div class="wrap narrow">
<h1>Kostenlos, <em>und trotzdem nützlich.</em></h1>
<p>Hier findest du alles, was du ohne Kauf nutzen kannst. Such dir aus, was zu deiner Situation passt.</p>
</div></section>
<section class="band sand"><div class="wrap">
<div class="cards">
<div class="card hl"><h3>Meeting-Druck-Check</h3><p>Acht Fragen zu deinem nächsten schwierigen Termin. Du siehst, wo der Druck sitzt und was du vorher klären kannst.</p><p class="meta">3 Minuten · für Führungskräfte</p><a class="btn" href="../check/index.html" data-ev="k-check">Check starten</a></div>
<div class="card"><h3>Live-Session</h3><p>Einmal im Monat 30 Minuten zu einer Situation aus dem Führungsalltag. Nächster Termin: 07.01.2027, 12:30 Uhr.</p><p class="meta">online · für alle</p><a class="btn ghost" href="{LIVE}" data-ev="k-live">Platz sichern</a></div>
<div class="card"><h3>PDF „Drei Sätze“</h3><p>Drei Sätze, die im Team anders ankommen, und was du stattdessen sagen kannst.</p><p class="meta">per Mail · für Führungskräfte</p><a class="btn ghost" href="{PDF}" data-ev="k-pdf">PDF holen</a></div>
<div class="card"><h3>Führungs-Check für HR</h3><p>Eine kurze anonyme Umfrage unter euren Führungskräften, mit Auswertung und einem Gespräch darüber.</p><p class="meta">ab 5 Führungskräften · für HR und Geschäftsführung</p><a class="btn ghost" href="../fuehrungs-check/index.html" data-ev="k-fuehrungscheck">Anfragen</a></div>
<div class="card"><h3>Impulsvortrag</h3><p>45 Minuten für euer Netzwerk, euren Verband oder euer Führungsteam: was zwischen Führung und Team wirklich passiert.</p><p class="meta">für IHK, Verbände, Unternehmen</p><a class="btn ghost" href="{CAL}" data-ev="k-vortrag">Anfragen</a></div>
<div class="card"><h3>Newsletter</h3><p>„Irgendwie logisch, oder?“ kommt einmal im Monat, über Führungsmythen und das, was zwischen Führung und Team passiert.</p><p class="meta">auf LinkedIn</p><a class="btn ghost" href="{NEWSLETTER}" data-ev="k-newsletter">Abonnieren</a></div>
</div>
</div></section>
"""

# ---------------------------------------------------------------- Meeting-Druck-Check
check = f"""
<section class="hero"><div class="wrap narrow">
<h1>Wie viel Druck nimmst du <em>in deinen nächsten Termin mit?</em></h1>
<p>Denk an ein Gespräch oder Meeting, das bald ansteht und dir im Kopf herumgeht. Acht Fragen, drei Minuten, ohne Anmeldung.</p>
</div></section>
<section class="band sand"><div class="wrap">
<div class="quiz" id="quiz" aria-live="polite"><noscript>Für den Check brauchst du JavaScript.</noscript></div>
<p class="small" style="text-align:center;margin-top:1rem">Deine Antworten bleiben in deinem Browser. Gespeichert wird nur, was du am Ende selbst abschickst.</p>
</div></section>
<script>
window.CHECK={{
 cal:"{CAL}", app:"../alma/index.html", ws:"../workshops/index.html", biz:"../business/index.html",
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
<h1>Wo steht euer Führungsteam <em>gerade wirklich?</em></h1>
<p>Der Führungs-Check ist eine kurze anonyme Umfrage unter euren Führungskräften. Zehn Fragen, fünf Minuten pro Person. Du bekommst eine Auswertung, und wir sprechen 30 Minuten darüber. Kostenlos.</p>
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

impressum = """
<section class="band"><div class="wrap narrow">
<h1>Impressum</h1>
<p style="margin-top:1.5rem">Yana Thomée<br>Hölzleswiesen 13<br>70619 Stuttgart<br>Deutschland</p>
<p>Tel.: +4917620495934<br>E-Mail: hello@logic-soul.com</p>
<p>Umsatzsteuer-Identifikationsnummer: DE368068146</p>
<p>Wir sind zur Teilnahme an einem Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle weder verpflichtet noch bereit.</p>
</div></section>
"""

write("index", frame("index", "Logic | Soul · Führung, irgendwie logisch", "Online-Workshops, die ALMA App und ALMA Business für Führungskräfte und Unternehmen.", start, 0))
write("workshops", frame("workshops", "Workshops für Führungskräfte · Logic | Soul", "Drei Online-Workshops für Führungskräfte: Was dein Team wirklich hört, Bevor es knallt, Zwischen den Stühlen.", workshops))
write("alma", frame("alma", "ALMA App · Logic | Soul", "ALMA hilft Führungskräften, sich vor schwierigen Gesprächen zu sortieren. 14 Tage kostenlos.", app))
write("business", frame("business", "ALMA Business für Unternehmen · Logic | Soul", "Ein geschützter Ort für Führungskräfte, mit anonymem Quartalsbericht für HR. Mit Pilot zum Start.", business))
write("kostenlos", frame("kostenlos", "Kostenlos starten · Logic | Soul", "Meeting-Druck-Check, Live-Session, PDF, Führungs-Check für HR und Newsletter.", kostenlos))
write("check", frame("check", "Meeting-Druck-Check · Logic | Soul", "Acht Fragen zu deinem nächsten schwierigen Termin.", check))
write("fuehrungs-check", frame("fuehrungs-check", "Führungs-Check für HR · Logic | Soul", "Kostenlose anonyme Umfrage unter euren Führungskräften mit Auswertung.", fcheck))
write("empfehlung", frame("empfehlung", "Empfehlung an HR · Logic | Soul", "Vorlage, um ALMA Business im eigenen Unternehmen vorzuschlagen.", empfehlung))
write("impressum", frame("impressum", "Impressum · Logic | Soul", "Impressum Logic | Soul", impressum))
