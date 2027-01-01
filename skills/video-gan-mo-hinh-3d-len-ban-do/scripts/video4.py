import sys,time,math,subprocess,os; sys.argv=['x']
exec(open('render_w.py').read())
src=open('scenes.py').read()
o=src[src.index('from PIL import ImageDraw'):src.index('tgt=(cen')]
o=o.replace("def overlay(im,title,sub,caps,out):","def overlay(im,title,sub,caps,out=None):").replace("im.convert('RGB').save(out)","return im.convert('RGB')")
exec(o)
tgt=(cen[0],cen[1],Hm*0.85)
pans={k:make_panel(f'/mnt/user-data/uploads/Downloads/canho_{k}.jpg') for k in (2,6)}
FPS=30; DUR=19.0
ease=lambda x:x*x*(3-2*x)
cl=lambda x,a=0,b=1:max(a,min(b,x))
def angd(a,b): d=abs((a-b+180)%360-180); return d
def cam(t):
    k=ease(cl(t/3.2)); dist=520-170*k; el=55-19*k
    if t<7: az=172+18*ease(t/7)
    elif t<15: az=190+342*ease((t-7)/8)
    else: az=532
    el+=3*math.sin(math.pi*cl((t-7)/8))
    return az,el,dist
def frame(t):
    az,el,dist=cam(t)
    d=angd(az,172); vis=1-cl((d-80)/30)
    a_in=ease(cl((t-2.0)/1.4))
    which=6 if az<352 else 2
    PANELS[:]=[dict(pan=pans[which],lat=0,back=30,z0=40,h=84,world=True,alpha=vis*a_in,dz=-36*(1-a_in))]
    im,_=render(az,el,dist,34,tgt,None)
    nm='CĂN MẪU C1' if which==6 else 'CĂN MẪU E'
    caps=[(540,1530,nm)] if vis*a_in>0.6 else []
    return overlay(im,'CĂN HỘ 1–3 PHÒNG NGỦ','Mặt bằng căn mẫu theo hồ sơ chủ đầu tư',caps)
if __name__=='__main__':
    a,b=int(os.environ.get('A',0)),int(os.environ.get('B',0))
    os.makedirs('fr4',exist_ok=True)
    t0=time.time()
    for i in range(a,b):
        frame(i/FPS).save(f'fr4/f{i:04d}.jpg',quality=93)
        if i==a: print('first',time.time()-t0,flush=True)
    print('done',time.time()-t0)
