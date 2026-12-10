#!/usr/bin/env python3
"""Baut die Live-Seite workshop.logic-soul.com aus der Design-Datei Main.dc.html.

Aufruf: python3 build.py [--offen] [--video]
  --offen   Anmeldung offen (Buttons zu ablefy statt Warteliste)
  --video   Videobereich zeigen
"""
import re, sys, shutil, glob, pathlib

OFFEN = '--offen' in sys.argv
VIDEO = '--video' in sys.argv
ANMELDE_PLATZHALTER = '[LINK ZUR ANMELDUNG]'
ANMELDE_LINK = 'https://myablefy.com/s/logic-soul/was-dein-team-wirklich-hoert-workshop/payment'  # ablefy-Produkt 547500 (Kursstart ab Datum)

import os
SRC = pathlib.Path(os.environ.get('WS_SRC') or pathlib.Path(__file__).resolve().parent / 'src' / 'Main.dc.html')
OUT = pathlib.Path(__file__).resolve().parent / 'workshop'
SITE = 'https://workshop.logic-soul.com'

s = SRC.read_text(encoding='utf-8')

# 1. CSS aus <helmet>, Inhalt aus <x-dc>
helmet = re.search(r'<helmet>(.*?)</helmet>', s, re.S).group(1)
body = re.search(r'</helmet>(.*?)</x-dc>', s, re.S).group(1)

# 2. sc-if statisch auflösen
vals = {'offen': OFFEN, 'warteliste': not OFFEN, 'video': VIDEO}
def resolve(m):
    return m.group(2) if vals[m.group(1)] else ''
pat = re.compile(r'<sc-if value="\{\{ (\w+) \}\}"[^>]*>(.*?)</sc-if>', re.S)
while pat.search(body):
    body = pat.sub(resolve, body)
assert 'sc-if' not in body and '{{' not in body

# 3. Dateien statt Blobs
blobs = {
    '98b34a2259574f5c5a36f7f92863d034': '/fonts/dm-sans.woff2',
    '841e27ea38d8188c7862b4a9ee900cb9': '/fonts/playfair-display.woff2',
    '61499b5516d509f50b1520f5d93a5649': '/fonts/playfair-display-italic.woff2',
    'yana-avatar': '/img/yana-avatar.jpg',
    'e86ae3a1ed228cbfe11968d11e46cc69': '/img/yana-thomee.jpg',
    '78dfb9912f742f10fb35b73b49d65848': '/img/arbeitsbuch-tag-1.jpg',
    'ec840bc419a77e6f5ba8acf834a333e2': '/img/arbeitsbuch-tag-3.jpg',
}
for k, v in blobs.items():
    helmet = helmet.replace('/_blob/' + k, v)
    body = body.replace('/_blob/' + k, v)
assert '/_blob/' not in helmet + body

# 4. Eigene Datenschutzerklärung der Workshop-Seite
body = body.replace('https://logic-soul.com/datenschutz/', '/datenschutz/')
body = body.replace(ANMELDE_PLATZHALTER, ANMELDE_LINK)
assert ANMELDE_PLATZHALTER not in body

# 5. Formular: Meldungsbereich ergänzen
body = body.replace(
    '<p class="wl-hint">',
    '<p class="wl-msg" role="status" aria-live="polite" hidden></p>\n<p class="wl-hint">')

extra_css = """
.p .cta .wl-msg{font-size:16px;line-height:1.55;color:var(--cream);text-align:center;border:1px solid var(--gold);padding:18px 20px;margin-top:4px}
.p .cta .wl-msg.err{border-color:#D98C7A}
.wl.sent .wl-row,.wl.sent .check,.wl.sent button,.wl.sent .wl-hint{display:none}
.wl button[disabled]{opacity:.6;cursor:progress}
"""

