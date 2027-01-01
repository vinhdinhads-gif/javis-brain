import math,io,json,requests
from PIL import Image,ImageDraw
LAT,LON=16.0228,108.2245
S=requests.Session();S.headers['User-Agent']='javis'
def px(lat,lon,z):
    n=256*2**z;return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
meta={}
for z in (15,17):
    cx,cy=px(LAT,LON,z);W,H=1080,1920;x0,y0=cx-W/2,cy-H/2
    im=Image.new('RGB',(W,H))
    for tx in range(int(x0//256),int((x0+W)//256)+1):
        for ty in range(int(y0//256),int((y0+H)//256)+1):
            r=S.get(f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}',timeout=30);r.raise_for_status()
            im.paste(Image.open(io.BytesIO(r.content)).convert('RGB'),(round(tx*256-x0),round(ty*256-y0)))
    im.save(f'dung/sat{z}.jpg',quality=92)
    d=ImageDraw.Draw(im);lines={}
    for e in json.load(open('dung/osm.json',encoding='utf-8')):
        name=e.get('tags',{}).get('name')
        if not name or 'geometry' not in e: continue
        pts=[(a-x0,b-y0) for a,b in (px(p['lat'],p['lon'],z) for p in e['geometry'])]
        lines.setdefault(name,[]).append(pts);d.line(pts,fill=(255,220,0),width=4);d.text(pts[len(pts)//2],name,fill='white')
    meta[z]=lines;im.save(f'dung/doi-chieu{z}.jpg',quality=85)
json.dump(meta,open('dung/lines.json','w',encoding='utf-8'),ensure_ascii=False)
