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

  // Systembrett: Figuren ziehen
  const brett = document.getElementById('brett');
  if (brett) {
    const start = [['Du', 50, 62, 'du', 0], ['Tom', 22, 30, '', 140], ['Aylin', 78, 28, '', 220], ['Miriam', 80, 74, '', 300], ['Chefin', 20, 78, '', 60], ['Thema', 50, 22, 'thema', 0]];
    const place = () => {
      brett.innerHTML = '';
      start.forEach(([n, x, y, c, r]) => {
        const f = document.createElement('div');
        f.className = 'fig ' + c; f.textContent = n; f.style.left = x + '%'; f.style.top = y + '%';
        const d = document.createElement('i'); d.className = 'dir'; d.style.transform = `rotate(${r}deg)`; f.appendChild(d);
        f.tabIndex = 0; f.setAttribute('role', 'button'); f.setAttribute('aria-label', n + ', mit Pfeiltasten verschieben');
        f.addEventListener('pointerdown', e => {
          brett.appendChild(f); f.setPointerCapture(e.pointerId);
          const mv = ev => { const b = brett.getBoundingClientRect(); f.style.left = Math.min(95, Math.max(5, (ev.clientX - b.left) / b.width * 100)) + '%'; f.style.top = Math.min(90, Math.max(10, (ev.clientY - b.top) / b.height * 100)) + '%'; };
          const up = () => { f.removeEventListener('pointermove', mv); f.removeEventListener('pointerup', up); };
          f.addEventListener('pointermove', mv); f.addEventListener('pointerup', up);
        });
        f.addEventListener('keydown', e => {
          const d = { ArrowLeft: [-3, 0], ArrowRight: [3, 0], ArrowUp: [0, -4], ArrowDown: [0, 4] }[e.key]; if (!d) return; e.preventDefault();
          f.style.left = Math.min(95, Math.max(5, parseFloat(f.style.left) + d[0])) + '%'; f.style.top = Math.min(90, Math.max(10, parseFloat(f.style.top) + d[1])) + '%';
        });
        brett.appendChild(f);
      });
    };
    place();
    document.getElementById('brett-reset').addEventListener('click', place);
  }

  // Konfliktkompass
  const k = document.getElementById('kompass');
  if (k) {
    const deg = { 'k-n': 0, 'k-o': 90, 'k-s': 180, 'k-w': 270 };
    k.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
      k.querySelectorAll('button').forEach(o => o.setAttribute('aria-pressed', o === b));
      document.getElementById('nadel').style.transform = `rotate(${deg[b.className]}deg)`;
      document.getElementById('kompass-q').textContent = b.dataset.q;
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

/* Ansicht umschalten: abgerundet oder eckig (nur Entwurf) */
(function(){
  var h=document.documentElement,bs=document.querySelectorAll('.look button');
  function set(v){h.classList.toggle('rund',v==='rund');bs.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.look===v))});try{localStorage.setItem('ls-look',v)}catch(e){}}
  var saved;try{saved=localStorage.getItem('ls-look')}catch(e){}
  if(saved)set(saved);
  bs.forEach(function(b){b.addEventListener('click',function(){set(b.dataset.look)})});
})();
