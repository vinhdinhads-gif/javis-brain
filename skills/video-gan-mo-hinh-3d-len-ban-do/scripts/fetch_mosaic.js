// Chạy trong trình duyệt (khung trình duyệt của app): ghép tile Esri World_Imagery thành 1 ảnh rồi tải về.
// Đổi z, x0, y0, n theo dự án (x0,y0 = tile góc trên-trái; n = số tile mỗi cạnh). z19 quanh dự án: n=8..10.
(async()=>{const z=19,x0=417416,y0=246442,n=10;const c=document.createElement('canvas');c.width=c.height=n*256;const g=c.getContext('2d');
const jobs=[];for(let j=0;j<n;j++)for(let i=0;i<n;i++)jobs.push((async()=>{const r=await fetch(`https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/${z}/${y0+j}/${x0+i}`);g.drawImage(await createImageBitmap(await r.blob()),i*256,j*256)})());
await Promise.all(jobs);const b=await new Promise(r=>c.toBlob(r,'image/png'));const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=`ground_z${z}.png`;document.body.appendChild(a);a.click();return b.size})()
