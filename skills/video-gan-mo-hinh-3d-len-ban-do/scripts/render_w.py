import numpy as np, moderngl, cv2, math, json, sys
from PIL import Image
W,H=1080,1920
# ---- georef
Z=19; TS=256; tx0,ty0=417421,246447
lat0=10.71244475
mpp=156543.03392804097*math.cos(math.radians(lat0))/2**Z
def wpx(lon,lat):
    x=(lon+180)/360*TS*2**Z; r=math.radians(lat); y=(1-math.log(math.tan(r)+1/math.cos(r))/math.pi)/2*TS*2**Z; return x,y
rect=[(106.6227885, 10.7125426), (106.6228408, 10.7123226), (106.6235609, 10.7123331), (106.6236079, 10.7125702)]
pc=wpx(106.62319852499999,10.71244475)
def enu(lon,lat):
    x,y=wpx(lon,lat); return ((x-pc[0])*mpp, -(y-pc[1])*mpp)
R=np.array([enu(*p) for p in rect]); cen=R.mean(axis=0)
site=[(106.6227885, 10.7125426), (106.6228408, 10.7123226), (106.6235609, 10.7123331), (106.6236079, 10.7125702)]
SITE=np.array([enu(*p) for p in site])
# long axis from rect edge 1->2
e=R[2]-R[1]; L=np.linalg.norm(e); th=math.atan2(e[1],e[0]); d=np.linalg.norm(R[1]-R[0])
print('rect long',L,'depth',d,'angle deg',math.degrees(th))
# ---- ground texture (mosaic)
mos=np.array(Image.open('/mnt/user-data/uploads/Downloads/bcons_ground_z19.png').convert('RGB'))
N=mos.shape[0]
# pixel coords of ENU: mosaic px = (world - tx0*256)
def to_mosaic(x,y): return ((x/mpp+pc[0]-tx0*TS),(-y/mpp+pc[1]-ty0*TS))
poly_px=np.array([to_mosaic(*p) for p in SITE],np.float32)
mask=np.zeros((N,N),np.float32); cv2.fillPoly(mask,[poly_px.astype(np.int32)],1.0); mask=cv2.GaussianBlur(mask,(0,0),3)
dim=0.38+0.62*mask
img=(mos.astype(np.float32)*dim[...,None])
IH=int(sys.argv[1]) if len(sys.argv)>1 else 0
ground=np.clip(img,0,255).astype(np.uint8)
# ---- model
pos=np.fromfile('pos.f32',np.float32).reshape(-1,3); uv=np.fromfile('uv.f32',np.float32).reshape(-1,2); nor=np.fromfile('nor.f32',np.float32).reshape(-1,3); idx=np.fromfile('idx.u32',np.uint32)
s=(55.35211560394152-1.0)/(pos[:,0].max()-pos[:,0].min()); Hm=(pos[:,1].max())*s
print('scale',s,'height m',Hm,'width m',(pos[:,0].max()-pos[:,0].min())*s)
u=np.array([math.cos(th),math.sin(th)]); v=np.array([-math.sin(th),math.cos(th)])
FLIP=float(sys.argv[2]) if len(sys.argv)>2 else 1.0   # 1 = model +z faces south(-v); -1 = north
def xf(p):
    x=p[:,0]*s; y=p[:,1]*s; z=p[:,2]*s*FLIP; x=x*FLIP if FLIP<0 else x
    E=cen[0]+x*u[0]-z*v[0]; Nn=cen[1]+x*u[1]-z*v[1]
    return np.stack([E,Nn,y],1).astype(np.float32)
def xn(n):
    z=n[:,2]*FLIP; x=n[:,0]*(FLIP if FLIP<0 else 1)
    return np.stack([x*u[0]-z*v[0],x*u[1]-z*v[1],n[:,1]],1).astype(np.float32)
