// camera_end_overview.js — khung hình cho video ngang 16:9: tàu dừng từng ga, thống kê chạy theo tàu,
// và 18 s cuối bay lên cao: (1) toàn cảnh thấy ga cuối, (2) cao hơn nữa thấy cả tuyến ga đầu -> ga cuối.
// Cần sẵn: RT, TL (timeline_stops.js), createHud/createDraw3D bản mới, ss, lerp.
// const HUD=createHud({orientation:'landscape',noteVN:...,noteEN:...}); const drawL=createDraw3D(RT,{font:'BTDanta B',W:1920,H:1080,FOC:1500,sy0:.6,cx:1120,...HUD.cfg});
// Dùng: const [sA,pB,o]=CAMX(t); const c=await drawL(sA,pB,o);   (o.stats -> số ga + km chạy theo tàu; không có header)
window.E_D=7000;window.E_A=74;   // độ cao & độ nghiêng cảnh toàn tuyến (chỉnh theo độ dài tuyến)
(()=>{const n=TL.pos.length,L=RT.len,TA=132,KM=18.8,tot=TL.pos[n-1]-TL.pos[0];
const p0=RT.pt(TL.pos[0]),p1=RT.pt(TL.pos[n-1]),mid=[(p0[0]+p1[0])/2,(p0[1]+p1[1])/2];
let sm=0,bd=1e18;for(let s=0;s<L;s+=10){const q=RT.pt(s),d=Math.hypot(q[0]-mid[0],q[1]-mid[1]);if(d<bd){bd=d;sm=s}}
const ch=Math.hypot(p1[0]-p0[0],p1[1]-p0[1]),cdir=[(p1[0]-p0[0])/ch,(p1[1]-p0[1])/ch];
const yawFor=(cs,t)=>{const h=RT.tan(cs),f=[t[1],-t[0]];return(Math.atan2(f[1],f[0])-Math.atan2(h[1],h[0]))*180/Math.PI}; // tuyến nằm ngang màn hình
window.CAMX=t=>{const tf=t<TA?t*141/TA:141+(t-TA);const [sA0,pB,o0]=TL.frame(tf),u=t-TA,sA=Math.min(sA0,TL.pos[n-1]);
 let nst=0;for(let j=0;j<n;j++)if(TL.pos[j]<=sA+1)nst++;
 const stats={n:nst,km:Math.max(0,Math.min(1,(sA-TL.pos[0])/tot))*KM};
 const k0=o0.station?o0.station.k:0,k=k0*(1-ss((u-3)/.8)),intro=1-ss(t/3.2);
 let yaw=-62+12*Math.sin(2*Math.PI*t/22),alpha=40+3*Math.sin(2*Math.PI*t/17)+8*intro,D=330-24*k0+140*intro,ahead=-80,cs;
 if(u>3){const e1=ss((u-3)/6),e2=ss((u-9.5)/7),last=TL.pos[n-1];
  D=lerp(D,1100,e1);alpha=lerp(alpha,56,e1);cs=lerp(Math.min(sA+ahead,L-250),last-150,e1);yaw=lerp(yaw,-40,e1);
  if(e2>0){const d=((yawFor(sm,cdir)-yaw+540)%360)-180,c1=cs;D=lerp(1100,E_D,e2);alpha=lerp(56,E_A,e2);cs=lerp(c1,sm,e2);yaw=yaw+d*e2}}
 return[sA,pB,{yaw,alpha,D,ahead,cs,station:k>.001?{idx:o0.station.idx,k}:null,stats}]}})();
