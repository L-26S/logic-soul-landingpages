{
  // Menü auf dem Handy
  const b = document.querySelector('.burger'), m = document.getElementById('menu');
  if (b) b.addEventListener('click', () => { const o = m.classList.toggle('open'); b.setAttribute('aria-expanded', o); });

  // Besucherzählung nur auf der echten Domain (GoatCounter, ohne Cookies)
  const live = /(^|\.)logic-soul\.com$/.test(location.hostname);
  if (live) {
    const s = document.createElement('script');
    s.async = true; s.src = 'https://gc.zgo.at/count.js';
    s.dataset.goatcounter = 'https://logicsoul.goatcounter.com/count';
    document.head.appendChild(s);
  }
  const ev = name => { if (live && window.goatcounter && goatcounter.count) goatcounter.count({ path: name, event: true }); };
  document.addEventListener('click', e => { const a = e.target.closest('[data-ev]'); if (a && a.tagName !== 'FORM') ev(a.dataset.ev); });

  // Formulare: im Entwurf wird nichts verschickt. Live: hier an Brevo senden.
  document.querySelectorAll('form.f').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); f.classList.add('sent'); ev(f.dataset.ev);
  }));

  // Meeting-Druck-Check
  const box = document.getElementById('quiz'), C = window.CHECK;
  if (box && C) {
    const esc = t => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    let role = null, ans = [];
    const total = C.qs.length + 1;
    const ask = (q, opts, step) => {
      box.innerHTML = `<div class="bar"><i style="width:${Math.round(step / total * 100)}%"></i></div>
        <p class="small">Frage ${step + 1} von ${total}</p><p class="q">${esc(q)}</p>
        <div class="opts">${opts.map((o, i) => `<button type="button" data-i="${i}">${esc(o)}</button>`).join('')}</div>
        ${step ? '<button type="button" class="back">Zurück</button>' : ''}`;
      box.querySelector('.opts button').focus({ preventScroll: true });
    };
    const next = () => {
      if (role === null) return ask(C.role.q, C.role.o, 0);
      if (ans.length < C.qs.length) { const [q, o] = C.qs[ans.length]; return ask(q, o, ans.length + 1); }
      result();
    };
    const result = () => {
      const score = ans.reduce((a, b) => a + b, 0), max = C.qs.length * 2;
      const lvl = score <= 5 ? 0 : score <= 10 ? 1 : 2;
      const title = ['Du gehst ziemlich sortiert hinein.', 'Da ist spürbar Druck.', 'Da sitzt viel Druck.'][lvl];
      const text = [
        'Du weißt, was du willst, und hast an die anderen gedacht. Ein Punkt kann trotzdem helfen:',
        'Ein paar Dinge sind noch offen. Wenn du sie vorher klärst, musst du sie nicht im Termin sortieren:',
        'Das ist normal vor wichtigen Terminen, und es lässt sich vorher deutlich verringern. Fang hier an:'][lvl];
      const tips = ans.map((v, i) => [v, i]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).slice(0, 3).map(x => C.tips[x[1]]);
      if (!tips.length) tips.push(C.tips[2]);
      const bars = Array.from({ length: max }, (_, i) => `<i class="${i < score ? 'on' : ''}"></i>`).join('');
      let rec;
      if (role === 1) rec = `<h3>Für dein Führungsteam</h3><p>Diese Fragen stellen sich deine Führungskräfte vor jedem schwierigen Termin. In ALMA Business ist der vollständige Meeting-Druck-Check eines von drei Werkzeugen.</p><div class="btns"><a class="btn" href="${C.biz}" data-ev="check-zu-business">ALMA Business ansehen</a><a class="btn ghost" href="${C.cal}" data-ev="check-gespraech">Gespräch buchen</a></div>`;
      else if (lvl === 2) rec = `<h3>Wenn es öfter so ist</h3><p>Im Workshop „Bevor es knallt“ lernst du in zehn Tagen, Spannungen früh zu erkennen und schwierige Gespräche klar zu führen.</p><div class="btns"><a class="btn" href="${C.ws}" data-ev="check-zu-ws">Workshops ansehen</a></div><p class="small" style="margin-top:1rem">Für den Termin selbst: ALMA gibt es auch als App für dich privat. <a href="${C.app}" data-ev="check-zu-app">ALMA App ansehen</a></p>`;
      else rec = `<h3>Wenn du tiefer gehen willst</h3><p>Im Workshop „Was dein Team wirklich hört“ lernst du in zehn Tagen, früher zu merken, wenn ein Satz anders ankommt.</p><div class="btns"><a class="btn" href="${C.ws}" data-ev="check-zu-ws">Workshops ansehen</a></div>`;
      box.innerHTML = `<div class="bar"><i style="width:100%"></i></div>
        <p class="q">${title}</p><div class="meter" aria-label="${score} von ${max} Punkten">${bars}</div>
        <p>${text}</p><ul class="check">${tips.map(t => `<li>${esc(t)}</li>`).join('')}</ul>
        <div style="margin-top:2rem;padding-top:1.5rem;border-top:1px solid var(--line)">${rec}</div>
        <form class="f" data-ev="form-check" style="margin-top:2rem;padding-top:1.5rem;border-top:1px solid var(--line)">
          <p><b style="font-weight:500">Willst du die Auswertung behalten?</b> Ich schicke sie dir mit drei Fragen, mit denen du dich vor jedem schwierigen Termin sortierst.</p>
          <div class="row"><label>Vorname<input name="vorname" autocomplete="given-name" required></label><label>E-Mail<input type="email" name="email" autocomplete="email" required></label></div>
          <button class="btn" type="submit">Auswertung schicken</button>
          <p class="ok">Danke! Im Entwurf wird noch nichts verschickt. Live geht das an Brevo, mit Ergebnis und Rolle als Merkmal.</p>
        </form>
        <button type="button" class="back" data-restart>Noch mal von vorn</button>`;
      ev('check-fertig-' + ['niedrig', 'mittel', 'hoch'][lvl]);
      box.querySelector('form').addEventListener('submit', e => { e.preventDefault(); e.target.classList.add('sent'); ev('form-check'); });
    };
    box.addEventListener('click', e => {
      const o = e.target.closest('.opts button');
      if (o) { const i = +o.dataset.i; if (role === null) role = i; else ans.push(i); return next(); }
      if (e.target.closest('[data-restart]')) { role = null; ans = []; return next(); }
      if (e.target.closest('.back')) { if (ans.length) ans.pop(); else role = null; next(); }
    });
    next();
  }
}
{
  const c = document.getElementById('copy'), t = document.getElementById('empf');
  if (c && t) c.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(t.value); } catch (e) { t.select(); }
    document.getElementById('copied').hidden = false;
  });
}
{
  // Pinnwand: Klick auf einen Satz pinnt einen neuen Notizzettel obenauf
  const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const esc = t => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  Object.entries(window.BOARDS || {}).forEach(([key, B]) => {
    const bd = document.getElementById('board-' + key), ch = document.getElementById('chips-' + key);
    if (!bd || !ch) return;
    let seed = 7;
    const rnd = (a, b) => { seed = (seed * 9301 + 49297) % 233280; return a + (b - a) * seed / 233280; };
    const pin = (i, anim) => {
      const n = B.notes[i], f = document.createElement('figure');
      f.className = 'note' + (anim && !reduce ? ' new' : '');
      f.style.setProperty('--r', rnd(-3, 3).toFixed(2) + 'deg');
      f.style.setProperty('--dx', rnd(-24, 24).toFixed(0) + 'px');
      f.style.setProperty('--dy', rnd(-8, 8).toFixed(0) + 'px');
      const said = B.strike ? `<s>„${esc(n[0])}“</s>` : esc(n[0]);
      f.innerHTML = `<p class="k">${esc(B.k1)}</p><p class="said">${said}</p><p class="k k2">${esc(B.k2)}</p><p class="heard">${B.strike ? '„' + esc(n[1]) + '“' : esc(n[1])}</p>${n[4] ? `<p class="foot"><a class="go" href="${esc(n[2])}" data-ev="zettel-${key}-${i}">${esc(n[4])}</a></p>` : `<p class="foot">${esc(n[2])}</p>`}`;
      [...bd.children].forEach(o => { o.classList.add('old'); o.classList.remove('new'); });
      bd.appendChild(f);
      while (bd.children.length > 3) bd.firstChild.remove();
    };
    B.notes.forEach((n, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.textContent = n[3] || '„' + n[0] + '“';
      b.setAttribute('aria-pressed', i === 0);
      b.addEventListener('click', () => {
        if (b.getAttribute('aria-pressed') === 'true') return;
        [...ch.children].forEach(o => o.setAttribute('aria-pressed', o === b));
        pin(i, true);
      });
      ch.appendChild(b);
    });
    pin(2, false); pin(1, false); pin(0, false);
  });
}
{
  // Werkzeug-Reiter
  const tabs = [...document.querySelectorAll('.tabs [role=tab]')];
  const sel = (t, focus) => { tabs.forEach(o => { const on = o === t; o.setAttribute('aria-selected', on); o.tabIndex = on ? 0 : -1; document.getElementById(o.getAttribute('aria-controls')).hidden = !on; }); if (focus) t.focus(); };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => sel(t));
    t.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); sel(tabs[(i + d + tabs.length) % tabs.length], true); } });
  });

  // Systembrett: Figuren ziehen, drehen, Ergebnis zeigen (Beispiel nach festen Regeln, ohne KI)
  const brett = document.getElementById('brett');
  if (brett) {
    const start = [['Du', 50, 62, 'du', 0], ['Tom', 22, 30, '', 90], ['Aylin', 78, 28, '', 270], ['Miriam', 80, 74, '', 315], ['Chefin', 12, 80, '', 75], ['Thema', 50, 22, 'thema', 0]];
    const tools = document.getElementById('brett-tools'), out = document.getElementById('brett-out');
    let figs = [], sel = null, shown = false;
    const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
    const draw = f => { f.el.style.left = f.x + '%'; f.el.style.top = f.y + '%'; f.d.style.transform = `rotate(${f.r}deg)`; f.el.classList.toggle('sel', f === sel); };
    const showTools = () => {
      if (!sel) { tools.innerHTML = '<span>Tipp eine Figur an, um sie zu drehen.</span>'; return; }
      tools.innerHTML = `<span><b>${sel.n}</b> schaut</span>${sel.c === 'thema' ? '<span>(Themen haben keine Blickrichtung)</span>' : '<button type="button" data-t="-45" aria-label="nach links drehen">↺</button><button type="button" data-t="45" aria-label="nach rechts drehen">↻</button>'}`;
    };
    const changed = () => { figs.forEach(draw); showTools(); if (shown) read(); };
    const select = f => { sel = f; changed(); };
    tools.addEventListener('click', e => { const b = e.target.closest('button'); if (!b || !sel) return; sel.r = (sel.r + Number(b.dataset.t) + 360) % 360; changed(); });

    // Lesen: Abstände in Pixeln, 0° = Blick nach oben
    const pos = f => { const b = brett.getBoundingClientRect(); return { x: f.x / 100 * b.width, y: f.y / 100 * b.height, w: b.width }; };
    const ang = (a, b) => { const p = pos(a), q = pos(b); return (Math.atan2(q.x - p.x, -(q.y - p.y)) * 180 / Math.PI + 360) % 360; };
    const facing = (a, b) => { if (a.c === 'thema') return 'neutral'; let d = Math.abs(a.r - ang(a, b)) % 360; if (d > 180) d = 360 - d; return d <= 35 ? 'zu' : d >= 145 ? 'ruecken' : 'seitlich'; };
    const dist = (a, b) => { const p = pos(a), q = pos(b); return Math.hypot(p.x - q.x, p.y - q.y) / p.w; };
    const edge = f => f.x < 16 || f.x > 84 || f.y < 20 || f.y > 80;
    const name = f => f.n === 'Thema' ? 'das Thema' : f.n === 'Chefin' ? 'die Chefin' : f.n;
    const Name = f => { const s = name(f); return s.charAt(0).toUpperCase() + s.slice(1); };
    const zu = f => f.n === 'Thema' ? 'zum Thema' : f.n === 'Chefin' ? 'zur Chefin' : 'zu ' + f.n;
    const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' und ' + a[a.length - 1];
    const List = fs => { const s = list(fs.map(name)); return s.charAt(0).toUpperCase() + s.slice(1); };
    function read() {
      const du = figs.find(f => f.c === 'du'), people = figs.filter(f => f.c !== 'thema'), thema = figs.find(f => f.c === 'thema');
      const others = people.filter(f => f !== du), chef = figs.find(f => f.n === 'Chefin'), team = others.filter(f => f !== chef);
      // Jede Figur schaut auf genau eine Figur: die, die ihrer Blickrichtung am nächsten ist (höchstens 35° daneben)
      const diff = (a, b) => { let d = Math.abs(a.r - ang(a, b)) % 360; return d > 180 ? 360 - d : d; };
      const target = new Map(figs.map(a => [a, a.c === 'thema' ? null : figs.filter(b => b !== a && diff(a, b) <= 35).sort((b, c) => diff(a, b) - diff(a, c))[0] || null]));
      const sees = (a, b) => target.get(a) === b;
      // 1. Was auffällt (Beobachtung)
      const obs = [];
      const unseen = others.filter(f => !figs.some(o => o !== f && sees(o, f)));
      if (unseen.length) obs.push(`${List(unseen)} ${unseen.length > 1 ? 'werden' : 'wird'} von niemandem angeschaut.`);
      const backs = others.filter(f => facing(f, du) === 'ruecken');
      if (backs.length) obs.push(`${List(backs)} ${backs.length > 1 ? 'kehren' : 'kehrt'} dir den Rücken zu.`);
      const lookDu = figs.filter(f => f !== du && sees(du, f));
      obs.push(lookDu.length ? `Du selbst schaust ${list(lookDu.map(zu))}.` : 'Du selbst schaust auf keine der anderen Figuren.');
      const pairs = [];
      for (let i = 0; i < others.length; i++) for (let j = i + 1; j < others.length; j++) { const a = others[i], b = others[j]; if (sees(a, b) && sees(b, a)) pairs.push([a, b]); }
      if (pairs.length) obs.push(`${Name(pairs[0][0])} und ${name(pairs[0][1])} schauen sich an.`);
      // 2. Muster suchen: eine Hypothese, eine Frage, ein Versuch
      const nearT = thema ? others.slice().sort((a, b) => dist(a, thema) - dist(b, thema))[0] : null;
      const themaSeen = thema && people.some(f => sees(f, thema));
      const atDu = others.filter(f => sees(f, du));
      let hyp, ask, try_;
      const pair = pairs[0], third = pair && others.find(f => f !== pair[0] && f !== pair[1] && !sees(pair[0], f) && !sees(pair[1], f) && f !== chef);
      if (pair && third) {
        hyp = `${Name(pair[0])} und ${name(pair[1])} sind einander zugewandt, ${name(third)} steht außerhalb davon. Vielleicht ist das ein Dreieck, in dem die Nähe der beiden auch davon lebt, dass jemand draußen bleibt. Dann wäre der Platz von ${name(third)} kein Zufall, sondern Teil des Musters.`;
        ask = `Wenn ${name(third)} beschreiben müsste, wie ${name(pair[0])} und ${name(pair[1])} zueinander stehen: Was würde ${third.n === 'Tom' ? 'er' : 'sie'} sagen?`;
        try_ = `Stell ${name(third)} probeweise zwischen die beiden und schau, was sich an deinem Blick verändert.`;
      } else if (chef && sees(chef, du) && !sees(du, chef) && lookDu.some(f => team.includes(f))) {
        hyp = 'Die Chefin schaut auf dich, du schaust zum Team. Vielleicht stehst du zwischen den Stühlen und trägst Erwartungen von oben nach unten weiter, ohne dass beide Seiten sich direkt sehen.';
        ask = 'Was würde die Chefin über das Team sagen, wenn sie es einmal von deinem Platz aus sehen könnte?';
        try_ = 'Dreh dich probeweise so, dass du die Chefin und das Team zugleich im Blick hast. Wo müsstest du dafür stehen?';
      } else if (atDu.length >= 2) {
        hyp = `${List(atDu)} schauen auf dich. Vielleicht läuft vieles über dich: Das gibt dem Team Halt, und zugleich trägst du dadurch mehr, als eine Person tragen kann.`;
        ask = 'Was würde im Team als Erstes passieren, wenn du einen Schritt zurücktrittst?';
        try_ = 'Stell dich probeweise an den Rand und schau, wohin sich die Blicke dann richten würden.';
      } else if (thema && !themaSeen) {
        hyp = 'Niemand schaut zum Thema. Vielleicht ist es leichter, über die Beziehungen zu sprechen als über die Sache selbst. Oder das Thema ist für jemanden so heikel, dass alle lieber wegschauen.';
        ask = 'Wer würde als Erstes merken, dass das Thema geklärt ist, und woran?';
        try_ = 'Dreh dich probeweise zum Thema und spür nach, wie es ist, es direkt anzuschauen.';
      } else if (unseen.length) {
        const u = unseen[0];
        hyp = `${Name(u)} wird nicht angeschaut und hat trotzdem einen Platz im Bild. Vielleicht hat dieser Platz eine Funktion für das Ganze: Solange ${name(u)} außen steht, muss im Team etwas nicht angesprochen werden.`;
        ask = `Angenommen, ${name(u)} würde ab morgen von allen angeschaut: Wer wäre am meisten überrascht, und was würde sich für dich ändern?`;
        try_ = `Stell ${name(u)} probeweise neben dich und schau, was sich an deinem Blick verändert.`;
      } else if (nearT && dist(nearT, thema) < dist(du, thema)) {
        hyp = `${Name(nearT)} steht näher am Thema als du. Vielleicht trägt ${nearT.n === 'Tom' ? 'er' : 'sie'} schon mehr davon, als im Alltag sichtbar wird.`;
        ask = `Was würde ${name(nearT)} sagen, wie es ist, so nah am Thema zu stehen?`;
        try_ = 'Geh probeweise einen Schritt näher ans Thema und schau, wer dann wo steht.';
      } else {
        hyp = 'Das Bild wirkt recht ausgeglichen. Systemisch lohnt die Frage, was dieses Gleichgewicht zusammenhält, und was es kosten würde, wenn sich eine Figur bewegt.';
        ask = 'Wer im Bild hätte am meisten davon, wenn alles so bleibt, wie es ist?';
        try_ = 'Stell eine Figur probeweise um und schau, wie sich die anderen dann zueinander verhalten.';
      }
      out.hidden = false;
      out.innerHTML = `<p class="brett-k">Was auffällt</p><p>${obs.slice(0, 3).join(' ')}</p>`
        + `<p class="brett-k">Eine mögliche Lesart</p><p>${hyp} <span class="brett-hint">Das ist eine Hypothese, keine Tatsache.</span></p>`
        + `<p class="brett-k">Eine Frage dazu</p><p class="kk-q">„${ask}“</p>`
        + `<p class="brett-k">Zum Ausprobieren</p><p>${try_}</p>`
        + '<p class="brett-note">Das Brett zeigt dein inneres Bild, nicht die Wirklichkeit. Auf dieser Seite entsteht der Text nach festen Regeln. In ALMA liest die KI dein Brett frei, bildet Hypothesen und fragt nach.</p>';
    }

    const place = () => {
      brett.innerHTML = ''; sel = null; shown = false; out.hidden = true;
      figs = start.map(([n, x, y, c, r]) => {
        const el = document.createElement('div'); el.className = 'fig ' + c; el.textContent = n;
        const d = document.createElement('i'); d.className = 'dir'; el.appendChild(d);
        el.tabIndex = 0; el.setAttribute('role', 'button'); el.setAttribute('aria-label', n + '. Pfeiltasten verschieben, Q und E drehen.');
        const f = { n, x, y, c, r, el, d };
        el.addEventListener('pointerdown', e => {
          brett.appendChild(el); el.setPointerCapture(e.pointerId); select(f);
          const mv = ev => { const b = brett.getBoundingClientRect(); f.x = clamp((ev.clientX - b.left) / b.width * 100, 5, 95); f.y = clamp((ev.clientY - b.top) / b.height * 100, 10, 90); changed(); };
          const up = () => { el.removeEventListener('pointermove', mv); el.removeEventListener('pointerup', up); };
          el.addEventListener('pointermove', mv); el.addEventListener('pointerup', up);
        });
        el.addEventListener('focus', () => { if (sel !== f) select(f); });
        el.addEventListener('keydown', e => {
          const m = { ArrowLeft: [-3, 0], ArrowRight: [3, 0], ArrowUp: [0, -4], ArrowDown: [0, 4] }[e.key];
          if (m) { e.preventDefault(); f.x = clamp(f.x + m[0], 5, 95); f.y = clamp(f.y + m[1], 10, 90); changed(); }
          else if ((e.key === 'q' || e.key === 'e') && f.c !== 'thema') { f.r = (f.r + (e.key === 'q' ? -45 : 45) + 360) % 360; changed(); }
        });
        brett.appendChild(el); return f;
      });
      changed();
    };
    place();
    document.getElementById('brett-reset').addEventListener('click', place);
    document.getElementById('brett-go').addEventListener('click', () => { shown = true; read(); out.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); });
  }

  // Konfliktkompass: ein Satz, vier mögliche Ebenen
  const k = document.getElementById('kompass');
  if (k) {
    const out = document.getElementById('kompass-q');
    k.querySelectorAll('.kk-opts button').forEach(b => b.addEventListener('click', () => {
      k.querySelectorAll('.kk-opts button').forEach(o => o.setAttribute('aria-pressed', o === b));
      out.innerHTML = `<p class="kk-a"><b>Beobachtet:</b> Toms Satz. <b>Vermutet:</b> ${b.dataset.a}</p><p class="kk-q"><span>ALMA fragt dich:</span>„${b.dataset.q}“</p><p class="kk-g">${b.dataset.g}</p>`;
    }));
  }
}
{
  // Ja-Straße: antippen, zählen, nächsten Schritt zeigen
  document.querySelectorAll('.yes').forEach(y => {
    const key = y.id.slice(4), out = document.getElementById('yes-out-' + key), cta = document.getElementById('yes-cta-' + key);
    let r; try { r = JSON.parse(y.dataset.r); } catch (e) { r = []; }
    y.addEventListener('click', e => {
      const b = e.target.closest('.yes-i'); if (!b) return;
      b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true');
      const n = y.querySelectorAll('[aria-pressed=true]').length;
      out.textContent = r[Math.min(n, r.length - 1)] || '';
      cta.hidden = n === 0;
    });
  });
  // Fester Knopf unten
  const st = document.querySelector('.sticky'), hero = document.querySelector('.hero'), fin = document.querySelector('.final');
  if (st && hero && 'IntersectionObserver' in window) {
    let past = false, atEnd = false;
    const upd = () => st.classList.toggle('on', past && !atEnd);
    new IntersectionObserver(([e]) => { past = !e.isIntersecting; upd(); }).observe(hero);
    if (fin) new IntersectionObserver(([e]) => { atEnd = e.isIntersecting; upd(); }).observe(fin);
  }
}