P=xf(pos); Nn=xn(nor)
tex=np.array(Image.open('tex1.png').convert('RGB'))
# ---- gl
ctx=moderngl.create_standalone_context(backend='egl')
prog=ctx.program(vertex_shader='''#version 330
uniform mat4 mvp; in vec3 p; in vec2 t; in vec3 n; out vec2 vt; out vec3 vn; out vec3 wp;
void main(){gl_Position=mvp*vec4(p,1);vt=t;vn=n;wp=p;}''',fragment_shader='''#version 330
uniform sampler2D tx; uniform int mode; uniform vec3 look; uniform vec3 sun; uniform vec4 flatc; uniform float palpha; uniform vec2 fogr; uniform float fa; in vec2 vt; in vec3 vn; in vec3 wp; out vec4 col;
void main(){vec3 c=texture(tx,vt).rgb;
 if(mode==2){col=flatc;return;}
 if(mode==3){vec4 t4=texture(tx,vt);col=vec4(t4.rgb,palpha);return;}
 if(mode==1){float dl=length((wp-look).xy);float f=1.0-smoothstep(fogr.x,fogr.y,dl);if(fa>0.5){col=vec4(c,f);return;}c*=mix(0.12,1.0,f);col=vec4(c,1);return;}
 if(mode==5){float dl=length((wp-look).xy);float f=1.0-smoothstep(fogr.x,fogr.y,dl);c*=mix(0.10,0.80,f);col=vec4(c,1);return;}
 vec3 n=normalize(vn);float lam=max(dot(n,normalize(sun)),0.0);float sky=0.5+0.5*n.z;float sh=0.42+0.62*lam+0.18*sky;
 c=pow(c,vec3(0.95))*sh; col=vec4(c,1);}''')
def tex_gl(a,mip=True):
    t=ctx.texture((a.shape[1],a.shape[0]),3,a.tobytes()); 
    if mip: t.build_mipmaps(); t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=8.0
    else: t.filter=(moderngl.LINEAR,moderngl.LINEAR)
    t.repeat_x=False;t.repeat_y=False; return t
tg=tex_gl(ground); tm=tex_gl(tex)
half=N*mpp/2
# ground quad ENU (centered at pc -> mosaic center offset)
cx_m=(N/2+tx0*TS-pc[0])*mpp; cy_m=-(N/2+ty0*TS-pc[1])*mpp
gq=np.array([[cx_m-half,cy_m-half,0,0,1],[cx_m+half,cy_m-half,0,1,1],[cx_m+half,cy_m+half,0,1,0],[cx_m-half,cy_m+half,0,0,0]],np.float32)
gvbo=ctx.buffer(np.hstack([gq[:,:3],gq[:,3:5],np.tile([0,0,1],(4,1))]).astype(np.float32).tobytes()); gib=ctx.buffer(np.array([0,1,2,0,2,3],np.uint32).tobytes())
gva=ctx.vertex_array(prog,[(gvbo,'3f 2f 3f','p','t','n')],gib)
wide=np.array(Image.open('wide.jpg').convert('RGB')); tw=tex_gl(wide)
outer=np.array(Image.open('outer.jpg').convert('RGB')); to_=tex_gl(outer)
OX0,OY0,ONX,ONY=26076,15391,26,25
far=np.array(Image.open('far.jpg').convert('RGB')); tf_=tex_gl(far)
FX0,FY0,FNX,FNY=6512,3841,21,20
fe0=(FX0*16384-pc[0])*mpp; fe1=((FX0+FNX)*16384-pc[0])*mpp; fn0=-(FY0*16384-pc[1])*mpp; fn1=-((FY0+FNY)*16384-pc[1])*mpp
fq=np.array([[fe0,fn1,-1.6,0,1],[fe1,fn1,-1.6,1,1],[fe1,fn0,-1.6,1,0],[fe0,fn0,-1.6,0,0]],np.float32)
fvbo=ctx.buffer(np.hstack([fq[:,:3],fq[:,3:5],np.tile([0,0,1],(4,1))]).astype(np.float32).tobytes())
oe0=(OX0*4096-pc[0])*mpp; oe1=((OX0+ONX)*4096-pc[0])*mpp; on0=-(OY0*4096-pc[1])*mpp; on1=-((OY0+ONY)*4096-pc[1])*mpp
oq=np.array([[oe0,on1,-0.9,0,1],[oe1,on1,-0.9,1,1],[oe1,on0,-0.9,1,0],[oe0,on0,-0.9,0,0]],np.float32)
ovbo=ctx.buffer(np.hstack([oq[:,:3],oq[:,3:5],np.tile([0,0,1],(4,1))]).astype(np.float32).tobytes())
WX0,WY0,WNX,WNY=52172,30797,19,13
we0=(WX0*2048-pc[0])*mpp; we1=((WX0+WNX)*2048-pc[0])*mpp; wn0=-(WY0*2048-pc[1])*mpp; wn1=-((WY0+WNY)*2048-pc[1])*mpp
wq=np.array([[we0,wn1,-0.4,0,1],[we1,wn1,-0.4,1,1],[we1,wn0,-0.4,1,0],[we0,wn0,-0.4,0,0]],np.float32)
wvbo=ctx.buffer(np.hstack([wq[:,:3],wq[:,3:5],np.tile([0,0,1],(4,1))]).astype(np.float32).tobytes())
wva=ctx.vertex_array(prog,[(wvbo,'3f 2f 3f','p','t','n')],gib); ova=ctx.vertex_array(prog,[(ovbo,'3f 2f 3f','p','t','n')],gib); fva=ctx.vertex_array(prog,[(fvbo,'3f 2f 3f','p','t','n')],gib)
mv=np.hstack([P,uv,Nn]).astype(np.float32); mvbo=ctx.buffer(mv.tobytes()); mib=ctx.buffer(idx.tobytes())
mva=ctx.vertex_array(prog,[(mvbo,'3f 2f 3f','p','t','n')],mib)
def outline_va(w):
    q=[]; n=len(SITE)
    for i in range(n):
        a=SITE[i];b=SITE[(i+1)%n];dv=(b-a)/np.linalg.norm(b-a);nv=np.array([-dv[1],dv[0]])*w/2;ex=dv*w/2
        a2=a-ex;b2=b+ex
        for p in (a2+nv,b2+nv,b2-nv,a2+nv,b2-nv,a2-nv): q.append([p[0],p[1],0.12+0.05*(w<2),0,0,0,0,1])
    buf=ctx.buffer(np.array(q,np.float32).tobytes()); return ctx.vertex_array(prog,[(buf,'3f 2f 3f','p','t','n')])
def persp(fovy,asp,n,f):
    t=1/math.tan(math.radians(fovy)/2); return np.array([[t/asp,0,0,0],[0,t,0,0],[0,0,(f+n)/(n-f),2*f*n/(n-f)],[0,0,-1,0]],np.float32)
def look(eye,tgt,up=(0,0,1)):
    f=np.array(tgt)-np.array(eye); f/=np.linalg.norm(f); s_=np.cross(f,up); s_/=np.linalg.norm(s_); u_=np.cross(s_,f)
    M=np.eye(4,dtype=np.float32); M[0,:3]=s_; M[1,:3]=u_; M[2,:3]=-f; M[:3,3]=-M[:3,:3]@np.array(eye); return M
PANELS=[]
def make_panel(path,pad=14):
    im=Image.open(path).convert('RGB'); w,h=im.size
    bg=Image.new('RGB',(w+2*pad,h+2*pad),(245,245,245)); bg.paste(im,(pad,pad)); a=np.array(bg)
    t=tex_gl(a); return dict(tex=t,aspect=bg.size[0]/bg.size[1])
def panel_va(cx,cy,z0,z1,halfw,rx,ry):
    q=[[cx-rx*halfw,cy-ry*halfw,z0,0,1],[cx+rx*halfw,cy+ry*halfw,z0,1,1],[cx+rx*halfw,cy+ry*halfw,z1,1,0],[cx-rx*halfw,cy-ry*halfw,z0,0,1],[cx+rx*halfw,cy+ry*halfw,z1,1,0],[cx-rx*halfw,cy-ry*halfw,z1,0,0]]
    a=np.array([[*p[:3],*p[3:5],0,0,1] for p in q],np.float32); b=ctx.buffer(a.tobytes()); return ctx.vertex_array(prog,[(b,'3f 2f 3f','p','t','n')])
def render(az,el,dist,fov,tgt,out):
    a=math.radians(az); e=math.radians(el)
    eye=np.array(tgt)+dist*np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)])
    mvp=(persp(fov,W/H,max(4.0,dist*0.04),dist*6.0)@look(eye,tgt)).astype(np.float32)
    msaa=ctx.renderbuffer((W,H),samples=4); dep=ctx.depth_renderbuffer((W,H),samples=4); fb=ctx.framebuffer(msaa,dep)
    fb.use(); ctx.clear(0.04,0.06,0.1,1.0); ctx.enable(moderngl.DEPTH_TEST)
    prog['mvp'].write(mvp.T.tobytes()); prog['look'].value=tuple(tgt); prog['sun'].value=(-0.5,-0.6,0.9)
    FOG=globals().get('FOGR',(150.0,290.0)); WIDE=globals().get('WIDE_ON',False)
    prog['fa'].value=0.0
    if WIDE:
        prog['fogr'].value=globals().get('WFOG',(9000.0,14000.0)); prog['mode'].value=5; tf_.use(0); prog['tx'].value=0; fva.render(); to_.use(0); prog['tx'].value=0; ova.render(); tw.use(0); prog['tx'].value=0; wva.render()
        ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA; prog['fa'].value=1.0
    prog['fogr'].value=FOG; prog['mode'].value=1; tg.use(0); prog['tx'].value=0; gva.render()
    prog['fa'].value=0.0; ctx.disable(moderngl.BLEND)
    # panels (billboards behind the building relative to camera)
    ar=math.radians(az); fx,fy=-math.sin(ar),-math.cos(ar); rx,ry=-math.cos(ar),math.sin(ar)
    prog['mode'].value=3; ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA
    for P_ in PANELS:
        lat,back,z0,height,yaw=P_['lat'],P_['back'],P_['z0'],P_['h'],P_.get('yaw',0)
        halfw=height*P_['pan']['aspect']/2
        if P_.get('world'):
            cxp=cen[0]+v[0]*back+u[0]*lat; cyp=cen[1]+v[1]*back+u[1]*lat; rrx,rry=u[0],u[1]
        else:
            cxp=tgt[0]+fx*back+rx*lat; cyp=tgt[1]+fy*back+ry*lat
            yv=math.radians(yaw); rrx=rx*math.cos(yv)+fx*math.sin(yv)*-1; rry=ry*math.cos(yv)+fy*math.sin(yv)*-1
        if P_.get('alpha',1)<=0.003: continue
        prog['palpha'].value=P_.get('alpha',1); z0=z0+P_.get('dz',0)
        P_['pan']['tex'].use(0); prog['tx'].value=0; panel_va(cxp,cyp,z0,z0+height,halfw,rrx,rry).render()
    ctx.disable(moderngl.BLEND); prog['palpha'].value=1.0
    prog['mode'].value=0; tm.use(0); prog['tx'].value=0; mva.render()
    ctx.enable(moderngl.BLEND); ctx.blend_func=moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA
    prog['mode'].value=2; fb.depth_mask=False
    for wdt,colr in [(5.0,(1.0,0.62,0.0,0.30)),(2.2,(1.0,0.66,0.0,0.55)),(0.9,(1.0,0.84,0.27,1.0))]:
        prog['flatc'].value=colr; outline_va(wdt).render()
    ctx.disable(moderngl.BLEND)
    rb=ctx.renderbuffer((W,H)); fb2=ctx.framebuffer(rb); ctx.copy_framebuffer(fb2,fb)
    data=fb2.read(components=3,alignment=1); im=Image.frombytes('RGB',(W,H),data).transpose(Image.FLIP_TOP_BOTTOM); fb.release();msaa.release();dep.release();fb2.release();rb.release()
    if out: im.save(out)
    return im,mvp
