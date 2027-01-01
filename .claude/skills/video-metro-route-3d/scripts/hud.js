// hud.js — lớp thẻ giao diện kiểu video mẫu (thẻ sáng, song ngữ Việt–Anh) cho video metro 3D.
// Dùng: const H = createHud({orientation:'portrait'|'landscape', ...nội dung});
//       draw3D = createDraw3D(RT,{font:'BTDanta B', W:H.W, H:H.H, FOC:H.FOC, sy0:H.sy0, ...H.cfg});
// QUY TẮC: 3 thẻ chính (đếm năm, thẻ tuyến, thống kê) + hàng chip luôn CÙNG BỀ RỘNG (H.CW) và thẳng hàng mép trái.
//          Nhãn ga tự né các thẻ (không đè lên thẻ/bản đồ nhỏ), kẹp trong lề 64 px. Chữ tự co để nằm trọn trong thẻ.
function createHud(opt={}){
 const P=(opt.orientation||'portrait')==='portrait';
 const W=P?1080:1920,H=P?1920:1080,CW=P?600:560;
 const ACC=opt.accent||'#d93a2f',INK='#17212e',GR='#566272',CYN='#14a9c9',BLUE='#2b6cdb';
 const o=Object.assign({year:'2024',lineNo:'1',statusVN:'ĐANG KHAI THÁC',statusEN:'IN OPERATION',
  nameVN:'Bến Thành – Suối Tiên',nameEN:'Metro Line 1 · Ben Thanh – Suoi Tien',
  milestoneVN:'Mốc khai thác',milestoneEN:'Operation milestone',
  noteVN:'Mô phỏng minh họa — không đảm bảo chính xác hướng tuyến, nhà ga.',noteEN:'Illustrative simulation: alignment and stations not guaranteed accurate.',
  underVN:'Đi ngầm',underEN:'Underground',elevVN:'Trên cao',elevEN:'Elevated',
  underStat:'3 ga · 2,5 km',elevStat:'11 ga · 16,3 km',stations:'14',lengthInt:'18',lengthDec:'.8',
  stationsEN:['Ben Thanh','Opera House','Ba Son','Van Thanh','Tan Cang','Thao Dien','An Phu','Rach Chiec','Phuoc Long','Binh Thai','Thu Duc','High-Tech Park','National University','Suoi Tien'],
  stationsVN:null,headerLeft:'CHỦ ĐỀ',headerRight:'Đình Văn Discover'},opt);
 const L=P?{flip:[64,72],line:[64,326],chips:[64,1396],stats:[64,1474],mini:[W-64-250,72],hy:66}
          :{flip:[64,64],line:[64,318],chips:[64,690],stats:[64,768],mini:[W-64-250,64],hy:46};
 const FH=236,LH=132,SH=236,MN=250,CHH=60;
 const avoid=[[...L.flip,CW,FH],[...L.line,CW,LH],[...L.chips,CW,CHH],[...L.stats,CW,SH],[...L.mini,MN,MN]].map(([x,y,w,h])=>[x,y,w,h]);
 avoid.push(P?[64,L.line[1]+LH+22,W-128,124]:[64+CW+30,L.flip[1],W-64-MN-30-(64+CW+30),124]); // chỗ dành cho băng rôn ga đang dừng
 const hit=(x,y,w,h)=>avoid.some(([ax,ay,aw,ah])=>x<ax+aw+14&&x+w>ax-14&&y<ay+ah+14&&y+h>ay-14);
 const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
 const card=(g,x,y,w,h,r=20)=>{g.save();g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=28;g.shadowOffsetY=7;g.fillStyle='rgba(255,255,255,.95)';rr(g,x,y,w,h,r);g.fill();g.restore();g.strokeStyle='rgba(0,0,0,.07)';g.lineWidth=1.5;rr(g,x,y,w,h,r);g.stroke()};
 // vẽ chữ tự co cho vừa maxW
 const tx=(g,fnt,px,txt,x,y,maxW,align)=>{let s=px;g.font=fnt(s);while(g.measureText(txt).width>maxW&&s>12){s--;g.font=fnt(s)}g.textAlign=align||'left';g.fillText(txt,x,y)};
 const labelFn=(g,{name,q,port,idx,ly,fnt})=>{
  const vn=port?'CỬA HẦM':(o.stationsVN?o.stationsVN[idx]:name),en=port?'Tunnel portal':(o.stationsEN[idx]||'');
  const asc=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D');
  const showEn=en&&asc(vn).toLowerCase()!==en.toLowerCase();
  if(q[2]>1800)return;
  g.save();g.textBaseline='middle';g.font=fnt(28);const w1=g.measureText(vn).width;g.font=fnt(20);const w2=showEn?g.measureText(en).width:0;
  const bw=(port?0:56)+Math.max(w1,w2)+40,bh=76;
  const cx=Math.max(64+bw/2,Math.min(W-64-bw/2,q[0])),x0=cx-bw/2,y0=ly-bh/2;
  if(hit(x0,y0,bw,bh)||y0<24||y0+bh>H-90){g.restore();return}
  g.strokeStyle=port?'#5fe3ff':'rgba(255,255,255,.9)';g.lineWidth=3;g.beginPath();g.moveTo(q[0],q[1]);g.lineTo(q[0],y0+bh);g.stroke();
  g.save();g.shadowColor=port?'#6fe6ff':'rgba(0,0,0,.45)';g.shadowBlur=port?28:18;g.shadowOffsetY=port?0:4;g.fillStyle=port?'rgba(8,28,44,.93)':'rgba(255,255,255,.97)';rr(g,x0,y0,bw,bh,18);g.fill();g.restore();
  g.strokeStyle=port?'#6fe6ff':'rgba(0,0,0,.08)';g.lineWidth=port?3:1.5;rr(g,x0,y0,bw,bh,18);g.stroke();
  let tx0=x0+20;
  if(!port){g.fillStyle=ACC;g.beginPath();g.arc(x0+34,ly,19,0,7);g.fill();g.fillStyle='#fff';g.font=fnt(24);g.textAlign='center';g.fillText(o.lineNo,x0+34,ly+1);tx0=x0+64}
  g.textAlign='left';g.fillStyle=port?'#6fe6ff':INK;g.font=fnt(28);g.fillText(vn,tx0,showEn?ly-13:ly);
  if(showEn){g.fillStyle=port?'#bfefff':GR;g.font=fnt(20);g.fillText(en,tx0,ly+16)}
  g.restore()};
 const SC=o.cardScale||.5,BS=o.bannerScale||.75,T0=48,GAP=10,BWD=P?(W-128)/BS:640;
 const cardsO=[[L.flip,CW,FH],[L.line,CW,LH],[L.chips,CW,CHH],[L.stats,CW,SH],[L.mini,MN,MN]];
 const NP=[];{let y=T0;for(let i=0;i<4;i++){NP.push([64,y]);y+=cardsO[i][2]*SC+GAP}NP.push([W-64-MN*SC,T0])}
 const bnN=P?[64,NP[3][1]+SH*SC+14]:[64+CW*SC+30,T0],bnO=P?[64,L.line[1]+LH+22]:[64+CW+30,420];
 avoid.length=0;cardsO.forEach(([,w,h],i)=>avoid.push([NP[i][0],NP[i][1],w*SC,h*SC]));avoid.push([bnN[0],bnN[1],BWD*BS,124*BS]);
 let HC=null;
 const hud=(g,a)=>{const S=g.getTransform().a;if(!HC||HC.width!==W*S||HC.height!==H*S){HC=document.createElement('canvas');HC.width=W*S;HC.height=H*S}
  const h=HC.getContext('2d');h.setTransform(1,0,0,1,0,0);h.clearRect(0,0,W*S,H*S);h.setTransform(S,0,0,S,0,0);hudO(h,a);g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
  const cp=(sx,sy,w,h2,dx,dy,s,mx,my)=>g.drawImage(HC,(sx-mx)*S,(sy-my)*S,(w+2*mx)*S,(h2+2*my)*S,dx-mx*s,dy-my*s,(w+2*mx)*s,(h2+2*my)*s);
  cardsO.forEach(([p,w,h2],i)=>cp(p[0],p[1],w,h2,NP[i][0],NP[i][1],SC,24,24));
  cp(bnO[0],bnO[1],BWD,124,bnN[0],bnN[1],BS,24,80);g.restore()};
 const hudO=(g,{sA,pB,R,fnt,o:o2})=>{
  g.save();g.textBaseline='middle';
  if(o.showHeader){g.textAlign='left';g.fillStyle='#ff4a4a';g.beginPath();g.arc(70,L.hy,7,0,7);g.fill();g.fillStyle='#fff';g.font=fnt(26);g.fillText(o.headerLeft,86,L.hy+1);g.textAlign='right';g.fillText(o.headerRight,W-64,L.hy+1)}
  // --- thẻ 1: đếm năm + lưu ý
  {const [fx,fy]=L.flip;card(g,fx,fy,CW,FH);
   for(let i=0;i<4;i++){const x=fx+24+i*78,y=fy+22;const gr=g.createLinearGradient(0,y,0,y+96);gr.addColorStop(0,'#2b2b2e');gr.addColorStop(.5,'#1a1a1c');gr.addColorStop(.5,'#0f0f10');gr.addColorStop(1,'#202022');g.fillStyle=gr;rr(g,x,y,68,96,10);g.fill();g.fillStyle='#f7c63a';g.font=fnt(74);g.textAlign='center';g.fillText(o.year[i]||'',x+34,y+50);g.fillStyle='rgba(0,0,0,.65)';g.fillRect(x,y+47,68,3)}
   const rx=fx+350,rw=CW-350-24;g.fillStyle=GR;tx(g,fnt,20,'NĂM · YEAR',rx,fy+38,rw);g.fillStyle=INK;tx(g,fnt,26,o.milestoneVN,rx,fy+76,rw);g.fillStyle=GR;tx(g,fnt,20,o.milestoneEN,rx,fy+106,rw);
   g.fillStyle='#9a3a22';tx(g,fnt,22,o.noteVN,fx+24,fy+170,CW-48);g.fillStyle=GR;tx(g,fnt,19,o.noteEN,fx+24,fy+204,CW-48)}
  // --- thẻ 2: thẻ tuyến
  {const [lx,ly]=L.line;card(g,lx,ly,CW,LH);g.fillStyle=ACC;rr(g,lx+20,ly+22,88,88,16);g.fill();g.fillStyle='#fff';g.font=fnt(58);g.textAlign='center';g.fillText(o.lineNo,lx+64,ly+68);
   const rx=lx+130,rw=CW-130-24;g.fillStyle=ACC;tx(g,fnt,20,o.statusVN+' · '+o.statusEN,rx,ly+28,rw);g.fillStyle=INK;tx(g,fnt,38,o.nameVN,rx,ly+66,rw);g.fillStyle=GR;tx(g,fnt,24,o.nameEN,rx,ly+100,rw)}
  // --- bản đồ nhỏ
  {const [mx,my]=L.mini;card(g,mx,my,MN,MN,20);const X=R.X,Y=R.Y;let x0=1e18,x1=-1e18,y0=1e18,y1=-1e18;for(let i=0;i<X.length;i+=10){x0=Math.min(x0,X[i]);x1=Math.max(x1,X[i]);y0=Math.min(y0,Y[i]);y1=Math.max(y1,Y[i])}
   const pad=30,k=Math.min((MN-2*pad)/(x1-x0),(MN-2*pad)/(y1-y0)),ox=mx+MN/2-(x0+x1)/2*k,oy=my+MN/2-(y0+y1)/2*k;
   const Pp=s=>{const p=R.pt(s);return[ox+p[0]*k,oy+p[1]*k]};
   const path=(a,b)=>{g.beginPath();for(let s=a;s<=b;s+=10){const p=Pp(s);s===a?g.moveTo(p[0],p[1]):g.lineTo(p[0],p[1])}g.stroke()};
   g.lineCap='round';g.lineJoin='round';g.lineWidth=7;g.strokeStyle=CYN;path(0,R.sPortal);g.strokeStyle='#8a94a3';g.lineWidth=6;path(R.sPortal,R.len);
   g.strokeStyle=ACC;g.lineWidth=3.5;path(0,Math.max(0,sA));g.strokeStyle=BLUE;path(Math.max(0,Math.min(pB,R.len)),R.len);
   R.stS.forEach(s=>{const p=Pp(s);g.fillStyle='#fff';g.strokeStyle='#445';g.lineWidth=1.8;g.beginPath();g.arc(p[0],p[1],4.2,0,7);g.fill();g.stroke()});
   for(const [s,c] of [[sA,ACC],[pB,BLUE]]){const p=Pp(Math.max(0,Math.min(s,R.len)));g.fillStyle='#fff';g.beginPath();g.arc(p[0],p[1],11,0,7);g.fill();g.fillStyle=c;g.beginPath();g.arc(p[0],p[1],7.5,0,7);g.fill()}}
  // --- hàng chip: 2 chip chia đều đúng bề rộng CW
  {const [cx0,cy0]=L.chips,cw=(CW-14)/2;const chip=(x,lab,sub,col)=>{card(g,x,cy0,cw,CHH,30);g.strokeStyle=col;g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(x+22,cy0+30);g.lineTo(x+54,cy0+30);g.stroke();
    let s=24;const inner=cw-68-18;g.font=fnt(s);let a=g.measureText(lab).width,b;g.font=fnt(Math.round(s*.82));b=g.measureText(sub).width;while(a+b+10>inner&&s>12){s--;g.font=fnt(s);a=g.measureText(lab).width;g.font=fnt(Math.round(s*.82));b=g.measureText(sub).width}
    g.textAlign='left';g.fillStyle=INK;g.font=fnt(s);g.fillText(lab,x+68,cy0+31);g.fillStyle=GR;g.font=fnt(Math.round(s*.82));g.fillText(sub,x+68+a+10,cy0+32)};
   chip(cx0,o.underVN,o.underEN,CYN);chip(cx0+cw+14,o.elevVN,o.elevEN,'#8a94a3')}
  // --- thẻ 3: thống kê
  {const [sx,sy]=L.stats,rx=sx+CW-24,lx=sx+24;card(g,sx,sy,CW,SH);
   g.textAlign='left';g.fillStyle=INK;g.font=fnt(22);g.fillText(o.underVN+' · '+o.underEN,lx,sy+32);g.fillText(o.elevVN+' · '+o.elevEN,lx,sy+68);
   g.textAlign='right';g.fillStyle=GR;g.fillText(o.underStat,rx,sy+32);g.fillText(o.elevStat,rx,sy+68);g.fillStyle='rgba(0,0,0,.1)';g.fillRect(lx,sy+92,CW-48,2);
   const S2=(o2&&o2.stats)||null;
   const big=(label,sub,val,dec,y,tot)=>{g.textAlign='left';g.fillStyle=INK;g.font=fnt(26);g.fillText(label,lx,y-12);g.fillStyle=GR;g.font=fnt(20);g.fillText(sub,lx,y+16);g.textAlign='right';let rr0=rx;if(tot){g.font=fnt(30);g.fillStyle=GR;g.fillText(tot,rx,y+8);rr0=rx-g.measureText(tot).width-6}g.font=fnt(58);const dw=dec?g.measureText(dec).width:0;g.fillStyle=ACC;if(dec)g.fillText(dec,rr0,y+2);g.fillStyle=INK;g.fillText(val,rr0-dw,y+2)};
   if(S2){big('Số ga','Stations',String(S2.n),'',sy+138,'/'+o.stations);const kk=S2.km.toFixed(1);big('Chiều dài (km)','Route length',kk.split('.')[0],'.'+kk.split('.')[1],sy+196,'/'+o.lengthInt+o.lengthDec)}
   else{big('Số ga','Stations',o.stations,'',sy+138);big('Chiều dài (km)','Route length',o.lengthInt,o.lengthDec,sy+196)}}
  // --- băng rôn GA ĐANG DỪNG (o.station={idx,k}; k=0..1 độ hiện, trượt xuống + mờ dần)
  if(o2&&o2.station){const st=o2.station,k=Math.max(0,Math.min(1,st.k));if(k>0){
   const bx=P?64:64+CW+30,bw=BWD,by=(P?L.line[1]+LH+22:420)-(1-k)*34,bh=124;
   g.save();g.globalAlpha=k;card(g,bx,by,bw,bh,22);
   const i=st.idx,und=R.stS[i]<R.sPortal;
   g.fillStyle=und?CYN:ACC;g.beginPath();g.arc(bx+62,by+bh/2,38,0,7);g.fill();g.fillStyle='#fff';g.textAlign='center';g.font=fnt(40);g.fillText(R.ST[i][0].startsWith('Depot')?'D':String(i+1),bx+62,by+bh/2+2);
   const rw=230,tx0=bx+118,mw=bw-118-24-rw;
   g.textAlign='left';g.fillStyle=INK;tx(g,fnt,46,(o.stationsVN?o.stationsVN[i]:R.ST[i][0]),tx0,by+48,mw);
   g.fillStyle=GR;tx(g,fnt,26,o.stationsEN[i]||'',tx0,by+90,mw);
   g.fillStyle=und?CYN:'#6b7686';tx(g,fnt,22,und?'Ga ngầm · Underground':'Ga trên cao · Elevated',bx+bw-24,by+48,rw,'right');
   g.fillStyle=GR;tx(g,fnt,22,(R.ST[i][0].startsWith('Depot')?'Depot · Depot':'Ga '+(i+1)+'/'+o.stations+' · Station '+(i+1)),bx+bw-24,by+88,rw,'right');
   g.restore()}}
  g.restore()};
 return {W,H,CW,FOC:P?1900:1500,sy0:P?.64:.6,cx:P?W/2:1000,cfg:{noHeader:true,labelFn,hud,labelMinY:0,labelBottom:90}};
}
window.createHud=createHud;if(typeof module!=='undefined')module.exports={createHud};
