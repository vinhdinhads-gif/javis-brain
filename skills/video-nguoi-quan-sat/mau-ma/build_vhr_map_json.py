import json, math, os
from PIL import Image, ImageDraw, ImageFont

ASSETS = r'C:\Users\Admin\.gemini\antigravity\scratch\nqs-vinhomes-riverside\canh\assets'
SCRATCH = r'C:\Users\Admin\.gemini\antigravity\brain\233c831f-bb9c-4bd6-bb27-f05fc6fce489\scratch'

ground = json.load(open(os.path.join(ASSETS, 'ground.json'), encoding='utf-8'))
LAT0, LON0 = 21.0448, 105.9188
kx = 111320.0 * math.cos(math.radians(LAT0))
ky = 110574.0

def enu(lon, lat):
    return [round((lon - LON0) * kx, 1), round((lat - LAT0) * ky, 1)]

vhr = json.load(open(os.path.join(ASSETS, 'osm_vhr.json'), encoding='utf-8'))['elements']
wards_raw = json.load(open(os.path.join(ASSETS, 'osm_wards.json'), encoding='utf-8'))['elements']

# 1. Exact OSM master polygon of Vinhomes Riverside
master = None
for el in vhr:
    if el['type'] == 'way' and el.get('tags', {}).get('name') == 'Vinhomes Riverside':
        master = [enu(p['lon'], p['lat']) for p in el['geometry']]
        break
print('Master pts:', len(master))

# Helper: convex hull + slight outward padding (in meters)
def convex_hull(pts):
    pts = sorted(set((round(p[0], 1), round(p[1], 1)) for p in pts))
    if len(pts) <= 2: return [list(p) for p in pts]
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0: lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0: upper.pop()
        upper.append(p)
    return [list(p) for p in (lower[:-1] + upper[:-1])]

def expand_poly(poly, pad=18.0):
    cx = sum(p[0] for p in poly) / len(poly)
    cy = sum(p[1] for p in poly) / len(poly)
    out = []
    for x, y in poly:
        dx, dy = x - cx, y - cy
        d = math.hypot(dx, dy) or 1.0
        out.append([round(x + dx / d * pad, 1), round(y + dy / d * pad, 1)])
    return out

def centroid(poly):
    return [round(sum(p[0] for p in poly)/len(poly), 1), round(sum(p[1] for p in poly)/len(poly), 1)]

def collect_pts(pred, pt_filter=None):
    pts = []
    for el in vhr:
        nm = el.get('tags', {}).get('name', '').lower()
        if not nm or not pred(nm): continue
        if el['type'] == 'node':
            p = enu(el['lon'], el['lat'])
            if not pt_filter or pt_filter(p): pts.append(p)
        elif 'geometry' in el:
            for g in el['geometry']:
                p = enu(g['lon'], g['lat'])
                if not pt_filter or pt_filter(p): pts.append(p)
    return pts

# Sub-zones (with clean outlier filtering so zero overlaps!)
# Hoa Phượng: clean northern teardrop above Vinhomes Symphony (y > 575)
hp_pts = collect_pts(lambda n: 'hoa phượng' in n, pt_filter=lambda p: p[1] > 575)
# Hoa Sữa: exclude points overlapping Hoa Lan (east of line from (-210, 120) to (180, -520))
hs_pts = collect_pts(lambda n: 'hoa sữa' in n and 'mầm non' not in n and 'đối diện' not in n and 'ngã 3' not in n and 'vòng xoay' not in n)
# Hoa Lan: keep main Hoa Lan strip
hl_pts = collect_pts(lambda n: 'hoa lan' in n)
# Bằng Lăng
bl_pts = collect_pts(lambda n: 'bằng lăng' in n)
# Hoa Anh Đào
had_pts = collect_pts(lambda n: 'anh đào' in n)
# Nguyệt Quế (exclude northern outlier overlapping Tulip if y > 480)
nq_pts = collect_pts(lambda n: 'nguyệt quế' in n, pt_filter=lambda p: p[1] < 450)
# Tulip
tl_pts = collect_pts(lambda n: 'tulip' in n)
# Phong Lan
pl_pts = collect_pts(lambda n: 'phong lan' in n)
# Hướng Dương
hd_pts = collect_pts(lambda n: 'hướng dương' in n)
# Vinhomes Symphony (clean rectangle around the actual Symphony towers & office)
sym_poly = [[-335, 565], [-135, 565], [-135, 465], [-335, 465]]

