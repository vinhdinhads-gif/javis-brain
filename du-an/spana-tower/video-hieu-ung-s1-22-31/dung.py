import asyncio,subprocess,json,re,edge_tts
L=["S một, hai hai, ba mốt. Sáu mươi bảy mét vuông mà trần cao bảy mét, giá thanh toán sớm sáu phẩy một lăm tỷ.",
"Vì trần cao, bản vẽ gợi ý thêm một tầng lửng bốn mươi bảy mét, để chỗ ngủ và chỗ làm tách khỏi phòng khách.",
"Mở cửa sổ phía Tây Bắc là quay về sông. Lô gia Tây Nam mở xuống khu Hòa Xuân.",
"Từ cửa vào là bếp chạy dọc tường, bàn ăn bốn người, rồi tới phòng khách thông tầng.",
"Tầng dưới có hai phòng ngủ, phòng nào cũng có cửa sổ, sau này có em bé hay đón ba mẹ vào vẫn có chỗ.",
"Lên lửng là phòng ngủ chính có vách kính, góc làm việc, tủ đồ và nhà tắm riêng. Đóng cửa họp on lai, dưới nhà vẫn sinh hoạt bình thường.",
"Gió vào phía cửa sổ sông, ra phía lô gia. Máy lùi ra là thấy đường gió đi hết căn.",
"Em nói thật, hướng Tây có nắng chiều, mình nên tính rèm hai lớp hoặc kính cản nhiệt ngay từ đầu. Nhà lại bàn giao thô, nên dành thêm một khoản hoàn thiện.",
"Dưới nhà có hồ bơi, phòng gym, spa, cà phê và chỗ làm việc chung, trên mái là sân vườn.",
"Quanh đó, cụm nút giao ngay chân cầu đã khởi công, còn Aeon Mall mới ở mức dự kiến. Đây là thông tin hạ tầng, em không hứa tăng giá.",
"Giá thanh toán sớm sáu phẩy một lăm tỷ áp dụng khi đóng chín mươi lăm phần trăm, chốt muộn nhất ngày hai mươi lăm tháng một.",
"Chưa đóng sớm được thì theo tiến độ không vay là sáu phẩy bốn tám tỷ, có vay là sáu phẩy tám hai.",
"Anh chị để lại số, em gửi bảng tính ba cách thanh toán của đúng căn này, kèm bản vẽ tầng lửng, thuế và phí bảo trì, để mình biết cần sẵn bao nhiêu tiền."]
async def tts():
    for i,t in enumerate(L):
        await edge_tts.Communicate(t,'vi-VN-HoaiMyNeural').save(f'assets/l{i:02}.mp3')
asyncio.run(tts())
dur=[float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f'assets/l{i:02}.mp3'])) for i in range(len(L))]
# edge-tts chèn khoảng lặng đầu cuối, giữ nguyên; thêm nhịp nghỉ để tổng >= 92 giây
pad=max(0.25,(92-sum(dur))/len(L))
D=[round(d+pad,2) for d in dur];S=[round(sum(D[:i]),2) for i in range(len(D))];T=round(sum(D),2)
cmd=['ffmpeg','-y','-v','error']
for i in range(len(L)): cmd+=['-i',f'assets/l{i:02}.mp3']
f=';'.join(f'[{i}]adelay={int(S[i]*1000)}:all=1[a{i}]' for i in range(len(L)))+';'+''.join(f'[a{i}]' for i in range(len(L)))+f'amix=inputs={len(L)}:normalize=0,apad,atrim=0:{T},loudnorm=I=-16[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','-ar','48000','assets/voice.mp3'],check=True)

