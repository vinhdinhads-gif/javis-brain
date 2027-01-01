import subprocess,os,pathlib
ROOT=pathlib.Path('.').resolve();A='../anh-tai/';os.makedirs('khung-xem-thu',exist_ok=True)
CSS='''<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@600;800&display=block" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:"Be Vietnam Pro",sans-serif;color:#fff;background:#0b0e14}
div,img,svg{position:absolute}.grid{inset:0;background:linear-gradient(#ffffff0c 2px,transparent 2px) 0 0/72px 72px,linear-gradient(90deg,#ffffff0c 2px,transparent 2px) 0 0/72px 72px}
.full{inset:0;width:1080px;height:1920px;object-fit:cover}.t{left:50px;right:50px;text-align:center;font-weight:800;text-shadow:0 4px 18px #000,0 0 4px #000}.g{color:#ffd166}
.pol{background:#fff;padding:18px 18px 70px;box-shadow:0 20px 45px #000a}.pol img{position:static;display:block;object-fit:cover}
.bar{left:50px;background:rgba(168,28,28,.95);border-radius:8px;padding:18px 28px;font-size:40px;font-weight:800;white-space:nowrap}.bar b{color:#ffd166}
.note{left:40px;right:40px;bottom:120px;text-align:center;font-size:27px;font-weight:600;color:#e5e7eb;text-shadow:0 2px 8px #000,0 0 4px #000}
.shade{inset:0;background:linear-gradient(#000c,transparent 32%,transparent 60%,#000d)}</style>'''
def pin(x,y,label,dx=0,dy=-170):
    return f'<svg style="left:{x-35}px;top:{y-90}px" width="70" height="92"><path d="M35 90C20 65 5 52 5 33a30 30 0 1 1 60 0C65 52 50 65 35 90Z" fill="#fff" stroke="#111" stroke-width="3"/><circle cx="35" cy="33" r="11" fill="#b91c1c"/></svg><div style="left:{x+dx-300}px;width:600px;top:{y+dy}px;text-align:center;font-size:48px;font-weight:800;text-shadow:0 0 6px #000,0 3px 12px #000">{label}</div>'
P=[]
# 1 intro
pol=lambda img,x,y,r,w,h:f'<div class="pol" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><img src="{A}{img}" width="{w}" height="{h}"></div>'
P.append('<div class="grid"></div>'+pol('phoi-canh-spana-tower-song-cam-le.jpg',60,150,-7,720,420)+pol('view-song-cam-le-cau-hoa-xuan.jpg',290,640,6,680,390)+pol('penthouse-ban-cong-view-song.jpg',80,1110,-4,700,400)
 +'<div class="t" style="top:720px;font-size:170px;line-height:1.05"><span class="g">67 m²</span><br>HAI TẦNG?</div><div class="t" style="top:1640px;font-size:52px">SPANA TOWER · S1.22.31</div><div class="note">Tầng lửng theo gợi ý trên bản vẽ · Hình ảnh minh họa</div>')
# 2 map: ảnh z17 phóng 1.6 quanh chân cầu
def m(x,y):return (540+(x-520)*1.6,1080+(y-925)*1.6)
x0,y0=m(0,0)
P.append(f'<img src="sat17.jpg" style="left:{x0}px;top:{y0}px;width:1728px;height:3072px;filter:brightness(.66)">'
 +'<svg width="1080" height="1920" style="left:0;top:0"><polyline fill="none" stroke="#fbbf24" stroke-width="12" opacity=".9" points="'+' '.join('%d,%d'%m(*p) for p in [(306,724),(470,884),(575,968),(650,1055),(780,1158),(900,1240),(1035,1345)])+'"/></svg>'
 +pin(*m(500,950),'TÒA S1',-190,-40)+pin(*m(545,900),'TÒA S2',200,-110)
 +f'<div class="t" style="left:{m(330,780)[0]-20}px;top:{m(330,780)[1]-20}px;right:auto;font-size:36px;transform:rotate(44deg)">CẦU HÒA XUÂN</div>'
 +f'<div class="t" style="left:330px;top:540px;right:auto;transform:rotate(-38deg);font-size:44px;color:#bae6fd">SÔNG CẨM LỆ</div>'
 +'<div class="bar" style="top:110px">Vị trí: <b>chân cầu Hòa Xuân</b></div><div class="bar" style="top:220px">Quy mô: <b>2 tháp · 22 tầng</b></div><div class="bar" style="top:330px">Căn S1.22.31: <b>67,4 m² · trần 7 m</b></div><div class="note">Ảnh vệ tinh Esri · đường theo OpenStreetMap · vị trí tòa là tương đối</div>')
