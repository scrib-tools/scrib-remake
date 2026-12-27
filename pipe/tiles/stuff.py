"""Materials every piece of a tileset shares: repeating sheets, colour + _n (DirectX green) + _spec (red metal, green roughness, blue shade), as the props have them.
usage: stuff.py [half] [NAME...]   Each is a function of its size alone and wraps round at all four sides. Scans: CC0, tool/library."""
import sys;from pathlib import Path;import numpy as np,cv2 as cv
R=Path(__file__).resolve().parents[2];LIB=R/'tool/library/textures';OUT=R/'out/textures/remake/hlaalu';WRAP=cv.BORDER_WRAP
sat=lambda a:np.clip(a,0,1);step=lambda a,l,h:(lambda t:t*t*(3-2*t))(sat((a-l)/(h-l)));nrm=lambda a:(a-a.mean())/(a.std()+1e-9)
def blur(a,s,t=None):
    k=int(3*max(s,t or s))+2;k=min(k,len(a)-1);return cv.GaussianBlur(cv.copyMakeBorder(a.astype('f'),k,k,k,k,WRAP),(0,0),s,sigmaY=t or s)[k:-k,k:-k]
def cloud(N,seed,lo,hi,sx=1.,sy=1.,p=1.6):
    "Wrapping noise with waves between lo and hi to a sheet; sx, sy stretch it."
    g=np.random.default_rng(seed);f=np.fft.fft2(g.standard_normal((N,N)).astype('f'));y=np.fft.fftfreq(N,1/N)[:,None]*sy;x=np.fft.fftfreq(N,1/N)[None]*sx;r=np.hypot(x,y);k=np.where((r>=lo)&(r<=hi),np.maximum(r,1e-6)**-p,0);return nrm(np.fft.ifft2(f*k).real.astype('f'))
def scan(name,kind,N,times,turn=0,gray=True):
    f=next(q for q in sorted((LIB/name).iterdir()) if kind.lower() in q.name.lower());a=cv.imread(str(f),cv.IMREAD_COLOR);a=np.rot90(a,turn);s=N//times;a=cv.resize(a,(s,s),interpolation=cv.INTER_AREA).astype('f')[:,:,::-1];a=np.tile(a,(times,times,1));a=a if len(a)==N else cv.resize(a,(N,N),interpolation=cv.INTER_LINEAR);return a.mean(2) if gray else a
def lines(N,L,soft=.7):
    "Lines drawn over the edge of the sheet and back in on the other side. L: (points x, y; width; value)."
    a=np.zeros((N,N),np.uint8)
    for P,w,v in L:
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                q=P+[ox,oy]
                if (q.max(0)<-9).any() or (q.min(0)>N+9).any():continue
                cv.polylines(a,[np.int32(np.round(q*16))],False,int(v),max(1,int(w)),cv.LINE_AA,4)
    return blur(a,soft)/255