H=[];J=[];G='#ffd166'
def img(src,sty,cls='',i=''): return f'<img id="{i}" class="{cls}" src="assets/{src}" style="{sty}">'
def div(cls,sty,txt='',i=''): return f'<div id="{i}" class="{cls}" style="{sty}">{txt}</div>'
def title(y,t,size=76): return div('t in',f'top:{y}px;font-size:{size}px',t)
def note(t): return div('note','',t)
def anim(sel,frm,to,at,d=0.6,ease='power3.out'): J.append(f'tl.fromTo("{sel}",{json.dumps(frm)},{{...{json.dumps(to)},duration:{d},ease:"{ease}"}},{round(at,2)});')
def pop(i,at,y=40): anim('#'+i,{'opacity':0,'y':y},{'opacity':1,'y':0},at,.5,'back.out(1.6)')
def draw(i,at,d=1.2): anim('#'+i,{'strokeDashoffset':1},{'strokeDashoffset':0},at,d,'power1.inOut')
def zoom(i,n,a=1.0,b=1.14): anim('#'+i,{'scale':a},{'scale':b},S[n],D[n],'none')
def count(i,val,at,d=1.3): J.append(f'count("{i}",{val},{round(at,2)},{d});')
def svg(inner): return f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">{inner}</svg>'
def path(i,d,c=G,w=12,extra=''): return f'<path id="{i}" d="{d}" pathLength="1" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="1 1" {extra}/>'
def chip(i,x,y,t): return div('chip',f'left:{x}px;top:{y}px',t,i)
grid=div('grid','')
def plan(n,extra=''):
    return grid+img('can.jpg','left:90px;top:300px;width:900px;height:1145px;border:6px solid #ffd166','', f'plan{n}')+extra