# 3 mặt bằng
k=8.6
P.append(f'<div class="grid"></div><div class="t" style="top:130px;font-size:72px">CĂN <span class="g">S1.22.31</span></div>'
 +f'<div style="left:{540-99*k/2}px;top:310px;width:{99*k}px;height:{126*k}px;overflow:hidden;border:8px solid #fbbf24;background:#fff"><img src="{A}mat-bang-tang-22-penthouse-duplex-s1.jpg" style="left:{-178*k}px;top:{-572*k}px;width:{1400*k}px"></div>'
 +'<div class="t" style="top:1430px;font-size:54px">Tầng dưới: <span class="g">2 phòng ngủ</span><br>Gợi ý thêm lửng <span class="g">47 m²</span></div><div class="t" style="top:1630px;font-size:36px">TÂY BẮC: SÔNG · TÂY NAM: LÔ GIA</div><div class="note">Trích mặt bằng tầng 22 tòa S1 · chỉ mang tính tham khảo</div>')
# 4 thông tầng
P.append(f'<img class="full" src="{A}penthouse-phong-khach-thong-tang.jpg"><div class="shade"></div><div class="t" style="top:130px;font-size:84px">TRẦN CAO <span class="g">7 M</span></div><div class="t" style="top:1550px;font-size:52px">Dưới sinh hoạt<br>trên ngủ và làm việc</div><div class="note">Nội thất minh họa, căn bàn giao thô · trần tính tim tường</div>')
# 5 giá
col=lambda x,h,v,l,c:f'<div style="left:{x}px;top:{1350-h}px;width:270px;height:{h}px;background:{c};border-radius:16px 16px 0 0"></div><div style="left:{x}px;width:270px;top:{1260-h}px;text-align:center;font-size:66px;font-weight:800">{v}</div><div style="left:{x}px;width:270px;top:1380px;text-align:center;font-size:34px;font-weight:600;line-height:1.35">{l}</div>'
P.append('<div class="grid"></div><div class="t" style="top:200px;font-size:70px">GIÁ CĂN <span class="g">S1.22.31</span><br><span style="font-size:44px">đơn vị: tỷ đồng</span></div>'+col(75,560,'6,15','Thanh toán<br>sớm 95%','#b91c1c')+col(405,620,'6,48','Theo tiến độ<br>không vay','#334155')+col(735,680,'6,82','Theo tiến độ<br>có vay','#334155')
 +'<div class="bar" style="left:200px;top:1570px">Đóng sớm chậm nhất <b>25/1/2027</b></div><div class="note">Theo poster booking · chưa xác nhận VAT và phí bảo trì</div>')
# 6 CTA
P.append(f'<img class="full" src="{A}penthouse-phong-ngu-view-dem.jpg" style="filter:brightness(.5)"><div class="t" style="top:600px;font-size:96px;line-height:1.2">ĐỂ LẠI SỐ<br><span class="g">NHẬN BẢNG TÍNH</span></div><div class="t" style="top:930px;font-size:48px;line-height:1.6">3 cách thanh toán<br>bản vẽ tầng lửng<br>thuế và phí bảo trì</div><div class="t" style="top:1420px;font-size:46px">Spana Tower · Hòa Xuân · Đà Nẵng</div><div class="note">Phối cảnh minh họa</div>')
CH=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
for i,b in enumerate(P,1):
    h=ROOT/'dung'/f'khung{i}.html';h.write_text(CSS+b,encoding='utf-8')
    subprocess.run([CH,'--headless=new','--hide-scrollbars','--force-device-scale-factor=1','--window-size=1080,1920','--virtual-time-budget=8000',f'--screenshot={ROOT/"khung-xem-thu"/f"khung{i}.png"}',h.as_uri()],check=True,capture_output=True,timeout=90)
from PIL import Image
S=Image.new('RGB',(1620,1920),'white')
for i in range(6): S.paste(Image.open(f'khung-xem-thu/khung{i+1}.png').resize((540,960)),((i%3)*540,(i//3)*960))
S.save('khung-xem-thu/tong-hop.jpg',quality=88)