SUBZONES_SPEC = [
    ('BẰNG LĂNG',         1, '#9146e6', convex_hull(bl_pts), 15),
    ('HOA PHƯỢNG',        1, '#eb3c3c', convex_hull(hp_pts), 14),
    ('HOA ANH ĐÀO',       1, '#f56eaf', convex_hull(had_pts), 14),
    ('HOA SỮA',           1, '#f5e16e', convex_hull(hs_pts), 14),
    ('HOA LAN',           1, '#b95ff0', convex_hull(hl_pts), 14),
    ('NGUYỆT QUẾ',        2, '#3cc373', convex_hull(nq_pts), 16),
    ('TULIP',             2, '#ff6482', convex_hull(tl_pts), 14),
    ('HƯỚNG DƯƠNG',       2, '#faaa23', convex_hull(hd_pts), 14),
    ('PHONG LAN',         2, '#3ca5f5', convex_hull(pl_pts), 14),
    ('VINHOMES SYMPHONY', 3, '#00d2ff', sym_poly, 0),
]

zones = []
for name, phase, color, hull, pad in SUBZONES_SPEC:
    poly = expand_poly(hull, pad) if pad else hull
    c = centroid(poly)
    zones.append({'name': name, 'phase': phase, 'color': color, 'ring': poly, 'at': c})
    print(f'Zone P{phase} {name:18s}: {len(poly):2d} pts, at={c}')

# 3. Exact OSM ward polygons: Việt Hưng + split post-2025 Phúc Lợi into historic Phúc Lợi (NE) & Phúc Đồng (SW)
def chain_ways(segs, tol=15.0):
    segs = [s[:] for s in segs if len(s) >= 2]
    rings = []
    while segs:
        cur = segs.pop(0)
        grown = True
        while grown:
            grown = False
            for i, s in enumerate(segs):
                if math.dist(cur[-1], s[0]) < tol: cur += s[1:]
                elif math.dist(cur[-1], s[-1]) < tol: cur += s[::-1][1:]
                elif math.dist(cur[0], s[-1]) < tol: cur = s[:-1] + cur
                elif math.dist(cur[0], s[0]) < tol: cur = s[::-1][:-1] + cur
                else: continue
                segs.pop(i); grown = True; break
        rings.append(cur)
    rings.sort(key=len, reverse=True)
    return rings

ward_rings = {}
for el in wards_raw:
    nm = el.get('tags', {}).get('name', '')
    segs = [[enu(p['lon'], p['lat']) for p in m['geometry']] for m in el.get('members', []) if m.get('role') == 'outer' and 'geometry' in m]
    rings = chain_ways(segs)
    if rings:
        ward_rings[nm] = rings[0]

# Sutherland-Hodgman half-plane clip of Phúc Lợi along the Chu Huy Mân / Sài Đồng axis
# Line passes through P1 = (-600, 620) [north edge near Hội Xá/Chu Huy Mân] and P2 = (-1200, -1400) [south edge near QL5]
# Actually let's check where Chu Huy Mân runs: from (-400, 800) through (-850, 0) down to (-1200, -1350) -> slope dx/dy ~ -0.37
def clip_halfplane(poly, ax, ay, bx, by, keep_left=True):
    def side(p):
        v = (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax)
        return v >= 0 if keep_left else v <= 0
    def intersect(p1, p2):
        x1, y1 = p1; x2, y2 = p2
        dx, dy = x2 - x1, y2 - y1
        # (bx-ax)*(y1+t*dy - ay) - (by-ay)*(x1+t*dx - ax) = 0
        num = (bx - ax) * (y1 - ay) - (by - ay) * (x1 - ax)
        den = (by - ay) * dx - (bx - ax) * dy
        t = num / den if abs(den) > 1e-9 else 0.0
        return [round(x1 + t * dx, 1), round(y1 + t * dy, 1)]
    out = []
    n = len(poly)
    for i in range(n):
        cur = poly[i]; nxt = poly[(i + 1) % n]
        c_in = side(cur); n_in = side(nxt)
        if c_in:
            out.append(cur)
            if not n_in: out.append(intersect(cur, nxt))
        elif n_in:
            out.append(intersect(cur, nxt))
    return out

pl_full = ward_rings['Phường Phúc Lợi']
vh_ring = ward_rings['Phường Việt Hưng']
# Historic divider between Phúc Lợi (east) and Phúc Đồng (west):
# runs from (-400, 1200) -> (-750, 0) -> (-1100, -1350) => straight line through A=(-400, 1200), B=(-1100, -1350)
# Vector A->B = (-700, -2550). Left side of A->B is EAST (Phúc Lợi), Right side is WEST (Phúc Đồng)!
pl_east = clip_halfplane(pl_full, -400, 1200, -1100, -1350, keep_left=True)
pd_west = clip_halfplane(pl_full, -400, 1200, -1100, -1350, keep_left=False)

