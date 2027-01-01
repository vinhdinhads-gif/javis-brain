// timeline_stops.js — dòng thời gian "tàu dừng từng ga": chạy ga này -> dừng -> hiện băng rôn ga phía trên -> chạy tiếp ... tới ga cuối.
// Cần: window.RT (route.js), createHud/createDraw3D đã nạp. Dùng trước exporter: frame(t) -> [sA,pB,opts] cho draw3D.
// T = tổng giây (vd 150). Dwell: ga đầu 4.5 s, ga giữa 3.6 s, ga cuối 9 s (kéo lùi toàn cảnh 7 s cuối). Thời gian chạy mỗi chặng tỉ lệ độ dài.
(function(){
const T=window.VT||150,L=RT.len,n=RT.stS.length,ss=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k;
const pos=RT.stS.map((s,i)=>i===0?170:Math.min(s+81,L-6));          // đầu tàu dừng sao cho đoàn tàu nằm trên ga
const dw=pos.map((_,i)=>i===0?4.5:i===n-1?9:3.6);
const dist=[];for(let i=0;i<n-1;i++)dist.push(pos[i+1]-pos[i]);
const travel=T-dw.reduce((a,b)=>a+b,0),dsum=dist.reduce((a,b)=>a+b,0),tt=dist.map(d=>d*travel/dsum);
const Ts=[],Te=[];let c=0;for(let i=0;i<n;i++){Ts.push(c);c+=dw[i];Te.push(c);if(i<n-1)c+=tt[i]}
window.TL={T,Ts,Te,pos,tt,frame:t=>{
 let i=0;while(i<n-1&&t>=Te[i]+tt[i])i++;
 let sA,k=0,dwell=0;
 if(t<=Te[i]||i===n-1){sA=pos[i];const a=ss((t-Ts[i]-(i?0:0.3))/0.55),b=i===n-1?1:1-ss((t-(Te[i]-0.45))/0.4);k=Math.min(a,b);dwell=ss((t-Ts[i])/1.1)*(i===n-1?1:1-ss((t-(Te[i]-1.1))/1.1))}
 else sA=lerp(pos[i],pos[i+1],ss((t-Te[i])/tt[i]));
 const pB=lerp(L-170,10,ss(t/T));                                    // tàu ngược chiều chạy liên tục
 let yaw=-30+14*Math.sin(2*Math.PI*t/22),alpha=32+2*Math.sin(2*Math.PI*t/17),D=285-26*dwell,ahead=-150; // camera luôn chuyển động, đẩy vào khi dừng
 const intro=1-ss(t/3.2);D+=140*intro;alpha+=10*intro;
 const out=ss((t-(T-7))/6.5);D+=210*out;alpha+=8*out;ahead+=-60*out;yaw=lerp(yaw,-24,out);
 return [sA,pB,{yaw,alpha,D,ahead,station:k>0?{idx:i,k}:null}]}};
// Camera cho video NGANG 16:9: nhìn ngang tuyến (yaw ~-62°), cao hơn (alpha ~40°), xa hơn (D~330) để thấy TRỌN đoàn tàu; tâm nhìn đặt giữa đoàn tàu (ahead -80).
// Dùng với createDraw3D(...,{cx:h.cx}) để đẩy cảnh sang phải, tàu không bị cột thẻ bên trái che.
TL.frameLandscape=t=>{const [sA,pB,o]=TL.frame(t);const k=o.station?o.station.k:0,T=TL.T;
 const intro=1-ss(t/3.2),out=ss((t-(T-7))/6.5);
 const yaw=-62+12*Math.sin(2*Math.PI*t/22),alpha=40+3*Math.sin(2*Math.PI*t/17)+8*intro+6*out,D=330-24*k+140*intro+300*out,ahead=-80-340*out;
 return [sA,pB,{yaw:lerp(yaw,-40,out),alpha,D,ahead,station:o.station}]};
})();
