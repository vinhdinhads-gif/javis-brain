// Thành phần dùng chung cho các cảnh bản đồ Norton Park
import * as THREE from 'three';
import { Line2 } from 'three/addons/lines/Line2.js';
import { LineMaterial } from 'three/addons/lines/LineMaterial.js';
import { LineGeometry } from 'three/addons/lines/LineGeometry.js';
import { W, H, ease, easeOutBack } from './engine.js';
// Nạp phông ĐỦ cả Latin lẫn tiếng Việt. Google Fonts chia subset theo unicode-range: nạp chỉ 'ẬỜƯ' mới có subset vietnamese, chữ Latin (A-Z) chưa nạp
// => canvas vẽ một lần (tên phường/TP) rơi về phông serif dự phòng. Luôn gọi hàm này trước khi vẽ chữ lên canvas.
export async function loadFonts() {
  const sample = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,-–/ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬĐÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ';
  await Promise.all(['600', '800'].map(w => document.fonts.load(`${w} 20px "Be Vietnam Pro"`, sample))); await document.fonts.ready;
  for (const w of ['600', '800']) if (!document.fonts.check(`${w} 20px "Be Vietnam Pro"`, 'AaẬỜƯ')) throw new Error('Chưa nạp đủ phông Be Vietnam Pro ' + w);
}
export const loadImg = src => new Promise(ok => { const i = new Image(); i.onload = () => ok(i); i.src = src; });
// Viền ranh nét đứt gradient chạy đều; progress 0..1 vẽ dần (trim path)
export function makeRanh(scene, ring, { width = 3, hue = 0.5 } = {}) {
  const pts = [], cols = [];
  for (let i = 0; i < ring.length - 1; i++) { const a = ring[i], b = ring[i + 1]; for (let k = 0; k < 8; k++) { const f = k / 8; pts.push(a[0] + (b[0] - a[0]) * f, 0.6, -(a[1] + (b[1] - a[1]) * f)); } }
  pts.push(ring[ring.length - 1][0], 0.6, -ring[ring.length - 1][1]);
  const n = pts.length / 3; for (let i = 0; i < n; i++) { const c = new THREE.Color().setHSL(hue + 0.12 * Math.sin(i / n * Math.PI * 2), 1, 0.6); cols.push(c.r, c.g, c.b); }
  const g = new LineGeometry(); g.setPositions(pts); g.setColors(cols);
  const m = new LineMaterial({ vertexColors: true, linewidth: width, dashed: true, dashSize: 6, gapSize: 4, transparent: true, opacity: 0, depthTest: false, toneMapped: false });
  m.resolution.set(W, H); const l = new Line2(g, m); l.computeLineDistances(); l.renderOrder = 10; scene.add(l);
  const segs = n - 1;
  return {
    line: l,
    set(t, opacity, progress, distKm) {
      m.opacity = opacity; const s = Math.max(1, distKm / 1.5); m.dashSize = 6 * s; m.gapSize = 4 * s; m.dashOffset = -t * 1.8 * 10 * s;   // pha nét đứt tỉ lệ theo cỡ nét => khi zoom nét không bị nhảy/rung
      g.instanceCount = Math.max(0, Math.round(segs * progress));
    }
  };
}
// Chấm sáng + 3 vòng lan toả nằm trên mặt đất (dẹt theo góc nghiêng camera)
export function glow(ctx, p, a, t, el = 90, R = 46) {
  if (a <= 0) return; const sy = Math.max(0.25, Math.sin(el * Math.PI / 180));
  ctx.save(); ctx.translate(p.x, p.y); ctx.scale(1, sy);
  for (let k = 0; k < 3; k++) { const ph = ((t * 0.9 + k / 3) % 1); ctx.strokeStyle = `rgba(80,230,255,${a * (1 - ph) * 0.9})`; ctx.lineWidth = 2 / sy; ctx.beginPath(); ctx.arc(0, 0, 6 + ph * R, 0, Math.PI * 2); ctx.stroke(); }
  const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 16); g.addColorStop(0, `rgba(255,255,255,${a})`); g.addColorStop(0.4, `rgba(90,235,255,${a * 0.8})`); g.addColorStop(1, 'rgba(90,235,255,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, 16, 0, Math.PI * 2); ctx.fill(); ctx.restore();
}
// Label dự án: mũi nhọn (49,15% ngang, 95,96% dọc ảnh) chạm đúng vị trí dự án
export const LBL_TIP = [0.4915, 0.9596];
export function drawLabel(ctx, img, p, w, s, a = 1) {
  if (s <= 0.001 || a <= 0) return; const h = w * img.height / img.width;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(p.x, p.y); ctx.scale(s, s);
  ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 4;
  withSweep(ctx, -LBL_TIP[0] * w, -LBL_TIP[1] * h, w, h, g => g.drawImage(img, -LBL_TIP[0] * w, -LBL_TIP[1] * h, w, h), 0.4); ctx.restore();
}
// ---------- Light sweep mềm: vẽ nội dung lên canvas riêng rồi quét ánh sáng bằng 'source-atop' => ánh sáng chỉ nằm trong label/bảng ----------
const _sw = document.createElement('canvas'), _sg = _sw.getContext('2d'), SWEEP_RES = 4;   // px ảnh trung gian / 1 đơn vị toạ độ nhãn (đủ nét cho 1080 x tỉ lệ nhãn ≤ 2)
export function sweepAmt(t, seed = 0, period = 2.8) { return ((t + seed) % period) / period; }
// vẽ draw(g) trong khung (x,y,w,h) theo toạ độ cục bộ của ctx; phủ dải sáng chéo mềm chạy qua
export function withSweep(ctx, x, y, w, h, draw, seed = 0, strength = 0.42) {
  const k = SWEEP_RES, pad = 2;   // ĐỘ PHÂN GIẢI CỐ ĐỊNH: bảng + chữ luôn vẽ y hệt nhau mỗi khung rồi mới co/dời mượt -> chữ không nhảy so với bảng khi camera zoom (trước đây k theo tỉ lệ nhãn nên cỡ chữ bị làm tròn khác nhau từng khung)
  const cw = Math.ceil((w + pad * 2) * k), ch = Math.ceil((h + pad * 2) * k);
  if (_sw.width < cw || _sw.height < ch) { _sw.width = Math.max(_sw.width, cw); _sw.height = Math.max(_sw.height, ch); }
  const g = _sg; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.filter = 'none'; g.clearRect(0, 0, cw + 2, ch + 2);
  g.setTransform(k, 0, 0, k, (pad - x) * k, (pad - y) * k); draw(g);
  const u = sweepAmt(window.__T || 0, seed);
  if (u < 0.6) {   // quét trong 60% chu kỳ, phần còn lại nghỉ
    const f = u / 0.6, bw = Math.max(w, h) * 0.9, sx = x - bw + f * (w + bw * 2);
    g.globalCompositeOperation = 'source-atop'; g.filter = `blur(${(4 * k).toFixed(1)}px)`;
    const gr = g.createLinearGradient(sx - bw / 2, y, sx + bw / 2, y + h * 0.6);
    const A = strength * Math.sin(Math.PI * Math.min(1, f * 1.15));
    [[0, 0], [0.3, 0.25], [0.45, 0.85], [0.5, 1], [0.55, 0.85], [0.7, 0.25], [1, 0]].forEach(([o, v]) => gr.addColorStop(o, `rgba(255,248,232,${(A * v).toFixed(3)})`));
    g.fillStyle = gr; g.fillRect(x - pad, y - pad, w + pad * 2, h + pad * 2); g.filter = 'none'; g.globalCompositeOperation = 'source-over';
  }
  const sq = ctx.imageSmoothingQuality; ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(_sw, 0, 0, cw, ch, x - pad, y - pad, cw / k, ch / k); ctx.imageSmoothingQuality = sq;
}
// ---------- Đường = dải hình học phẳng theo mét (viền + ruột vàng kem + nét đứt đen giữa chạy đều) ----------
function ribbon(pts, width, y) {
  const P = [], UV = [], I = []; let acc = 0;
  for (let i = 0; i < pts.length; i++) {
    const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)];
    let dx = b[0] - a[0], dy = b[1] - a[1]; const L = Math.hypot(dx, dy) || 1; dx /= L; dy /= L;
    const nx = -dy, ny = dx;
    if (i > 0) acc += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
    for (const s of [-1, 1]) { const x = pts[i][0] + nx * s * width / 2, z = pts[i][1] + ny * s * width / 2; P.push(x, y, -z); UV.push(acc, (s + 1) / 2); }
    if (i > 0) { const k = i * 2; I.push(k - 2, k - 1, k, k - 1, k + 1, k); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); g.setIndex(I);
  return { g, len: acc };
}
export function makeRoad(scene, pts, { width = 34, outline = 3, core = '#F5E6A8', edge = '#6b4f3a', dash = 12, gap = 10, speed = 14 } = {}) {
  const mk = (w, color, withDash, order, y) => {
    const { g, len } = ribbon(pts, w, y);
    const m = new THREE.ShaderMaterial({
      transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide,
      uniforms: { uCol: { value: new THREE.Color(color).convertLinearToSRGB() }, uProg: { value: 0 }, uOp: { value: 1 }, uT: { value: 0 }, uDash: { value: withDash ? 1 : 0 } },
      vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
      fragmentShader: `uniform vec3 uCol; uniform float uProg, uOp, uT, uDash; varying vec2 vUv;
        void main(){ if(vUv.x>uProg) discard; vec3 c=uCol;
          if(uDash>0.5){ float ph=mod(vUv.x - uT*${speed.toFixed(1)}, ${(dash + gap).toFixed(1)}); if(abs(vUv.y-0.5)<${(0.9 / w).toFixed(4)} && ph<${dash.toFixed(1)}) c=vec3(0.06); }
          gl_FragColor=vec4(c,uOp); }`
    });
    const mesh = new THREE.Mesh(g, m); mesh.renderOrder = order; scene.add(mesh); return { m, len };
  };
  const o = mk(width + 2 * outline, edge, false, 4, 0.8), c = mk(width, core, true, 5, 0.9);
  return { len: c.len, set(t, prog, op) { for (const x of [o, c]) { x.m.uniforms.uProg.value = prog * c.len; x.m.uniforms.uOp.value = op; x.m.uniforms.uT.value = t; } } };
}
// Nhãn tên đường: tấm phẳng dán mặt đất, dài ~160 m, cao không vượt bề rộng lòng đường; tự lật để chữ đọc trái->phải
export function makeRoadLabel(scene, text, pts, { length = 160, height = 26, at = [0, 0] } = {}) {
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 160; const g = cv.getContext('2d');
  g.fillStyle = 'rgba(70,48,32,0.92)'; g.beginPath(); g.roundRect(4, 4, 1016, 152, 70); g.fill();
  g.strokeStyle = '#E9CFB4'; g.lineWidth = 6; g.stroke();
  let fs = 96; g.font = `800 ${fs}px "Be Vietnam Pro"`; while (g.measureText(text).width > 1024 - 2 * 70 && fs > 30) { fs -= 4; g.font = `800 ${fs}px "Be Vietnam Pro"`; }
  g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 512, 84);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, opacity: 0 });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(length, height, 10, 2), mat); mesh.renderOrder = 6; scene.add(mesh);
  // điểm trên tuyến gần 'at' nhất và hướng tuyến tại đó
  let best = 0, bd = 1e18; pts.forEach((p, i) => { const d = (p[0] - at[0]) ** 2 + (p[1] - at[1]) ** 2; if (d < bd) { bd = d; best = i; } });
  const a = pts[Math.max(0, best - 1)], b = pts[Math.min(pts.length - 1, best + 1)]; const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
  mesh.position.set(pts[best][0], 1.2, -pts[best][1]);
  return {
    mesh, set(op, camYawDeg) {
      mat.opacity = op;
      // hướng chữ: trục x của tấm theo hướng tuyến; nếu ngược hướng nhìn thì lật 180°
      const right = camYawDeg * Math.PI / 180;   // vector phải màn hình (đông-bắc): (cosψ, -sinψ)
      const dirx = Math.cos(ang), diry = Math.sin(ang); const flip = (dirx * Math.cos(right) - diry * Math.sin(right)) < 0 ? Math.PI : 0;
      mesh.rotation.set(-Math.PI / 2, 0, ang + flip);
    }
  };
}
// Vùng khoanh / phân khu chức năng: lớp phủ đa giác + nhiều lớp đường viền xếp chồng theo trục đứng tạo chiều sâu 3D (mặc định 5 lớp; nét & opacity giảm dần từ dưới lên trên)
export function makeZone(scene, ring, {
  color = '#3fa9ff', hue = 0.58, fillOp = 0.18,
  layers = 5, height = 180, baseWidth = 4.6, topWidth = 1.2,
  baseOp = 0.95, topOp = 0.24, shrink = 0.0, dashed = false
} = {}) {
  const nL = Math.max(1, Math.round(layers));
  const cx = ring.reduce((s, p) => s + p[0], 0) / ring.length;
  const cy = ring.reduce((s, p) => s + p[1], 0) / ring.length;

  const sh = new THREE.Shape(ring.map(p => new THREE.Vector2(p[0], p[1])));
  const fm = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0, depthTest: false, depthWrite: false, side: THREE.DoubleSide });
  const fill = new THREE.Mesh(new THREE.ShapeGeometry(sh), fm);
  fill.rotation.x = -Math.PI / 2; fill.position.y = 0.3; fill.renderOrder = 4; scene.add(fill);

  const closedRing = [...ring, ring[0]];
  const stack = [];
  for (let idx = 0; idx < nL; idx++) {
    const f = nL === 1 ? 0 : idx / (nL - 1);
    const s = 1 - shrink * f;
    const y = 0.6 + height * f;
    const lw = baseWidth + (topWidth - baseWidth) * f;
    const opK = baseOp + (topOp - baseOp) * f;

    const pts = closedRing.map(p => [cx + (p[0] - cx) * s, y, -(cy + (p[1] - cy) * s)]).flat();

    const g = new LineGeometry(); g.setPositions(pts);
    const col = new THREE.Color(color).lerp(new THREE.Color('#ffffff'), f * 0.35);
    const m = new LineMaterial({
      color: col.getHex(), linewidth: lw, dashed, dashSize: 6, gapSize: 4,
      transparent: true, opacity: 0, depthTest: false, toneMapped: false
    });
    m.resolution.set(W, H);
    const line = new Line2(g, m);
    if (dashed) line.computeLineDistances();
    line.renderOrder = 10 + idx;
    scene.add(line);
    stack.push({ g, m, line, segs: pts.length / 3 - 1, opK, baseY: y });
  }

  return {
    stack,
    set(t, a, prog, distKm) {
      fm.opacity = fillOp * a;
      fill.visible = a > 0.005;
      const sc = Math.max(1, (distKm || 4) / 1.5);
      stack.forEach((st, idx) => {
        const stagger = nL === 1 ? prog : Math.max(0, Math.min(1, prog * 1.9 - (idx / (nL - 1)) * 0.9));
        st.line.position.y = -(1 - stagger) * st.baseY * 0.65;
        st.m.opacity = a * st.opK * stagger;
        if (dashed) { st.m.dashSize = 6 * sc; st.m.gapSize = 4 * sc; st.m.dashOffset = -t * 1.8 * 10 * sc; }
        st.g.instanceCount = st.segs;
        st.line.visible = a > 0.005 && stagger > 0.005;
      });
    }
  };
}
// Ranh phường + tên phường ghi phẳng trên mặt vùng khoanh, chạy dọc theo trục dài nhất của phường (nguồn ranh: OpenStreetMap)
// Nền tô màu chủ đạo dự án (đồng #A0703F), đậm ~70%; chữ có viền tối + bóng đổ để nổi trên nền
export function makeWard(scene, PW, { fill = '#A0703F', fillOp = 0.7, scale = 1, len = 6400, lineW = 3, hue = 0.1 } = {}) {
  const sh = new THREE.Shape(PW.ring.map(p => new THREE.Vector2(p[0], p[1])));
  // Nền phường hiện bằng VẾT MỰC LOANG: mực lan từ vị trí dự án ra hết ranh, mép loang méo theo nhiễu và nhoè rất mềm (filter lớn),
  // ngay mép lan có quầng cháy ấm kiểu FILM BURN (cam/vàng) rồi lắng thành màu đồng của dự án
  const seed = PW.seed || [0, 0], RMAX = Math.max(...PW.ring.map(p => Math.hypot(p[0] - seed[0], p[1] - seed[1]))) + 600 * scale;
  const fm = new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false,
    uniforms: { uCol: { value: new THREE.Color(fill).convertLinearToSRGB() }, uOp: { value: 0 }, uInk: { value: 1 }, uT: { value: 0 }, uSeed: { value: new THREE.Vector2(seed[0], seed[1]) }, uR: { value: RMAX }, uSc: { value: scale } },
    vertexShader: 'varying vec2 vP; void main(){ vP = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform vec3 uCol; uniform float uOp, uInk, uT, uR, uSc; uniform vec2 uSeed; varying vec2 vP;
      float h(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
        return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      float fbm(vec2 p){ float v = 0.0, a = 0.5; for (int i = 0; i < 5; i++) { v += a * n2(p); p *= 2.03; a *= 0.5; } return v; }
      void main(){
        vec2 q = vP - uSeed; float d = length(q);
        float wob = (fbm(vP / (900.0 * uSc) + uT * 0.15) - 0.5) * 2600.0 * uSc + (fbm(vP / (260.0 * uSc)) - 0.5) * 700.0 * uSc;   // mép mực méo, có tua nhỏ
        float front = uInk * (uR + 1400.0 * uSc) - 700.0 * uSc, dd = d + wob - front;
        float feather = 1100.0 * uSc;                                                // độ nhoè lớn của mép mực
        float m = 1.0 - smoothstep(-feather, feather * 0.35, dd);
        float burn = exp(-pow(dd / (650.0 * uSc), 2.0)) * (1.0 - smoothstep(0.85, 1.0, uInk));   // quầng cháy tại mép, tắt khi mực đã phủ kín
        vec3 c = mix(uCol, vec3(1.0, 0.62, 0.22), 0.75 * burn) + vec3(1.0, 0.85, 0.5) * 0.35 * burn * burn;
        float a = uOp * clamp(m + 0.6 * burn * smoothstep(-feather, 0.0, -abs(dd)), 0.0, 1.0);
        gl_FragColor = vec4(c, a);
      }` });
  const fillM = new THREE.Mesh(new THREE.ShapeGeometry(sh), fm); fillM.rotation.x = -Math.PI / 2; fillM.position.y = 0.3; fillM.renderOrder = 3; scene.add(fillM);
  const r = makeRanh(scene, PW.ring, { width: lineW, hue }); r.line.renderOrder = 4;
  const cv = document.createElement('canvas'); cv.width = 2048; cv.height = 320; const g = cv.getContext('2d');
  g.textAlign = 'center'; g.textBaseline = 'middle';
  let fs = 240; g.font = `800 ${fs}px "Be Vietnam Pro"`; while (g.measureText(PW.name).width > 1880 && fs > 60) { fs -= 6; g.font = `800 ${fs}px "Be Vietnam Pro"`; }
  g.shadowColor = 'rgba(0,0,0,0.9)'; g.shadowBlur = 34; g.shadowOffsetY = 10; g.fillStyle = '#000'; g.fillText(PW.name, 1024, 166);   // bóng đổ
  g.shadowColor = 'transparent'; g.lineJoin = 'round'; g.lineWidth = 16; g.strokeStyle = 'rgba(45,26,14,0.85)'; g.strokeText(PW.name, 1024, 160);   // viền tối
  const gr = g.createLinearGradient(0, 60, 0, 260); gr.addColorStop(0, '#FFFFFF'); gr.addColorStop(1, '#FFE9C8'); g.fillStyle = gr; g.fillText(PW.name, 1024, 160);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, depthTest: false, depthWrite: false, toneMapped: false });
  // Tự canh tâm chính giữa vùng khoanh đa giác (trọng tâm diện tích + trục dài nhất) để chữ luôn nằm giữa khung khoanh
  let _area = 0, _cx = 0, _cy = 0;
  for (let i = 0; i < PW.ring.length; i++) {
    const a = PW.ring[i], b = PW.ring[(i + 1) % PW.ring.length], cr = a[0] * b[1] - b[0] * a[1];
    _area += cr; _cx += (a[0] + b[0]) * cr; _cy += (a[1] + b[1]) * cr;
  }
  const _cen = Math.abs(_area) > 1e-6 ? [_cx / (3 * _area), _cy / (3 * _area)] : (PW.at || [0, 0]);
  const _at = (PW.center === false && PW.at) ? PW.at : _cen;
  const L = PW.len || len, mesh = new THREE.Mesh(new THREE.PlaneGeometry(L, L * 320 / 2048), mat); mesh.position.set(_at[0], 2, -_at[1]); mesh.renderOrder = 11; scene.add(mesh);
  const ang = (PW.axis_deg || 0) * Math.PI / 180;
  return { set(t, a, prog, nameA, c, ink = 1, yOff = 2) { r.set(t, a, prog, c.distKm); fm.uniforms.uOp.value = fillOp * a; fm.uniforms.uInk.value = ink; fm.uniforms.uT.value = t; mat.opacity = nameA; mesh.position.y = yOff;
    const yr = c.yaw * Math.PI / 180, flip = (Math.cos(ang) * Math.cos(yr) - Math.sin(ang) * Math.sin(yr)) < 0 ? Math.PI : 0;   // luôn đọc trái -> phải
    mesh.rotation.set(-Math.PI / 2, 0, ang + flip); const s = 0.92 + 0.08 * nameA; mesh.scale.set(s, s, 1); } };
}
// ---------- Icon trắng vẽ nét (cùng kiểu ico-*.png) cho label chưa có icon: tự chọn theo nội dung chữ ----------
const _ic = {};
function mkIc(name, draw) { if (_ic[name]) return _ic[name]; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.scale(2, 2);
  g.strokeStyle = g.fillStyle = '#fff'; g.lineWidth = 5; g.lineCap = g.lineJoin = 'round'; draw(g); return (_ic[name] = c); }
const ICONS = {
  tree: g => { g.beginPath(); g.arc(32, 24, 15, 0, 7); g.fill(); g.beginPath(); g.arc(20, 32, 10, 0, 7); g.arc(44, 32, 10, 0, 7); g.fill(); g.fillRect(29, 36, 6, 22); },
  layers: g => { for (const y of [18, 32, 46]) { g.beginPath(); g.moveTo(8, y); g.lineTo(32, y - 9); g.lineTo(56, y); g.lineTo(32, y + 9); g.closePath(); y === 18 ? g.fill() : g.stroke(); } },
  home: g => { g.beginPath(); g.moveTo(8, 30); g.lineTo(32, 10); g.lineTo(56, 30); g.stroke(); g.strokeRect(15, 28, 34, 26); g.fillRect(27, 38, 10, 16); },
  stairs: g => { g.beginPath(); g.moveTo(8, 54); g.lineTo(8, 44); g.lineTo(20, 44); g.lineTo(20, 33); g.lineTo(32, 33); g.lineTo(32, 22); g.lineTo(44, 22); g.lineTo(44, 11); g.lineTo(56, 11); g.lineTo(56, 54); g.closePath(); g.stroke(); },
  shop: g => { g.beginPath(); g.moveTo(8, 22); g.lineTo(14, 10); g.lineTo(50, 10); g.lineTo(56, 22); g.closePath(); g.fill(); g.strokeRect(12, 26, 40, 28); g.fillRect(28, 36, 10, 18); },
  eye: g => { g.beginPath(); g.moveTo(6, 32); g.quadraticCurveTo(32, 6, 58, 32); g.quadraticCurveTo(32, 58, 6, 32); g.closePath(); g.stroke(); g.beginPath(); g.arc(32, 32, 8, 0, 7); g.fill(); },
  leaf: g => { g.beginPath(); g.moveTo(12, 52); g.bezierCurveTo(10, 20, 30, 10, 54, 10); g.bezierCurveTo(54, 36, 40, 54, 12, 52); g.fill(); g.strokeStyle = '#86674d'; g.lineWidth = 3; g.beginPath(); g.moveTo(14, 50); g.lineTo(42, 22); g.stroke(); },
  tag: g => { g.beginPath(); g.moveTo(8, 32); g.lineTo(30, 10); g.lineTo(54, 10); g.lineTo(54, 34); g.lineTo(32, 56); g.closePath(); g.stroke(); g.beginPath(); g.arc(44, 20, 4.5, 0, 7); g.fill(); },
  bed: g => { g.strokeRect(8, 30, 48, 16); g.beginPath(); g.moveTo(8, 18); g.lineTo(8, 54); g.moveTo(56, 46); g.lineTo(56, 54); g.stroke(); g.fillRect(12, 22, 14, 8); },
  factory: g => { g.beginPath(); g.moveTo(8, 54); g.lineTo(8, 28); g.lineTo(22, 36); g.lineTo(22, 28); g.lineTo(36, 36); g.lineTo(36, 14); g.lineTo(46, 14); g.lineTo(46, 54); g.closePath(); g.fill(); g.fillRect(48, 30, 8, 24); },
  cart: g => { g.beginPath(); g.moveTo(6, 12); g.lineTo(14, 12); g.lineTo(20, 40); g.lineTo(50, 40); g.lineTo(56, 20); g.lineTo(17, 20); g.stroke(); g.beginPath(); g.arc(24, 50, 4.5, 0, 7); g.arc(46, 50, 4.5, 0, 7); g.fill(); },
  flag: g => { g.beginPath(); g.moveTo(18, 56); g.lineTo(18, 8); g.stroke(); g.beginPath(); g.moveTo(20, 9); g.lineTo(50, 18); g.lineTo(20, 28); g.closePath(); g.fill(); g.beginPath(); g.ellipse(30, 56, 18, 4, 0, 0, 7); g.stroke(); },
  train: g => { g.beginPath(); g.roundRect(14, 6, 36, 40, 9); g.stroke(); g.fillRect(19, 13, 26, 12); g.beginPath(); g.arc(23, 36, 3.5, 0, 7); g.arc(41, 36, 3.5, 0, 7); g.fill(); g.beginPath(); g.moveTo(20, 48); g.lineTo(12, 58); g.moveTo(44, 48); g.lineTo(52, 58); g.stroke(); },
  school: g => { g.beginPath(); g.moveTo(4, 24); g.lineTo(32, 10); g.lineTo(60, 24); g.lineTo(32, 38); g.closePath(); g.fill(); g.beginPath(); g.moveTo(16, 31); g.lineTo(16, 46); g.quadraticCurveTo(32, 56, 48, 46); g.lineTo(48, 31); g.stroke(); },
  gallery: g => { g.beginPath(); g.moveTo(6, 24); g.lineTo(32, 8); g.lineTo(58, 24); g.closePath(); g.fill(); for (const x of [14, 26, 38, 50]) g.fillRect(x - 2.5, 28, 5, 20); g.fillRect(8, 50, 48, 6); },
};
export function autoIcon(big = '', small = '') {
  const s = (big + ' ' + small).toUpperCase(); let k = 'home';
  if (/FOREST|RỪNG|CÔNG VIÊN|PHÂN KHU/.test(s)) k = 'tree';
  if (/MẢNG XANH/.test(s)) k = 'leaf';
  if (/TẦM NHÌN|VIEW/.test(s)) k = 'eye';
  if (/^TẦNG \d+$|MẶT BẰNG TẦNG/.test(big.toUpperCase())) k = 'layers';
  if (/SHOPHOUSE|THƯƠNG MẠI/.test(s)) k = 'shop';
  if (/DUPLEX/.test(s)) k = 'stairs';
  if (/SÂN VƯỜN/.test(s)) k = 'tree';
  if (/3PN|2PN|1PN|STUDIO|CĂN GÓC/.test(s)) k = 'bed';
  if (/TỶ|GIÁ/.test(s)) k = 'tag';
  if (/NHÀ MẪU|GALLERY/.test(s)) k = 'gallery';
  if (/KHU CÔNG NGHIỆP|VSIP/.test(s)) k = 'factory';
  if (/MALL|TRUNG TÂM THƯƠNG MẠI/.test(s)) k = 'cart';
  if (/GOLF/.test(s)) k = 'flag';
  if (/METRO/.test(s)) k = 'train';
  if (/MẦM NON|TRƯỜNG/.test(s)) k = 'school';
  return mkIc(k, ICONS[k]);
}
// Nhãn địa điểm: bảng 2 hàng (nhỏ / IN HOA) + ghim có icon, mũi ghim chạm đúng vị trí
export function drawLoc(ctx, imgs, p, small, big, icon, s, a = 1, { foot = true } = {}) {
  if (s <= 0.001 || a <= 0) return; const { board, pin } = imgs; if (!icon || icon.width <= 32) icon = autoIcon(big, small);   // icon PNG 32px quá nhỏ cho 4K -> thay bằng icon vẽ nét
  // luồng sáng dưới chân ghim (giống label dự án): chấm sáng + vòng lan toả nằm trên mặt đất
  if (foot) glow(ctx, p, a * Math.min(1, s), window.__T || 0, window.__EL ?? 90, 30 * Math.min(1.2, s));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(p.x, p.y); ctx.scale(s, s);
  const ph = 46, pw = ph * pin.width / pin.height;
  ctx.font = '600 11px "Be Vietnam Pro"'; const w1 = ctx.measureText(small).width; ctx.font = '800 15px "Be Vietnam Pro"'; const w2 = ctx.measureText(big).width;
  const bw = Math.max(w1, w2) + 34, bh = 46, by = -ph - 6 - bh, X = -Math.max(bw, pw) / 2;
  let seed = 0; for (const ch of big) seed = (seed * 31 + ch.charCodeAt(0)) % 997; seed = seed / 997 * 2.8;
  ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 10;
  withSweep(ctx, X, by, -2 * X, -by, g => {
    g.drawImage(pin, -pw / 2, -ph, pw, ph);
    if (icon) { const is = pw * 0.46; g.drawImage(icon, -is / 2, -ph * (1 - 0.355) - is / 2, is, is); }
    g.drawImage(board, -bw / 2, by, bw, bh);
    g.textAlign = 'center'; g.fillStyle = '#F3E3CF'; g.font = '600 11px "Be Vietnam Pro"'; g.fillText(small, 0, by + 18);
    g.fillStyle = '#fff'; g.font = '800 15px "Be Vietnam Pro"'; g.fillText(big, 0, by + 36);
  }, seed);
  ctx.restore();
}
export { ease, easeOutBack };

// ---------- Vật liệu tòa: tương phản cao hơn, bóng nhẹ, phản chiếu môi trường dịu (không chói) ----------
const CONTRAST_GLSL = '#include <map_fragment>\n diffuseColor.rgb = pow(max(diffuseColor.rgb, vec3(0.0)), vec3(1.22)) * 1.1;';
export function tuneMat(m) {
  if (!m || !m.isMeshStandardMaterial) return;
  if (!m.userData.tuned) { m.userData.tuned = true; m.color.multiplyScalar(0.84);
    m.roughness = Math.min(m.roughness ?? 1, 0.46); m.metalness = Math.max(m.metalness ?? 0, 0.12); m.envMapIntensity = 0.85; }
  if (!m.onBeforeCompile || m.onBeforeCompile === Object.getPrototypeOf(m).onBeforeCompile) {
    m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', CONTRAST_GLSL); };
    m.customProgramCacheKey = () => 'tuned'; m.needsUpdate = true; }
}
export function tuneRoot(root) { root.traverse(o => { if (o.isMesh) tuneMat(o.material); }); }

// ================= Hiệu ứng từ kho (17 Building Rise · 08 Deep Glow · x1 Zone Extrude) =================
// 17 Building Rise: mép đang xây/đang cắt tan thành ô pixel ánh kim. Dưới mép (uH - uBand) đặc; trong dải là ô ngẫu nhiên;
// trên mép: 'discard' (biến mất) hoặc 'ghost' (giữ dạng kính mờ X-ray, không để tòa bị ẩn đột ngột).
export function riseUniforms() { return { uH: { value: 1e4 }, uBand: { value: 6 }, uAmt: { value: 0 }, uCell: { value: 1.6 }, uT: { value: 0 }, uOn: { value: 0 }, uGhost: { value: 0 }, uTilePass: { value: 0 } }; }
export function patchRise(mat, U, { above = 'auto', key = '' } = {}) {
  const prev = mat.onBeforeCompile && mat.onBeforeCompile !== Object.getPrototypeOf(mat).onBeforeCompile ? mat.onBeforeCompile : null;
  mat.onBeforeCompile = (sh, r) => {
    if (prev) prev(sh, r);
    if (mat.userData.tuned && !sh.fragmentShader.includes('vec3(1.22)')) sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', CONTRAST_GLSL);
    Object.assign(sh.uniforms, U);
    sh.vertexShader = 'varying vec3 vRw;\n' + sh.vertexShader.replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\n vRw = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sh.fragmentShader = `uniform float uH, uBand, uAmt, uCell, uT, uOn, uGhost, uTilePass; varying vec3 vRw;
      float rHash(vec3 p){ return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }\n` +
      sh.fragmentShader.replace('#include <dithering_fragment>', `#include <dithering_fragment>
      bool rTile = false;
      if (uOn > 0.5) {
        vec3 cid = floor(vRw / uCell); float hh = rHash(cid); float hc = (cid.y + 0.5) * uCell; float d = (uH - hc) / uBand;
        bool tile = d < hh * uAmt;
        if (d < 0.0) {
          ${above === 'discard' ? 'discard;' : 'if (uGhost > 0.5) gl_FragColor = vec4(mix(gl_FragColor.rgb, vec3(0.75, 0.91, 1.0), 0.45), 0.22); else discard;'}
        } else if (!gl_FrontFacing) {
          // mặt trong của vỏ tường (nhìn từ trên xuống qua mép đang mọc): tô như sàn đặc màu kem, sáng xanh gần mép => khối không bị rỗng
          float gw = exp(-max(0.0, uH - vRw.y) / 2.5) * uAmt;
          gl_FragColor = vec4(mix(vec3(0.50, 0.45, 0.40), vec3(0.20, 0.70, 0.95), 0.45 * gw), 1.0);
        } else if (tile) {
          rTile = gl_FrontFacing;
          float k = fract(hh * 7.31 + floor(uT * 6.0) * 0.137);
          vec3 pal = mix(vec3(0.20, 0.85, 1.0), vec3(0.45, 0.55, 1.0), 0.5 + 0.5 * sin(hh * 9.0 + uT * 2.0));   // xanh ánh kim
          if (k > 0.93) pal = vec3(0.92, 0.98, 1.0); else if (k > 0.8) pal = vec3(1.0, 0.80, 0.45); else if (k < 0.12) pal = vec3(0.05, 0.18, 0.45);
          gl_FragColor = vec4(pal * (0.9 + 0.3 * sin(uT * 9.0 + hh * 20.0)), 1.0);
        }
      }
      if (uTilePass > 0.5) gl_FragColor = rTile ? vec4(mix(gl_FragColor.rgb, vec3(0.25, 0.8, 1.0), 0.55) * 0.8, 1.0) : vec4(0.0, 0.0, 0.0, 1.0);   // glow cùng tông xanh ánh kim   // lượt dựng riêng ô pixel cho glow`);
  };
  mat.side = THREE.DoubleSide;   // cần mặt sau để lấp lòng khối khi mép mọc/cắt đi qua
  mat.customProgramCacheKey = () => 'rise' + above + key + (prev ? 'p' : ''); mat.needsUpdate = true;
}
// Deep Glow + blur cùng màu cho ô pixel (như kho 17): lượt 2 chỉ dựng ô pixel trên nền đen -> làm mờ 3 cỡ (dọc dài hơn) -> cộng sáng lên hình
export function makeBloom(st, meshes, Us, { strength = 1 } = {}) {
  const r = st.renderer, sz = r.getDrawingBufferSize(new THREE.Vector2()), w = sz.x >> 1, h = sz.y >> 1, HF = THREE.HalfFloatType;
  const rtB = new THREE.WebGLRenderTarget(w, h, { type: HF }), rtC = new THREE.WebGLRenderTarget(w, h, { type: HF, depthBuffer: false });
  const rtG = [0, 1, 2].map(() => new THREE.WebGLRenderTarget(w, h, { type: HF, depthBuffer: false }));
  const VERT = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }';
  const blur = new THREE.ShaderMaterial({ uniforms: { tex: { value: null }, dir: { value: new THREE.Vector2() } }, vertexShader: VERT, depthTest: false, depthWrite: false,
    fragmentShader: 'uniform sampler2D tex; uniform vec2 dir; varying vec2 vUv; void main(){ vec3 c = texture2D(tex, vUv).rgb * 0.227027; vec2 o1 = dir * 1.3846153846, o2 = dir * 3.2307692308; c += (texture2D(tex, vUv + o1).rgb + texture2D(tex, vUv - o1).rgb) * 0.3162162162 + (texture2D(tex, vUv + o2).rgb + texture2D(tex, vUv - o2).rgb) * 0.0702702703; gl_FragColor = vec4(c, 1.0); }' });
  const comp = new THREE.ShaderMaterial({ uniforms: { g0: { value: rtG[0].texture }, g1: { value: rtG[1].texture }, g2: { value: rtG[2].texture }, k: { value: strength } }, vertexShader: VERT,
    depthTest: false, depthWrite: false, transparent: true, blending: THREE.AdditiveBlending, toneMapped: false,
    fragmentShader: 'uniform sampler2D g0, g1, g2; uniform float k; varying vec2 vUv; void main(){ vec3 c = texture2D(g0, vUv).rgb * 0.7 + texture2D(g1, vUv).rgb * 0.75 + texture2D(g2, vUv).rgb * 0.6; gl_FragColor = vec4(c * k, 1.0); }' });
  const qs = new THREE.Scene(), qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), blur); quad.frustumCulled = false; qs.add(quad);
  const pass = (m, tgt) => { quad.material = m; r.setRenderTarget(tgt); r.render(qs, qc); };
  const keep = new Set(); meshes.forEach(m => m.traverse(o => keep.add(o)));
  return {
    render(on = 1) {
      if (on <= 0.01) return;
      const sc = st.scene, hidden = [];
      sc.traverse(o => { if ((o.isMesh || o.isLine || o.isPoints || o.isSprite) && o.visible && !keep.has(o)) { hidden.push(o); o.visible = false; } });
      const bg = sc.background, fog = sc.fog, au = r.shadowMap.autoUpdate, tm = r.toneMapping; sc.background = null; sc.fog = null; r.shadowMap.autoUpdate = false; r.toneMapping = THREE.NoToneMapping;
      Us.forEach(U => U.uTilePass.value = 1); r.setClearColor(0x000000, 1); r.setRenderTarget(rtB); r.clear(); r.render(sc, st.camera); Us.forEach(U => U.uTilePass.value = 0);
      hidden.forEach(o => o.visible = true); sc.background = bg; sc.fog = fog; r.shadowMap.autoUpdate = au; r.toneMapping = tm;
      [1.0, 3.2, 8.5].forEach((rad, i) => { blur.uniforms.tex.value = rtB.texture; blur.uniforms.dir.value.set(rad / w, 0); pass(blur, rtC);
        blur.uniforms.tex.value = rtC.texture; blur.uniforms.dir.value.set(0, 2 * rad / h); pass(blur, rtG[i]); });
      comp.uniforms.k.value = strength * on; const ac = r.autoClear; r.autoClear = false; pass(comp, null); r.autoClear = ac;
    }
  };
}
// 08 Deep Glow: viền phát sáng = lõi sáng + các lớp rộng dần, cường độ giảm ~1/r²
export function makeGlowRing(parent, ring2d, { color = 0x5ff0ff, core = 0xe8fcff, y = 0, widths = [2.5, 7, 16], levels = [1, 0.42, 0.16], closed = true } = {}) {
  const pts = (closed ? [...ring2d, ring2d[0]] : ring2d).flatMap(p => [p[0], 0, -p[1]]);
  const layers = widths.map((w, i) => { const g = new LineGeometry(); g.setPositions(pts);
    const m = new LineMaterial({ color: i ? color : core, linewidth: w, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false });
    m.resolution.set(W, H); const l = new Line2(g, m); l.renderOrder = 40 + i; parent.add(l); return { l, m, lv: levels[i] }; });
  return { layers, set(yy, a, t = 0) { const br = 0.85 + 0.15 * Math.sin(t * 5); layers.forEach(({ l, m, lv }, i) => { l.position.y = yy; m.opacity = Math.min(1, a * lv * br); l.visible = a > 0.005; }); } };
}
// x1 Zone Extrude: vòng sóng xung kích lan ra từ viền vùng lúc khối bật lên (sao chép viền, phóng to quanh tâm, mờ dần)
export function makeShockRing(scene, ring2d, { color = 0xffffff } = {}) {
  const c = ring2d.reduce((s, q) => [s[0] + q[0] / ring2d.length, s[1] + q[1] / ring2d.length], [0, 0]);
  const grp = new THREE.Group(); grp.position.set(c[0], 0.8, -c[1]); scene.add(grp);
  const gr = makeGlowRing(grp, ring2d.map(p => [p[0] - c[0], p[1] - c[1]]), { color, core: 0xffffff, widths: [2, 6], levels: [0.9, 0.35] });
  return { set(t, t0, dur = 0.9) { const u = (t - t0) / dur; if (u <= 0 || u >= 1) { gr.set(0, 0); return; } const e = 1 - Math.pow(1 - u, 3); grp.scale.set(1 + 0.45 * e, 1, 1 + 0.45 * e); gr.set(0, 1 - u, 0); } };
}
// ---------- Mũi tên ở ĐẦU MÚT TỰ DO của tuyến đường (tuyến còn kéo dài ra ngoài vùng / không nối vào tuyến nào): tam giác phẳng dán đất, cùng màu đường ----------
// pts: nhánh đường, mũi tên đặt ở điểm CUỐI, hướng ra ngoài. Kích thước theo bề rộng đường (mét) nên co giãn cùng đường khi camera zoom.
export function makeRoadArrow(scene, pts, { width = 16, outline = 2, core = '#F5E6A8', edge = '#6b4f3a' } = {}) {
  const e = pts[pts.length - 1]; let k = pts.length - 2; while (k > 0 && Math.hypot(e[0] - pts[k][0], e[1] - pts[k][1]) < 30) k--;
  const b = pts[Math.max(0, k)], ang = Math.atan2(e[1] - b[1], e[0] - b[0]);
  const mk = (W, L, back, color, order, y) => {
    const s = new THREE.Shape(); s.moveTo(-back, -W / 2); s.lineTo(L, 0); s.lineTo(-back, W / 2); s.lineTo(-back, -W / 2);
    const m = new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide,
      uniforms: { uCol: { value: new THREE.Color(color).convertLinearToSRGB() }, uOp: { value: 0 } },
      vertexShader: 'void main(){ gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
      fragmentShader: 'uniform vec3 uCol; uniform float uOp; void main(){ gl_FragColor=vec4(uCol,uOp); }' });
    const mesh = new THREE.Mesh(new THREE.ShapeGeometry(s), m); mesh.rotation.set(-Math.PI / 2, 0, ang); mesh.position.set(e[0], y, -e[1]); mesh.renderOrder = order; scene.add(mesh); return { mesh, m };
  };
  const Wc = width * 2.5, Lc = width * 2.1, o = mk(Wc + outline * 3.2, Lc + outline * 2.6, outline * 1.2, edge, 4, 0.8), c = mk(Wc, Lc, 0, core, 5, 0.9);
  return { set(op, pop = 1) { for (const x of [o, c]) { x.m.uniforms.uOp.value = Math.max(0, Math.min(1, op)); x.mesh.visible = op > 0.01; x.mesh.scale.set(pop, pop, 1); } } };
}
