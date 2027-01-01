// Thành phần 3D chuyên biệt cho Đất nền KML (thửa đất phát sáng, 4 cọc mốc, 4 thẻ thông số 3D line sweep, bảng giá, đường nền, radar)
import * as THREE from 'three';
import { Line2 } from 'three/addons/lines/Line2.js';
import { LineMaterial } from 'three/addons/lines/LineMaterial.js';
import { LineGeometry } from 'three/addons/lines/LineGeometry.js';
import { W, H, ease, easeOutBack } from './engine.js';
import { makeGlowRing, makeShockRing, makeZone, sweepAmt } from './common.js';

// 1. Nền đường giao thông chính khu vực dạng phủ mờ (opacity = 0.30, Screen blend làm sáng nhẹ hệ thống đường)
export function makeBgRoads(scene, lines, { color = '#d6e9ff', opacity = 0.30, y = 0.35 } = {}) {
  const pos = [];
  for (const pts of lines) {
    for (let i = 0; i < pts.length - 1; i++) {
      pos.push(pts[i][0], y, -pts[i][1], pts[i + 1][0], y, -pts[i + 1][1]);
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  const m = new THREE.LineBasicMaterial({
    color, transparent: true, opacity: 0, depthWrite: false,
    blending: THREE.CustomBlending, blendEquation: THREE.AddEquation,
    blendSrc: THREE.SrcAlphaFactor, blendDst: THREE.OneMinusSrcAlphaFactor
  });
  const seg = new THREE.LineSegments(g, m);
  seg.renderOrder = 2;
  scene.add(seg);
  return { set(op) { m.opacity = opacity * op; seg.visible = op > 0.005; } };
}

// 1b. Tuyến đường giao thông sáng liền mạch chế độ Screen / Color (tùy chọn viền màu riêng & làm mượt khúc gãy OSM)
export function makeGlowRoad(scene, pts, { width = 34, color = '#ffd93b', edgeColor = null, op = 0.88, y = 1.1, speed = 420, capFade = 0, smooth = false } = {}) {
  let basePts = pts;
  if (smooth && pts.length > 4) {
    // Bỏ đỉnh giật ngang OSM (đoạn ngắn bẻ góc ~90°) rồi bo mượt 2 lượt Chaikin để dải đường không xoắn tam giác
    const cleaned = [pts[0]];
    for (let i = 1; i < pts.length - 1; i++) {
      const a = cleaned[cleaned.length - 1], b = pts[i], c = pts[i + 1];
      const d1 = Math.hypot(b[0] - a[0], b[1] - a[1]), d2 = Math.hypot(c[0] - b[0], c[1] - b[1]);
      if (Math.min(d1, d2) < 42) {
        const cos = ((b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])) / (Math.max(1e-3, d1) * Math.max(1e-3, d2));
        if (cos < 0.35) continue;
      }
      cleaned.push(b);
    }
    cleaned.push(pts[pts.length - 1]);
    basePts = cleaned;
    for (let pass = 0; pass < 2; pass++) {
      const nxt = [basePts[0]];
      for (let i = 0; i < basePts.length - 1; i++) {
        const p = basePts[i], q = basePts[i + 1];
        nxt.push([p[0] * 0.75 + q[0] * 0.25, p[1] * 0.75 + q[1] * 0.25]);
        nxt.push([p[0] * 0.25 + q[0] * 0.75, p[1] * 0.25 + q[1] * 0.75]);
      }
      nxt.push(basePts[basePts.length - 1]);
      basePts = nxt;
    }
  }
  // Nội suy mượt các đoạn dài để ôm cua liên tục không gãy khúc
  const dense = [basePts[0]];
  for (let i = 1; i < basePts.length; i++) {
    const a = basePts[i - 1], b = basePts[i], L = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const steps = Math.max(1, Math.ceil(L / 22));
    for (let k = 1; k <= steps; k++) {
      const f = k / steps;
      dense.push([a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f]);
    }
  }
  const P = [], UV = [], I = [];
  let acc = 0;
  for (let i = 0; i < dense.length; i++) {
    const a = dense[Math.max(0, i - 1)], b = dense[Math.min(dense.length - 1, i + 1)];
    let dx = b[0] - a[0], dy = b[1] - a[1];
    const L = Math.hypot(dx, dy) || 1;
    dx /= L; dy /= L;
    const nx = -dy, ny = dx;
    if (i > 0) acc += Math.hypot(dense[i][0] - dense[i - 1][0], dense[i][1] - dense[i - 1][1]);
    for (const s of [-1, 1]) {
      const x = dense[i][0] + nx * s * width / 2, z = dense[i][1] + ny * s * width / 2;
      P.push(x, y, -z);
      UV.push(acc, (s + 1) / 2);
    }
    if (i > 0) { const k = i * 2; I.push(k - 2, k - 1, k, k - 1, k + 1, k); }
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2));
  geo.setIndex(I);

  const mat = new THREE.ShaderMaterial({
    transparent: true, depthTest: false, depthWrite: false, side: THREE.DoubleSide, toneMapped: false,
    blending: THREE.CustomBlending,
    blendEquation: THREE.AddEquation,
    blendSrc: THREE.OneFactor,
    blendDst: THREE.OneMinusSrcColorFactor,
    uniforms: {
      uCol: { value: new THREE.Color(color).convertLinearToSRGB() },
      uEdge: { value: new THREE.Color(edgeColor || color).convertLinearToSRGB() },
      uHasEdge: { value: edgeColor ? 1.0 : 0.0 },
      uOp: { value: 0 },
      uProg: { value: 0 },
      uLen: { value: acc },
      uT: { value: 0 },
      uSpd: { value: speed },
      uCap: { value: capFade }
    },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform vec3 uCol, uEdge; uniform float uHasEdge, uOp, uProg, uLen, uT, uSpd, uCap; varying vec2 vUv;
      void main(){
        float head = uProg * uLen;
        if (head <= 0.5) discard;
        float lead = 1.0 - smoothstep(head - 90.0, head + 20.0, vUv.x);
        if (lead <= 0.002) discard;
        float startFade = uCap > 0.0 ? smoothstep(0.0, uCap, vUv.x) : 1.0;
        float across = sin(3.14159265 * clamp(vUv.y, 0.0, 1.0));
        float pulse = 0.88 + 0.12 * sin(vUv.x * 0.015 - uT * 4.5);
        float tip = exp(-pow((vUv.x - head) / 80.0, 2.0)) * 0.55 * step(vUv.x, head + 20.0) * step(0.01, uProg) * (1.0 - smoothstep(0.95, 1.0, uProg));
        vec3 base;
        if (uHasEdge > 0.5) {
          float d = abs(vUv.y - 0.5) * 2.0;
          float fillMask = (1.0 - smoothstep(0.58, 0.82, d)) * 0.52;
          float borderMask = smoothstep(0.42, 0.68, d) * (1.0 - smoothstep(0.86, 1.0, d)) * 1.12;
          base = (uCol * fillMask + uEdge * borderMask) * pulse;
        } else {
          float glow = pow(across, 0.55);
          float core = pow(across, 1.8) * 0.35;
          base = uCol * (glow + core) * pulse;
        }
        vec3 c = (base + vec3(1.0, 0.96, 0.82) * tip) * uOp * lead * startFade;
        gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0);
      }`
  });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.renderOrder = 13;
  scene.add(mesh);
  return {
    mesh,
    set(t, alpha, prog = 1, distKm = 3) {
      // tự giãn nhẹ bề rộng theo độ cao camera để khi zoom xa đường vẫn sáng rõ, zoom gần vẫn ôm lòng đường
      const wScale = Math.max(1.0, Math.min(3.4, distKm / 5.5));
      // giữ mặt phẳng ổn định (không scale trục y), chỉ điều chỉnh độ sáng & tiến độ
      mat.uniforms.uOp.value = op * alpha * (distKm > 12 ? 1.05 : 0.95);
      mat.uniforms.uProg.value = Math.min(1, Math.max(0, prog));
      mat.uniforms.uT.value = t;
      mesh.visible = alpha > 0.005 && prog > 0.001;
      void wScale;
    }
  };
}

// 2. Đùn khối ranh hành chính 3D (TP / Phường): nắp trên + vách đứng đậm màu hơn + viền sáng nổi bật + chữ trên đỉnh nằm đúng tâm đa giác (Shoelace) & nghiêng theo trục dài nhất
export function makeExtrudeRegion(scene, ring, { color = '#A0703F', edgeColor = '#9ee4ff', height = 1600, op = 0.35, label = null, labelLen = 14000, labelAngDeg = null } = {}) {
  const sh = new THREE.Shape(ring.map(p => new THREE.Vector2(p[0], p[1])));
  const geo = new THREE.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false });
  geo.rotateX(-Math.PI / 2);

  const baseCol = new THREE.Color(color).convertLinearToSRGB();
  const topMat = new THREE.MeshBasicMaterial({
    color: baseCol, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide
  });
  const sideMat = new THREE.MeshBasicMaterial({
    color: baseCol.clone().multiplyScalar(0.52), transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide
  });
  const mesh = new THREE.Mesh(geo, [topMat, sideMat]);
  mesh.renderOrder = 3;
  scene.add(mesh);

  const edgePts = [...ring, ring[0]].flatMap(p => [p[0], 0, -p[1]]);
  const eg = new LineGeometry(); eg.setPositions(edgePts);
  const em = new LineMaterial({
    color: new THREE.Color(edgeColor).getHex(), linewidth: 3.4,
    transparent: true, opacity: 0, depthTest: false, toneMapped: false
  });
  em.resolution.set(W, H);
  const edge = new Line2(eg, em);
  edge.renderOrder = 5;
  scene.add(edge);

  let lblMesh = null, lblMat = null;
  let lblAng = (labelAngDeg || 0) * Math.PI / 180;
  if (label) {
    let area = 0, cx = 0, cy = 0;
    for (let i = 0; i < ring.length; i++) {
      const a = ring[i], b = ring[(i + 1) % ring.length], cr = a[0] * b[1] - b[0] * a[1];
      area += cr; cx += (a[0] + b[0]) * cr; cy += (a[1] + b[1]) * cr;
    }
    const cen = Math.abs(area) > 1e-6 ? [cx / (3 * area), cy / (3 * area)] : [0, 0];
    if (labelAngDeg == null) {
      let mx = 0, my = 0, cxx = 0, cyy = 0, cxy = 0;
      for (const p of ring) { mx += p[0]; my += p[1]; }
      mx /= ring.length; my /= ring.length;
      for (const p of ring) { const dx = p[0] - mx, dy = p[1] - my; cxx += dx * dx; cyy += dy * dy; cxy += dx * dy; }
      lblAng = 0.5 * Math.atan2(2 * cxy, cxx - cyy);
    }
    const cv = document.createElement('canvas'); cv.width = 2048; cv.height = 360;
    const g = cv.getContext('2d');
    g.textAlign = 'center'; g.textBaseline = 'middle';
    let fs = 240; g.font = `800 ${fs}px "Be Vietnam Pro", sans-serif`;
    while (g.measureText(label).width > 1880 && fs > 60) { fs -= 6; g.font = `800 ${fs}px "Be Vietnam Pro", sans-serif`; }
    g.shadowColor = 'rgba(6,16,32,0.92)'; g.shadowBlur = 36; g.shadowOffsetY = 12;
    g.fillStyle = '#040c18'; g.fillText(label, 1024, 186);
    g.shadowColor = 'transparent'; g.lineJoin = 'round'; g.lineWidth = 18;
    g.strokeStyle = 'rgba(10,28,54,0.9)'; g.strokeText(label, 1024, 180);
    const gr = g.createLinearGradient(0, 65, 0, 295);
    gr.addColorStop(0, '#FFFFFF'); gr.addColorStop(1, '#BCEAFF');
    g.fillStyle = gr; g.fillText(label, 1024, 180);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    lblMat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, depthTest: false, depthWrite: false, toneMapped: false });
    lblMesh = new THREE.Mesh(new THREE.PlaneGeometry(labelLen, labelLen * 360 / 2048), lblMat);
    lblMesh.position.set(cen[0], 10, -cen[1]);
    lblMesh.renderOrder = 11;
    scene.add(lblMesh);
  }

  return {
    mesh,
    edge,
    set(lift, alpha, camYawDeg = 0) {
      const h = Math.max(0.5, height * lift);
      mesh.scale.set(1, h, 1);
      topMat.opacity = op * alpha;
      sideMat.opacity = Math.min(0.88, op * 2.15) * alpha;
      mesh.visible = alpha > 0.005;

      edge.position.y = h + 2;
      em.opacity = Math.min(1, alpha * 0.95);
      edge.visible = alpha > 0.005;

      if (lblMesh && lblMat) {
        const yr = camYawDeg * Math.PI / 180;
        const flip = (Math.cos(lblAng) * Math.cos(yr) - Math.sin(lblAng) * Math.sin(yr)) < 0 ? Math.PI : 0;
        lblMesh.position.y = h + 24;
        lblMesh.rotation.set(-Math.PI / 2, 0, lblAng + flip);
        lblMat.opacity = Math.min(1, alpha * 1.15);
        const sc = 0.92 + 0.08 * Math.min(1, lift);
        lblMesh.scale.set(sc, sc, 1);
        lblMesh.visible = alpha > 0.005;
      }
    }
  };
}

// 3. Đường dẫn kết nối nét đứt phát sáng (chạy từ tâm BĐS tới điểm neo / điểm động lực)
export function makeRoute(scene, pts, { color = 0x5ff0ff, width = 2.8, dash = 24, gap = 12, speed = 90 } = {}) {
  const dense = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const a = pts[i], b = pts[i + 1];
    const dist = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const steps = Math.max(4, Math.ceil(dist / 20));
    for (let k = 0; k < steps; k++) {
      const f = k / steps;
      dense.push(a[0] + (b[0] - a[0]) * f, 1.4, -(a[1] + (b[1] - a[1]) * f));
    }
  }
  dense.push(pts[pts.length - 1][0], 1.4, -pts[pts.length - 1][1]);
  const g = new LineGeometry();
  g.setPositions(dense);
  const m = new LineMaterial({
    color, linewidth: width, dashed: true, dashSize: dash, gapSize: gap,
    transparent: true, opacity: 0, depthTest: false, toneMapped: false
  });
  m.resolution.set(W, H);
  const l = new Line2(g, m);
  l.computeLineDistances();
  l.renderOrder = 14;
  scene.add(l);
  const segs = dense.length / 3 - 1;
  return {
    set(t, op, prog, distKm = 3) {
      const sc = Math.max(0.15, distKm / 4.0);
      m.opacity = op;
      m.dashSize = dash * sc;
      m.gapSize = gap * sc;
      m.dashOffset = -t * speed * sc;
      g.instanceCount = Math.max(0, Math.round(segs * Math.min(1, Math.max(0, prog))));
      l.visible = op > 0.005 && prog > 0.001;
    }
  };
}

// 4. Tạo thẻ 3D thật có CanvasTexture + Line Sweep mỗi khung
function makeCard3D(title, sub, iconKind, { w = 13.5, h = 5.2, seed = 0 } = {}) {
  const S = 4, cw = 520 * S, ch = 200 * S;
  const base = document.createElement('canvas'); base.width = cw; base.height = ch;
  const bg = base.getContext('2d'); bg.scale(S, S);

  // Dark bronze card with metallic gold rim
  const gr = bg.createLinearGradient(0, 6, 0, 194);
  gr.addColorStop(0, 'rgba(42,31,22,0.96)');
  gr.addColorStop(1, 'rgba(18,14,10,0.96)');
  bg.fillStyle = gr;
  bg.beginPath(); bg.roundRect(6, 6, 508, 188, 28); bg.fill();

  const br = bg.createLinearGradient(0, 0, 520, 200);
  br.addColorStop(0, '#FFE7BA'); br.addColorStop(0.5, '#C88D4B'); br.addColorStop(1, '#FFE7BA');
  bg.strokeStyle = br; bg.lineWidth = 5; bg.stroke();

  // Left gold medallion
  const mg = bg.createLinearGradient(0, 42, 0, 158);
  mg.addColorStop(0, '#E8B878'); mg.addColorStop(1, '#9A622E');
  bg.fillStyle = mg;
  bg.beginPath(); bg.arc(78, 100, 44, 0, Math.PI * 2); bg.fill();
  bg.strokeStyle = '#FFF0D4'; bg.lineWidth = 3; bg.stroke();

  // Icon inside medallion
  bg.save(); bg.translate(78, 100); bg.strokeStyle = '#fff'; bg.fillStyle = '#fff'; bg.lineWidth = 4; bg.lineCap = 'round'; bg.lineJoin = 'round';
  if (iconKind === 'size') {
    bg.strokeRect(-20, -16, 40, 32);
    bg.beginPath(); bg.moveTo(-20, -24); bg.lineTo(20, -24); bg.moveTo(-26, -16); bg.lineTo(-26, 16); bg.stroke();
  } else if (iconKind === 'compass') {
    bg.beginPath(); bg.arc(0, 0, 21, 0, Math.PI * 2); bg.stroke();
    bg.beginPath(); bg.moveTo(0, -14); bg.lineTo(7, 4); bg.lineTo(-7, 4); bg.closePath(); bg.fill();
  } else if (iconKind === 'deed') {
    bg.strokeRect(-16, -20, 32, 40);
    bg.beginPath(); bg.moveTo(-9, -8); bg.lineTo(9, -8); bg.moveTo(-9, 2); bg.lineTo(9, 2); bg.stroke();
    bg.fillStyle = '#FFE4A8'; bg.beginPath(); bg.arc(8, 13, 6, 0, Math.PI * 2); bg.fill();
  } else {
    bg.beginPath(); bg.moveTo(-22, 14); bg.lineTo(-8, -14); bg.lineTo(8, -14); bg.lineTo(22, 14); bg.stroke();
    bg.beginPath(); bg.moveTo(0, -10); bg.lineTo(0, 14); bg.stroke();
  }
  bg.restore();

  bg.textAlign = 'left'; bg.textBaseline = 'middle';
  let sfs = 25; bg.font = `600 ${sfs}px "Be Vietnam Pro", sans-serif`;
  while (bg.measureText(sub).width > 355 && sfs > 15) { sfs -= 1; bg.font = `600 ${sfs}px "Be Vietnam Pro", sans-serif`; }
  bg.fillStyle = '#FFDCA6';
  bg.fillText(sub, 142, 66);
  let tfs = 42; bg.font = `800 ${tfs}px "Be Vietnam Pro", sans-serif`;
  while (bg.measureText(title).width > 355 && tfs > 22) { tfs -= 2; bg.font = `800 ${tfs}px "Be Vietnam Pro", sans-serif`; }
  bg.fillStyle = '#FFFFFF';
  bg.fillText(title, 142, 128);

  const live = document.createElement('canvas'); live.width = cw; live.height = ch;
  const lg = live.getContext('2d');
  lg.drawImage(base, 0, 0);

  const tex = new THREE.CanvasTexture(live);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  const mat = new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, depthTest: false, depthWrite: false, side: THREE.DoubleSide, toneMapped: false });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat);
  mesh.renderOrder = 48;

  return {
    mesh,
    update(t, a) {
      mat.opacity = a;
      mesh.visible = a > 0.01;
      if (!mesh.visible) return;
      lg.setTransform(1, 0, 0, 1, 0, 0);
      lg.globalCompositeOperation = 'source-over';
      lg.clearRect(0, 0, cw, ch);
      lg.drawImage(base, 0, 0);
      const u = sweepAmt(t, seed, 2.8);
      if (u < 0.6) {
        const f = u / 0.6, bw = cw * 0.45, sx = -bw + f * (cw + bw * 2);
        lg.globalCompositeOperation = 'source-atop';
        const sg = lg.createLinearGradient(sx - bw / 2, 0, sx + bw / 2, ch * 0.6);
        const A = 0.42 * Math.sin(Math.PI * Math.min(1, f * 1.15));
        [[0, 0], [0.4, 0.4], [0.5, 1], [0.6, 0.4], [1, 0]].forEach(([o, v]) => sg.addColorStop(o, `rgba(255,248,232,${(A * v).toFixed(3)})`));
        lg.fillStyle = sg;
        lg.fillRect(0, 0, cw, ch);
      }
      tex.needsUpdate = true;
    }
  };
}

// 5. Cụm 3D Thửa đất KML: dùng makeZone 5 lớp (mặc định 5, tùy chỉnh 3–5+) xếp chồng thẳng trục đứng (độ lớn bằng nhau, nét & opacity giảm dần từ dưới lên trên) + đường gióng Ngang/Dài + Tổng diện tích + vệt đường vàng ĐƯỜNG NGUYÊN HỒNG + mạng lưới đường lân cận
export function makeParcel3D(scene, parcel, frontRoad, { layers = 5, roadPts = null, nearbyRoads = null, minimalAreaOnly = false, areaLabelOnly = false, stackT0 = 0.58, keepRoadsAtEnd = false } = {}) {
  const grp = new THREE.Group();
  scene.add(grp);

  const ring = parcel.ring_enu; // [p0(N), p1(W), p2(S), p3(E)]
  const H_BLOCK = 4.8;
  const cx = ring.reduce((s, p) => s + p[0], 0) / ring.length;
  const cy = ring.reduce((s, p) => s + p[1], 0) / ring.length;

  // Lớp phủ đa giác + 5 lớp đường viền xếp chồng thẳng từ trục Z đi lên (độ lớn bằng nhau shrink = 0; nét 6.0->1.2 & opacity 0.98->0.18 giảm dần lên trên)
  const zoneStack = makeZone(grp, ring, {
    color: '#38e4ff',
    fillOp: 0.24,
    layers,
    height: H_BLOCK,
    baseWidth: 6.0,
    topWidth: 1.2,
    baseOp: 0.98,
    topOp: 0.18,
    shrink: 0.0,
    dashed: false,
  });
  const shock = makeShockRing(scene, ring, { color: 0x5ff0ff });

  // Nhãn diện tích gọn ở tâm khu đất (chế độ minimalAreaOnly / areaLabelOnly chỉ hiển thị đúng "240 m²")
  const aCv = document.createElement('canvas'); aCv.width = 1024; aCv.height = 560;
  const ag = aCv.getContext('2d');
  if (minimalAreaOnly || areaLabelOnly) {
    ag.fillStyle = 'rgba(12,22,36,0.62)';
    ag.beginPath(); ag.roundRect(120, 120, 784, 320, 56); ag.fill();
    ag.strokeStyle = '#5FF0FF'; ag.lineWidth = 10; ag.stroke();
    ag.textAlign = 'center'; ag.textBaseline = 'middle';
    ag.fillStyle = '#FFFFFF'; ag.font = '800 210px "Be Vietnam Pro", sans-serif';
    ag.fillText('240 m²', 512, 286);
  } else {
    ag.fillStyle = 'rgba(12,22,36,0.68)';
    ag.beginPath(); ag.roundRect(60, 60, 904, 440, 56); ag.fill();
    ag.strokeStyle = '#FFE2A8'; ag.lineWidth = 10; ag.stroke();
    ag.textAlign = 'center'; ag.textBaseline = 'middle';
    ag.fillStyle = '#FFE2A8'; ag.font = '800 60px "Be Vietnam Pro", sans-serif';
    ag.fillText('TỔNG DIỆN TÍCH', 512, 175);
    ag.fillStyle = '#FFFFFF'; ag.font = '800 195px "Be Vietnam Pro", sans-serif';
    ag.fillText('240 m²', 512, 355);
  }
  const aTex = new THREE.CanvasTexture(aCv); aTex.colorSpace = THREE.SRGBColorSpace; aTex.anisotropy = 8;
  const aMat = new THREE.MeshBasicMaterial({ map: aTex, transparent: true, opacity: 0, depthTest: false, depthWrite: false, toneMapped: false });
  const aMesh = new THREE.Mesh(new THREE.PlaneGeometry(9.6, 5.25), aMat);
  aMesh.rotation.set(-Math.PI / 2, 0, Math.atan2(ring[3][1] - ring[2][1], ring[3][0] - ring[2][0]));
  aMesh.renderOrder = 46;
  grp.add(aMesh);

  // Hàm dựng đường kích thước 2 đầu mũi tên + đường gióng kiến trúc + nhãn phẳng bên ngoài cạnh
  function makeDimLine(pA, pB, outDist, labelText, { color = '#FFE6A8', textBg = 'rgba(20,16,12,0.92)' } = {}) {
    const dx = pB[0] - pA[0], dy = pB[1] - pA[1];
    const L = Math.hypot(dx, dy) || 1;
    const ux = dx / L, uy = dy / L;
    // Outward normal (right-hand side when pA->pB is CCW, check sign for CCW/CW)
    let nx = uy, ny = -ux;
    const mx = (pA[0] + pB[0]) / 2, my = (pA[1] + pB[1]) / 2;
    if (nx * mx + ny * my < 0) { nx = -nx; ny = -ny; }

    const aOut = [pA[0] + nx * outDist, pA[1] + ny * outDist];
    const bOut = [pB[0] + nx * outDist, pB[1] + ny * outDist];
    const aExt = [pA[0] + nx * (outDist + 1.0), pA[1] + ny * (outDist + 1.0)];
    const bExt = [pB[0] + nx * (outDist + 1.0), pB[1] + ny * (outDist + 1.0)];

    const dimGrp = new THREE.Group();
    grp.add(dimGrp);
    const y0 = 0.65;

    // 2 đường gióng vuông góc
    const extMat = new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0, depthTest: false });
    const extGeo = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(pA[0] + nx * 0.4, y0, -(pA[1] + ny * 0.4)), new THREE.Vector3(aExt[0], y0, -aExt[1]),
      new THREE.Vector3(pB[0] + nx * 0.4, y0, -(pB[1] + ny * 0.4)), new THREE.Vector3(bExt[0], y0, -bExt[1])
    ]);
    const extLines = new THREE.LineSegments(extGeo, extMat);
    extLines.renderOrder = 36;
    dimGrp.add(extLines);

    // Đường trục chính (Line2 dày, vẽ dần từ giữa ra 2 đầu)
    const shaftPts = [];
    const steps = 24;
    for (let i = 0; i <= steps; i++) {
      const f = i / steps;
      shaftPts.push(aOut[0] + (bOut[0] - aOut[0]) * f, y0, -(aOut[1] + (bOut[1] - aOut[1]) * f));
    }
    const sg = new LineGeometry(); sg.setPositions(shaftPts);
    const sm = new LineMaterial({ color: new THREE.Color(color).getHex(), linewidth: 3.6, transparent: true, opacity: 0, depthTest: false, toneMapped: false });
    sm.resolution.set(W, H);
    const shaft = new Line2(sg, sm); shaft.renderOrder = 37;
    dimGrp.add(shaft);

    // 2 mũi tên 3D nhọn ở 2 đầu (tạo hình tam giác phẳng)
    const headMat = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0, side: THREE.DoubleSide, depthTest: false, toneMapped: false });
    function makeHead(tip, dirX, dirY) {
      const hw = 0.72, hl = 1.45;
      const px = -dirY, py = dirX;
      const hg = new THREE.BufferGeometry();
      hg.setAttribute('position', new THREE.Float32BufferAttribute([
        tip[0], y0 + 0.05, -tip[1],
        tip[0] - dirX * hl + px * hw, y0 + 0.05, -(tip[1] - dirY * hl + py * hw),
        tip[0] - dirX * hl - px * hw, y0 + 0.05, -(tip[1] - dirY * hl - py * hw),
      ], 3));
      const hm = new THREE.Mesh(hg, headMat); hm.renderOrder = 38;
      dimGrp.add(hm);
      return hm;
    }
    const hA = makeHead(aOut, -ux, -uy);
    const hB = makeHead(bOut, ux, uy);

    // Nhãn kích thước nằm phẳng ngay bên ngoài đường mũi tên
    const cv = document.createElement('canvas'); cv.width = 512; cv.height = 148;
    const cg = cv.getContext('2d');
    cg.fillStyle = textBg; cg.beginPath(); cg.roundRect(6, 6, 500, 136, 40); cg.fill();
    cg.strokeStyle = color; cg.lineWidth = 7; cg.stroke();
    cg.fillStyle = '#FFFFFF'; cg.font = '800 72px "Be Vietnam Pro", sans-serif';
    cg.textAlign = 'center'; cg.textBaseline = 'middle';
    cg.fillText(labelText, 256, 78);
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
    const lm = new THREE.MeshBasicMaterial({ map: tx, transparent: true, opacity: 0, depthTest: false, depthWrite: false, toneMapped: false });
    const lMesh = new THREE.Mesh(new THREE.PlaneGeometry(8.2, 2.38), lm);
    lMesh.position.set(mx + nx * (outDist + 2.2), y0 + 0.15, -(my + ny * (outDist + 2.2)));
    const ang = Math.atan2(dy, dx);
    lMesh.renderOrder = 39;
    dimGrp.add(lMesh);

    return {
      set(prog, op, camYawDeg) {
        const p = Math.min(1, Math.max(0, prog));
        extMat.opacity = op * 0.9;
        sm.opacity = op;
        sg.instanceCount = Math.max(0, Math.round(steps * p));
        headMat.opacity = op * ease((p - 0.65) / 0.35);
        lm.opacity = op * ease((p - 0.45) / 0.45);
        const yr = camYawDeg * Math.PI / 180;
        const flip = (Math.cos(ang) * Math.cos(yr) - Math.sin(ang) * Math.sin(yr)) < 0 ? Math.PI : 0;
        lMesh.rotation.set(-Math.PI / 2, 0, ang + flip);
        dimGrp.visible = op > 0.01;
      }
    };
  }

  // Edge 1: p1->p2 (chiều ngang 12m, cạnh Tây Nam); Edge 2: p2->p3 (chiều dài 20m, cạnh Đông Nam)
  const dimW = makeDimLine(ring[1], ring[2], 3.0, 'NGANG 12m', { color: '#5FF0FF' });
  const dimL = makeDimLine(ring[2], ring[3], 3.0, 'DÀI 20m', { color: '#FFE2A8' });

  // 4 cọc mốc góc nổi bật ở 4 đỉnh khối
  const stakes = ring.map(([x, y]) => {
    const sg = new THREE.Group();
    sg.position.set(x, 0, -y);
    const capMat = new THREE.MeshBasicMaterial({ color: 0xffe4a8, transparent: true, opacity: 0 });
    const cap = new THREE.Mesh(new THREE.SphereGeometry(0.45, 16, 16), capMat);
    sg.add(cap);
    sg.renderOrder = 25;
    grp.add(sg);
    return { sg, cap, capMat };
  });

  // 3 thẻ thông số 3D thật ở 3 tầng cao tách biệt (14.5 / 21.5 / 26.5 m) để không che khối 240 m² và không đè nhau suốt nửa vòng orbit
  const cardSpecs = [
    { pos: [-10.0, 14.5, -4.5], title: 'ĐÃ CÓ SỔ',  sub: 'NGÂN HÀNG ĐỊNH GIÁ CAO', kind: 'deed',    t0: 2.8, seed: 0.3 },
    { pos: [10.5,  21.5, -3.5], title: 'ĐỒNG BỘ',   sub: 'HẠ TẦNG ĐƯỜNG BÀN CỜ',   kind: 'road',    t0: 4.2, seed: 1.0 },
    { pos: [-1.0,  26.5,  1.5], title: 'ĐÔNG NAM',  sub: 'HƯỚNG ĐẤT MÁT MẺ',       kind: 'compass', t0: 5.5, seed: 1.7 },
  ];
  const cards = cardSpecs.map(sp => {
    const cg = new THREE.Group();
    cg.position.set(sp.pos[0], 0, sp.pos[2]);
    const card = makeCard3D(sp.title, sp.sub, sp.kind, { w: 11.4, h: 4.4, seed: sp.seed });
    card.mesh.position.set(0, sp.pos[1], 0);
    const stemMat = new THREE.LineBasicMaterial({ color: 0xffe4b0, transparent: true, opacity: 0, depthTest: false });
    const stemGeo = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(0, H_BLOCK, 0), new THREE.Vector3(0, sp.pos[1] - 2.2, 0)
    ]);
    const stem = new THREE.Line(stemGeo, stemMat);
    stem.renderOrder = 46;
    const dotMat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthTest: false });
    const dot = new THREE.Mesh(new THREE.SphereGeometry(0.35, 12, 12), dotMat);
    dot.position.y = H_BLOCK + 0.1;
    dot.renderOrder = 47;
    cg.add(card.mesh, stem, dot);
    grp.add(cg);
    return { cg, card, stemMat, dotMat, sp };
  });

  // Mạng lưới đường giao thông lân cận quanh khu vực khoanh đất (vẽ mảnh trong lòng đường, giữ nguyên cấu trúc ngã ba/ngã tư)
  const nearGlows = [];
  if (nearbyRoads && nearbyRoads.length) {
    for (const pts of nearbyRoads) {
      if (!pts || pts.length < 2) continue;
      nearGlows.push(makeGlowRoad(grp, pts, { color: '#9cd8ff', width: 5.5, op: 0.28, y: 0.34, speed: 120 }));
    }
  }

  // Vệt bôi vàng đường giao thông trước khu vực khoanh đất (ĐƯỜNG NGUYÊN HỒNG) — bám đúng lòng đường thực tế, không chạy vượt ra ngoài ngã ba
  let nhYellow = null;
  let roadAng = -Math.PI / 4;
  if (roadPts && roadPts.length >= 2) {
    nhYellow = makeGlowRoad(grp, roadPts, { color: '#ffd93b', width: 6.8, op: 0.68, y: 0.40, speed: 120, capFade: 10 });
    roadAng = Math.atan2(roadPts[1][1] - roadPts[0][1], roadPts[1][0] - roadPts[0][0]);
  }

  // Ground flat street label (ĐƯỜNG NGUYÊN HỒNG) nằm bên trên vệt đường vàng
  const rCv = document.createElement('canvas'); rCv.width = 1024; rCv.height = 176;
  const rg = rCv.getContext('2d');
  rg.fillStyle = 'rgba(32,24,16,0.92)'; rg.beginPath(); rg.roundRect(6, 6, 1012, 164, 78); rg.fill();
  rg.strokeStyle = '#E8B878'; rg.lineWidth = 7; rg.stroke();
  rg.fillStyle = '#FFFFFF'; rg.font = '800 76px "Be Vietnam Pro", sans-serif';
  rg.textAlign = 'center'; rg.textBaseline = 'middle';
  rg.fillText(frontRoad.name, 512, 92);
  const rTex = new THREE.CanvasTexture(rCv); rTex.colorSpace = THREE.SRGBColorSpace; rTex.anisotropy = 8;
  const rMat = new THREE.MeshBasicMaterial({ map: rTex, transparent: true, opacity: 0, depthTest: false, depthWrite: false });
  const rMesh = new THREE.Mesh(new THREE.PlaneGeometry(21, 3.6), rMat);
  rMesh.position.set(frontRoad.road_center[0], 2.4, -frontRoad.road_center[1]);
  rMesh.rotation.set(-Math.PI / 2, 0, roadAng);
  rMesh.renderOrder = 35;
  grp.add(rMesh);

  // Lớp phủ đa giác + 5 lớp viền xếp chồng trục đứng (stackT0 mặc định 0.58s ở Cảnh 2) + tùy chọn minimalAreaOnly chỉ hiện 240 m²
  return {
    set(t, camYawDeg, { showCards = false } = {}) {
      const s0 = stackT0;
      const aBase = ease((t - s0) / 0.40);
      const prog = ease((t - s0) / 1.45);
      zoneStack.set(t, aBase, prog, 0.17);
      shock.set(t, 0.3, 1.2);
      const topY = 0.6 + H_BLOCK * prog;

      // Nhãn diện tích nằm đúng tâm mặt phẳng khu đất, tự lật trái -> phải
      const yr = camYawDeg * Math.PI / 180;
      const topAng = Math.atan2(ring[3][1] - ring[2][1], ring[3][0] - ring[2][0]);
      const topFlip = (Math.cos(topAng) * Math.cos(yr) - Math.sin(topAng) * Math.sin(yr)) < 0 ? Math.PI : 0;
      const aTop = ease((t - (s0 + 1.37)) / 0.50) * aBase;
      aMat.opacity = aTop;
      aMesh.position.set(cx, 0.48, -cy);
      aMesh.rotation.set(-Math.PI / 2, 0, topAng + topFlip);
      aMesh.visible = aTop > 0.01;

      if (minimalAreaOnly) {
        dimW.set(0, 0, camYawDeg);
        dimL.set(0, 0, camYawDeg);
        stakes.forEach(s => { s.cap.position.y = 0.32; s.capMat.opacity = aBase; s.sg.visible = aBase > 0.01; });
        nearGlows.forEach(ng => ng.set(t, 0, 0, 0.17));
        if (nhYellow) nhYellow.set(t, 0, 0, 0.17);
        rMat.opacity = 0; rMesh.visible = false;
        cards.forEach(c => { c.card.update(t, 0); c.stemMat.opacity = 0; c.dotMat.opacity = 0; c.cg.visible = false; });
        void topY;
        return;
      }

      // 3. Đường kích thước 2 đầu mũi tên: Ngang 12m & Dài 20m (vẽ sau khi các lớp stroke hoàn thành)
      dimW.set(ease((t - (s0 + 1.42)) / 0.80), ease((t - (s0 + 1.32)) / 0.40), camYawDeg);
      dimL.set(ease((t - (s0 + 1.82)) / 0.80), ease((t - (s0 + 1.72)) / 0.40), camYawDeg);

      // 4. 4 điểm chốt góc ở tầng stroke đáy KML
      stakes.forEach(s => {
        s.cap.position.y = 0.32;
        s.capMat.opacity = aBase;
        s.sg.visible = aBase > 0.01;
      });

      // Vệt bôi vàng đường trước lô đất & mạng lưới đường lân cận + nhãn ĐƯỜNG NGUYÊN HỒNG bên trên (tự lật đọc xuôi trái -> phải)
      const rStart = s0 + 0.67;
      const roadOut = keepRoadsAtEnd ? 1.0 : (1 - ease((t - 8.6) / 0.7));
      const roadOp = ease((t - rStart) / 0.55) * roadOut;
      nearGlows.forEach(ng => ng.set(t, roadOp, 1.5, 0.17));
      if (nhYellow) nhYellow.set(t, roadOp, 1.48 * ease((t - rStart) / 0.90), 0.17);
      const roadFlip = (Math.cos(roadAng) * Math.cos(yr) - Math.sin(roadAng) * Math.sin(yr)) < 0 ? Math.PI : 0;
      const aRoad = ease((t - (rStart + 0.30)) / 0.55) * roadOut;
      rMat.opacity = aRoad;
      rMesh.rotation.set(-Math.PI / 2, 0, roadAng + roadFlip);
      rMesh.visible = aRoad > 0.01;

      // 3 thẻ thông số 3D luôn quay mặt vuông góc với camera (-yawRad) để đọc xuôi mọi góc orbit, tắt dần khi zoom lên cao
      const cardOut = 1 - ease((t - 8.4) / 0.7);
      cards.forEach(c => {
        if (!showCards || cardOut <= 0.01) { c.card.update(t, 0); c.stemMat.opacity = 0; c.dotMat.opacity = 0; c.cg.visible = false; return; }
        const k = easeOutBack((t - c.sp.t0) / 0.55);
        const a = Math.min(1, k) * cardOut;
        c.cg.scale.setScalar(0.85 + 0.15 * Math.min(1.1, k));
        c.card.mesh.rotation.y = -yr;
        c.card.update(t, a);
        c.stemMat.opacity = a * 0.85;
        c.dotMat.opacity = a;
        c.cg.visible = a > 0.01;
      });
    }
  };
}

// 6. Radar tiện ích bán kính cố định (quét đúng chiều kim đồng hồ khi angle = -t)
export function makeRadar(scene, maxR = 6000) {
  const grp = new THREE.Group();
  grp.position.set(0, 1.2, 0);
  scene.add(grp);

  // Outer dashed/glow ring
  const ringPts = [];
  for (let i = 0; i <= 96; i++) {
    const th = i / 96 * Math.PI * 2;
    ringPts.push([Math.cos(th) * maxR, Math.sin(th) * maxR]);
  }
  const outer = makeGlowRing(grp, ringPts, { color: 0x45e8ff, core: 0xdffbff, widths: [2.5, 6, 12], levels: [0.95, 0.38, 0.14], closed: false });
  const inner = makeGlowRing(grp, ringPts.map(p => [p[0] * 0.5, p[1] * 0.5]), { color: 0x45e8ff, core: 0x99efff, widths: [1.5, 4], levels: [0.55, 0.2], closed: false });

  // Sweeping radar wedge shader
  const wedgeMat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, toneMapped: false,
    uniforms: { uAng: { value: 0 }, uOp: { value: 0 }, uR: { value: maxR } },
    vertexShader: 'varying vec2 vP; void main(){ vP = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform float uAng, uOp, uR; varying vec2 vP;
      void main(){
        float r = length(vP); if (r > uR) discard;
        float a = atan(vP.y, vP.x);
        // Quay theo chiều kim đồng hồ (uAng giảm dần theo -t): dải mờ trailing nằm tại a > uAng
        float diff = mod(a - uAng + 6.2831853, 6.2831853);
        float sweep = smoothstep(1.35, 0.0, diff);
        float edge = exp(-pow(diff / 0.035, 2.0));
        float rim = smoothstep(uR * 0.88, uR, r) * 0.45;
        vec3 col = mix(vec3(0.15, 0.78, 1.0), vec3(0.85, 0.98, 1.0), edge);
        gl_FragColor = vec4(col, uOp * (sweep * 0.28 + edge * 0.45 + rim * 0.2));
      }`
  });
  const disc = new THREE.Mesh(new THREE.CircleGeometry(maxR, 96), wedgeMat);
  disc.rotation.x = -Math.PI / 2;
  disc.renderOrder = 12;
  grp.add(disc);

  return {
    set(t, op, sweepAng) {
      outer.set(0, op, t);
      inner.set(0, op * 0.75, t);
      wedgeMat.uniforms.uOp.value = op;
      wedgeMat.uniforms.uAng.value = sweepAng;
      grp.visible = op > 0.005;
    }
  };
}
