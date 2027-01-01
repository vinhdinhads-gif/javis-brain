import json, math, os, urllib.request, urllib.parse

ASSETS = r'd:\ANTIGRAVITY\NQS\sala-thu-thiem\canh\assets'
with open(os.path.join(ASSETS, 'ground.json')) as f:
    G = json.load(f)
LAT0, LON0 = G['lat0'], G['lon0']
R = 6378137.0
COS = math.cos(math.radians(LAT0))

def enu(lat, lon):
    return [round(math.radians(lon - LON0) * R * COS, 1), round(math.radians(lat - LAT0) * R, 1)]

q = '''[out:json][timeout:45];
(
  way["highway"~"^(motorway|trunk|primary)$"](10.71,106.64,10.85,106.83);
);
out geom;'''

data = urllib.parse.urlencode({'data': q}).encode('utf-8')
js = None
for url in [
    'https://maps.mail.ru/osm/tools/overpass/api/interpreter',
    'https://overpass.kumi.systems/api/interpreter',
    'https://overpass-api.de/api/interpreter',
]:
    try:
        req = urllib.request.Request(url, data=data, headers={'User-Agent': 'AntigravityMap/1.0'})
        raw = urllib.request.urlopen(req, timeout=45).read()
        js = json.loads(raw.decode('utf-8'))
        print('OK', url, 'ways:', len(js.get('elements', [])))
        break
    except Exception as e:
        print('FAIL', url, e)

roads = []
for el in (js or {}).get('elements', []):
    geom = el.get('geometry', [])
    if len(geom) < 2:
        continue
    hw = el.get('tags', {}).get('highway', 'primary')
    w = 28 if hw in ('motorway', 'trunk') else 18
    pts = [enu(p['lat'], p['lon']) for p in geom]
    roads.append({'w': w, 'pts': pts})

out_path = os.path.join(ASSETS, 'hcmc_arterials.json')
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(roads, f, separators=(',', ':'))
print(f"Saved {len(roads)} HCMC major arterial ways -> {out_path}")
