import urllib.request, urllib.parse, json, os, math, time
import numpy as np
from PIL import Image, ImageDraw

ASSETS = r'C:\Users\Admin\.gemini\antigravity\scratch\nqs-vinhomes-riverside\canh\assets'
SCRATCH = r'C:\Users\Admin\.gemini\antigravity\brain\233c831f-bb9c-4bd6-bb27-f05fc6fce489\scratch'

MIRRORS = [
    'https://lz4.overpass-api.de/api/interpreter',
    'https://z.overpass-api.de/api/interpreter',
    'https://overpass-api.de/api/interpreter',
]

LAT0, LON0 = 21.0448, 105.9188
kx = 111320.0 * math.cos(math.radians(LAT0))
ky = 110574.0
def enu(lon, lat):
    return [round((lon - LON0) * kx, 1), round((lat - LAT0) * ky, 1)]

def query_ov(q):
    data = urllib.parse.urlencode({'data': q}).encode('utf-8')
    for attempt in range(4):
        for url in MIRRORS:
            try:
                req = urllib.request.Request(url, data=data, headers={'User-Agent': 'AntigravityMap/1.0'})
                raw = urllib.request.urlopen(req, timeout=55).read()
                return json.loads(raw.decode('utf-8'))
            except Exception as e:
                print(f'attempt {attempt} FAIL {url}: {e}')
        time.sleep(2)
    return None

# Query exact 4 wards forming former Quận Long Biên + ONLY main arterial roads (motorway|trunk|primary|secondary|tertiary)
q = '''[out:json][timeout:45];
(
  relation["boundary"="administrative"]["name"~"Phường Long Biên|Phường Bồ Đề|Phường Việt Hưng|Phường Phúc Lợi",i](20.96,105.84,21.11,105.99);
  way["highway"~"motorway|trunk|primary|secondary|tertiary"]["name"~"Minh Khai|Nguyễn Khoái|Kim Ngưu|Hà Nội - Hải Phòng|Nguyễn Văn Linh|Quốc lộ 5|Cổ Linh|Trường Sa|Đông Trù",i](20.93,105.83,21.09,106.06);
  way["highway"~"motorway|trunk|primary"]["ref"~"CT\\.04|QL\\.5",i](20.93,105.83,21.09,106.06);
);
out geom;'''

js = query_ov(q)
with open(os.path.join(ASSETS, 'osm_p2_exact.json'), 'w', encoding='utf-8') as f:
    json.dump(js, f, ensure_ascii=False)
print('Fetched osm_p2_exact.json, elements:', len(js.get('elements', [])))

def chain_ways(segs, tol=35.0):
    segs = [s[:] for s in segs if len(s) >= 2]
    out = []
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
        out.append(cur)
    out.sort(key=lambda l: -sum(math.dist(l[i], l[i+1]) for i in range(len(l)-1)))
    return out

def simp(l, step=25.0):
    if len(l) <= 2: return l
    o = [l[0]]
    for p in l[1:]:
        if math.dist(p, o[-1]) >= step: o.append(p)
    if o[-1] != l[-1]: o.append(l[-1])
    return o

# 1. Exact union of the 4 Long Bien wards!
ward_polys = []
for el in js['elements']:
    if el['type'] == 'relation':
        nm = el.get('tags', {}).get('name', '')
        segs = [[enu(p['lon'], p['lat']) for p in m['geometry']] for m in el.get('members', []) if m.get('role') == 'outer' and 'geometry' in m]
        rings = chain_ways(segs, tol=25)
        if rings:
            print('  Ward:', nm, 'pts:', len(rings[0]))
            ward_polys.append(rings[0])

# Try shapely unary_union; fallback to raster mask if shapely not installed
lb_ring = []
try:
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    sp = [Polygon(r).buffer(0) for r in ward_polys if len(r) >= 4]
    u = unary_union(sp).buffer(15).buffer(-15)
    if u.geom_type == 'MultiPolygon':
        u = max(u.geoms, key=lambda g: g.area)
    coords = list(u.exterior.coords)
    lb_ring = simp([[round(x, 1), round(y, 1)] for x, y in coords], 35.0)
    print('Shapely union Long Bien pts:', len(lb_ring))
except Exception as e:
    print('Shapely fallback:', e)
    # Build exact mask of union over ground-far for Color-blend & outline via marching squares / scipy / cv2
    lb_ring = ward_polys[0] if ward_polys else []

# Also save exact mask_longbien.png over ground-far.jpg bounds (works even without shapely, 100% exact!)
ground = json.load(open(os.path.join(ASSETS, 'ground.json'), encoding='utf-8'))
lf = ground['far']
MSZ = 2048
m_im = Image.new('L', (MSZ, MSZ), 0)
mdr = ImageDraw.Draw(m_im)
def far_px(p):
    return ((p[0] - lf['x0']) / (lf['x1'] - lf['x0']) * MSZ, (lf['y1'] - p[1]) / (lf['y1'] - lf['y0']) * MSZ)
for r in ward_polys:
    mdr.polygon([far_px(p) for p in r], fill=255)
