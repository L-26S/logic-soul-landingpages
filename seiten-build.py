#!/usr/bin/env python3
"""Baut die Zusatzseiten /pdf, /pdf/danke und /live der Workshop-Seite.
Aufruf: python3 seiten-build.py
Formular-Adressen (Brevo) stehen unten in FORM_PDF, FORM_LIVE, FORM_NEWSLETTER.
"""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent / 'workshop'
FORM_PDF = 'https://f9d582da.sibforms.com/serve/MUIFANB0Nb-5LJjvnBOLruVUmOkpGe0pqemk_l8XeC33aOCCQaPp57vFWAZEEeSJq4JlBcKigxxK_8fXqHxB3rFaDpn1K1bK7n9HDPxUYkSO5FEpEqjBsLWNIRHNOCN6fFL2ak47v3Gi_K_dgaylJbcM42FGtC0KeFJrdtyv_ebPRymbTcKxGury7wvYPFtmJbp46occQaH-6d2vZw=='      # Brevo-Formular „PDF Drei Sätze“ (Double-Opt-In, Weiterleitung nach Bestätigung auf /pdf/danke/)
FORM_LIVE = 'https://f9d582da.sibforms.com/serve/MUIFAPb1Cv0fZW2RUpa0lwcwCBdbj-3VIBfj1Ipw-qoeMMGhLluKkUQtMuBzlhiNohCz-2RMsCk1aiNKFBT3u4B7XddVpT3GPz-TFQMqD8hfbPCW4KPCRSXzvMT2nkdEPcX4MUE_ggBjrcVpkvi1PQsBrlXwiGPvQeG2yoB3FfvwmYL2dC59a7tjSZkUNJqwfCew0BHlq8zsKlHyPQ=='    # Brevo-Formular „Live-Session 07.01.2027“
FORM_NEWSLETTER = 'https://f9d582da.sibforms.com/serve/MUIFAGbSFzbtEEY72yLD6JElk3AlRvEr6iiFEIjyvvXNZpC0BeOFZRcXoOWfO_H-DgB2t67X6GQv1ZPYWtLRVC6rVY_CF7O-3LpV6Gg3wzXzYxZjADPHHhHVmZ6_vtXmN9cFd8_Cd5cNirt3o_Xvlsh4Ez94pl9wGl004Sjcbd_Uw7Tb_b8EDVBv6XawqR6gDgfwfqKG8D7RYf0jlA=='

