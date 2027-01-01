import urllib.request, urllib.parse, json, os

OUT_DIR = r'C:\Users\Admin\.gemini\antigravity\scratch\nqs-vinhomes-riverside\canh\assets'
MIRRORS = [
    'https://overpass.private.coffee/api/interpreter',
    'https://lz4.overpass-api.de/api/interpreter',
    'https://z.overpass-api.de/api/interpreter',
    'https://overpass-api.de/api/interpreter',
]

def query_overpass(q, out_name):
    data = urllib.parse.urlencode({'data': q}).encode('utf-8')
    out_path = os.path.join(OUT_DIR, out_name)
    for url in MIRRORS:
        try:
            req = urllib.request.Request(url, data=data, headers={'User-Agent': 'AntigravityMap/1.0'})
            raw = urllib.request.urlopen(req, timeout=60).read()
            js = json.loads(raw.decode('utf-8'))
            with open(out_path, 'w', encoding='utf-8') as f:
                json.dump(js, f, ensure_ascii=False)
            print('OK', url, out_name, 'elements:', len(js.get('elements', [])))
            return js
        except Exception as e:
            print('FAIL', url, e)
    return None

q_wards = '''[out:json][timeout:45];
(
  relation["boundary"="administrative"]["name"~"Phúc Lợi|Phúc Đồng|Việt Hưng",i](21.00,105.86,21.09,105.98);
);
out geom;'''

q_vhr = '''[out:json][timeout:45];
(
  way["highway"]["name"](21.031,105.902,21.059,105.936);
  way["natural"="water"](21.031,105.902,21.059,105.936);
  relation["natural"="water"](21.031,105.902,21.059,105.936);
  way["landuse"](21.031,105.902,21.059,105.936);
  relation["landuse"](21.031,105.902,21.059,105.936);
  node["name"~"Bằng Lăng|Hoa Phượng|Hoa Anh Đào|Hoa Sữa|Hoa Lan|Nguyệt Quế|Phong Lan|Hướng Dương|Tulip|Symphony|Vinhomes|Almaz|Vincom",i](21.031,105.902,21.059,105.936);
  way["name"~"Bằng Lăng|Hoa Phượng|Hoa Anh Đào|Hoa Sữa|Hoa Lan|Nguyệt Quế|Phong Lan|Hướng Dương|Tulip|Symphony|Vinhomes|Almaz|Vincom",i](21.031,105.902,21.059,105.936);
);
out geom;'''

w = query_overpass(q_wards, 'osm_wards.json')
if w:
    for el in w.get('elements', []):
        t = el.get('tags', {})
        print('  WARD:', el['id'], t.get('name'), 'admin_level=', t.get('admin_level'), 'members=', len(el.get('members', [])))

v = query_overpass(q_vhr, 'osm_vhr.json')
if v:
    names = {}
    for el in v.get('elements', []):
        nm = el.get('tags', {}).get('name', '')
        if nm:
            names[nm] = names.get(nm, 0) + 1
    print('  VHR named features:', len(names))
    for k in sorted(names):
        if any(x in k.lower() for x in ['bằng lăng', 'hoa phượng', 'hoa anh đào', 'hoa sữa', 'hoa lan', 'nguyệt quế', 'phong lan', 'hướng dương', 'tulip', 'symphony', 'vinhomes', 'almaz', 'vincom', 'chu huy mân', 'đoàn khuê', 'hội xá', 'phúc lợi', 'nguyễn lam', 'việt hưng']):
            print('   ', k, 'x', names[k])