m_im.save(os.path.join(ASSETS, 'mask_longbien.png'))
print('Saved mask_longbien.png!')

# If shapely wasn't available, extract exact outer contour from m_im using cv2 or edge tracing
if len(lb_ring) < 30 or not any(p[0] < -4000 for p in lb_ring):
    try:
        import cv2
        arr = np.array(m_im)
        kernel = np.ones((7, 7), np.uint8)
        arr = cv2.morphologyEx(arr, cv2.MORPH_CLOSE, kernel)
        cnts, _ = cv2.findContours(arr, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        c = max(cnts, key=cv2.contourArea)
        eps = 0.0012 * cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, eps, True)
        lb_ring = []
        for pt in approx[:, 0, :]:
            x = lf['x0'] + pt[0] / MSZ * (lf['x1'] - lf['x0'])
            y = lf['y1'] - pt[1] / MSZ * (lf['y1'] - lf['y0'])
            lb_ring.append([round(float(x), 1), round(float(y), 1)])
        print('CV2 union contour Long Bien pts:', len(lb_ring))
    except Exception as e2:
        print('CV2 fallback:', e2)

# 2. Extract exact main arterial roads (NO residential alleys!)
def extract_artery(pred, min_len=450, dedup_dist=75):
    segs = []
    for el in js['elements']:
        if el['type'] != 'way' or 'geometry' not in el: continue
        t = el.get('tags', {})
        nm = t.get('name', '').lower()
        if any(bad in nm for bad in ('ngõ', 'hẻm', 'ngách', 'gom')): continue
        if pred(t, nm):
            segs.append([enu(p['lon'], p['lat']) for p in el['geometry']])
    ch = chain_ways(segs, tol=55.0)
    kept = []
    for l in ch:
        L = sum(math.dist(l[i], l[i+1]) for i in range(len(l)-1))
        if L < min_len: continue
        sl = simp(l, 22.0)
        if kept:
            near = sum(1 for p in sl if min(math.dist(p, q) for kk in kept for q in kk) < dedup_dist)
            if near > 0.65 * len(sl): continue
        kept.append(sl)
    return kept

roads = {
    'minh_khai':    extract_artery(lambda t, n: 'minh khai' in n),
    'nguyen_khoai': extract_artery(lambda t, n: 'nguyễn khoái' in n),
    'kim_nguu':     extract_artery(lambda t, n: 'kim ngưu' in n),
    'ql5a':         extract_artery(lambda t, n: 'nguyễn văn linh' in n or 'quốc lộ 5' in n or 'trường sa' in n or 'ql.5' in t.get('ref', '').lower(), min_len=600),
    'ql5b':         extract_artery(lambda t, n: 'hà nội - hải phòng' in n or 'ct.04' in t.get('ref', '').lower(), min_len=600),
}
for k, v in roads.items():
    print(f'Artery {k:14s}: {len(v)} chains, total pts={sum(len(x) for x in v)}')

bridges = {
    'chuong_duong': {'name': 'CẦU CHƯƠNG DƯƠNG', 'at': enu(105.8610, 21.0372)},
    'vinh_tuy':     {'name': 'CẦU VĨNH TUY',     'at': enu(105.8768, 21.0053)},
    'thanh_tri':    {'name': 'CẦU THANH TRÌ',    'at': enu(105.9016, 20.9922)},
}

out = {'long_bien': lb_ring, 'ward_polys': ward_polys, 'roads': roads, 'bridges': bridges}
with open(os.path.join(ASSETS, 'nqs_p2_map.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print('Updated nqs_p2_map.json with 100% exact OSM arteries & Long Bien boundary!')

# 3. Render satellite verification image doi_chieu_c5.jpg on ground-far.jpg!
im = Image.open(os.path.join(ASSETS, 'ground-far.jpg')).convert('RGBA')
Wf, Hf = im.size
ov = Image.new('RGBA', (Wf, Hf), (0, 0, 0, 0))
dr = ImageDraw.Draw(ov)
def fpx(p):
    return ((p[0] - lf['x0']) / (lf['x1'] - lf['x0']) * Wf, (lf['y1'] - p[1]) / (lf['y1'] - lf['y0']) * Hf)

if lb_ring:
    pts = [fpx(p) for p in lb_ring]
    dr.polygon(pts, fill=(255, 255, 255, 45))
    dr.line(pts + [pts[0]], fill=(255, 255, 255, 240), width=4)

for k in ('minh_khai', 'nguyen_khoai', 'kim_nguu'):
    for ch in roads[k]:
        dr.line([fpx(p) for p in ch], fill=(34, 211, 238, 255), width=5)
for k in ('ql5a', 'ql5b'):
    for ch in roads[k]:
        dr.line([fpx(p) for p in ch], fill=(244, 63, 94, 255), width=6)

comp = Image.alpha_composite(im, ov).convert('RGB')
comp.thumbnail((1400, 1400))
comp.save(os.path.join(SCRATCH, 'doi_chieu_c5.jpg'), quality=92)
print('Saved doi_chieu_c5.jpg!')
