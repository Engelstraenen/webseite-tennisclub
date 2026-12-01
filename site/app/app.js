/* Club-App TC Kreidelinie – Demo-PWA, alle Daten lokal. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = { get: (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, set: (k, v) => localStorage.setItem(k, JSON.stringify(v)) };
  const push = (t, s) => { $('#pushT').textContent = t; $('#pushS').textContent = s || ''; $('#push').classList.add('on'); clearTimeout(push.t); push.t = setTimeout(() => $('#push').classList.remove('on'), 3800); };

  /* Tabs */
  const titles = { buchen: 'Platz buchen', partner: 'Partnerbörse', spiel: 'Spielplan', ausweis: 'Mein Ausweis' };
  const show = (v) => { $$('.view').forEach(x => x.classList.toggle('is-on', x.id === 'v-' + v)); $$('.tabs button').forEach(b => b.classList.toggle('on', b.dataset.v === v)); $('#title').textContent = titles[v]; history.replaceState(null, '', '#' + v); };
  $$('.tabs button').forEach(b => b.addEventListener('click', () => show(b.dataset.v)));
  if (titles[location.hash.slice(1)]) show(location.hash.slice(1));

  /* Buchen */
  const today = new Date(), wd = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
  let day = 0, pick = null;
  const mine = store.get('tk-mine', []);
  const rnd = (s) => { const x = Math.sin(s) * 10000; return x - Math.floor(x); };
  const busy = (d, h, c) => { const dow = (today.getDay() + d) % 7, we = dow === 0 || dow === 6; const p = .15 + (h >= 17 && h <= 20 ? .45 : 0) + (we && h >= 9 && h <= 13 ? .45 : 0); return rnd(d * 97 + h * 13 + c * 7) < p; };
  const dateOf = (d) => { const x = new Date(today); x.setDate(today.getDate() + d); return x; };
  for (let d = 0; d < 7; d++) { const x = dateOf(d), b = document.createElement('button'); b.dataset.d = d; b.innerHTML = `${d ? wd[x.getDay()] : 'Heute'}<small>${x.getDate()}.${x.getMonth() + 1}.</small>`; b.setAttribute('aria-pressed', !d); b.addEventListener('click', () => { day = d; $$('#aDays button').forEach(y => y.setAttribute('aria-pressed', y === b)); grid(); }); $('#aDays').appendChild(b); }
  const isMine = (d, h, c) => mine.some(m => m.k === `${dateOf(d).toDateString()}|${h}|${c}`);
  function grid() {
    let t = '<thead><tr><th scope="col">Uhr</th>' + [1, 2, 3, 4, 5, 6].map(c => `<th scope="col">P${c}</th>`).join('') + '</tr></thead><tbody>';
    for (let h = 7; h <= 21; h++) { t += `<tr><th scope="row">${h}</th>`; for (let c = 1; c <= 6; c++) { const m = isMine(day, h, c), b = !m && busy(day, h, c); t += `<td><button data-h="${h}" data-c="${c}" class="${m ? 'mine' : b ? 'busy' : ''}" ${b ? 'disabled' : ''} aria-label="Platz ${c}, ${h} Uhr, ${m ? 'meine Buchung' : b ? 'belegt' : 'frei'}">${m ? '✓' : b ? '' : 'frei'}</button></td>`; } t += '</tr>'; }
    $('#aGrid').innerHTML = t + '</tbody>';
  }
  $('#aGrid').addEventListener('click', e => { const b = e.target.closest('button'); if (!b || b.disabled || b.classList.contains('mine')) return; pick = { h: +b.dataset.h, c: +b.dataset.c }; $('#aSheetT').textContent = `Platz ${pick.c} · ${pick.h}:00–${pick.h + 1}:00`; $('#aSheet').classList.add('on'); });
  $('#aCancel').addEventListener('click', () => $('#aSheet').classList.remove('on'));
  $('#aOk').addEventListener('click', () => {
    const x = dateOf(day), code = String(1000 + Math.floor(Math.random() * 9000));
    mine.push({ k: `${x.toDateString()}|${pick.h}|${pick.c}`, t: `${day ? wd[x.getDay()] : 'Heute'} ${x.getDate()}.${x.getMonth() + 1}. · Platz ${pick.c} · ${pick.h}:00`, code, table: [$('#aRacket').checked ? 'Leihschläger + Bälle' : '', $('#aMachine').checked ? 'Ballmaschine' : '', $('#aTable').checked ? `Tisch ab ${pick.h + 1}:00` : ''].filter(Boolean).join(' · ') });
    store.set('tk-mine', mine); $('#aSheet').classList.remove('on'); grid(); list();
    push('Platz gebucht', `Torcode ${code.split('').join(' ')}`);
    if ($('#aTable').checked) setTimeout(() => push('Dein Tisch ist bereit', `Terrasse, ab ${pick.h + 1}:00 Uhr – Getränke stehen kalt.`), 4200);
  });
  function list() { $('#aMine').innerHTML = mine.length ? mine.slice().reverse().map((m, i) => `<div class="card"><b>${m.t}</b><small>Torcode ${m.code.split('').join(' ')}${m.table ? ' · ' + m.table : ''}</small><button class="act" data-i="${mine.length - 1 - i}">Stornieren</button></div>`).join('') : '<div class="card"><small>Noch keine Buchung – oben ein grünes Feld antippen.</small></div>'; }
  $('#aMine').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; mine.splice(+b.dataset.i, 1); store.set('tk-mine', mine); grid(); list(); });
  grid(); list();

  /* Partner */
  const P = [['Anna', 17, 'Doppel · abends'], ['Tobias', 19, 'Einzel · morgens'], ['Mira', 15, 'Einzel · abends'], ['Kemal', 21, 'Doppel · morgens'], ['Sophie', 23, 'Einzel · abends'], ['Jan', 12, 'Einzel · morgens'], ['Ute', 18, 'Doppel · vormittags'], ['Felix', 16, 'Mixed · abends']];
  const lk = $('#aLk');
  const pl = () => { const me = +lk.value; $('#aLkOut').textContent = 'LK ' + me; const f = P.filter(p => Math.abs(p[1] - me) <= 3); $('#aPeople').innerHTML = f.length ? f.map(p => `<div class="card"><b>${p[0]} · LK ${p[1]}</b><small>${p[2]}</small><button class="act">Anfragen</button></div>`).join('') : '<div class="card"><small>Gerade niemand in deiner LK ± 3 – probier das Feierabend-Doppel am Samstag.</small></div>'; };
  lk.addEventListener('input', pl); pl();
  $('#aPeople').addEventListener('click', e => { const b = e.target.closest('.act'); if (!b) return; b.classList.add('sent'); b.textContent = 'Angefragt ✓'; push('Anfrage gesendet', 'Wenn zugesagt wird, schlagen wir einen freien Platz vor.'); });

  /* Spielplan */
  const rows = [['Einzel 1', 6, 4, 3], ['Einzel 2', 3, 6, 5], ['Einzel 3', 6, 2, 0]];
  const sc = () => { $('#aScore').innerHTML = rows.map(r => `<span>${r[0]}</span><span class="s">${r[1]}</span><span class="s">${r[2]}</span><span class="s">${r[3]}</span>`).join(''); };
  sc(); setInterval(() => { const r = rows[Math.floor(Math.random() * 3)]; if (r[3] < 6) { r[3]++; sc(); } }, 6000);
  $('#aFix').innerHTML = [['Sa 14:00', 'Damen 30 gegen TC Am Wald', 'Heimspiel · Grill danach'], ['Sa 10:00', 'Herren 40 bei TV Lindenhof', 'Auswärts'], ['So 10:00', 'U12 gegen TC Fliederweg', 'Heimspiel']].map(f => `<div class="card"><b>${f[0]} · ${f[1]}</b><small>${f[2]}</small></div>`).join('');

  /* Ausweis: Demo-Muster, erneuert sich */
  const code = () => { let s = ''; const seed = Math.floor(Date.now() / 30000); for (let y = 0; y < 21; y++) for (let x = 0; x < 21; x++) { const corner = (x < 7 && y < 7) || (x > 13 && y < 7) || (x < 7 && y > 13); const v = corner ? ((x % 6 === 0 || y % 6 === 0 || (x > 1 && x < 5 && y > 1 && y < 5)) && !(x > 13 && (x === 14 || y === 6) && false)) : rnd(seed + x * 31 + y * 17) > .52; if (corner) { const cx = x > 13 ? x - 14 : x, cy = y > 13 ? y - 14 : y; if (!((cx === 0 || cx === 6 || cy === 0 || cy === 6) || (cx > 1 && cx < 5 && cy > 1 && cy < 5))) continue; } else if (!v) continue; s += `<rect x="${x}" y="${y}" width="1" height="1"/>`; } $('#aCode').innerHTML = s; };
  code(); setInterval(code, 30000);
  let left = 30; setInterval(() => { left = 30 - Math.floor((Date.now() / 1000) % 30); $('#aCodeT').textContent = `Code erneuert sich in ${left} s`; }, 1000);

  $('#bell').addEventListener('click', () => push('Platz 3 ist frei geworden', 'Heute 18:00 – jetzt buchen?'));

  /* Installieren */
  let dp = null;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); dp = e; if (!store.get('tk-inst-x', false)) $('#install').classList.add('on'); });
  $('#instBtn').addEventListener('click', async () => { if (dp) { dp.prompt(); dp = null; } $('#install').classList.remove('on'); });
  $('#instX').addEventListener('click', () => { store.set('tk-inst-x', true); $('#install').classList.remove('on'); });
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
})();
