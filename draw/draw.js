// spriteer.com: what is drawn on the 8 × 8 grid is the army on the field, at once (tools/site.py).
import { sprite, drawFrame, hex } from '/js/pixels.js';
const $ = s => document.querySelector(s), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rgba = h => ((parseInt(h.slice(1), 16) << 8) | 0xff) >>> 0;
const COLORS = ['#000000', '#ffffff', '#ff004d', '#ffa300', '#ffec27', '#00e436', '#29adff', '#e6b47a'];   // the colours of the app; the last place rubs out
let face; try { face = Uint32Array.from(JSON.parse(sessionStorage.getItem('face'))); } catch {}
if (face?.length !== 64) face = sprite('hero_idle');
let color = rgba(COLORS[2]);

// The grid
const grid = $('#grid'), g = grid.getContext('2d');
const show = () => { g.clearRect(0, 0, 8, 8); drawFrame(g, face, 0, 0, 1); };
const put = (x, y, v) => { if (x < 0 || y < 0 || x > 7 || y > 7 || face[y * 8 + x] === v) return; face[y * 8 + x] = v; show(); };
let from = null, ink = 0;
const cell = e => { const b = grid.getBoundingClientRect(), k = grid.clientWidth / 8; return [Math.floor((e.clientX - b.left - grid.clientLeft) / k), Math.floor((e.clientY - b.top - grid.clientTop) / k)]; };
grid.onpointerdown = e => { e.preventDefault(); grid.setPointerCapture(e.pointerId); const [x, y] = from = cell(e); ink = face[y * 8 + x] === color ? 0 : color; put(x, y, ink); };
grid.onpointermove = e => { if (!from) return; const to = cell(e), n = Math.max(Math.abs(to[0] - from[0]), Math.abs(to[1] - from[1])); for (let i = 1; i <= n; i++) put(Math.round(from[0] + (to[0] - from[0]) * i / n), Math.round(from[1] + (to[1] - from[1]) * i / n), ink); from = to; };
grid.onpointerup = grid.onpointercancel = () => { from = null; try { sessionStorage.setItem('face', JSON.stringify([...face])); } catch {} };
$('#paint').append(...COLORS.map((c, i) => { const b = document.createElement('button'); b.type = 'button'; b.style.setProperty('--c', c); b.setAttribute('aria-label', c); b.setAttribute('aria-pressed', rgba(c) === color);
  b.onclick = () => { color = rgba(c); for (const o of $('#paint').children) o.setAttribute('aria-pressed', o === b); }; return b; }));

// The field: a green land in the sea. Yours come from the left, blue around them; the enemy from the right, red around them.
const f = $('#field').getContext('2d'), W = 200, H = 128, TOP = 8, LEFT = 10, land = new OffscreenCanvas(W, H), l = land.getContext('2d');
{
  let s = 11; const r = n => (s = s * 16807 % 2147483647) % n, box = (c, x, y, w, h) => { l.fillStyle = c; l.fillRect(x, y, w, h); };
  box('#122a40', 0, 0, W, H); for (let i = 0; i < 26; i++) box('#18374f', r(W) - 8, r(H), 10 + r(20), 2 + r(5)); for (let i = 0; i < 16; i++) box('#2a5a76', r(W), r(H), 2, 1);
  const w = W - LEFT * 2, h = H - TOP * 2 - 4; box('#2a5a76', LEFT - 1, TOP + 1, w + 2, h + 5); box('#54402a', LEFT, TOP + 1, w, h + 3); box('#7d6038', LEFT + 1, TOP + 1, w - 2, h + 1); box('#a5d768', LEFT, TOP, w, h); box('#7ac252', LEFT + 1, TOP + 1, w - 2, h - 1);
  for (let i = 0; i < 22; i++) box('#6cad4b', LEFT + 3 + r(w - 24), TOP + 3 + r(h - 12), 8 + r(14), 3 + r(6));
  for (let i = 0; i < 90; i++) box(i % 5 ? '#a5d768' : '#ffd34a', LEFT + 3 + r(w - 6), TOP + 3 + r(h - 6), i % 5 ? 2 : 1, 1);
}
const ring = (fr, x, y, c, flip) => { f.fillStyle = c; const on = (a, b) => a >= 0 && b >= 0 && a < 8 && b < 8 && fr[b * 8 + (flip ? 7 - a : a)] & 0xff;
  for (let b = -1; b < 9; b++) for (let a = -1; a < 9; a++) if (!on(a, b) && (on(a - 1, b) || on(a + 1, b) || on(a, b - 1) || on(a, b + 1))) f.fillRect(x + a, y + b, 1, 1); drawFrame(f, fr, x, y, 1, flip); };
const FOES = ['zombie', 'slime', 'bat', 'skeleton', 'spider'].map(n => ({ idle: sprite(n + '_idle'), die: sprite(n + '_die') }));
const ROWS = [14, 28, 42, 56, 70, 84, 98], T = 11;
// Every row is a small war of three against three, each a little later: they come, they meet, the enemy falls one by one, yours march on.
const scene = t => {
  f.drawImage(land, 0, 0);
  ROWS.forEach((y, i) => {
    const u = (t + i * 2.9) % T, meet = 84 + i * 5 % 4 * 9, hop = v => Math.floor(v * 5) % 2, down = u < 4 ? 0 : Math.min(3, Math.floor((u - 3.4) / .7)), foe = FOES[i % FOES.length];
    const walk = u < 3.4 || u > 5.6, front = u < 3.4 ? 38 + (meet - 38) * u / 3.4 : u < 5.6 ? meet + down * 11 : Math.min(180, meet + 33 + (u - 5.6) * 22);
    for (let k = 2; k >= 0; k--) {
      const x = Math.round(front - k * 11); if (u < T - .3) ring(face, x + (!walk && !k && hop(u * 1.3) ? 1 : 0), y - (walk ? hop(u + k * .13) : 0), '#2558ab', false);
      const e = Math.round(u < 3.4 ? 174 - (174 - meet - 10) * u / 3.4 : meet + 10) + k * 11 - (u < 3.4 ? k * 2 * (1 - u / 3.4) | 0 : 0), fell = 4.1 + k * .7;
      if (u < fell) { if (e < 183) ring(foe.idle, e, y - (u < 3.4 ? hop(u + k * .13 + .1) : 0), '#9c2a22', true); } else if (u < fell + .5 && hop(u * 1.6)) drawFrame(f, foe.die, e, y, 1, true);
    }
  });
};
show();
let seen = true; new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe($('#field'));
let was = 0; const tick = ms => { if (seen && ms - was > 60) { was = ms; scene(still ? 4.2 : ms / 1000 + 2); } requestAnimationFrame(tick); }; requestAnimationFrame(tick);
