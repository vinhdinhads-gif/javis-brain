import sys,os,math,json; sys.argv=['x']
exec(open('render_w.py').read())
from PIL import ImageDraw,ImageFont
WIDE_ON=True; FOGR=(250.0,330.0); WFOG=(40000.0,60000.0)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; F2='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
fnt=lambda s,b=True:ImageFont.truetype(F if b else F2,s)
FPS=30
ease=lambda x:x*x*(3-2*x); cl=lambda x,a=0,b=1:max(a,min(b,x))
PRJ=np.array([cen[0],cen[1]])
ROUTES=json.load(open('routes.json'))
def route_xy(k): return np.array([PRJ]+[enu(*c) for c in ROUTES[k]['c']])
def mvp_for(az,el,dist,tgt):
    a=math.radians(az); e=math.radians(el)
    eye=np.array(tgt)+dist*np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)])
    return (persp(34,W/H,max(4.0,dist*0.04),dist*6.0)@look(eye,tgt)).astype(np.float32)
def proj(mvp,x,y,z):
    c=mvp@np.array([x,y,z,1.0],np.float32)
    if c[3]<=0: return None
    return ((c[0]/c[3]+1)/2*W,(1-c[1]/c[3])/2*H)
def azto(d): return math.degrees(math.atan2(-d[0],-d[1]))
def fit(points,az,el=70.0,box=(110,970,430,1500)):
    """project stays centered; smallest dist so all points fall in box"""
    tgt=(PRJ[0],PRJ[1],0.0)
    for dist in np.arange(500,40000,150):
        m=mvp_for(az,el,dist,tgt); ok=True
        for p in points:
            sp=proj(m,p[0],p[1],0.0)
            if sp is None or not(box[0]<=sp[0]<=box[1] and box[2]<=sp[1]<=box[3]): ok=False;break
        if ok: return dist
    return 40000
def pin_icon(d,x,y,al=255,col=(255,80,55)):
    # teardrop pin with tip at (x,y)
    r=20; cx,cy=x,y-46
    d.polygon([(x,y),(cx-r*0.86,cy+r*0.5),(cx+r*0.86,cy+r*0.5)],fill=col+(al,))
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=col+(al,)); d.ellipse((cx-7,cy-7,cx+7,cy+7),fill=(255,255,255,al))
def label(d,x,y,name,sub,al=255):
    # pin icon with the short name above it
    pin_icon(d,x,y,al)
    f1=fnt(32); f2=fnt(24,False); w=max(d.textlength(name,font=f1),d.textlength(sub,font=f2) if sub else 0)+44; h=(88 if sub else 56)
    x0=min(max(x-w/2,20),W-20-w); y0=y-46-20-12-h
    d.rounded_rectangle((x0,y0,x0+w,y0+h),18,fill=(10,18,40,int(225*al/255)),outline=(255,255,255,int(160*al/255)),width=2)
    d.text((x0+22,y0+9),name,font=f1,fill=(255,211,107,al))
    if sub: d.text((x0+22,y0+49),sub,font=f2,fill=(255,255,255,al))
def draw_poly(d,mvp,pts,upto,col=(255,205,70),w=9):
    P2=[]
    n=len(pts)
    for i in range(n):
        if i>upto: break
        sp=proj(mvp,pts[i][0],pts[i][1],5.0)
        P2.append(sp)
    seg=[q for q in P2 if q]
    if len(seg)>1:
        d.line(seg,fill=(255,120,0,90),width=w+10,joint='curve')
        d.line(seg,fill=col+(255,),width=w,joint='curve')
        d.line(seg,fill=(255,255,255,200),width=3,joint='curve')
def route_prog(pts,p):
    # return partial list with interpolated end
    seg=np.linalg.norm(np.diff(pts,axis=0),axis=1); cum=np.concatenate([[0],np.cumsum(seg)]); tgtl=cum[-1]*p
    i=int(np.searchsorted(cum,tgtl)); 
    out=[q for q in pts[:max(i,1)]]
    if i<len(pts):
        a=pts[i-1]; b=pts[i]; u_=(tgtl-cum[i-1])/max(cum[i]-cum[i-1],1e-6); out.append(a+(b-a)*u_)
    return np.array(out)
def base(t,st,title):
    tgt=(PRJ[0],PRJ[1],st[2]); im,mvp=render(st[3],st[4],st[5],34,tgt,None)
    im=im.convert('RGBA')
    t_=np.linspace(0,1,H); alpha=np.clip(np.where(t_<.18,(.18-t_)/.18*190,0)+np.where(t_>.78,(t_-.78)/.22*215,0),0,255).astype(np.uint8)
    arr=np.zeros((H,W,4),np.uint8); arr[...,0]=5;arr[...,1]=10;arr[...,2]=25;arr[...,3]=alpha[:,None]; im=Image.alpha_composite(im,Image.fromarray(arr))
    return im,mvp
def finish(im,title,credit):
    d=ImageDraw.Draw(im)
    def cen_(txt,y,size,fill,b=True):
        f=fnt(size,b); w=d.textlength(txt,font=f); d.text(((W-w)/2+2,y+3),txt,font=f,fill=(0,0,0,170)); d.text(((W-w)/2,y),txt,font=f,fill=fill)
    cen_(title,130,60,(255,205,70,255)); d.text((40,40),'● BCONS RIVERSIDE · PHÚ ĐỊNH',font=fnt(24),fill=(255,255,255,235))
    cen_(credit,1815,20,(255,211,107,230)); cen_('Ảnh vệ tinh: Esri, Maxar, Earthstar Geographics',1850,22,(255,255,255,210),False)
    return im.convert('RGB')
def interp(K,t):
    for i in range(len(K)-1):
        t0,a=K[i];t1,b=K[i+1]
        if t<=t1:
            k=ease(cl((t-t0)/(t1-t0))); a=np.array(a,float);b=np.array(b,float)
            da=(b[3]-a[3]+180)%360-180; b=b.copy(); b[3]=a[3]+da
            return a+(b-a)*k
    return np.array(K[-1][1],float)

from scipy.interpolate import PchipInterpolator
def make_cam(keys):
    """keys: [(t, az, el, dist, z)] -> f(t)->(0,0,z,az,el,dist). PCHIP (C1, no overshoot): slow near holds, fast mid-move, never a dead stop. log-dist for even zoom."""
    ts=np.array([k[0] for k in keys],float); az=np.unwrap(np.radians([k[1] for k in keys])); az=np.degrees(az)
    el=np.array([k[2] for k in keys],float); ld=np.log([k[3] for k in keys]); z=np.array([k[4] for k in keys],float)
    P=[PchipInterpolator(ts,v) for v in (az,el,ld,z)]
    def f(t):
        t=min(max(t,ts[0]),ts[-1]); a,e,l,zz=[float(p(t)) for p in P]
        e=36+34*ease(cl((l-math.log(350))/(math.log(2500)-math.log(350))))   # tilt up early so the horizon never shows
        return np.array([0,0,zz,a+1.2*math.sin(0.7*t),e+0.6*math.sin(0.5*t+1),math.exp(l)*(1+0.008*math.sin(0.9*t))])
    return f
def back(x,s=1.9):  # ease-out-back (pop with slight overshoot)
    x=cl(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def label_pop(ov,x,y,name,sub,p):
    """pop-up pin+label scaling from the pin tip."""
    if p<=0: return
    L=Image.new('RGBA',(760,300),(0,0,0,0)); dd=ImageDraw.Draw(L); lx,ly=380,260
    label(dd,lx,ly,name,sub,255)
    s=max(back(p),0.01)
    if abs(s-1)>1e-3: L=L.resize((max(1,int(760*s)),max(1,int(300*s))),Image.LANCZOS)
    tx_,ty_=int(380*s),int(260*s)
    # keep inside frame horizontally
    px=int(x-tx_); px=min(max(px,10-int(0)),W-L.size[0]-10) if L.size[0]<W else px
    a=L.getchannel('A').point(lambda v:int(v*min(1,p*2.2))); L.putalpha(a)
    ov.alpha_composite(L,(px,int(y-ty_)))