P=['' for _ in L]
# 0 hook
P[0]=img('penthouse-phong-khach-thong-tang.jpg','','full','bg0')+div('shade','')+title(150,'S1.22.31 · 67,4 M² · TRẦN 7 M',52)+div('t glow','top:1110px;font-size:230px','<span id="gia">0,00</span> TỶ','g0')+title(1370,'giá thanh toán sớm, chưa xác nhận VAT',38)+note('Nội thất minh họa · căn bàn giao thô')
zoom('bg0',0,1.18,1.0);pop('g0',S[0]+.3);count('gia',6.15,S[0]+.4,1.8)
# 1 blueprint
P[1]=plan(1,div('bp','left:90px;top:300px;width:900px;height:1145px','','bp1')+div('scan','left:70px;top:300px','','scan1'))+title(130,'GỢI Ý THÊM <span class="g">LỬNG 47 M²</span>',62)+note('Tầng lửng theo gợi ý trên bản vẽ, chỉ mang tính tham khảo')
anim('#bp1',{'clipPath':'inset(0% 0% 0% 0%)'},{'clipPath':'inset(100% 0% 0% 0%)'},S[1]+.8,2.6,'power1.inOut');anim('#scan1',{'y':0,'opacity':1},{'y':1145,'opacity':1},S[1]+.8,2.6,'power1.inOut');anim('#scan1',{'opacity':1},{'opacity':0},S[1]+3.4,.3)
# 2 views
P[2]=plan(2,svg(f'<path id="c1" d="M96 600 L0 440 L0 900 L96 740Z" fill="#38bdf8" opacity="0"/><path id="c2" d="M560 1440 L420 1570 L900 1570 L760 1440Z" fill="#fbbf24" opacity="0"/>'+path('a1','M330 560 L40 640','#38bdf8')+path('a2','M660 1330 L660 1540')))+chip('v1',40,200,'TÂY BẮC: <b>SÔNG</b>')+chip('v2',560,200,'TÂY NAM: <b>LÔ GIA</b>')+note('Hướng theo bản vẽ, cần đối chiếu thực địa')
anim('#c1',{'opacity':0},{'opacity':.55},S[2]+.5,.8);draw('a1',S[2]+.4,.8);pop('v1',S[2]+.5);anim('#c2',{'opacity':0},{'opacity':.55},S[2]+D[2]*.5,.8);draw('a2',S[2]+D[2]*.5,.8);pop('v2',S[2]+D[2]*.5)
# 3 walk
P[3]=plan(3,svg(path('w3','M935 360 C 800 470 850 560 740 680 S 640 860 750 1080',G,14))+chip('k1',850,640,'BẾP')+chip('k2',480,690,'BÀN ĂN 4')+chip('k3',480,1100,'KHÁCH THÔNG TẦNG'))+title(130,'TỪ CỬA VÀO <span class="g">PHÒNG KHÁCH</span>',58)+note('Trích mặt bằng tầng 22 tòa S1 · tham khảo')
draw('w3',S[3]+.3,D[3]-1.2);[pop(f'k{j+1}',S[3]+.5+j*D[3]*.28) for j in range(3)]
# 4 bedrooms
P[4]=plan(4,div('room','left:120px;top:318px;width:400px;height:420px','','r1')+div('room','left:120px;top:1038px;width:400px;height:300px','','r2')+chip('p1',150,500,'PHÒNG NGỦ 1')+chip('p2',150,1160,'PHÒNG NGỦ 2'))+title(130,'DƯỚI: <span class="g">2 PHÒNG NGỦ</span>')+note('Trích mặt bằng tầng 22 tòa S1 · tham khảo')
for j,at in enumerate([S[4]+.4,S[4]+D[4]*.4]): anim(f'#r{j+1}',{'opacity':0},{'opacity':1},at,.6);pop(f'p{j+1}',at+.2)
# 5 loft
P[5]=img('penthouse-phong-khach-thong-tang.jpg','object-position:30% 20%','full','bg5')+div('shade','')+title(150,'LỬNG: <span class="g">NGỦ CHÍNH<br>+ GÓC LÀM VIỆC</span>',68)+''.join(div('glass',f'top:{950+j*125}px',t,f'q{j}') for j,t in enumerate(['Vách kính','Góc làm việc','Tủ đồ','Nhà tắm riêng']))+note('Hình ảnh minh họa · bố trí lửng là gợi ý')
zoom('bg5',5,1.05,1.3);[pop(f'q{j}',S[5]+1+j*.9) for j in range(4)]
# 6 wind
P[6]=plan(6,svg(''.join(path(f'g{j}',d,'#7dd3fc',9) for j,d in enumerate(['M30 520 C 300 500 420 800 560 900 S 640 1300 600 1520','M30 640 C 280 660 430 880 620 1000 S 720 1300 700 1520','M30 1150 C 250 1150 400 850 620 1100 S 800 1350 800 1520']))))+title(130,'ĐƯỜNG GIÓ <span class="g">XUYÊN CĂN</span>')+note('Hình ảnh minh họa · luồng gió suy từ bản vẽ')
[draw(f'g{j}',S[6]+.3+j*.5,2) for j in range(3)];anim('#plan6',{'scale':1.08},{'scale':1},S[6],D[6],'power1.out')
# 7 honest
P[7]=img('penthouse-phong-khach-thong-tang.jpg','','full','bg7')+div('shade','')+div('sun','','','sun')+title(150,'EM <span class="g">NÓI THẬT</span>')+div('glass big','top:900px','NẮNG CHIỀU<br><b>Rèm hai lớp / kính cản nhiệt</b>','n1')+div('glass big','top:1140px','BÀN GIAO THÔ<br><b>Chuẩn bị phí hoàn thiện</b>','n2')+note('Hình ảnh minh họa')
anim('#sun',{'opacity':0,'x':-500},{'opacity':.85,'x':0},S[7]+.3,3);pop('n1',S[7]+1.2);pop('n2',S[7]+D[7]*.62)
# 8 amenities
P[8]=img('phoi-canh-spana-tower-song-cam-le.jpg','','full','bg8')+div('shade','')+title(150,'TIỆN ÍCH <span class="g">SPANA TOWER</span>')+''.join(div('glass',f'top:{780+j*115}px',t,f'm{j}') for j,t in enumerate(['Hồ bơi','Phòng gym','Spa','Cà phê','Chỗ làm việc chung','Sân vườn mái']))+note('Phối cảnh minh họa · theo tài liệu chủ đầu tư')
anim('#bg8',{'scale':1.05,'x':-120},{'scale':1.2,'x':120},S[8],D[8],'none');[pop(f'm{j}',S[8]+.4+j*.65) for j in range(6)]
# 9 map
m=lambda x,y:(540+(x-520)*1.6,1080+(y-925)*1.6)
x0,y0=m(0,0);road='M'+' L'.join('%d %d'%m(*p) for p in [(306,724),(470,884),(575,968),(650,1055),(780,1158),(900,1240),(1035,1345)])
a,b=m(470,884);t1=m(500,950)
pin=f'<g id="pin"><path d="M{t1[0]} {t1[1]}c-18-30-40-48-40-76a40 40 0 1 1 80 0c0 28-22 46-40 76z" fill="#fff" stroke="#111" stroke-width="3"/><circle cx="{t1[0]}" cy="{t1[1]-76}" r="15" fill="#b91c1c"/></g>'
rings=''.join(f'<circle id="rd{j}" cx="{a}" cy="{b}" r="20" fill="none" stroke="#fbbf24" stroke-width="7" opacity="0"/>' for j in range(3))
P[9]=div('mapw','',f'<img src="assets/sat17.jpg" style="left:{x0}px;top:{y0}px;width:1728px;height:3072px;filter:brightness(.66)">'+svg(path('rd','%s'%road)+rings+pin),'map')+chip('h1',50,170,'NÚT GIAO CHÂN CẦU: <b>ĐÃ KHỞI CÔNG</b>')+div('chip dash','left:50px;top:300px','AEON MALL: <b>DỰ KIẾN</b>','h2')+chip('h3',int(t1[0])-330,int(t1[1])+25,'SPANA TOWER')+note('Ảnh Esri · đường theo OpenStreetMap · vị trí tương đối · không cam kết tăng giá')
draw('rd',S[9]+.2,2);anim('#pin',{'opacity':0,'y':-500},{'opacity':1,'y':0},S[9]+.8,.8,'bounce.out');pop('h3',S[9]+1.5);pop('h1',S[9]+2);pop('h2',S[9]+D[9]*.5)
for j in range(3):
    for r in range(3):
        at=S[9]+2+j*.45+r*1.6
        if at+1.5<S[9]+D[9]: anim(f'#rd{j}',{'attr':{'r':20},'opacity':.9},{'attr':{'r':190},'opacity':0},at,1.5,'power1.out')
