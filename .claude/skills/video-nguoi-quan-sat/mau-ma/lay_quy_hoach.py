# Ảnh LỚP QUY HOẠCH quanh lô (Guland QH 2030: sử dụng đất 'sdd' z17 + ranh thửa 'thuadat' z18), ghép đúng toạ độ, tâm = gốc ENU của dự án.
# Ra: assets/qh-lo.png (vuông 2R m, z18 ~0,59 m/px) + assets/qh-lo.json (R, m/px) để cảnh 2 đặt đúng tỉ lệ.
import math, io, json, urllib.request
from PIL import Image
LAT0, LON0, R = 10.686660, 106.855830, 260
def px(lon, lat, z):
    n = 2 ** z; return (lon + 180) / 360 * n * 256, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n * 256
mpp18 = 40075016 * math.cos(math.radians(LAT0)) / (256 * 2 ** 18)
def layer(url, z):
    cx, cy = px(LON0, LAT0, z); r = R / (mpp18 * 2 ** (18 - z))
    X0, Y0, X1, Y1 = int((cx - r) // 256), int((cy - r) // 256), int((cx + r) // 256), int((cy + r) // 256)
    im = Image.new('RGBA', ((X1 - X0 + 1) * 256, (Y1 - Y0 + 1) * 256), (0, 0, 0, 0))
    for X in range(X0, X1 + 1):
        for Y in range(Y0, Y1 + 1):
            for _ in range(5):   # mạng chập chờn: thử lại
              try:
                t = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(url.format(z=z, x=X, y=Y), headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://guland.vn/'}), timeout=60).read())).convert('RGBA')
                if t.size[0] != 256: t = t.resize((256, 256), Image.LANCZOS)   # ô 'retina' 512 px của Guland
                im.paste(t, ((X - X0) * 256, (Y - Y0) * 256)); break
              except Exception as e: print('thử lại', z, X, Y, e)
    c = im.crop((int(cx - r - X0 * 256), int(cy - r - Y0 * 256), int(cx + r - X0 * 256), int(cy + r - Y0 * 256)))
    S = int(2 * R / mpp18); return c.resize((S, S), Image.LANCZOS)
sdd = layer('https://s3.hn-1.cloud.cmctelecom.vn/guland9/qh-dong-nai/sdd/{z}/{x}/{y}.png', 17)
rd = layer('https://s3.hn-1.cloud.cmctelecom.vn/guland6/brvt-road-2/{z}/{x}/{y}.png', 18)   # lớp ĐƯỜNG QUY HOẠCH (cam)
th = layer('https://s3.hn-1.cloud.cmctelecom.vn/guland9/qh-dong-nai/thuadat/{z}/{x}/{y}.png', 18)
# lớp ranh thửa: một số ô có nền hồng đặc => chỉ giữ NÉT ranh (màu xanh, R thấp), bỏ nền
px_ = th.load()
for y in range(th.size[1]):
    for x in range(th.size[0]):
        r, g, b, a = px_[x, y]
        if a and r > 150: px_[x, y] = (0, 0, 0, 0)
sdd.save('assets/qh-sdd.png'); th.save('assets/qh-thua.png')
rd.save('assets/qh-duong.png'); out = Image.alpha_composite(Image.alpha_composite(sdd, rd), th); out.save('assets/qh-lo.png')
json.dump({'R': R, 'mpp': mpp18, 'size': out.size[0]}, open('assets/qh-lo.json', 'w'))
print('ok', out.size, round(mpp18, 3))