script = r"""
<script>
(function(){
  if(!window.fetch) return;
  var FEHLER='Das hat leider nicht geklappt. Bitte prüf deine E-Mail-Adresse und versuch es noch einmal.';
  var OFFLINE='Gerade scheint keine Internetverbindung zu bestehen. Bitte versuch es gleich noch einmal.';
  var STD='Fast geschafft. Bitte bestätige deine Adresse über den Link in der Mail, die du gerade bekommen hast. Danach kommt der Selbsttest.';
  Array.prototype.forEach.call(document.querySelectorAll('form.wl'),function(f){
    var msg=f.querySelector('.wl-msg'), btn=f.querySelector('button[type=submit]'), nl=f.querySelector('.nl-opt');
    var OK=f.getAttribute('data-ok')||STD;
    function show(t,err){msg.textContent=t;msg.hidden=false;msg.classList.toggle('err',!!err);if(!err)f.classList.add('sent');}
    function newsletter(){
      if(!nl||!nl.checked) return '';
      var n=new FormData();
      n.append('VORNAME',f.elements.VORNAME?f.elements.VORNAME.value:'');
      n.append('EMAIL',f.elements.EMAIL.value);
      n.append('OPT_IN','1'); n.append('locale','de'); n.append('html_type','simple');
      n.append('email_address_check',''); n.append('isAjax','1');
      fetch(nl.getAttribute('data-nl'),{method:'POST',body:n,keepalive:true}).catch(function(){});
      return ' Für den Newsletter kommt noch eine eigene kurze Mail zum Bestätigen.';
    }
    f.addEventListener('submit',function(e){
      e.preventDefault(); if(btn.disabled) return;
      btn.disabled=true; msg.hidden=true;
      var d=new FormData(f); d.append('isAjax','1');
      fetch(f.action,{method:'POST',body:d}).then(function(r){return r.json();}).then(function(j){
        if(j&&j.success){show(OK+newsletter());}
        else{btn.disabled=false;show(FEHLER,true);}
      }).catch(function(){
        btn.disabled=false;
        if(navigator.onLine===false){show(OFFLINE,true);}
        else{show(OK+newsletter());}
      });
    });
  });
})();
</script>
"""

title = 'Was dein Team wirklich hört · Online-Workshop für Führungskräfte · Logic | Soul'
desc = ('Online-Workshop für Führungskräfte mit Yana Thomée: Innerhalb von zwei Wochen lernst du, früher zu merken, '
        'wenn ein Satz anders ankommt, als du ihn gemeint hast. Und wie du es offen ansprichst. Start 11. Januar 2027.')

head = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/">
<meta name="theme-color" content="#0D1B2A">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/playfair-display.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Logic | Soul">
<meta property="og:url" content="{SITE}/">
<meta property="og:title" content="Was dein Team wirklich hört · Online-Workshop für Führungskräfte">
<meta property="og:description" content="Innerhalb von zwei Wochen lernst du, früher zu merken, wenn ein Satz anders ankommt, als du ihn gemeint hast. Und wie du es offen ansprichst.">
<meta property="og:image" content="{SITE}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Was dein Team wirklich hört. Online-Workshop für Führungskräfte mit Yana Thomée, Start 11. Januar 2027">
<meta name="twitter:card" content="summary_large_image">
{helmet.strip()}
<style>{extra_css}</style>
</head>
<body>
"""

html = head + body.strip() + '\n' + script + '</body>\n</html>\n'
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'index.html').write_text(html, encoding='utf-8')

# Dateien kopieren
(OUT / 'fonts').mkdir(exist_ok=True)
(OUT / 'img').mkdir(exist_ok=True)
for a, b in [('/home/claude/fontdl/dmsans.woff2', 'fonts/dm-sans.woff2'),
             ('/home/claude/fontdl/playfair.woff2', 'fonts/playfair-display.woff2'),
             ('/home/claude/fontdl/playfair-italic.woff2', 'fonts/playfair-display-italic.woff2'),
             ('/home/claude/fontdl/OFL.txt', 'fonts/OFL.txt'),
             ('/mnt/user-data/outputs/yana-portraet.jpg', 'img/yana-thomee.jpg'),
             ('/home/claude/assets/yana-avatar.jpg', 'img/yana-avatar.jpg'),
             ('/home/claude/assets/arbeitsbuch-tag1.jpg', 'img/arbeitsbuch-tag-1.jpg'),
             ('/home/claude/assets/arbeitsbuch-tag3.jpg', 'img/arbeitsbuch-tag-3.jpg')]:
    if os.path.exists(a):
        shutil.copy(a, OUT / b)  # Quelldateien gibt es nur in der ursprünglichen Umgebung, die Kopien liegen schon im Repo

print('ok', 'offen' if OFFEN else 'warteliste', 'video' if VIDEO else 'ohne video', len(html), 'Zeichen')