CSS = """
@font-face{font-family:'DM Sans';font-style:normal;font-weight:300 500;font-display:swap;src:url(/fonts/dm-sans.woff2) format('woff2')}
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:400 600;font-display:swap;src:url(/fonts/playfair-display.woff2) format('woff2')}
@font-face{font-family:'Playfair Display';font-style:italic;font-weight:400 500;font-display:swap;src:url(/fonts/playfair-display-italic.woff2) format('woff2')}
:root{--navy:#0D1B2A;--navy2:#13263A;--gold:#C5A059;--gold-d:#8A6A2F;--cream:#FAFAF8;--sand:#F1EEE6;--line:#DDD7C9;--mid:#3A4654}
*{box-sizing:border-box}
html{background:var(--navy)}
body{margin:0;font-family:'DM Sans',system-ui,sans-serif;font-weight:300;color:var(--navy);background:var(--cream);font-size:17px;line-height:1.6;min-height:100vh;display:flex;flex-direction:column}
a{color:var(--navy)}
:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.wrap{max-width:1040px;margin:0 auto;padding:0 24px;width:100%}
.top{background:var(--navy);color:var(--cream)}
.top .wrap{padding-top:22px;padding-bottom:22px}
.logo{display:inline-flex;align-items:baseline;text-decoration:none;color:var(--cream)}
.logo-logik{font-size:1rem;font-weight:500;letter-spacing:.18em;text-transform:uppercase}
.logo-pipe{font-size:1.1rem;font-weight:300;color:var(--gold);padding:0 .13rem}
.logo-soul{font-family:'Playfair Display',serif;font-size:1.1rem;font-style:italic}
.head{background:var(--navy);color:var(--cream);padding:30px 0 64px}
.head-grid{display:grid;grid-template-columns:1.3fr 1fr;gap:56px;align-items:center}
.eyebrow{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin:0 0 18px}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:50px;line-height:1.1;margin:0 0 20px}
h1 em{color:var(--gold);font-style:italic;font-weight:400}
.when{display:inline-block;border:1px solid var(--gold);color:var(--cream);padding:8px 14px;font-size:16px;margin:0 0 20px}
.when b{color:var(--gold);font-weight:500}
.lead{margin:0;color:#D9DEE4;max-width:34em;font-size:19px}
.cover{justify-self:center;outline:1px solid rgba(250,250,248,.18);transform:rotate(2.5deg);box-shadow:0 18px 40px rgba(0,0,0,.45);background:#fff;padding:0;max-width:300px;width:100%}
.cover img{display:block;width:100%;height:auto}
.tape{position:relative}
.tape::before{content:"";position:absolute;top:-12px;left:50%;margin-left:-48px;width:96px;height:24px;background:var(--gold);opacity:.6;z-index:1}
main{flex:1}
.body-grid{display:grid;grid-template-columns:1fr 1.1fr;gap:56px;padding-top:56px;padding-bottom:72px;align-items:start}
h2{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:30px;line-height:1.2;margin:0 0 14px}
.list{list-style:none;margin:0;padding:0}
.list li{padding:12px 0 12px 28px;border-top:1px solid var(--line);color:var(--mid);position:relative}
.list li:last-child{border-bottom:1px solid var(--line)}
.list li::before{content:"";position:absolute;left:4px;top:23px;width:12px;height:2px;background:var(--gold)}
.note{font-size:15px;color:var(--mid);margin:20px 0 0}
.card{background:#fff;border:1px solid var(--line);padding:32px 32px 28px}
label.f{display:block;font-weight:500;font-size:15px;margin:0 0 14px}
input[type=text],input[type=email]{display:block;width:100%;font:inherit;font-size:17px;font-weight:300;color:var(--navy);background:var(--cream);border:1px solid var(--line);border-radius:2px;padding:13px 14px;margin-top:6px}
input:focus{outline:none;border-color:var(--gold);background:#fff}
.check{display:flex;gap:12px;align-items:flex-start;font-size:14px;color:var(--mid);margin:6px 0 14px;line-height:1.5}
.check input{margin:4px 0 0;accent-color:var(--gold-d);flex:none}
.check a{color:var(--gold-d)}
.hp{position:absolute;left:-5000px}
button{font:inherit;font-weight:500;background:var(--gold);color:var(--navy);border:0;border-radius:2px;padding:16px 30px;cursor:pointer;font-size:17px;width:100%}
button:hover{background:#D4B472}
button[disabled]{opacity:.6;cursor:progress}
.hint{font-size:14px;color:var(--mid);margin:14px 0 0}
.msg{border:1px solid var(--gold);padding:18px 20px;margin:0;font-size:17px}
.msg.err{border-color:#D98C7A;margin-top:16px}
form.sent .fields{display:none}
.me{display:flex;gap:18px;align-items:center;margin-top:36px}
.me img{width:64px;height:64px;border-radius:50%;object-fit:cover;flex:none}
.me p{margin:0;font-size:15px;color:var(--mid)}
.big-btn{display:inline-block;background:var(--gold);color:var(--navy);text-decoration:none;font-weight:500;padding:17px 32px;border-radius:2px;font-size:18px}
.big-btn:hover{background:#D4B472}
.textlink{color:var(--gold);text-decoration:underline;text-underline-offset:3px}
.foot{background:var(--navy);color:#9AA5B1;font-size:14px}
.foot .wrap{display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between;padding-top:26px;padding-bottom:26px}
.foot a{color:var(--cream);text-decoration:none}
.foot-links{display:flex;gap:20px;flex-wrap:wrap}
@media (max-width:860px){.head-grid,.body-grid{grid-template-columns:1fr;gap:36px}.body-grid .card{order:-1}.cover{max-width:220px}h1{font-size:38px}}
@media (max-width:560px){h1{font-size:33px}.lead{font-size:17px}.card{padding:24px 18px 20px}.head{padding-bottom:48px}.body-grid{padding-top:40px}}
"""

