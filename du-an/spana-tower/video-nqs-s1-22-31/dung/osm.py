import requests,json
q='[out:json][timeout:60];(way(16.000,108.205,16.035,108.240)["name"~"Nguyễn Phước Lan|Nguyễn Văn Thông|Cầu Hòa Xuân"];nwr(16.000,108.205,16.035,108.240)["name"~"Spana|Euro Village",i];way(16.000,108.205,16.035,108.240)["building"="construction"];way(16.000,108.205,16.035,108.240)["landuse"="construction"];);out geom;'
for u in ['https://overpass-api.de/api/interpreter','https://lz4.overpass-api.de/api/interpreter','https://z.overpass-api.de/api/interpreter']:
    r=requests.post(u,data={'data':q},headers={'User-Agent':'javis'},timeout=90)
    if r.ok:
        e=r.json()['elements'];open('osm.json','w',encoding='utf-8').write(json.dumps(e,ensure_ascii=False))
        for x in e:
            g=x.get('geometry') or []
            la=[p['lat'] for p in g] or [x.get('lat')];lo=[p['lon'] for p in g] or [x.get('lon')]
            print(x['type'],x['id'],x.get('tags',{}).get('name'),x.get('tags',{}).get('building') or x.get('tags',{}).get('landuse') or '',min(la),max(la),min(lo),max(lo))
        break
    print(u,r.status_code)
