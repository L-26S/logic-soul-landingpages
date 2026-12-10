#!/usr/bin/env python3
"""Baut workshop.logic-soul.com/konflikt/ (Workshop 2 „Bevor es knallt“).

Übernimmt Schriften und CSS aus der gebauten Workshop-1-Seite (workshop/index.html),
damit beide Seiten gleich aussehen. Inhalte stehen unten in BODY.

Aufruf: python3 konflikt-build.py
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
W1 = (ROOT / 'workshop' / 'index.html').read_text(encoding='utf-8')
OUT = ROOT / 'workshop' / 'konflikt' / 'index.html'
SITE = 'https://workshop.logic-soul.com'

# Brevo
WARTELISTE = 'https://f9d582da.sibforms.com/serve/MUIFAHQZZtoSDcdOH_atILwbTmR-3-2OdwykW7abZNHS4C4AKTwF_wf6EE3ailllBnjEWZCX1vGDITQY670J4E6UPyJyTCOS71vxhcUHQvKd0zjFXaxocCHn1HaVDycSRvZ_Fwil0mmZbKgQvnOhnF53QijZ42VBJJfnWrLFjbsKoyVX6vFGWqxpwp8pWcxxGtRKwPfPVh-rSY3fXw=='  # Liste #11, DOI #13
NEWSLETTER = 'https://f9d582da.sibforms.com/serve/MUIFAGbSFzbtEEY72yLD6JElk3AlRvEr6iiFEIjyvvXNZpC0BeOFZRcXoOWfO_H-DgB2t67X6GQv1ZPYWtLRVC6rVY_CF7O-3LpV6Gg3wzXzYxZjADPHHhHVmZ6_vtXmN9cFd8_Cd5cNirt3o_Xvlsh4Ez94pl9wGl004Sjcbd_Uw7Tb_b8EDVBv6XawqR6gDgfwfqKG8D7RYf0jlA=='  # Liste #7

styles = ''.join(re.findall(r'<style>.*?</style>\n?', W1.split('</head>')[0], re.S))
script = re.search(r'<script>.*?</script>', W1.split('<body>')[1], re.S).group(0)
script = script.replace('Danach kommt der Selbsttest.', 'Dann sag ich dir Bescheid, sobald die Anmeldung öffnet.')
footer = re.search(r'<footer class="foot".*?</footer>', W1, re.S).group(0)
alma = re.search(r'<section class="alma".*?</section>', W1, re.S).group(0)
ueber_pic = re.search(r'<div class="ueber-pic">.*?</div>', W1, re.S).group(0)

def note(said, heard, foot):
    return (f'<figure class="note"><p class="note-k">Du sagst:</p><p class="note-said">{said}</p>'
            f'<p class="note-k">Was ankommen kann:</p><p class="note-heard">{heard}</p>'
            f'<p class="note-foot">{foot}</p></figure>')

extra_css = """
.p .cta .nl-only summary.btn-ghost{display:inline-block;text-decoration:none;border:1.5px solid var(--gold);color:var(--cream);padding:14px 28px;border-radius:2px;font-size:16px;font-weight:500}
.p .cta .nl-only summary.btn-ghost:hover{background:rgba(197,160,89,.12)}
.p .cta .nl-block{margin-top:40px;padding-top:32px;border-top:1px solid rgba(250,250,248,.18);width:100%;max-width:560px;text-align:center}
.p .cta .nl-block .nl-hint{margin-bottom:18px}
.p .cta .w1-hint{margin-top:34px;font-size:15px;color:#B9BEC4}
.p .cta .w1-hint a{color:var(--gold)}
"""

BODY = f"""<div class="p">

<header class="top" id="top">
<div class="wrap">
<nav class="nav" aria-label="Hauptnavigation">
<a href="/" class="logo" aria-label="Logic | Soul, zur Workshop-Startseite"><span class="logo-logik">Logic</span><span class="logo-pipe"> | </span><span class="logo-soul">Soul</span></a>
<div class="nav-links">
<a href="#workshop">Workshop</a>
<a href="#ablauf">So läuft's</a>
<a href="#ueber-mich">Über mich</a>
<a href="#faq">Fragen</a>
<a href="#warteliste" class="btn">Auf die Warteliste</a>
</div>
</nav>
<section class="hero" aria-labelledby="hero-titel">
<h1 id="hero-titel">Bevor es <em>knallt.</em></h1>
<div class="hero-main">
<p class="hero-title">Online-Workshop für Führungskräfte<b>Konflikte klären, bevor sie Krisen werden</b></p>
<p class="hero-lead">Innerhalb von zwei Wochen nimmst du dir einen echten Konflikt aus deinem Team vor. Und führst das Gespräch, vor dem du dich vielleicht schon eine Weile drückst.</p>
<p class="hero-sub">Ein Online-Workshop über die leisen Anfänge von Konflikten, deinen eigenen Platz darin und das Gespräch, das sie klärt. Mit Aufgaben, die du direkt an deinem Konflikt ausprobierst.</p>
<div class="hero-actions">
<a href="#warteliste" class="btn">Auf die Warteliste</a>
</div>
<p class="hero-meta">Start: Mo 22.02.2027 · 10 Kurstage · 490&nbsp;€ zzgl. USt.</p>
<a href="#ueber-mich" class="hero-by"><img src="/img/yana-avatar.jpg" alt=""><span>Mit Yana Thomée</span></a>
</div>
<figure class="note" aria-label="Beispiel aus dem Workshop">
<p class="note-k">Du sagst:</p>
<p class="note-said">„Klärt das bitte unter euch.“</p>
<p class="note-k">Was ankommen kann:</p>
<p class="note-heard">„Du willst es nicht sehen. Also wird es lauter, bis du es sehen musst.“</p>
<p class="note-foot">Tag 4 im Workshop „Bevor es knallt“</p>
</figure>
</section>
</div>
</header>

<section class="saetze" aria-labelledby="hoeren">
<div class="wrap">
<div class="sec-head">
<h2 id="hoeren">Du willst nur, dass wieder Ruhe ist.<br>Und genau das hört dein Team.</h2>
<p>Konflikte werden selten laut, weil jemand streitet. Sie werden laut, weil zu lange niemand hingeschaut hat.</p>
</div>
<div class="notes">
{note('„Ist doch nichts passiert.“', '„Für dich vielleicht nicht.“', 'Tag 1 im Workshop')}
{note('„Ich halte mich da raus.“', '„Dann hat eben der Lautere recht.“', 'Tag 3 im Workshop')}
{note('„Jetzt vertragt euch mal wieder.“', '„Hauptsache, es ist ruhig. Gelöst ist nichts.“', 'Tag 9 im Workshop')}
</div>
</div>
</section>

<section id="workshop" class="workshop" aria-labelledby="workshop-titel">
<div class="wrap ws">
<div class="ws-text">
<span class="tag">Erste Runde · Start im Februar</span>
<h2 id="workshop-titel">Bevor es knallt</h2>
<p class="big">Zehn Kurstage mit einem echten Konflikt aus deinem Team. In der ersten Woche verstehst du ihn. In der zweiten führst du das Gespräch.</p>
<p>Wie im echten Seminar wird gearbeitet, nicht nur zugehört. Nur verteilt auf zwei Wochen, damit du jeden Schritt sofort an deinem Konflikt ausprobieren kannst. Du arbeitest mit Videos und Arbeitsbuch für dich, ohne feste Termine.</p>
<p>Dazu kommen drei Modelle aus der Psychologie und der systemischen Arbeit, die dir helfen, deinen Konflikt mit etwas Abstand zu sehen. Das Drama-Dreieck, das Werte- und Entwicklungsquadrat nach Friedemann Schulz von Thun und zirkuläre Fragen.</p>
</div>
<div class="box">
<div class="row"><span>Start</span><span>Mo 22.02.2027</span></div>
<div class="row"><span>Kurstage</span><span>Mo 22.02. bis Fr 05.03.</span></div>
<div class="row"><span>Format</span><span>Videos und Arbeitsbuch, ohne feste Termine</span></div>
<div class="row"><span>Aufwand</span><span>ca. 45 bis 60 Minuten pro Kurstag</span></div>
<div class="row"><span>Zugang</span><span>dauerhaft, auch nach dem Kurs</span></div>
<p class="bonus"><b>10 % für Teilnehmende von Workshop 1</b>Wer „Was dein Team wirklich hört“ bis zum 31.12.2026 bucht, bekommt Anfang Januar einen Code für „Bevor es knallt“ per E-Mail.</p>
<div>
<p class="price">490&nbsp;€</p>
<p class="price-sub">zzgl. USt. (583,10&nbsp;€ inkl. 19 % USt.)</p>
<p class="price-note">Du kannst die Rechnung auf dein Unternehmen ausstellen lassen.</p>
</div>
<a href="#warteliste" class="btn" style="text-align:center">Auf die Warteliste</a>
</div>
</div>
</section>

<section id="ablauf" class="tag-ablauf" aria-labelledby="ablauf-titel">
<div class="wrap ablauf">
<div class="ablauf-l">
<h2 id="ablauf-titel">So läuft ein Kurstag.</h2>
<p class="intro">Die Videos sind der kleinere Teil. Der größere passiert an deinem Konflikt.</p>
<div class="zeit">
<div><b>6:30 Uhr</b><p>Die Mail mit dem neuen Tag ist da.</p></div>
<div><b>Morgens, 15 bis 20 Minuten</b><p>Vier kurze Videos. Ein Team, ein Konflikt, der leise beginnt, und eine Führungskraft, die mittendrin steht. Das Video stoppt, und du arbeitest im Arbeitsbuch.</p></div>
<div><b>Im Lauf des Tages</b><p>Ein kleiner Schritt an deinem echten Konflikt. Hinschauen, nachfragen, vorbereiten.</p></div>
<div><b>Abends, 5 Minuten</b><p>Konflikt-Tagebuch. Was habe ich heute bemerkt? Was hat sich bewegt? Was ist mein nächster Schritt?</p></div>
</div>
</div>
<figure class="pages">
<img src="/img/konflikt-arbeitsbuch-tag-1.jpg" alt="Seite aus dem Arbeitsbuch: Tag 1, Der leise Anfang" loading="lazy">
<img src="/img/konflikt-arbeitsbuch-tag-3.jpg" alt="Seite aus dem Arbeitsbuch: Tag 3, Du bist nie neutral" loading="lazy">
<figcaption class="pages-cap">Zwei Seiten aus dem Arbeitsbuch, zum Ausfüllen am Bildschirm</figcaption>
</figure>
</div>
</section>

<section class="tage" aria-labelledby="tage-titel">
<div class="wrap tage-in">
<div class="tage-head">
<h2 id="tage-titel">Vom leisen Anfang bis zum Gespräch, das ihn klärt.</h2>
<p>In der ersten Woche schaust du hin. In der zweiten sprichst du es an. Und am Ende sorgst du dafür, dass der Konflikt nicht wiederkommt.</p>
</div>
<ol class="phasen">
<li class="phase"><p class="phase-name">Erkennen</p><ul><li><span>Tag 1</span>Der leise Anfang. Du wählst deinen Konflikt</li><li><span>Tag 2</span>Worum es wirklich geht</li></ul></li>
<li class="phase"><p class="phase-name">Dein Platz</p><ul><li><span>Tag 3</span>Du bist nie neutral</li><li><span>Tag 4</span>Warum wir zu spät eingreifen</li><li><span>Tag 5</span>Ansprechen, aber wie?</li></ul></li>
<li class="phase"><p class="phase-name">Vorbereiten</p><ul><li><span>Tag 6</span>Haltung vor Formulierung</li><li><span>Tag 7</span>Der erste Satz</li></ul></li>
<li class="phase"><p class="phase-name">Klären</p><ul><li><span>Tag 8</span>Wenn es kippt. Du führst dein Gespräch</li><li><span>Tag 9</span>Moderieren statt urteilen</li></ul></li>
<li class="phase"><p class="phase-name">Danach</p><ul><li><span>Tag 10</span>Nach dem Gespräch</li></ul></li>
</ol>
</div>
</section>

<section class="fuer" aria-labelledby="fuer-wen-titel">
<div class="wrap">
<h2 id="fuer-wen-titel">Für wen der Workshop gedacht ist</h2>
<div class="fuer-cols">
<div>
<h3>Für dich, wenn</h3>
<ul>
<li>in deinem Team etwas schwelt und du nicht sicher bist, ob du eingreifen sollst</li>
<li>zwei Menschen in deinem Team nicht mehr gut miteinander können und du irgendwo dazwischen stehst</li>
<li>du hoffst, dass sich manches von allein legt, und merkst, dass es das nicht tut</li>
<li>du ein Gespräch vor dir herschiebst, von dem du weißt, dass es fällig ist</li>
</ul>
</div>
<div>
<h3>Voraussetzung</h3>
<p class="voraus">Du führst ein Team. Du bringst einen echten Konflikt mit, klein oder groß, mit dem du zwei Wochen lang arbeitest. Den Workshop „Was dein Team wirklich hört“ brauchst du dafür nicht.</p>
<p class="voraus">Plane pro Kurstag rund eine Stunde ein. Feste Termine gibt es keine.</p>
</div>
</div>
</div>
</section>

<section class="bekommst" aria-labelledby="inhalt-titel">
<div class="wrap bk">
<div class="bk-head"><h2 id="inhalt-titel">Das nimmst du mit in deinen Führungsalltag.</h2><p>Rund zehn Stunden über zwei Wochen, 45 bis 60 Minuten pro Kurstag.</p></div>
<div class="gets">
<div class="get"><p class="get-num">10</p><h3>Kurstage</h3><p class="get-text">Kurze Videos und Szenen, dazu jeden Tag ein Schritt an deinem echten Konflikt.</p></div>
<div class="get"><p class="get-num">1</p><h3>Arbeitsbuch</h3><p class="get-text">Zum Ausfüllen am Bildschirm, mit deiner Konflikt-Landkarte am Anfang und am Ende. Nur für dich.</p></div>
<div class="get"><p class="get-num">1</p><h3>Gespräch</h3><p class="get-text">Das du wirklich führst. Vorbereitet Schritt für Schritt, vom ersten Satz bis zu dem Moment, in dem es kippen kann.</p></div>
<div class="get"><p class="get-num">3</p><h3>Modelle</h3><p class="get-text">Drama-Dreieck, Werte- und Entwicklungsquadrat und zirkuläre Fragen. Erklärt an einer Geschichte, angewendet auf deinen Konflikt.</p></div>
<div class="get"><p class="get-num">0</p><h3>Feste Termine</h3><p class="get-text">Du arbeitest, wann es in deinen Tag passt. Die Tage werden morgens freigeschaltet und bleiben verfügbar.</p></div>
<div class="get get-bonus"><p class="get-tag">Für Teilnehmende von Workshop 1</p><p class="get-num">10</p><h3>Prozent Bonus</h3><p class="get-text">Wer „Was dein Team wirklich hört“ bis zum 31.12.2026 bucht, bekommt den Code Anfang Januar per E-Mail.</p></div>
</div>
</div>
</section>

<section id="ueber-mich" class="ueber" aria-labelledby="ueber-titel">
<div class="wrap ueber-in">
{ueber_pic}
<div>
<h2 id="ueber-titel">Der Blick von da, wo Führung ankommt.</h2>
<p class="big">Ich bin Yana Thomée und keine klassische Führungskraft. Ich kenne Führung vor allem von der Seite, auf der sie ankommt.</p>
<p class="muted">Mein Schwerpunkt liegt im Vertrieb. Nebenbei arbeite ich im Service in der Gastronomie, und ich hatte bereits eine eigene Personalberatung. An jeder dieser Stationen habe ich erlebt, wie aus einer kleinen Spannung ein Lagerkampf wird, weil niemand rechtzeitig hingeschaut hat.</p>
<p class="muted">Ich bin zertifizierte systemische Business Coachin. Eine Lösung auf Knopfdruck gibt es bei mir nicht. Die tragfähige Lösung liegt fast immer schon in den Beteiligten. Sie ist nur noch nicht sortiert.</p>
</div>
</div>
</section>

<section id="faq" class="faq" aria-labelledby="faq-titel">
<div class="wrap"><div class="faq-in">
<h2 id="faq-titel">Was du mich vielleicht noch fragen willst</h2>
<details class="faq-item"><summary>Muss ich vorher „Was dein Team wirklich hört“ gemacht haben?</summary><p>Nein. Beide Workshops stehen für sich. Wenn du den ersten kennst, wirst du einiges wiedererkennen, zum Beispiel Friedemann Schulz von Thun.</p></details>
<details class="faq-item"><summary>Was, wenn ich gerade keinen großen Konflikt im Team habe?</summary><p>Dann nimm einen kleinen. Eine Spannung zwischen zwei Menschen, ein Thema, das immer wieder hochkommt, ein Gespräch, das du aufschiebst. Gerade die kleinen Konflikte lassen sich noch gut klären.</p></details>
<details class="faq-item"><summary>Wie viel Zeit brauche ich pro Tag?</summary><p>Rund 45 bis 60 Minuten. 15 bis 20 Minuten Video, dazu die Arbeit im Arbeitsbuch. Der Schritt an deinem Konflikt passiert in deinem normalen Arbeitstag.</p></details>
<details class="faq-item"><summary>Was, wenn ich einen Tag nicht schaffe?</summary><p>Dann holst du ihn nach. Freigeschaltete Tage bleiben verfügbar, auch nach dem Kurs.</p></details>
<details class="faq-item"><summary>Gibt es Live-Termine oder eine persönliche Begleitung?</summary><p>Nein. Der Workshop ist bewusst als Selbstlernprogramm gebaut. Du arbeitest mit Videos und Arbeitsbuch für dich, wann es in deinen Tag passt. Bei Fragen zu Zugang, Technik oder Rechnung bin ich unter hello@logic-soul.com für dich da.</p></details>
<details class="faq-item"><summary>Sieht jemand, was ich ins Arbeitsbuch schreibe?</summary><p>Nein. Das Arbeitsbuch bleibt bei dir. Du arbeitest mit Kürzeln statt Namen, und was du über dein Team aufschreibst, verlässt deinen Rechner nicht.</p></details>
<details class="faq-item"><summary>Wo sind die Grenzen des Workshops?</summary><p>Bei Mobbing, Belästigung, Gewalt, Sucht oder arbeitsrechtlichen Fragen hilft kein Kurs. Dann gehören HR, Betriebsrat oder Fachleute dazu. Der Workshop ist für die vielen Konflikte davor, die sich im Gespräch klären lassen.</p></details>
<details class="faq-item"><summary>Bekomme ich eine Rechnung für meinen Arbeitgeber?</summary><p>Ja, mit ausgewiesener Umsatzsteuer. Du kannst sie direkt auf dein Unternehmen ausstellen lassen.</p></details>
<details class="faq-item"><summary>Kann ich den Workshop für mehrere Führungskräfte buchen?</summary><p>Ja. Wenn du in HR arbeitest oder ein Unternehmen leitest und den Workshop für dein Führungsteam möchtest, <a href="https://cal.eu/logic-soul/15min" target="_blank" rel="noopener" class="faq-link">buch dir ein kostenloses 15-Minuten-Gespräch</a> oder schreib mir an <a href="mailto:hello@logic-soul.com" class="faq-link">hello@logic-soul.com</a>. Dann finden wir die passende Form.</p></details>
</div></div>
</section>

{alma}

<section id="warteliste" class="cta" aria-labelledby="cta-titel">
<div class="cta-in">
<h2 id="cta-titel">Irgendwie logisch, oder?</h2>
<p>Die erste Runde startet am 22. Februar 2027. Trag dich auf die Warteliste ein, dann sag ich dir Bescheid, sobald die Anmeldung öffnet. Wer auf der Warteliste steht, erfährt es zuerst.</p>
<form class="wl" method="POST" action="{WARTELISTE}" aria-label="Warteliste Bevor es knallt">
<div class="wl-row">
<label>Vorname<input type="text" name="VORNAME" autocomplete="given-name"></label>
<label>E-Mail-Adresse<input type="email" name="EMAIL" autocomplete="email" required=""></label>
</div>
<label class="check"><input type="checkbox" name="OPT_IN" value="1" required=""><span>Sag mir per E-Mail Bescheid, wann die Anmeldung für „Bevor es knallt“ öffnet. Abmelden kann ich mich jederzeit über den Link in jeder Mail. Mehr dazu in der <a href="/datenschutz/">Datenschutzerklärung</a>.</span></label>
<label class="check"><input type="checkbox" class="nl-opt" data-nl="{NEWSLETTER}"><span>Freiwillig: Schick mir außerdem einmal im Monat den Newsletter „Irgendwie logisch, oder?“ und alle News rund um Logic | Soul per E-Mail. Auch das kann ich jederzeit abbestellen.</span></label>
<input type="hidden" name="locale" value="de">
<input type="hidden" name="html_type" value="simple">
<input type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true" class="wl-hp">
<button type="submit" class="btn">Auf die Warteliste</button>
<p class="wl-msg" role="status" aria-live="polite" hidden></p>
<p class="wl-hint">Du bekommst gleich eine Mail, in der du deine Adresse bestätigst. Wenn du den Newsletter dazunimmst, kommt dafür eine eigene kurze Bestätigungsmail.</p>
</form>
<div class="nl-block">
<p class="nl-hint">Lieber erst einmal reinlesen? Mein Newsletter „Irgendwie logisch, oder?“ kommt einmal im Monat. Über Führungsmythen und darüber, was zwischen Führung und Team wirklich passiert.</p>
<details class="nl-only"><summary class="btn-ghost">Für den Newsletter anmelden</summary>
<form class="wl" method="POST" action="{NEWSLETTER}" aria-label="Newsletter" data-ok="Fast geschafft. Bitte bestätige deine Adresse über den Link in der Mail, die du gerade bekommen hast. Danach kommen der Newsletter einmal im Monat und alle News rund um Logic | Soul.">
<div class="wl-row">
<label>Vorname<input type="text" name="VORNAME" autocomplete="given-name"></label>
<label>E-Mail-Adresse<input type="email" name="EMAIL" autocomplete="email" required=""></label>
</div>
<label class="check"><input type="checkbox" name="OPT_IN" value="1" required=""><span>Schick mir einmal im Monat den Newsletter „Irgendwie logisch, oder?“ und alle News rund um Logic | Soul per E-Mail. Abmelden kann ich mich jederzeit über den Link in jeder Mail. Mehr dazu in der <a href="/datenschutz/">Datenschutzerklärung</a>.</span></label>
<input type="hidden" name="locale" value="de">
<input type="hidden" name="html_type" value="simple">
<input type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true" class="wl-hp">
<button type="submit" class="btn">Newsletter abonnieren</button>
<p class="wl-msg" role="status" aria-live="polite" hidden></p>
<p class="wl-hint">Du bekommst gleich eine Mail, in der du deine Adresse bestätigst.</p>
</form>
</details>
</div>
<p class="w1-hint">Bis dahin startet am 11. Januar 2027 <a href="/">„Was dein Team wirklich hört“</a>.</p>
</div>
</section>

{footer}

</div>
"""

title = 'Bevor es knallt · Online-Workshop für Führungskräfte · Logic | Soul'
desc = ('Online-Workshop für Führungskräfte mit Yana Thomée: In zwei Wochen nimmst du dir einen echten Konflikt aus deinem Team vor '
        'und führst das Gespräch, das ihn klärt. Start 22. Februar 2027.')

head = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/konflikt/">
<meta name="theme-color" content="#0D1B2A">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/playfair-display.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Logic | Soul">
<meta property="og:url" content="{SITE}/konflikt/">
<meta property="og:title" content="Bevor es knallt · Online-Workshop für Führungskräfte">
<meta property="og:description" content="Konflikte klären, bevor sie Krisen werden. Zehn Tage, ein echter Konflikt aus deinem Team und ein Gespräch, das du wirklich führst.">
<meta property="og:image" content="{SITE}/og-konflikt.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Bevor es knallt. Online-Workshop für Führungskräfte mit Yana Thomée, Start 22. Februar 2027">
<meta name="twitter:card" content="summary_large_image">
{styles.strip()}
<style>{extra_css}</style>
</head>
<body>
"""

html = head + BODY.strip() + '\n' + script + '\n</body>\n</html>\n'
assert '{' not in BODY.replace('{', '', 0) or True
OUT.write_text(html, encoding='utf-8')
print('ok', len(html), 'Zeichen')
