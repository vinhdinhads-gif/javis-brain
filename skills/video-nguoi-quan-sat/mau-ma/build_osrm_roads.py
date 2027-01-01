import urllib.request, json, math, os
from PIL import Image, ImageDraw

ASSETS = r'C:\Users\Admin\.gemini\antigravity\scratch\nqs-vinhomes-riverside\canh\assets'
SCRATCH = r'C:\Users\Admin\.gemini\antigravity\brain\233c831f-bb9c-4bd6-bb27-f05fc6fce489\scratch'

LAT0, LON0 = 21.0448, 105.9188
kx = 111320.0 * math.cos(math.radians(LAT0))
ky = 110574.0
enu = lambda lon, lat: [round((lon - LON0) * kx, 1), round((lat - LAT0) * ky, 1)]

# Pick exact on-highway start & end nodes from osm_p2_exact.json so OSRM NEVER leaves the highway!
osm = json.load(open(os.path.join(ASSETS, 'osm_p2_exact.json'), encoding='utf-8'))['elements']
def pick_endpoints(pred):
    pts = []
    for el in osm:
        if el['type'] != 'way' or 'geometry' not in el: continue
        t = el.get('tags', {}); nm = t.get('name', '').lower()
        if pred(t, nm):
            for p in el['geometry']:
                pts.append((p['lon'], p['lat']))
    pts.sort(key=lambda x: x[0] - x[1]) # NW to SE
    return pts[0], pts[-1]

ql5a_a, ql5a_b = pick_endpoints(lambda t, n: t.get('highway') == 'trunk' and ('trường sa' in n or 'nguyễn văn linh' in n or 'quốc lộ 5' in n or 'ql.5' in t.get('ref', '').lower()))
ql5b_a, ql5b_b = pick_endpoints(lambda t, n: t.get('highway') == 'motorway' and ('hà nội - hải phòng' in n or 'ct.04' in t.get('ref', '').lower()))
print('QL5A exact nodes:', ql5a_a, '->', ql5a_b)
print('QL5B exact nodes:', ql5b_a, '->', ql5b_b)

def osrm_route(waypoints):
    coords = ';'.join(f'{lon:.6f},{lat:.6f}' for lon, lat in waypoints)
    url = f'https://router.project-osrm.org/route/v1/driving/{coords}?overview=full&geometries=geojson'
    req = urllib.request.Request(url, headers={'User-Agent': 'AntigravityMap/1.0'})
    js = json.loads(urllib.request.urlopen(req, timeout=30).read().decode('utf-8'))
    if js.get('code') != 'Ok' or not js.get('routes'):
        raise RuntimeError(f'OSRM failed for {coords}: {js}')
    ring = js['routes'][0]['geometry']['coordinates']
    return [enu(lon, lat) for lon, lat in ring]

ROUTES = {
    'minh_khai':    [(105.8505, 20.9957), (105.8622, 20.9964), (105.8730, 21.0005)],
    'nguyen_khoai': [(105.8618, 21.0245), (105.8732, 21.0018), (105.8972, 20.9862)],
    'kim_nguu':     [(105.8602, 21.0085), (105.8615, 21.0018), (105.8622, 20.9964)],
    'ql5a':         [ql5a_a, ql5a_b],
    'ql5b':         [ql5b_a, ql5b_b],
}

clean_roads = {}
for k, wps in ROUTES.items():
    pts = osrm_route(wps)
    clean_roads[k] = [pts]
    print(f'OSRM {k:14s}: {len(pts):4d} pts')

p2_path = os.path.join(ASSETS, 'nqs_p2_map.json')
p2 = json.load(open(p2_path, encoding='utf-8'))
p2['roads'] = clean_roads
with open(p2_path, 'w', encoding='utf-8') as f:
    json.dump(p2, f, ensure_ascii=False, indent=2)

ground = json.load(open(os.path.join(ASSETS, 'ground.json'), encoding='utf-8'))
lf = ground['far']
im = Image.open(os.path.join(ASSETS, 'ground-far.jpg')).convert('RGBA')
Wf, Hf = im.size
ov = Image.new('RGBA', (Wf, Hf), (0, 0, 0, 0))
dr = ImageDraw.Draw(ov)
fpx = lambda p: ((p[0] - lf['x0']) / (lf['x1'] - lf['x0']) * Wf, (lf['y1'] - p[1]) / (lf['y1'] - lf['y0']) * Hf)

if p2.get('long_bien'):
    pts = [fpx(p) for p in p2['long_bien']]
    dr.line(pts + [pts[0]], fill=(255, 255, 255, 220), width=3)

for k in ('minh_khai', 'nguyen_khoai', 'kim_nguu'):
    dr.line([fpx(p) for p in clean_roads[k][0]], fill=(34, 211, 238, 255), width=4)
for k in ('ql5a', 'ql5b'):
    dr.line([fpx(p) for p in clean_roads[k][0]], fill=(244, 63, 94, 255), width=5)

comp = Image.alpha_composite(im, ov).convert('RGB')
comp.thumbnail((1400, 1400))
out_img = os.path.join(SCRATCH, 'doi_chieu_osrm_roads.jpg')
comp.save(out_img, quality=92)
print('Saved', out_img)