wards_dict = {
    'phuc_loi':  {'name': 'PHÚC LỢI',  'color': '#e03e36', 'ring': pl_east, 'at': [620, -180]},
    'phuc_dong': {'name': 'PHÚC ĐỒNG', 'color': '#3b82f6', 'ring': pd_west, 'at': [-1580, -680]},
    'viet_hung': {'name': 'VIỆT HƯNG', 'color': '#22c55e', 'ring': vh_ring, 'at': [-1250, 1480]},
}

mxs = [p[0] for p in master]; mys = [p[1] for p in master]
master_bbox_center = [round((min(mxs)+max(mxs))/2, 1), round((min(mys)+max(mys))/2, 1)]

out_data = {
    'lat0': LAT0,
    'lon0': LON0,
    'master': {'ring': master, 'at': master_bbox_center},
    'wards': wards_dict,
    'zones': zones,
}
with open(os.path.join(ASSETS, 'nqs_map.json'), 'w', encoding='utf-8') as f:
    json.dump(out_data, f, ensure_ascii=False, indent=2)
print('Wrote nqs_map.json! Master bbox center:', master_bbox_center)

# Render verification images on ground-mid.jpg!
lm = ground['mid']
im_m = Image.open(os.path.join(ASSETS, 'ground-mid.jpg')).convert('RGBA')
Wm, Hm = im_m.size
def enu2px(pt):
    u = (pt[0] - lm['x0']) / (lm['x1'] - lm['x0']) * Wm
    v = (lm['y1'] - pt[1]) / (lm['y1'] - lm['y0']) * Hm
    return (u, v)

def hex2rgba(h, a):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

try:
    fnt = ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf', 22)
    fnt_sm = ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf', 16)
except Exception:
    fnt = fnt_sm = ImageFont.load_default()

# Image 1: Tightly cropped Vinhomes Riverside with Master Gold Outline + all 10 Subzones
ov1 = Image.new('RGBA', (Wm, Hm), (0, 0, 0, 0))
dr1 = ImageDraw.Draw(ov1)
for sz in zones:
    pxp = [enu2px(p) for p in sz['ring']]
    dr1.polygon(pxp, fill=hex2rgba(sz['color'], 95))
    dr1.line(pxp + [pxp[0]], fill=hex2rgba(sz['color'], 245), width=3)
    cx, cy = enu2px(sz['at'])
    dr1.text((cx-45, cy-8), sz['name'], fill=(255,255,255,255), font=fnt_sm, stroke_width=2, stroke_fill=(0,0,0,255))

mpx = [enu2px(p) for p in master]
dr1.line(mpx + [mpx[0]], fill=(255, 215, 50, 255), width=6)

comp1 = Image.alpha_composite(im_m, ov1).convert('RGB')
# Crop tightly around Vinhomes Riverside: x in [-2100, 800], y in [-1100, 1500]
x0p, y0p = enu2px([-2100, 1500])
x1p, y1p = enu2px([800, -1100])
crop1 = comp1.crop((int(x0p), int(y0p), int(x1p), int(y1p)))
crop1.save(os.path.join(SCRATCH, 'doi_chieu_final_zones.jpg'), quality=92)

# Image 2: 3 Wards + Master Gold Outline
ov2 = Image.new('RGBA', (Wm, Hm), (0, 0, 0, 0))
dr2 = ImageDraw.Draw(ov2)
for w in wards_dict.values():
    pxp = [enu2px(p) for p in w['ring']]
    dr2.polygon(pxp, fill=hex2rgba(w['color'], 65))
    dr2.line(pxp + [pxp[0]], fill=hex2rgba(w['color'], 240), width=4)
    cx, cy = enu2px(w['at'])
    dr2.text((cx-70, cy-10), w['name'], fill=(255,255,255,255), font=fnt, stroke_width=3, stroke_fill=(0,0,0,255))
dr2.line(mpx + [mpx[0]], fill=(255, 215, 50, 255), width=5)

comp2 = Image.alpha_composite(im_m, ov2).convert('RGB')
comp2.thumbnail((1200, 1200))
comp2.save(os.path.join(SCRATCH, 'doi_chieu_final_wards.jpg'), quality=90)
print('Saved verification images!')