anim('#map',{'scale':1},{'scale':1.1},S[9],D[9],'none')
# 10 price
P[10]=grid+title(230,'GIÁ THANH TOÁN SỚM',62)+div('t glow','top:560px;font-size:260px','<span id="gia2">0,00</span><br><span style="font-size:120px">TỶ</span>','g10')+div('glass big','top:1200px','ĐÓNG <b>95%</b><br>chậm nhất <b>25/1/2027</b>','o1')+note('Theo poster booking · chưa xác nhận VAT và phí bảo trì')
pop('g10',S[10]+.2);count('gia2',6.15,S[10]+.3);pop('o1',S[10]+D[10]*.45)
# 11 three prices
bars=''
for j,(v,h,l,c) in enumerate([(6.15,560,'Thanh toán<br>sớm 95%','#b91c1c'),(6.48,650,'Theo tiến độ<br>không vay','#334155'),(6.82,740,'Theo tiến độ<br>có vay','#334155')]):
    x=75+j*330
    bars+=div('bar',f'left:{x}px;top:{1280-h}px;height:{h}px;background:{c}','',f'b{j}')+div('t',f'left:{x}px;right:auto;width:270px;top:{1170-h}px;font-size:72px',f'<span id="pr{j}">0,00</span>')+div('t',f'left:{x}px;right:auto;width:270px;top:1305px;font-size:34px',l)
    at=S[11]+.2+j*D[11]*.25;anim(f"#pr{j}",{'opacity':0},{'opacity':1},at,.2);anim(f'#b{j}',{'scaleY':0},{'scaleY':1},at,.9);count(f"pr{j}",v,at,.9)
P[11]=grid+title(150,'BA MỨC GIÁ <span class="g">(TỶ)</span>')+bars+note('Theo poster booking · chưa xác nhận VAT và phí bảo trì')
# 12 CTA
P[12]=img('penthouse-phong-ngu-view-dem.jpg','filter:brightness(.55)','full','bg12')+title(520,'ĐỂ LẠI SỐ',110)+div('t glow','top:660px;font-size:84px','NHẬN BẢNG TÍNH','g12')+div('glass big','top:900px','3 cách thanh toán của căn <b>S1.22.31</b><br>bản vẽ tầng lửng<br>thuế và phí bảo trì','z1')+title(1250,'Spana Tower · Hòa Xuân · Đà Nẵng',44)+note('Hình ảnh minh họa')
zoom('bg12',12);pop('g12',S[12]+.4);pop('z1',S[12]+1.2)
# phụ đề
SUB=[t.replace('S một, hai hai, ba mốt','S1.22.31').replace('on lai','online') for t in L]
subs=''
for n,t in enumerate(SUB):
    w=t.split();ch=[' '.join(w[i:i+11]) for i in range(0,len(w),11)]
    tot=sum(map(len,ch));at=S[n]+.1
    for j,c in enumerate(ch):
        d=dur[n]*len(c)/tot;i=f's{n}_{j}';subs+=div('sub','',f'<span>{c}</span>',i)
        J.append(f'tl.set("#{i}",{{visibility:"visible"}},{at:.2f});tl.set("#{i}",{{visibility:"hidden"}},{at+d:.2f});');at+=d
