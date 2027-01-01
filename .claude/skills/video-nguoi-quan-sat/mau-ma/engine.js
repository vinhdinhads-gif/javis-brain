// Bộ xem trước cảnh bản đồ Norton Park: nền vệ tinh Esri 3 lớp, camera keyframe tự do (yaw/el/distKm/ox/oy, nội suy PCHIP),
// bảng điều khiển camera (chuột trái kéo, chuột phải xoay/nghiêng, lăn zoom), sao chép/dán JSON, đồng bộ audio.
import * as THREE from 'three';
export const W = 540, H = 960;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// ---------- nội suy PCHIP ----------
function pchip(xs, ys, x) {
  const n = xs.length; if (n === 1) return ys[0];
  if (x <= xs[0]) return ys[0]; if (x >= xs[n - 1]) return ys[n - 1];
  const h = [], d = [];
  for (let i = 0; i < n - 1; i++) { h.push(xs[i + 1] - xs[i]); d.push((ys[i + 1] - ys[i]) / h[i]); }
  const m = new Array(n).fill(0);
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) m[i] = 0;
    else { const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1]; m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]); }
  }
  let k = 0; while (x > xs[k + 1]) k++;
  const t = (x - xs[k]) / h[k], t2 = t * t, t3 = t2 * t;
  return (2 * t3 - 3 * t2 + 1) * ys[k] + (t3 - 2 * t2 + t) * h[k] * m[k] + (-2 * t3 + 3 * t2) * ys[k + 1] + (t3 - t2) * h[k] * m[k + 1];
}
export function camAt(kfs, t) {
  const k = [...kfs].sort((a, b) => a.t - b.t), xs = k.map(o => o.t);
  // mở vòng yaw để không xoay ngược 360°
  const yaw = [k[0].yaw]; for (let i = 1; i < k.length; i++) { let y = k[i].yaw; while (y - yaw[i - 1] > 180) y -= 360; while (y - yaw[i - 1] < -180) y += 360; yaw.push(y); }
  let seg = 0; while (seg < k.length - 2 && t > xs[seg + 1]) seg++;
  if (t >= xs[0] && t <= xs[xs.length - 1] && k[seg + 1]?.straight) {
    const a = k[seg], b = k[seg + 1];
    const u = ease((t - a.t) / Math.max(1e-6, b.t - a.t));
    const d0 = a.distKm, d1 = b.distKm;
    const d = d0 * Math.pow(d1 / d0, u);
    const ox = d1 <= d0 ? b.ox + (a.ox - b.ox) * (1 - u) * (d / d0) : a.ox + (b.ox - a.ox) * u * (d / d1);
    const oy = d1 <= d0 ? b.oy + (a.oy - b.oy) * (1 - u) * (d / d0) : a.oy + (b.oy - a.oy) * u * (d / d1);
    const oz = (a.oz || 0) + ((b.oz || 0) - (a.oz || 0)) * u;
    return { yaw: yaw[seg] + (yaw[seg + 1] - yaw[seg]) * u, el: a.el + (b.el - a.el) * u, distKm: d, ox, oy, oz };
  }
  return { yaw: pchip(xs, yaw, t), el: pchip(xs, k.map(o => o.el), t), distKm: Math.exp(pchip(xs, k.map(o => Math.log(o.distKm)), t)), ox: pchip(xs, k.map(o => o.ox), t), oy: pchip(xs, k.map(o => o.oy), t), oz: pchip(xs, k.map(o => o.oz || 0), t) };
}
// ---------- ảnh nền mờ viền ----------
function fadeTex(img, frac) {
  const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d');
  g.drawImage(img, 0, 0);
  if (frac > 0) {
    const m = document.createElement('canvas'); m.width = c.width; m.height = c.height; const mg = m.getContext('2d');
    const f = frac * c.width;
    const lin = (x0, y0, x1, y1, rx, ry, rw, rh) => { const gr = mg.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); mg.fillStyle = gr; mg.fillRect(rx, ry, rw, rh); };
    mg.fillStyle = '#000'; mg.fillRect(f, f, c.width - 2 * f, c.height - 2 * f);
    lin(0, 0, f, 0, 0, f, f, c.height - 2 * f); lin(c.width, 0, c.width - f, 0, c.width - f, f, f, c.height - 2 * f);
    lin(0, 0, 0, f, f, 0, c.width - 2 * f, f); lin(0, c.height, 0, c.height - f, f, c.height - f, c.width - 2 * f, f);
    for (const [cx, cy] of [[f, f], [c.width - f, f], [f, c.height - f], [c.width - f, c.height - f]]) {
      const gr = mg.createRadialGradient(cx, cy, 0, cx, cy, f); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); mg.fillStyle = gr;
      mg.fillRect(cx < c.width / 2 ? 0 : c.width - f, cy < c.height / 2 ? 0 : c.height - f, f, f);
    }
    g.globalCompositeOperation = 'destination-in'; g.drawImage(m, 0, 0);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
