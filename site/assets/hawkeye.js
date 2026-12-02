/* Prototyp „Hawk-Eye“: 3D-Ball → Portal → Aufschlag mit TV-Tracking → Platz von oben + halbes Buchungs-Paneel */
import * as THREE from './vendor/three.module.min.js';

const $ = (s) => document.querySelector(s);
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const seg = (p, a, b) => clamp((p - a) / (b - a));
const ease = (t) => 1 - Math.pow(1 - t, 3);
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const mobile = () => innerWidth < 760;

/* ---------- 3D-Tennisball (Filz + Naht als eigene Textur) ---------- */
function ballTexture() {
  const W = 2048, H = 1024, c = document.createElement('canvas'); c.width = W; c.height = H;
  const g = c.getContext('2d');
  g.fillStyle = '#d8de55'; g.fillRect(0, 0, W, H);
  // Filz: viele feine Fasern
  for (let i = 0; i < 90000; i++) {
    const x = Math.random() * W, y = Math.random() * H, l = 2 + Math.random() * 5, a = Math.random() * Math.PI;
    const s = 200 + Math.random() * 55; g.strokeStyle = `rgba(${s},${s + 10},${70 + Math.random() * 40},${0.18 + Math.random() * 0.25})`;
    g.lineWidth = 0.8; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
  // Naht: klassische Tennisball-Kurve, in Kugelkoordinaten auf die Textur projiziert
  const seam = []; const N = 1600, A = 0.44;
  for (let i = 0; i <= N; i++) {
    const t = (i / N) * Math.PI * 2;
    const x = Math.cos(t) + A * Math.cos(3 * t), y = Math.sin(t) - A * Math.sin(3 * t), z = 2 * Math.sqrt(A * (1 - A)) * Math.sin(2 * t);
    const r = Math.hypot(x, y, z); const lon = Math.atan2(y / r, x / r), lat = Math.asin(z / r);
    seam.push([(lon / (2 * Math.PI) + 0.5) * W, (0.5 - lat / Math.PI) * H]);
  }
  const drawSeam = (w, col) => { g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); seam.forEach(([x, y], i) => { if (i && Math.abs(x - seam[i - 1][0]) > W / 2) g.moveTo(x, y); else if (i) g.lineTo(x, y); else g.moveTo(x, y); }); g.stroke(); };
  drawSeam(30, 'rgba(255,255,255,0.35)'); drawSeam(18, '#f6f7ea');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const canvas = $('#ball3d');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(2, devicePixelRatio));
const scene = new THREE.Scene();
const cam = new THREE.PerspectiveCamera(35, 1, 0.1, 100); cam.position.set(0, 0, 8);
const ball = new THREE.Mesh(new THREE.SphereGeometry(1, 128, 128), new THREE.MeshStandardMaterial({ map: ballTexture(), roughness: 0.95, metalness: 0 }));
ball.rotation.set(0.4, 0.2, 0.1); scene.add(ball);
scene.add(new THREE.HemisphereLight(0xfffdf5, 0xb9c4a8, 1.2));
const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(-3, 4, 5); scene.add(key);
const rim = new THREE.DirectionalLight(0xe9f1e6, 1.0); rim.position.set(4, -2, -3); scene.add(rim);
const shadow = new THREE.Mesh(new THREE.CircleGeometry(1.1, 64), new THREE.MeshBasicMaterial({ color: 0x24262a, transparent: true, opacity: 0.12 }));
shadow.rotation.x = -Math.PI / 2; shadow.position.y = -1.35; shadow.scale.set(1, 0.35, 1); scene.add(shadow);
function size() { const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
size(); addEventListener('resize', size);

/* ---------- Film: per Scroll spulen, sonst Standbild mit Kamerafahrt ---------- */
const film = $('#film'), vid = $('#filmVideo'), still = $('#filmStill');
const src = mobile() ? 'assets/video/aufschlag-m.mp4' : 'assets/video/aufschlag.mp4';
fetch(src, { method: 'HEAD' }).then(r => { if (r.ok) { vid.src = src + '?v=8'; vid.addEventListener('loadedmetadata', () => film.classList.add('has-video'), { once: true }); } }).catch(() => {});

/* ---------- Buchung im Paneel ---------- */
const days = $('#hxDays'), hours = $('#hxHours'), wd = ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'];
let day = 0, hour = null;
const rnd = (s) => { const x = Math.sin(s) * 10000; return x - Math.floor(x); };
for (let d = 0; d < 7; d++) { const dt = new Date(); dt.setDate(dt.getDate() + d); const b = document.createElement('button'); b.type = 'button'; b.textContent = d ? `${wd[dt.getDay()]} ${dt.getDate()}.` : 'Heute'; b.setAttribute('aria-pressed', !d); b.onclick = () => { day = d; hour = null; [...days.children].forEach(x => x.setAttribute('aria-pressed', x === b)); drawHours(); }; days.appendChild(b); }
function drawHours() {
  hours.innerHTML = ''; let free = 0;
  for (let h = 7; h <= 21; h++) { const n = [1, 2, 3, 4, 5, 6].filter(c => rnd(day * 97 + h * 13 + c * 7) < .15 + (h >= 17 && h <= 20 ? .45 : 0)).length; const full = n >= 6; if (!full) free++; const b = document.createElement('button'); b.type = 'button'; b.textContent = h; b.className = full ? 'busy' : ''; b.disabled = full; b.setAttribute('aria-label', full ? `${h} Uhr belegt` : `${h} Uhr, ${6 - n} Plätze frei`); b.setAttribute('aria-pressed', h === hour); b.onclick = () => { hour = h; [...hours.children].forEach(x => x.setAttribute('aria-pressed', x === b)); $('#hxSum').textContent = `${6 - n} von 6 Plätzen frei um ${h} Uhr · Gast 20 € (Beispiel)`; }; hours.appendChild(b); }
  $('#hxSum').textContent = `${free} Stunden mit freien Plätzen – Stunde wählen`;
}
drawHours();

/* ---------- Scroll-Steuerung ---------- */
const stage = $('#stage'), intro = $('#intro'), arc = $('#arc'), dot = $('#dot'), landing = $('#landing'), court = $('#court');
const L = arc.getTotalLength(); arc.style.strokeDasharray = L;
const lines = [...document.querySelectorAll('.hx-line')];
let prog = 0, t0 = performance.now();
function onScroll() { const r = stage.getBoundingClientRect(); prog = clamp(-r.top / (r.height - innerHeight)); }
addEventListener('scroll', onScroll, { passive: true }); onScroll();

function frame(now) {
  const p = prog, t = (now - t0) / 1000;
  /* A · Ball dreht sich und fliegt auf dich zu (0 – 0.22) */
  const a = ease(seg(p, 0.02, 0.22));
  ball.rotation.y = t * 0.5 + p * 9; ball.rotation.x = 0.4 + Math.sin(t * 0.6) * 0.1 + p * 2;
  // Ball steht rechts (Handy: oben), die Kamera fliegt auf ihn zu und richtet sich dabei auf ihn aus
  const bx = mobile() ? 0 : 1.55, by = mobile() ? 1.05 : 0.15;
  ball.position.set(bx, by + Math.sin(t * 1.4) * 0.06 * (1 - a), 0);
  shadow.position.set(bx, by - 1.35, 0);
  cam.position.set(bx * a, by * a, 8 - a * 7.2); cam.lookAt(bx * a, by * a, 0);
  shadow.material.opacity = 0.12 * (1 - a);
  renderer.render(scene, cam);
  // sichtbarer Ballradius + Bildschirmposition → Kreismaske des Films (Portal)
  const v = ball.position.clone().project(cam);
  const cx = (v.x + 1) / 2 * innerWidth, cy = (1 - v.y) / 2 * innerHeight;
  const dist = cam.position.distanceTo(ball.position);
  const rPx = (1 / (Math.tan((cam.fov * Math.PI / 180) / 2) * dist)) * (innerHeight / 2);
  const diag = Math.hypot(innerWidth, innerHeight);
  const portal = seg(p, 0.12, 0.24);
  const circle = portal > 0 ? Math.min(diag, rPx * (0.96 + portal * 0.5)) : 0;
  film.style.clipPath = `circle(${p > 0.24 ? diag : circle}px at ${cx.toFixed(0)}px ${cy.toFixed(0)}px)`;
  intro.style.opacity = p < 0.2 ? 1 : (1 - seg(p, 0.2, 0.26)).toFixed(3);
  intro.style.pointerEvents = p > 0.2 ? 'none' : '';
  intro.querySelector('.hx-intro__txt').style.transform = `translateY(${-a * 40}px)`;
  intro.style.background = `rgba(241,236,226,${(1 - seg(p, 0.1, 0.2)).toFixed(3)})`;

  /* B · Aufschlag mit Tracking (0.26 – 0.64) */
  const b = seg(p, 0.38, 0.545);
  if (vid.readyState >= 2 && vid.duration) { const tt = seg(p, 0.24, 0.62) * (vid.duration - 0.05); if (Math.abs(vid.currentTime - tt) > 0.03) vid.currentTime = tt; }
  else { still.style.transform = `scale(${1.12 - seg(p, 0.2, 0.62) * 0.1})`; }
  arc.style.strokeDashoffset = L * (1 - b);
  const pt = arc.getPointAtLength(L * b); dot.setAttribute('cx', pt.x); dot.setAttribute('cy', pt.y);
  dot.style.opacity = p > 0.375 && p < 0.66 ? 1 : 0;
  $('#arcGhost').style.opacity = p > 0.37 && p < 0.66 ? 1 : 0;
  arc.style.opacity = p < 0.68 ? 1 : 1 - seg(p, 0.68, 0.72);
  $('#speed').textContent = Math.round(187 * ease(seg(p, 0.38, 0.47)));
  $('#spin').textContent = Math.round(2400 * ease(seg(p, 0.40, 0.52))).toLocaleString('de-DE');
  $('#tagSpeed').classList.toggle('is-on', p > 0.38 && p < 0.66);
  $('#tagSpin').classList.toggle('is-on', p > 0.40 && p < 0.66);
  const landed = p > 0.545 && p < 0.68; landing.style.opacity = landed ? 1 : 0; $('#tagIn').classList.toggle('is-on', landed);
  lines.forEach(l => l.classList.toggle('is-on', p >= +l.dataset.from && p < +l.dataset.to));

  /* C · Tracking-Linien werden zum Platz von oben, halbes Paneel fährt ein (0.64 – 1) */
  const c = ease(seg(p, 0.64, 0.76));
  court.style.opacity = c; court.style.transform = `translate(${mobile() ? 0 : c * 180}px, 0)`; court.style.transformOrigin = '800px 450px';
  film.style.filter = `saturate(${1 - c * 0.5}) brightness(${1 - c * 0.15})`;
  const pan = ease(seg(p, 0.70, 0.82));
  $('#panel').style.transform = mobile() ? `translateY(${(1 - pan) * 101}%)` : `translateX(${(pan - 1) * 101}%)`;
  $('#prog').style.width = (p * 100).toFixed(1) + '%';
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