def save(name,c,h,rough,metal=0.,shade=1.,mm=1.):
    "h in mm, mm = size of a texel in mm."
    OUT.mkdir(parents=True,exist_ok=True);gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2/mm;gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2/mm;n=np.dstack([-gx,-gy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);o=np.ones(h.shape,'f');b=lambda a:np.uint8(np.rint(255*sat(a*o)))
    w=lambda s,a:cv.imwrite(str(OUT/f'{name}{s}.png'),a);w('',np.uint8(np.clip(c,0,255))[:,:,::-1]);w('_n',np.uint8(np.rint(127.5+127.5*n))[:,:,::-1]);w('_spec',np.dstack([b(shade),b(rough),b(metal)]));print(name,h.shape,'colour',c.reshape(-1,3).mean(0).round().tolist(),'relief %.1f mm'%np.ptp(h),flush=True)
def tint(L,tone):return np.array(tone,'f')*np.maximum(L,.05)[...,None]
def hollow(h,s):return h-blur(h,s)
def clay(N,ceil=False):
    "Wall plaster of clay and straw, 256 units to a sheet, floor at the lower edge: soot under the beams, worn lighter where people touch it."
    mm=3657.6/N;s=70 if ceil else 0;px=N/4096;a=nrm(scan('Clay004','Color',N,4));d=nrm(scan('Clay004','Displacement',N,4));b=cloud(N,1+s,2,14);trowel=cloud(N,2+s,6,60,sx=.55,p=1.2);wave=cloud(N,3+s,2,9);g=np.random.default_rng(5+s)
    straw=[]
    for _ in range(3800):p=g.uniform(0,N,2);t=g.normal(0,.9);l=g.uniform(10,44)*px;c=g.normal(0,.25);q=np.array([p+l*np.array([np.cos(t+c*k),np.sin(t+c*k)])*k for k in(-.5,0,.5)]);straw.append((q,g.choice([1,2])*px,g.uniform(120,255)))
    S=lines(N,straw,.6);cr=[]
    for _ in range(26):
        p=g.uniform(0,N,2);t=g.uniform(0,6.28);q=[p]
        for _ in range(int(g.uniform(14,46))):t+=g.normal(0,.42);q.append(q[-1]+g.uniform(9,20)*px*np.array([np.cos(t),np.sin(t)]))
        cr.append((np.array(q),1,g.uniform(130,255)))
    K=lines(N,cr,.75);wide=blur(K,5*px);y=np.linspace(0,1,N,endpoint=False)[:,None].astype('f') # 0 = ceiling
    h=3.2*wave+.55*trowel+.42*d+.22*S-1.5*sat(K*1.6)-.5*sat(wide*3);pit=sat(-hollow(h,14*px)*.9)
    L=1+.13*b+.07*a+.045*trowel+.05*nrm(hollow(d,6*px))-.30*sat(K*1.5)-.16*pit
    if ceil:tone=(55,50,37);L*=1-.12*sat(cloud(N,77,2,8));c=tint(L,tone)
    else:
        z=y+.035*cloud(N,9,2,10);soot=step(z,.42,.02);damp=step(z,.62,.98);L*=1-.40*soot+.10*damp;c=tint(L,(68,60,43));run=blur(cloud(N,12,3,70,sx=1.,sy=.04,p=.7),1);c*=(1-.10*sat(run-.4)*step(z,.75,.1))[...,None];c+=(np.array((7,5,1.))*sat(cloud(N,13,2,7)-.2)[...,None])
    c=c+S[...,None]*np.array((26,23,12.));save('ceil' if ceil else 'clay',c,h,.86-.05*sat(trowel*.4)+.03*a,shade=1-.45*pit-.3*sat(K),mm=mm)
def wood(N,name='timber',tone=(66,62,47),seed=0,sawn=False,wear=.5):
    "Old hewn timber, 128 units to a sheet, grain along u: long cracks, knots, the marks of the adze."
    mm=1828.8/N;px=N/2048;g=np.random.default_rng(100+seed);src='rough_wood_x';a=nrm(scan(src,'diffuse',N,2));d=nrm(scan(src,'displacement',N,2));yy,xx=np.mgrid[:N,:N].astype('f')
    if np.abs(np.diff(blur(a,2),axis=0)).mean()<np.abs(np.diff(blur(a,2),axis=1)).mean():a,d=np.rot90(a).copy(),np.rot90(d).copy()   # grain along u
    fib=cloud(N,21+seed,10,900,sx=26,p=.75);band=cloud(N,22+seed,3,40,sx=14,p=1.);kn=np.zeros((N,N),'f');off=np.zeros((N,N),'f')
    for _ in range(7):
        x,y=g.uniform(0,N,2);r=g.uniform(9,20)*px;dx=(xx-x+N/2)%N-N/2;dy=(yy-y+N/2)%N-N/2;q=np.exp(-(dx/(r*3.4))**2-(dy/(r*2.2))**2);off+=dy*q*.75;kn=np.maximum(kn,step(np.hypot(dx/1.35,dy)/r,1.15,.55))
    m=lambda q:cv.remap(q,xx,np.float32((yy-off)%N),cv.INTER_LINEAR,borderMode=WRAP);fib,band,a2,d2=m(fib),m(band),m(a),m(d);ck=[]
    for _ in range(34):
        x,y=g.uniform(0,N,2);l=g.uniform(.1,.55)*N;n=26;w=np.cumsum(g.normal(0,1.5*px,n));t=np.linspace(0,1,n);ck.append((np.stack([x+l*t,y+w],1),g.choice([1,1,2,3])*px*(1.2 if not sawn else .7),g.uniform(110,255)))
    K=lines(N,ck,.8);K=m(K);lip=blur(K,4*px);adze=0 if sawn else cloud(N,31+seed,5,26,sx=.8,sy=1.6,p=.6);facet=np.abs(adze) if not sawn else 0
    h=.55*d2+.45*fib+.35*band+(1.9*facet if not sawn else 0)-7.*sat(K*1.5)-.9*sat(lip*2.4)+1.2*kn;dark=sat(-hollow(h,7*px)*.42)
    L=1+.17*nrm(a2)+.15*fib+.12*band-.62*sat(K*1.5)-.22*sat(lip*2)-.28*kn-.18*dark+wear*.16*sat(hollow(h,22*px)*.8);c=tint(L,tone);v=cloud(N,41+seed,2,9,sx=3);c*=1+v[...,None]*np.array((.05,.03,-.03));grey=c.mean(2,keepdims=True);c=c+(grey*1.04-c)*(.35*sat(.5+.5*cloud(N,42+seed,2,14,sx=5)))[...,None]
    save(name,c,h,.74-.10*sat(hollow(h,22*px))*wear+.05*fib*.5+.12*sat(K),shade=1-.55*dark-.45*sat(K*1.3),mm=mm)
def floor(N):
    "Laid stone, 256 units to a sheet. The joint runs along all four sides, so the tile may be turned."
    mm=3657.6/N;px=N/4096;g=np.random.default_rng(12);n=8;P=np.array([((i+.5+g.uniform(-.40,.40))/n,(j+.5+g.uniform(-.40,.40))/n) for i in range(n) for j in range(n)])*N;P=P[g.permutation(64)[:57]];S=N//2;yy,xx=np.mgrid[:S,:S].astype('f')*2+1
    wx=(cloud(S,51,3,24,p=1.5)*15+cloud(S,53,20,120,p=1.3)*3.4)*px;wy=(cloud(S,52,3,24,p=1.5)*15+cloud(S,54,20,120,p=1.3)*3.4)*px;edge=np.minimum(np.minimum(xx,N-xx),np.minimum(yy,N-yy));calm=step(edge,0,150*px);X,Y=xx+wx*calm,yy+wy*calm;D=np.stack([np.hypot(X-x,(Y-y)) for x,y in P]);
    i=np.argmin(D,0);d1=np.take_along_axis(D,i[None],0)[0];E=np.full((S,S),1e9,'f')
    for k,(x,y) in enumerate(P):
        q=P[i];sep=np.hypot(q[...,0]-x,q[...,1]-y);e=np.where(i==k,1e9,(D[k]**2-d1**2)/np.maximum(2*sep,1));E=np.minimum(E,e.astype('f'))
    rag=cloud(S,55,16,160,p=1.2)*2.6*px;E=np.minimum(E,edge)+rag*calm;up=lambda a:cv.resize(a.astype('f'),(N,N),interpolation=cv.INTER_LINEAR);I=cv.resize(i.astype('u1'),(N,N),interpolation=cv.INTER_NEAREST);E=up(E);top=step(E,6*px,34*px);T=g.standard_normal((len(P),6))
    yy,xx=np.mgrid[:N,:N].astype('f');tx=(xx-P[I][...,0].astype('f'))/N*8;ty=(yy-P[I][...,1].astype('f'))/N*8;rock=cloud(N,56,8,260,p=1.45);fine=nrm(scan('Clay004','Displacement',N,3));chip=cloud(N,57,30,400,p=1.1);wornm=cloud(N,58,2,8)
    face=T[I,0]*1.6+tx*T[I,1]*1.5+ty*T[I,2]*1.5+rock*1.15+.25*fine+.22*chip;sand=cloud(N,59,60,1500,p=.55);h=top*(8+face)+(1-top)*(.55*sand+.5*rock);
    st=(1+.15*T[I,3]+.10*rock+.055*fine+.05*chip+.10*sat(wornm)*top);hue=np.stack([1+.05*T[I,4],1+.012*T[I,5],1-.06*T[I,4]],-1);a=tint(st,(50,47,33))*hue;b=tint(1+.16*sand+.08*rock,(33,29,19));c=b+(a-b)*top[...,None];ed=step(E,5*px,16*px)*step(E,60*px,20*px);c*=(1+.12*ed)[...,None];dark=step(E,14*px,0);save('floor',c,h,.80-.17*top*sat(.4+.4*wornm)+.04*fine,shade=1-.5*dark,mm=mm)
def rings(N):
    "End of a log, once."
    y,x=np.mgrid[:N,:N].astype('f')/N-.5;w=cloud(N,61,2,9)*.012;r=np.hypot(x+.02,y-.01)+w;t=np.arctan2(y,x);g=np.random.default_rng(3);q=r*62+.8*np.sin(t*2+1);ring=.5+.5*np.sin(q*2*np.pi/2.2);K=[]
    for a in(.4,1.9,3.3,4.9,5.7):l=g.uniform(.25,.5);p=np.linspace(.0,l,12);b=a+np.cumsum(g.normal(0,.035,12));K.append((np.stack([(.5-.02+p*np.cos(b))*N,(.5+.01+p*np.sin(b))*N],1),max(1,3*N/1024),255))
    K=lines(N,K,1.2);f=cloud(N,62,30,400,p=.6);h=.5*ring+.3*f-5*sat(K*1.4);L=.92+.16*ring+.10*f-.55*sat(K*1.4)-.25*step(r,.40,.5);save('rings',tint(L,(62,55,40)),h,.8+0*r,shade=1-.4*sat(K),mm=1.)
def iron(N):
    a=nrm(scan('Metal055A','Color',N,1));b=cloud(N,71,3,40);d=cloud(N,72,20,400,p=1.);r=step(b+.4*d,.7,1.7);c=tint(1+.10*a+.08*b,(74,71,64));c=c+(np.array((66,42,26))-c)*r[...,None]*.75;save('iron',c,.25*b+.12*d-.15*r,.46+.08*b*.5+.32*r,.95*(1-.75*r),mm=572/N)
ALL=dict(clay=(lambda k:clay(4096//k)),ceil=(lambda k:clay(2048//k,True)),timber=(lambda k:wood(2048//k)),rail=(lambda k:wood(2048//k,'rail',(92,86,63),seed=7,sawn=True,wear=1.)),plank=(lambda k:wood(2048//k,'plank',(60,52,37),seed=13,sawn=True)),floor=(lambda k:floor(4096//k)),rings=(lambda k:rings(1024//k)),iron=(lambda k:iron(1024//k)))
def one(a):ALL[a[0]](a[1])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as P
    a=sys.argv[1:];k=2 if 'half' in a else 1;K=[n for n in ALL if n in a] or list(ALL)
    with P(4) as p:list(p.map(one,[(n,k) for n in K]))