const loadImg = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
// độ sáng nền vệ tinh (0,5 cũ; giảm để khối 3D nổi bật hơn)
export const GROUND_K = 0.28;   // đã giảm 2 lần theo góp ý (0,5 -> 0,36 -> 0,28)
// ---------- khởi tạo ----------
export async function initScene(S) {
  const stage = document.getElementById('stage');
  // thu nhỏ khung 540x960 cho vừa cửa sổ xem (không ảnh hưởng độ phân giải dựng)
  const fit = () => { const s = Math.min(1, (innerHeight - 24) / H, (innerWidth - 24 - 14 - 250) / W); stage.style.transform = `scale(${s})`; stage.style.transformOrigin = 'top left'; stage.style.marginRight = `${-(1 - s) * W}px`; stage.style.marginBottom = `${-(1 - s) * H}px`; };
  fit(); addEventListener('resize', fit);
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(window.__PR || S.pixelRatio || 1); renderer.setSize(W, H); renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.shadowMap.enabled = true; stage.appendChild(renderer.domElement);
  const ov = document.createElement('canvas'); const OVS = window.__OVS || 2; ov.width = W * OVS; ov.height = H * OVS; ov.className = 'ov'; stage.appendChild(ov); const ctx = ov.getContext('2d'); ctx.scale(OVS, OVS);   // lớp chữ: x2 khi xem, x4 khi xuất 4K
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x0c1118);
  const camera = new THREE.PerspectiveCamera(S.fov || 40, W / H, 5, 400000);
  scene.add(new THREE.HemisphereLight(0xdfe9f5, 0x4a4436, 1.0));
  const sun = new THREE.DirectionalLight(0xfff1dc, 2.4); sun.position.set(-600, 900, 700); scene.add(sun);
  // nền 4 lớp (wide z=8, far z=12, mid z=15, near z=18)
  const meta = await (await fetch('assets/ground.json')).json(); const ground = {};
  for (const [name, fade, y] of [['wide', 0, -4.5], ['far', 0.22, -3], ['mid', 0.18, -1.5], ['near', 0.16, 0]]) {
    if (!meta[name]) continue;
    const m = meta[name], img = await loadImg(`assets/ground-${name}.jpg`);
    const mat = new THREE.MeshBasicMaterial({ map: fadeTex(img, fade), transparent: fade > 0, depthWrite: !fade, color: new THREE.Color(GROUND_K, GROUND_K, GROUND_K) });
    const pl = new THREE.Mesh(new THREE.PlaneGeometry(m.x1 - m.x0, m.y1 - m.y0), mat);
    pl.rotation.x = -Math.PI / 2; pl.position.set((m.x0 + m.x1) / 2, y, -(m.y0 + m.y1) / 2); pl.renderOrder = name === 'wide' ? 0 : name === 'far' ? 1 : name === 'mid' ? 2 : 3;
    scene.add(pl); ground[name] = { mesh: pl, mat };
  }
  // ---------- camera & keyframe ----------
  const KEY = 'datnen-apt-' + S.id;
  let K = JSON.parse(JSON.stringify(S.keyframes));
  const BASE = JSON.stringify(S.keyframes);
  // chỉ dùng bản đã lưu nếu nó được chỉnh từ đúng bộ keyframe mặc định hiện tại
  try { const sv = JSON.parse(localStorage.getItem(KEY) || 'null'); if (sv && sv.base === BASE) K = sv.keyframes; } catch (e) { }
  let free = null, t = 0, playing = false, t0 = 0;
  const audio = new Audio('assets/audio.mp3');
  function applyCam(c) {
    const el = clamp(c.el, 2, 89.5) * Math.PI / 180, yw = c.yaw * Math.PI / 180, d = c.distKm * 1000;
    const tgt = new THREE.Vector3(c.ox, c.oz || 0, -c.oy), dir = new THREE.Vector3(Math.sin(yw), 0, -Math.cos(yw));
    camera.position.copy(tgt).addScaledVector(dir, -d * Math.cos(el)); camera.position.y = (c.oz || 0) + d * Math.sin(el);
    camera.up.set(0, 1, 0); camera.lookAt(tgt); camera.near = Math.max(1, d * 0.02); camera.far = d * 60; camera.updateProjectionMatrix();
    scene.fog = c.el < 70 ? new THREE.Fog(0x9fb4c6, d * 2.2, d * 9) : null;
  }
  const project = (x, y, z = 0) => { const v = new THREE.Vector3(x, z, -y).project(camera); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, vis: v.z < 1 }; };
  // ---------- bảng điều khiển ----------
  const ui = document.getElementById('ui');
  ui.innerHTML = `<h3>${S.title}</h3><div class="row"><button id="bp">▶ Phát</button><button id="b0">⏮</button>
   <input id="ts" type="range" min="0" max="${S.duration}" step="0.01" value="0" style="flex:1"><span id="tt">0.00</span></div>
   <div class="row"><button id="badd">Thêm keyframe tại giây này</button><button id="bdel">Xoá keyframe gần nhất</button></div>
   <div class="row"><button id="bc">Về tâm dự án</button><button id="bm">Nền: vệ tinh</button><button id="bo">Lớp phủ: bật</button></div>
   <div class="row"><button id="bcopy">Sao chép JSON</button><button id="bpaste">Dán JSON</button><button id="breset">Khôi phục mặc định</button></div>
   <div id="cur" class="mono"></div><textarea id="js" class="mono" rows="9"></textarea>
   <p class="tip">Dừng ở giây bất kỳ rồi: giữ chuột trái kéo = dời bản đồ, chuột phải kéo = xoay (ngang) / nghiêng (dọc), lăn = zoom. Bấm "Thêm keyframe" để lưu. Tự lưu trong trình duyệt.</p>`;
  const $ = id => document.getElementById(id);
  let overlayOn = true, mode = 'sat';
  const save = () => { const js = { scene: S.id, mode, road: S.road || {}, keyframes: K.sort((a, b) => a.t - b.t) }; $('js').value = JSON.stringify(js); try { localStorage.setItem(KEY, JSON.stringify(Object.assign({ base: BASE }, js))); } catch (e) { } };
  save();
  const round = c => Object.assign({ t: +t.toFixed(2), yaw: +c.yaw.toFixed(1), el: +c.el.toFixed(1), distKm: +c.distKm.toFixed(3), ox: Math.round(c.ox), oy: Math.round(c.oy) }, c.oz ? { oz: Math.round(c.oz) } : {});
  $('bp').onclick = () => { playing = !playing; $('bp').textContent = playing ? '⏸ Dừng' : '▶ Phát'; free = null; if (playing) { if (t >= S.duration - 0.01) t = 0; t0 = performance.now() - t * 1000; audio.currentTime = (S.audioStart || 0) + t; audio.play().catch(() => { }); } else audio.pause(); };
  $('b0').onclick = () => { t = 0; free = null; };
  $('ts').oninput = e => { t = +e.target.value; free = null; playing = false; audio.pause(); $('bp').textContent = '▶ Phát'; };
  $('badd').onclick = () => { const c = free || camAt(K, t); K = K.filter(k => Math.abs(k.t - t) > 0.05); K.push(round(c)); free = null; save(); };
  $('bdel').onclick = () => { if (K.length <= 2) return; let bi = 0; K.forEach((k, i) => { if (Math.abs(k.t - t) < Math.abs(K[bi].t - t)) bi = i; }); K.splice(bi, 1); save(); };
  $('bc').onclick = () => { free = Object.assign({}, free || camAt(K, t), { ox: 0, oy: 0 }); };
  $('bm').onclick = () => { mode = mode === 'sat' ? 'bw' : 'sat'; $('bm').textContent = 'Nền: ' + (mode === 'sat' ? 'vệ tinh' : 'trắng đen'); for (const g of Object.values(ground)) { g.mat.color.setScalar(mode === 'sat' ? GROUND_K : 0.85); g.mesh.material.map.colorSpace = THREE.SRGBColorSpace; } stage.classList.toggle('bw', mode === 'bw'); save(); };
  $('bo').onclick = () => { overlayOn = !overlayOn; $('bo').textContent = 'Lớp phủ: ' + (overlayOn ? 'bật' : 'tắt'); };
  $('bcopy').onclick = () => { save(); navigator.clipboard?.writeText($('js').value); $('js').select(); };
  $('bpaste').onclick = () => { try { const js = JSON.parse($('js').value); K = js.keyframes; save(); } catch (e) { alert('JSON không hợp lệ'); } };
  $('breset').onclick = () => { K = JSON.parse(JSON.stringify(S.keyframes)); save(); };
  // chuột
  const cv = renderer.domElement; let drag = null; cv.oncontextmenu = e => e.preventDefault();
  cv.onmousedown = e => { playing = false; audio.pause(); $('bp').textContent = '▶ Phát'; drag = { b: e.button, x: e.clientX, y: e.clientY, c: Object.assign({}, free || camAt(K, t)) }; };
  window.onmouseup = () => drag = null;
  window.onmousemove = e => {
    if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y, c = Object.assign({}, drag.c);
    if (drag.b === 0) { const mpp = c.distKm * 1000 * 2 * Math.tan((S.fov || 40) * Math.PI / 360) / H; const yw = c.yaw * Math.PI / 180;
      // kéo bản đồ theo tay: phải màn hình = (cosψ, -sinψ), lên màn hình = (sinψ, cosψ)
      c.ox = drag.c.ox + (-dx * Math.cos(yw) + dy * Math.sin(yw)) * mpp; c.oy = drag.c.oy + (dx * Math.sin(yw) + dy * Math.cos(yw)) * mpp; }
    else { c.yaw = drag.c.yaw + dx * 0.3; c.el = clamp(drag.c.el - dy * 0.2, 5, 89.5); }
    free = c;
  };
  cv.onwheel = e => { e.preventDefault(); const c = Object.assign({}, free || camAt(K, t)); c.distKm = clamp(c.distKm * Math.exp(e.deltaY * 0.0012), 0.05, 200); free = c; };
  // ---------- vòng lặp ----------
  const st = { renderer, scene, camera, ctx, project, ground, THREE, get t() { return t; }, get overlayOn() { return overlayOn; } };
  if (S.setup) await S.setup(st);
  function frame(tt) {
    // khi xuất liền mạch: dùng bộ keyframe chung của cả video (window.__GK, thời gian tuyệt đối) để camera nối mượt qua các cảnh
    const c = free || (window.__GK ? camAt(window.__GK, (S.audioStart || 0) + tt) : camAt(K, tt)); applyCam(c);
    if (S.update) S.update(tt, st, c);
    renderer.render(scene, camera); if (S.post) S.post(st, tt, c);   // lớp hậu kỳ (glow) của từng cảnh
    window.__T = tt; window.__EL = c.el;   // cho light sweep / luồng sáng chân label dùng chung
    ctx.clearRect(0, 0, W, H); if (overlayOn && S.overlay) S.overlay(tt, ctx, st, c);
    return c;
  }
  window.__st = st; window.__K = K; window.__S = { id: S.id, duration: S.duration, audioStart: S.audioStart };
  window.renderAt = tt => { t = tt; return frame(tt); };
  window.setCam = c => { free = Object.assign({}, camAt(K, t), c); };   // kiểm tra: đặt camera tự do      // dùng khi kiểm tra/xuất từng khung
  function loop() {
    if (playing) { t = (performance.now() - t0) / 1000; if (t >= S.duration) { t = S.duration; playing = false; audio.pause(); $('bp').textContent = '▶ Phát'; } }
    const c = frame(t); $('ts').value = t; $('tt').textContent = t.toFixed(2) + ' s';
    $('cur').textContent = `t ${t.toFixed(2)}  yaw ${c.yaw.toFixed(1)}  el ${c.el.toFixed(1)}  dist ${c.distKm.toFixed(2)} km  ox ${Math.round(c.ox)}  oy ${Math.round(c.oy)}${free ? '  (đang chỉnh, chưa lưu)' : ''}`;
    requestAnimationFrame(loop);
  }
  loop(); window.READY = 1; return st;
}
export function ease(x) { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }
export function sm5(x) { x = clamp(x, 0, 1); return x * x * x * (x * (x * 6 - 15) + 10); }
export function easeOutBack(x) { x = clamp(x, 0, 1); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }
