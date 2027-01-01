# Tự động xuất file KML chuẩn + ảnh đối chiếu vệ tinh (doi-chieu-thua.jpg) từ tọa độ ranh thửa soi được trên trang quy hoạch.
# Dùng: python -X utf8 tao_kml_tu_quy_hoach.py <input.json> <output.kml> [doi-chieu.jpg]
#
# Cấu trúc input.json:
# {
#   "ten": "Lô đất Xã Phước An, Đồng Nai — Thửa 490, 491, 492 tờ 159",
#   "nguon": "Lớp địa chính Guland (guland.vn)",
#   "ghim_gmaps": [10.686883, 106.855639],   // [lat, lon]
#   "ranh_tong": [[lon, lat], ...],           // tùy chọn; nếu chỉ có 1 thửa sẽ tự lấy thửa đó
#   "thua": [
#     {"ten": "Thửa 490 tờ 159 — 1.000,2 m²", "coords": [[lon, lat], ...]}
#   ]
# }
import sys, os, json, math, io, urllib.request
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding='utf-8')


def close_ring(coords):
    pts = [[float(p[0]), float(p[1])] for p in coords]
    if pts and (abs(pts[0][0] - pts[-1][0]) > 1e-9 or abs(pts[0][1] - pts[-1][1]) > 1e-9):
        pts.append(pts[0])
    return pts


def enu_metrics(coords):
    """Tính diện tích (m²) và độ dài các cạnh (m) của đa giác [lon, lat]."""
    pts = close_ring(coords)
    lon0 = sum(p[0] for p in pts[:-1]) / len(pts[:-1])
    lat0 = sum(p[1] for p in pts[:-1]) / len(pts[:-1])
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110574.0
    xy = [((p[0] - lon0) * kx, (p[1] - lat0) * ky) for p in pts]
    area = 0.0
    edges = []
    for i in range(len(xy) - 1):
        x1, y1 = xy[i]
        x2, y2 = xy[i + 1]
        area += x1 * y2 - x2 * y1
        edges.append(math.hypot(x2 - x1, y2 - y1))
    return abs(area) * 0.5, edges, (lat0, lon0)


