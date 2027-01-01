import json, math, os, io, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ASSETS = r'C:\Users\Admin\.gemini\antigravity\scratch\nqs-vinhomes-riverside\canh\assets'
SCRATCH = r'C:\Users\Admin\.gemini\antigravity\brain\233c831f-bb9c-4bd6-bb27-f05fc6fce489\scratch'

LAT0, LON0 = 21.0448, 105.9188
kx = 111320.0 * math.cos(math.radians(LAT0))
ky = 110574.0

def enu(lon, lat):
    return [(lon - LON0) * kx, (lat - LAT0) * ky]

def enu_to_ll(x, y):
    return LON0 + x / kx, LAT0 + y / ky

# Exact bounding box covering ALL of Vinhomes Riverside (Phase 1 + Phase 2 + margin)
X0, X1 = -1950.0, 650.0   # 2600m wide
Y0, Y1 = -1000.0, 1400.0  # 2400m tall
SIZE = 2048

def enu2px(x, y):
    u = (x - X0) / (X1 - X0) * SIZE
    v = (Y1 - y) / (Y1 - Y0) * SIZE
    return (u, v)

# 1. Fetch high-res Esri z17 satellite covering [X0..X1, Y0..Y1] (cached as vhr_sat.jpg)
sat_path = os.path.join(ASSETS, 'vhr_sat.jpg')
if not os.path.exists(sat_path):
    print('Downloading Esri z17 satellite for VHR bbox...')
    z = 17
    def ll2tilepx(lon, lat):
        n = 2 ** z
        return (lon + 180.0) / 360.0 * n * 256.0, (1.0 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2.0 * n * 256.0
    lon_w, lat_n = enu_to_ll(X0, Y1)
    lon_e, lat_s = enu_to_ll(X1, Y0)
    px0, py0 = ll2tilepx(lon_w, lat_n)
    px1, py1 = ll2tilepx(lon_e, lat_s)
    tx0, ty0 = int(px0 // 256), int(py0 // 256)
    tx1, ty1 = int(px1 // 256), int(py1 // 256)
    canvas = Image.new('RGB', ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256), (20, 26, 20))
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            url = f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty}/{tx}'
            for _ in range(3):
                try:
                    raw = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read()
                    canvas.paste(Image.open(io.BytesIO(raw)).convert('RGB'), ((tx - tx0) * 256, (ty - ty0) * 256))
                    break
                except Exception as e:
                    print('retry', tx, ty, e)
    crop = canvas.crop((int(px0 - tx0 * 256), int(py0 - ty0 * 256), int(px1 - tx0 * 256), int(py1 - ty0 * 256)))
    crop = crop.resize((SIZE, SIZE), Image.LANCZOS)
    crop.save(sat_path, quality=92)
    print('Saved', sat_path)

# 2. Load OSM streets and build exact concave street-buffered masks for all 10 sub-zones!
vhr = json.load(open(os.path.join(ASSETS, 'osm_vhr.json'), encoding='utf-8'))['elements']

def get_ways(pred):
    out = []
    for el in vhr:
        if el['type'] != 'way' or 'geometry' not in el: continue
        nm = el.get('tags', {}).get('name', '').lower()
        if nm and pred(nm):
            out.append([enu(p['lon'], p['lat']) for p in el['geometry']])
    return out

def draw_thick_ways(ways, radius_m, blur_px=3.5, extra_polys=None):
    img = Image.new('L', (SIZE, SIZE), 0)
    dr = ImageDraw.Draw(img)
    # meters to pixels (average of x & y scale)
    px_per_m = SIZE / ((X1 - X0 + Y1 - Y0) * 0.5)
    r = max(4, int(round(radius_m * px_per_m)))
    w = r * 2
    for seg in ways:
        pts = [enu2px(p[0], p[1]) for p in seg]
        if len(pts) >= 2:
            dr.line(pts, fill=255, width=w, joint='curve')
        for px, py in pts:
            dr.ellipse((px - r, py - r, px + r, py + r), fill=255)
    if extra_polys:
        for poly in extra_polys:
            pts = [enu2px(p[0], p[1]) for p in poly]
            dr.polygon(pts, fill=255)
    if blur_px > 0:
        img = img.filter(ImageFilter.GaussianBlur(blur_px))
    return img

# Sub-zone definitions matching original NQS video 1-to-1!
# Note: Hoa Phượng includes Hoa Phượng 1-8 (the red branches weaving between Hoa Sữa & Hoa Lan, just like t48.jpg!)
# Bằng Lăng also includes its central lake & villa peninsulas
# Keep ONLY numbered villa streets (exclude bare unnumbered collector boulevards that cross avenues!)
def has_digit(s): return any(c.isdigit() for c in s)
bl_ways = get_ways(lambda n: 'bằng lăng' in n and has_digit(n))
hp_ways = get_ways(lambda n: 'hoa phượng' in n and has_digit(n))
ad_ways = get_ways(lambda n: 'anh đào' in n and has_digit(n))
hs_ways = get_ways(lambda n: 'hoa sữa' in n and has_digit(n) and 'mầm non' not in n and 'đối diện' not in n and 'ngã 3' not in n and 'vòng xoay' not in n)
hl_ways = get_ways(lambda n: 'hoa lan' in n and has_digit(n))
nq_ways = get_ways(lambda n: 'nguyệt quế' in n and has_digit(n))
tl_ways = get_ways(lambda n: 'tulip' in n and has_digit(n))
pl_ways = get_ways(lambda n: 'phong lan' in n and has_digit(n))
hd_ways = get_ways(lambda n: 'hướng dương' in n and has_digit(n))

# Bằng Lăng central lake fill so the whole Bằng Lăng peninsula is smoothly tinted purple (matching t48.jpg!)
bl_lake = [[-1050, 740], [-820, 930], [-560, 820], [-500, 620], [-740, 420], [-980, 540]]

# Vinhomes Symphony: exact 6-tower residential block SOUTH of Chu Huy Mân, west of Hội Xá (matching t57.jpg!)
sym_poly = [[-260, 525], [-75, 595], [15, 345], [-165, 270]]

# Build 10 masks (order matches nqs_map.json zones!)
# Colors matched 1-to-1 to original NQS video (t48.jpg, t51.jpg, t54.jpg, t57.jpg):
ZONES_DEF = [
    ('BẰNG LĂNG',         1, '#7a22b8', [-760, 770],  draw_thick_ways(bl_ways, 36, 4.0, [bl_lake])),
    ('HOA PHƯỢNG',        1, '#d61818', [-410, 940],  draw_thick_ways(hp_ways, 30, 3.5)),
    ('ANH ĐÀO',           1, '#d83882', [-540, 220],  draw_thick_ways(ad_ways, 28, 3.5)),
    ('HOA SỮA',           1, '#c8b820', [-260, -280], draw_thick_ways(hs_ways, 26, 3.5)),
    ('HOA LAN',           1, '#2a78a8', [140, -180],  draw_thick_ways(hl_ways, 28, 3.5)),
    ('NGUYỆT QUẾ',        2, '#1898b0', [-1440, 180], draw_thick_ways(nq_ways, 26, 3.5)),
    ('TULIP',             2, '#c83880', [-1370, 610], draw_thick_ways(tl_ways, 26, 3.5)),
    ('PHONG LAN',         2, '#78c828', [-1250, -420],draw_thick_ways(pl_ways, 26, 3.5)),
    ('HƯỚNG DƯƠNG',       2, '#d8a820', [-930, -260], draw_thick_ways(hd_ways, 26, 3.5)),
    ('VINHOMES SYMPHONY', 3, '#22e030', [-105, 390],  draw_thick_ways([], 10, 3.0, [sym_poly])),
]

# Remove overlaps cleanly so priority zones don't muddy each other:
# Hoa Phượng (1) stays crisp over Hoa Sữa (3) & Hoa Lan (4)
arrs = [np.array(z[4], dtype=np.float32) / 255.0 for z in ZONES_DEF]
# Subtract Hoa Phượng mask from Hoa Sữa and Hoa Lan so red Hoa Phượng branches shine cleanly!
arrs[3] = np.clip(arrs[3] * (1.0 - arrs[1] * 0.92), 0, 1)
arrs[4] = np.clip(arrs[4] * (1.0 - arrs[1] * 0.92), 0, 1)
# Subtract Symphony from Hoa Lan / Hoa Phượng
arrs[1] = np.clip(arrs[1] * (1.0 - arrs[9] * 0.95), 0, 1)
arrs[4] = np.clip(arrs[4] * (1.0 - arrs[9] * 0.95), 0, 1)
# Subtract Tulip from Nguyệt Quế
arrs[5] = np.clip(arrs[5] * (1.0 - arrs[6] * 0.90), 0, 1)
# Subtract Hướng Dương from Nguyệt Quế
arrs[5] = np.clip(arrs[5] * (1.0 - arrs[8] * 0.90), 0, 1)

# Pack 10 masks into 3 RGBA PNGs (1024x1024 is plenty sharp for soft masks and ultra-fast to upload to WebGL!)
M_SZ = 1024
def pack_rgba(i0, i1, i2, i3, fname):
    ch = []
    for idx in (i0, i1, i2, i3):
        if idx is None:
            ch.append(Image.new('L', (M_SZ, M_SZ), 0))
        else:
            im = Image.fromarray((arrs[idx] * 255).astype(np.uint8), 'L').resize((M_SZ, M_SZ), Image.BILINEAR)
            ch.append(im)
    out = Image.merge('RGBA', tuple(ch))
    out.save(os.path.join(ASSETS, fname))
    print('Saved', fname)

pack_rgba(0, 1, 2, 3, 'mask_zones_0.png')
pack_rgba(4, 5, 6, 7, 'mask_zones_1.png')
pack_rgba(8, 9, None, None, 'mask_zones_2.png')

# 3. Also pack 3 Ward masks over ground-far bounds so Việt Hưng hugs the full curving Đuống River with ZERO clipping!
ground = json.load(open(os.path.join(ASSETS, 'ground.json'), encoding='utf-8'))
lm = ground['far']
nmap = json.load(open(os.path.join(ASSETS, 'nqs_map.json'), encoding='utf-8'))
W_SZ = 2048
w_chs = []
# Order: R=phuc_loi (red), G=phuc_dong (green), B=viet_hung (purple) — matching t41.jpg 1-to-1!
for key in ('phuc_loi', 'phuc_dong', 'viet_hung'):
    im = Image.new('L', (W_SZ, W_SZ), 0)
    dr = ImageDraw.Draw(im)
    ring = nmap['wards'][key]['ring']
    pts = [((p[0] - lm['x0']) / (lm['x1'] - lm['x0']) * W_SZ, (lm['y1'] - p[1]) / (lm['y1'] - lm['y0']) * W_SZ) for p in ring]
    dr.polygon(pts, fill=255)
    im = im.filter(ImageFilter.GaussianBlur(1.5))
    w_chs.append(im)
Image.merge('RGB', tuple(w_chs)).save(os.path.join(ASSETS, 'mask_wards.png'))
print('Saved mask_wards.png (far bounds, zero clipping)')

# Update nqs_map.json: place KĐT VINHOMES RIVERSIDE pin cleanly on the central roundabout [-820, 255] (matches t48.jpg, never overlaps Anh Đào!)
nmap['master']['at'] = [-820.0, 255.0]
nmap['vhr_box'] = {'x0': X0, 'x1': X1, 'y0': Y0, 'y1': Y1}
nmap['wards']['phuc_loi']['color']  = '#c82828'  # crimson red (t41.jpg)
nmap['wards']['phuc_dong']['color'] = '#18b858'  # emerald green (t41.jpg)
nmap['wards']['viet_hung']['color'] = '#5e3298'  # deep purple (t41.jpg)
nmap['zones'] = [
    {'name': z[0], 'phase': z[1], 'color': z[2], 'at': z[3]}
    for z in ZONES_DEF
]
with open(os.path.join(ASSETS, 'nqs_map.json'), 'w', encoding='utf-8') as f:
    json.dump(nmap, f, ensure_ascii=False, indent=2)
print('Updated nqs_map.json with Color-blend metadata!')

# 4. Render a Python preview using EXACT Photoshop Color blend rotated -26° so we can inspect vs t48.jpg & t54.jpg!
sat = np.array(Image.open(sat_path).convert('RGB'), dtype=np.float32) / 255.0
# Luminance of satellite
lum = 0.299 * sat[..., 0] + 0.587 * sat[..., 1] + 0.114 * sat[..., 2]

out = sat.copy()
for idx, z in enumerate(ZONES_DEF):
    m = arrs[idx][..., None]
    h = z[2].lstrip('#')
    zc = np.array([int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)], dtype=np.float32) / 255.0
    z_lum = 0.299 * zc[0] + 0.587 * zc[1] + 0.114 * zc[2]
    # Photoshop Color blend: setLum(zc, lum)
    d = lum[..., None] - z_lum
    c = zc + d
    cmin = c.min(axis=-1, keepdims=True)
    cmax = c.max(axis=-1, keepdims=True)
    # ClipColor preserving luminance
    L = lum[..., None]
    c = np.where(cmin < 0, L + (c - L) * L / np.maximum(L - cmin, 1e-5), c)
    c = np.where(cmax > 1, L + (c - L) * (1.0 - L) / np.maximum(cmax - L, 1e-5), c)
    c = np.clip(c, 0, 1)
    # Slight rich tint mix (0.85 color blend + 0.15 multiply for vibrant roof highlights)
    blended = np.clip(c * 0.88 + (sat * zc * 1.35) * 0.12, 0, 1)
    out = out * (1.0 - m * 0.90) + blended * (m * 0.90)

prev = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), 'RGB')
# Rotate -26° CW so Đoàn Khuê (north edge) is horizontal and Hội Xá (east edge) is vertical (1-to-1 with t48.jpg!)
prev_rot = prev.rotate(-26, resample=Image.BICUBIC, expand=False)
prev_rot.thumbnail((1400, 1400))
prev_rot.save(os.path.join(SCRATCH, 'doi_chieu_color_blend.jpg'), quality=92)
print('Saved doi_chieu_color_blend.jpg!')