scenes=''.join(f'<div id="sc{n}" class="clip scene" data-start="{S[n]}" data-duration="{D[n]}" data-track-index="1">{P[n]}</div>' for n in range(len(L)))
CSS='''*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0b0e14}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Be Vietnam Pro",sans-serif;color:#fff}
#root div,#root img,#root svg{position:absolute}.scene{inset:0;overflow:hidden;background:#0b0e14}.mapw{inset:0}
.grid{inset:0;background:linear-gradient(#ffffff0c 2px,transparent 2px) 0 0/72px 72px,linear-gradient(90deg,#ffffff0c 2px,transparent 2px) 0 0/72px 72px}
.full{left:0;top:0;width:1080px;height:1920px;object-fit:cover}.shade{inset:0;background:linear-gradient(#000c,transparent 30%,transparent 55%,#000d)}
.t{left:50px;right:50px;text-align:center;font-weight:800;line-height:1.2;text-shadow:0 4px 18px #000}.g,b{color:#ffd166}
.glow{color:#ffd166;text-shadow:0 0 24px #f59e0bcc,0 0 70px #f59e0b88,0 4px 14px #000}
.chip{padding:18px 28px;border-radius:14px;background:#0b1220e6;border:3px solid #ffd166;font-weight:800;font-size:36px;white-space:nowrap}.dash{border-style:dashed}
.glass{left:110px;right:110px;padding:22px 30px;text-align:center;border-radius:24px;background:#0f172aaa;border:2px solid #ffffff55;backdrop-filter:blur(14px);font-size:42px;font-weight:800}.big{font-size:44px;line-height:1.5}
.note{left:40px;right:40px;bottom:90px;text-align:center;font-size:27px;font-weight:600;text-shadow:0 2px 8px #000}
.bp{background:#0b3a66f2 linear-gradient(#7dd3fc55 2px,transparent 2px) 0 0/45px 45px;border:6px solid #7dd3fc}.scan{width:940px;height:8px;background:#7dd3fc;box-shadow:0 0 30px 10px #38bdf8}
.room{border:8px solid #ffd166;background:#ffd16655;box-shadow:0 0 50px #ffd166}.bar{width:270px;border-radius:16px 16px 0 0;transform-origin:bottom}
.sun{left:0;top:0;width:1080px;height:1920px;background:linear-gradient(115deg,#fb923ccc,transparent 55%);mix-blend-mode:screen}
.sub{left:60px;right:60px;top:1600px;text-align:center;visibility:hidden;font-size:44px;font-weight:800;line-height:1.5}.sub span{background:#000c;padding:6px 16px;border-radius:10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}'''
html=f'''<!doctype html><html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@600;800&display=block" rel="stylesheet"><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1080" data-height="1920">{scenes}{subs}
<audio id="voice" src="assets/voice.mp3" data-start="0" data-duration="{T}" data-track-index="9"></audio></div>
<script>const tl=gsap.timeline({{paused:true}});
function count(id,v,at,d){{const o={{x:0}},el=document.getElementById(id);tl.to(o,{{x:v,duration:d,ease:"power2.out",onUpdate:()=>el.textContent=o.x.toFixed(2).replace(".",",")}},at);}}
{chr(10).join(J)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;</script></body></html>'''
open('index.html','w',encoding='utf-8').write(html)
print('tong',T,'loi',round(sum(dur),1),'mids',','.join(str(round(S[n]+D[n]*.85,2)) for n in range(len(L))))