def write_kml(data, out_kml):
    ten = data.get('ten', 'Lô đất BĐS')
    nguon = data.get('nguon', 'Trang quy hoạch địa chính')
    ghim = data.get('ghim_gmaps')
    desc = f'Nguồn ranh thửa: {nguon}, chỉ có giá trị tham khảo.'
    if ghim:
        desc += f' Ghim Google Maps: {ghim[0]:.6f}, {ghim[1]:.6f}.'

    thuas = data.get('thua', [])
    ranh_tong = data.get('ranh_tong')
    if not ranh_tong and len(thuas) == 1:
        ranh_tong = thuas[0]['coords']

    def fmt_coords(coords):
        return ' '.join(f'{p[0]:.8f},{p[1]:.8f},0' for p in close_ring(coords))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<kml xmlns="http://www.opengis.net/kml/2.2">',
        '<Document>',
        f'  <name>{escape(ten)}</name>',
        f'  <description>{escape(desc)}</description>',
        '  <Style id="tong"><LineStyle><color>ff2f6dff</color><width>4</width></LineStyle><PolyStyle><color>402f6dff</color></PolyStyle></Style>',
        '  <Style id="thua"><LineStyle><color>ffffd23c</color><width>2</width></LineStyle><PolyStyle><color>00ffffff</color></PolyStyle></Style>',
    ]

    if ranh_tong:
        a_tong, e_tong, _ = enu_metrics(ranh_tong)
        lbl_tong = data.get('ten_tong') or f'Ranh tổng ({a_tong:,.1f} m²)'
        lines += [
            '  <Placemark>',
            f'    <name>{escape(lbl_tong)}</name>',
            '    <styleUrl>#tong</styleUrl>',
            f'    <Polygon><outerBoundaryIs><LinearRing><coordinates>\n      {fmt_coords(ranh_tong)}\n    </coordinates></LinearRing></outerBoundaryIs></Polygon>',
            '  </Placemark>',
        ]
        print(f'[Ranh tổng] Diện tích tính được: {a_tong:,.1f} m² | Các cạnh (m): {[round(e, 1) for e in e_tong]}')

    for idx, t in enumerate(thuas, 1):
        a_t, e_t, _ = enu_metrics(t['coords'])
        nm = t.get('ten') or f'Thửa {idx} ({a_t:,.1f} m²)'
        lines += [
            '  <Placemark>',
            f'    <name>{escape(nm)}</name>',
            '    <styleUrl>#thua</styleUrl>',
            f'    <Polygon><outerBoundaryIs><LinearRing><coordinates>\n      {fmt_coords(t["coords"])}\n    </coordinates></LinearRing></outerBoundaryIs></Polygon>',
            '  </Placemark>',
        ]
        print(f'  [{nm}] Diện tích: {a_t:,.1f} m² | Cạnh (m): {[round(e, 1) for e in e_t]}')

    lines += ['</Document>', '</kml>']
    os.makedirs(os.path.dirname(os.path.abspath(out_kml)), exist_ok=True)
    with open(out_kml, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('Đã lưu KML:', out_kml)


def render_preview(data, out_img):
    """Tải ảnh vệ tinh Esri z18 quanh lô và vẽ đè ranh thửa + ghim Google Maps để đối chiếu."""
    all_pts = []
    if data.get('ranh_tong'):
        all_pts.extend(data['ranh_tong'])
    for t in data.get('thua', []):
        all_pts.extend(t['coords'])
    lon0 = sum(p[0] for p in all_pts) / len(all_pts)
    lat0 = sum(p[1] for p in all_pts) / len(all_pts)

    z = 18
    def ll2px(lon, lat):
        n = 2 ** z
        return (lon + 180.0) / 360.0 * n * 256.0, (1.0 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2.0 * n * 256.0

    cx, cy = ll2px(lon0, lat0)
    half = 320  # khung 640x640 px (~380m x 380m ở z18)
    X0, Y0 = int((cx - half) // 256), int((cy - half) // 256)
    X1, Y1 = int((cx + half) // 256), int((cy + half) // 256)
    im = Image.new('RGB', ((X1 - X0 + 1) * 256, (Y1 - Y0 + 1) * 256), (18, 22, 28))
    for X in range(X0, X1 + 1):
        for Y in range(Y0, Y1 + 1):
            url = f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{Y}/{X}'
            try:
                raw = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20).read()
                tile = Image.open(io.BytesIO(raw)).convert('RGB')
                im.paste(tile, ((X - X0) * 256, (Y - Y0) * 256))
            except Exception:
                pass
    crop = im.crop((int(cx - half - X0 * 256), int(cy - half - Y0 * 256), int(cx + half - X0 * 256), int(cy + half - Y0 * 256)))
    ox, oy = cx - half, cy - half

    ov = Image.new('RGBA', crop.size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)

    def to_xy(coords):
        return [(ll2px(p[0], p[1])[0] - ox, ll2px(p[0], p[1])[1] - oy) for p in close_ring(coords)]

    if data.get('ranh_tong'):
        poly = to_xy(data['ranh_tong'])
        dr.polygon(poly, fill=(47, 109, 255, 65))
        dr.line(poly, fill=(80, 180, 255, 255), width=4)
    for t in data.get('thua', []):
        poly = to_xy(t['coords'])
        dr.line(poly, fill=(255, 210, 60, 255), width=2)
    if data.get('ghim_gmaps'):
        glat, glon = data['ghim_gmaps']
        gx, gy = ll2px(glon, glat)[0] - ox, ll2px(glon, glat)[1] - oy
        dr.ellipse((gx - 7, gy - 7, gx + 7, gy + 7), fill=(255, 50, 50, 255), outline=(255, 255, 255, 255), width=2)

    out = Image.alpha_composite(crop.convert('RGBA'), ov).convert('RGB')
    out.save(out_img, quality=92)
    print('Đã lưu ảnh đối chiếu:', out_img)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Dùng: python -X utf8 tao_kml_tu_quy_hoach.py <input.json> <output.kml> [doi-chieu.jpg]')
        sys.exit(1)
    data = json.load(open(sys.argv[1], encoding='utf-8'))
    write_kml(data, sys.argv[2])
    if len(sys.argv) >= 4:
        render_preview(data, sys.argv[3])