def page(title, desc, canonical, body, script=''):
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="https://workshop.logic-soul.com{canonical}">
<meta name="theme-color" content="#0D1B2A">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/playfair-display.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Logic | Soul">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://workshop.logic-soul.com/og.jpg">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap"><a href="/" class="logo" aria-label="Logic | Soul, zur Workshop-Seite"><span class="logo-logik">Logic</span><span class="logo-pipe"> | </span><span class="logo-soul">Soul</span></a></div></header>
{body}
<footer class="foot"><div class="wrap"><span>© 2026 Logic | Soul · Yana Thomée</span><div class="foot-links"><a href="/#impressum-fenster">Impressum</a><a href="/datenschutz/">Datenschutz</a></div></div></footer>
<script data-goatcounter="https://logicsoul.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
{script}
</body>
</html>
"""

ME = '<div class="me"><img src="/img/yana-avatar.jpg" alt="Yana Thomée"><p>{}</p></div>'

FORM_JS = """<script>
(function(){
  var f=document.getElementById('form'); if(!f||!window.fetch) return;
  var msg=f.querySelector('.msg'), btn=f.querySelector('button[type=submit]'), nl=f.querySelector('.nl-opt');
  var OK=f.getAttribute('data-ok');
  var FEHLER='Das hat leider nicht geklappt. Bitte prüf deine E-Mail-Adresse und versuch es noch einmal.';
  var OFFLINE='Gerade scheint keine Internetverbindung zu bestehen. Bitte versuch es gleich noch einmal.';
  function show(t,err){msg.textContent=t;msg.hidden=false;msg.classList.toggle('err',!!err);if(!err)f.classList.add('sent');}
  function newsletter(){
    if(!nl||!nl.checked) return '';
    var n=new FormData(); n.append('VORNAME',f.elements.VORNAME.value); n.append('EMAIL',f.elements.EMAIL.value);
    n.append('OPT_IN','1'); n.append('locale','de'); n.append('html_type','simple'); n.append('email_address_check',''); n.append('isAjax','1');
    fetch(nl.getAttribute('data-nl'),{method:'POST',body:n,keepalive:true}).catch(function(){});
    return ' Für den Newsletter kommt noch eine eigene kurze Mail zum Bestätigen.';
  }
  f.addEventListener('submit',function(e){
    e.preventDefault(); if(btn.disabled) return; btn.disabled=true; msg.hidden=true;
    var d=new FormData(f); d.append('isAjax','1');
    fetch(f.action,{method:'POST',body:d}).then(function(r){return r.json();}).then(function(j){
      if(j&&j.success){show(OK+newsletter());} else {btn.disabled=false;show(FEHLER,true);}
    }).catch(function(){btn.disabled=false; if(navigator.onLine===false){show(OFFLINE,true);} else {show(OK+newsletter());}});
  });
})();
</script>"""

# ---------- /pdf ----------
pdf_body = f"""<section class="head"><div class="wrap head-grid">
<div>
<h1>Drei Sätze, die im Team <em>anders ankommen</em>.</h1>
<p class="lead">Gut gemeint, anders gehört. Ein kleiner Selbsttest für Führungskräfte und die, die es werden wollen. Sieben Seiten, Lesezeit etwa acht Minuten.</p>
</div>
<figure class="cover tape" style="margin:0"><img src="/img/drei-saetze-titel.jpg" alt="Titelseite des PDFs „Drei Sätze, die im Team anders ankommen“" width="827" height="1170"></figure>
</div></section>
<main><div class="wrap body-grid">
<div>
<h2>Darin findest du</h2>
<ul class="list">
<li>drei Szenen aus dem Alltag eines Teams</li>
<li>was du meinst und was dein Team vielleicht hört</li>
<li>zu jedem Satz einen anderen Satz zum Ausprobieren</li>
<li>eine kleine Probe, die eine Woche lang nebenbei läuft</li>
</ul>
{ME.format('Ich bin Yana Thomée. Ich schaue auf Führung aus der Sicht derer, die geführt werden.')}
</div>
<div class="card">
<h2>Schick mir das PDF</h2>
<form id="form" method="POST" action="{FORM_PDF}" data-ok="Fast geschafft. Du bekommst gleich eine Mail. Bestätige darin deine Adresse, dann kannst du das PDF sofort herunterladen.">
<div class="fields">
<label class="f">Vorname<input type="text" name="VORNAME" autocomplete="given-name"></label>
<label class="f">E-Mail-Adresse<input type="email" name="EMAIL" autocomplete="email" required></label>
<label class="check"><input type="checkbox" name="OPT_IN" value="1" required><span>Schick mir das PDF und danach kleine Einblicke in Führungssituationen per E-Mail: in den ersten Tagen drei kurze Mails, danach einmal im Monat den Newsletter „Irgendwie logisch, oder?“ und alle News rund um Logic | Soul. Abmelden kann ich mich jederzeit über den Link in jeder Mail. Mehr dazu in der <a href="/datenschutz/">Datenschutzerklärung</a>.</span></label>
<input type="hidden" name="locale" value="de"><input type="hidden" name="html_type" value="simple">
<input type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
<button type="submit">PDF anfordern</button>
<p class="hint">Du bekommst gleich eine Mail. Bestätige darin deine Adresse, dann kannst du das PDF sofort herunterladen.</p>
</div>
<p class="msg" role="status" aria-live="polite" hidden></p>
</form>
</div>
</div></main>"""

danke_body = f"""<section class="head"><div class="wrap head-grid">
<div>
<h1>Da ist <em>es</em>.</h1>
<p class="lead">Danke, dass du deine Adresse bestätigt hast. Hier ist dein PDF. Nimm dir die acht Minuten, wenn du sie wirklich hast. Und mach den kurzen Check am Anfang ehrlich, das sieht niemand außer dir.</p>
<p style="margin:30px 0 0"><a class="big-btn" href="/pdf/drei-saetze-logic-soul.pdf" download>PDF herunterladen</a></p>
</div>
<figure class="cover tape" style="margin:0"><img src="/img/drei-saetze-titel.jpg" alt="Titelseite des PDFs" width="827" height="1170"></figure>
</div></section>
<main><div class="wrap" style="padding-top:56px;padding-bottom:72px;max-width:760px">
<h2>Wenn dich das Thema packt</h2>
<p style="color:var(--mid);margin:0">Im Online-Workshop „Was dein Team wirklich hört“ gehst du zehn Tage lang genau solchen Sätzen nach. Start am 11. Januar 2027. <a href="/" style="color:var(--gold-d)">Zum Workshop</a></p>
{ME.format('In den nächsten Tagen schicke ich dir noch drei kurze Mails. Danach kommt einmal im Monat mein Newsletter „Irgendwie logisch, oder?“. Yana')}
</div></main>"""

live_body = f"""<section class="head"><div class="wrap head-grid">
<div>
<h1>Drei Sätze, die im Team <em>anders ankommen</em>, als sie gemeint sind.</h1>
<p class="when"><b>Do, 7. Januar 2027</b> · 12:30 bis 13:00 Uhr · live auf Microsoft Teams</p>
<p class="lead">Eine halbe Stunde in der Mittagspause. Ich zeige dir drei Sätze, die Führungskräfte jeden Tag mit der besten Absicht sagen und die im Team trotzdem oft anders ankommen. Und was du stattdessen ausprobieren kannst.</p>
</div>
<figure class="cover tape" style="margin:0"><img src="/img/drei-saetze-titel.jpg" alt="Titelseite des PDFs „Drei Sätze, die im Team anders ankommen“, das Geschenk zur Live-Session" width="827" height="1170"></figure>
</div></section>
<main><div class="wrap body-grid">
<div>
<h2>Was dich erwartet</h2>
<ul class="list">
<li>drei kurze Szenen aus dem Alltag eines Teams</li>
<li>was gemeint ist und was im Team vielleicht ankommt</li>
<li>für jeden Satz eine Alternative, die du am nächsten Tag ausprobieren kannst</li>
<li>als Geschenk das PDF „Drei Sätze, die im Team anders ankommen“ zum Nachlesen</li>
</ul>
<p class="note"><b style="font-weight:500">Gut zu wissen:</b> Kamera und Mikro dürfen aus bleiben. Du brauchst kein Teams-Konto, der Link funktioniert auch im Browser.</p>
{ME.format('Ich bin Yana Thomée. Ich schaue auf Führung aus der Sicht derer, die geführt werden. Am 11. Januar startet mein Online-Workshop <a href="/" style="color:var(--gold-d)">„Was dein Team wirklich hört“</a>. Die Live-Session ist kein Teil davon, sondern ein kostenfreier Einstieg für alle.')}
</div>
<div class="card">
<h2>Kostenfrei anmelden</h2>
<form id="form" method="POST" action="{FORM_LIVE}" data-ok="Du bist dabei. Die Mail mit dem Teams-Link ist unterwegs. Falls sie nicht kommt, schau bitte im Spam-Ordner nach.">
<div class="fields">
<label class="f">Vorname<input type="text" name="VORNAME" autocomplete="given-name" required></label>
<label class="f">E-Mail-Adresse<input type="email" name="EMAIL" autocomplete="email" required></label>
<label class="check"><input type="checkbox" name="OPT_IN" value="1" required><span>Schick mir die Zugangsdaten zur Live-Session am 7. Januar 2027 und zwei Erinnerungen (am Vortag und eine Stunde vorher) per E-Mail. Mehr dazu in der <a href="/datenschutz/">Datenschutzerklärung</a>.</span></label>
<label class="check"><input type="checkbox" class="nl-opt" data-nl="{FORM_NEWSLETTER}"><span>Freiwillig: Schick mir außerdem einmal im Monat den Newsletter „Irgendwie logisch, oder?“ und alle News rund um Logic | Soul. Auch das kann ich jederzeit abbestellen.</span></label>
<input type="hidden" name="locale" value="de"><input type="hidden" name="html_type" value="simple">
<input type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
<button type="submit">Kostenfrei anmelden</button>
</div>
<p class="msg" role="status" aria-live="polite" hidden></p>
</form>
</div>
</div></main>"""

pages = {
  'pdf/index.html': page('Drei Sätze, die im Team anders ankommen · Kostenfreies PDF · Logic | Soul',
        'Gut gemeint, anders gehört. Ein kleiner Selbsttest für Führungskräfte: drei Sätze, die im Team oft anders ankommen. Kostenfrei als PDF.', '/pdf/', pdf_body, FORM_JS),
  'pdf/danke/index.html': page('Dein PDF · Drei Sätze, die im Team anders ankommen · Logic | Soul',
        'Hier kannst du das PDF „Drei Sätze, die im Team anders ankommen“ herunterladen.', '/pdf/danke/', danke_body),
  'live/index.html': page('Kostenfreie Live-Session am 7. Januar 2027 · Drei Sätze · Logic | Soul',
        'Kostenfreie Live-Session für Führungskräfte am 7. Januar 2027, 12:30 Uhr, 30 Minuten auf Teams: drei Sätze, die im Team anders ankommen, als sie gemeint sind.', '/live/', live_body, FORM_JS),
}
# /live geht erst online, wenn der Teams-Link in der Brevo-Bestätigungsmail (#15) steht.
LIVE_ONLINE = True
if not LIVE_ONLINE:
    pages.pop('live/index.html')
for rel, html in pages.items():
    p = OUT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(html, encoding='utf-8')
print('ok', ', '.join(pages))
