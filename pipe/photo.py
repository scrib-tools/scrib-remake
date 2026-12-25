"""photo.py [-t] BATCH|NAME... : the public pictures of a remake, no Blender: pics/NAME.webp, NAME_1, _2, _3 (other sides, close) and NAME_maps.webp
(shape, triangles, colour, normals, roughness, metal). Four soft lights with real shadows, all four sheets of the paint. NAME_old, _old1.._old3 = the original from the same places. --new: only what was painted since its last picture. --front: only the two pictures the gallery needs. --left: pictures of the originals nobody has made yet. -t writes to work/photo/ instead."""
import sys,os,time,cv2 as cv,numpy as np
from concurrent.futures import ProcessPoolExecutor as Pool
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
R=core.R;S=720;SS=1.34;F=85/36
unit=lambda v:np.asarray(v,float)/np.linalg.norm(v)
# direction, strength, width (1 = wide), colour: the three lamps of shots.py, and a tall strip that draws a line along metal
LAMPS=[((-.9,-1,1.2),3.4,.30,(1,.93,.84)),((1.2,-.5,.6),1.0,.42,(.75,.85,1)),((.5,1.2,1.1),2.2,.30,(1,.95,.9)),((-.2,.35,1.),1.6,.22,(.95,.97,1))]
SKY=np.array([.26,.285,.33],'f');FLOOR=np.array([.090,.088,.085],'f')
def rays():
    "Where light comes from, for shadows and the matt part: each lamp as a cloud of rays, the sky as a dome."
    g=np.random.default_rng(3);D=[];W=[]
    for d,e,w,c in LAMPS:
        n=14 if e>2.5 else 6;d=unit(d);a=unit(np.cross(d,[0,0,1.]));b=np.cross(d,a);t=np.arange(n)*2.39996;r=w*np.sqrt((np.arange(n)+.5)/n)
        for i in range(n):D.append(unit(d+a*r[i]*np.cos(t[i])+b*r[i]*np.sin(t[i])));W.append(np.array(c)*e*w*2.2/n)
    n=18
    for i in range(n):z=(i+.5)/n;q=i*2.39996+.7;h=np.sqrt(1-z*z);D.append(np.array([h*np.cos(q),h*np.sin(q),z]));W.append(SKY*2/n)
    return np.array(D),np.array(W,'f')
RD,RW=rays()
def _open():
    y,x=np.mgrid[:65,:128];t=y/64*np.pi;q=x/128*2*np.pi;n=np.stack([np.sin(t)*np.cos(q),np.sin(t)*np.sin(q),np.cos(t)],-1);return (np.maximum(n@RD.T,0)@RW).astype('f')
OPEN=np.concatenate([_open(),_open()[:,:1]],1)
def free(n):
    "Matt light at normal n where nothing stands in the way, out of a table."
    n=n.astype('f');k=len(n);w=2048;p=-k%w;y=np.arccos(np.clip(n[:,2],-1,1))/np.pi*64;x=np.arctan2(n[:,1],n[:,0])/(2*np.pi)*128%128;f=lambda a:np.concatenate([a,np.zeros(p,'f')]).reshape(-1,w).astype('f')
    return cv.remap(OPEN,f(x),f(y),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE).reshape(-1,3)[:k]
def shine(d,r):
    "What a surface of roughness r mirrors in direction d: lamps as soft lobes, sky above, floor below."
    d=d.astype('f');z=d[...,2:3];k=np.clip(.5+z/(.25+1.5*r),0,1);o=SKY*(.9+1.6*k)*k+FLOOR*2.2*(1-k)
    for a,e,w,c in LAMPS:
        l=2.2/(w*w);m=2/np.maximum(.02,r*r)**1.0;m=np.minimum(m,400.);s=l*m/(l+m);o=o+np.array(c,'f')*np.float32(e*3.4)*(s/l)*np.exp(s*((d@unit(a).astype('f'))[...,None]-1))
    return o
def draw(m,eye,at,w,px,cut=None):
    "What the camera sees: triangle, place in it, depth. The camera of shots.py: 85 mm, w metres wide at the target."
    d=unit(eye);r=unit(np.cross([0,0,1.],d));u=np.cross(d,r);D=w*F*1.06;C=np.asarray(at)+d*D;v=m['v']-C;z=-(v@d);X=np.stack([(v@r)/z*F*px+px/2,px/2-(v@u)/z*F*px],1);iz=1/z;zb=np.zeros((px,px));T=np.full((px,px),-1);B=np.zeros((px,px,2),'f')
    P=X[m['f']];ar=(P[:,1,0]-P[:,0,0])*(P[:,2,1]-P[:,0,1])-(P[:,1,1]-P[:,0,1])*(P[:,2,0]-P[:,0,0])
    for i in np.nonzero(ar<-1e-9)[0]:
        t=m['f'][i];a,b,e=P[i];lx,ly=np.maximum(0,np.floor(P[i].min(0)-.5)).astype(int);hx,hy=np.minimum(px-1,np.ceil(P[i].max(0)+.5)).astype(int)
        if hx<lx or hy<ly:continue
        x=np.arange(lx,hx+1)+.5;y=np.arange(ly,hy+1)[:,None]+.5;D_=ar[i];p=((x-a[0])*(e[1]-a[1])-(y-a[1])*(e[0]-a[0]))/D_;q=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/D_;s=np.s_[ly:hy+1,lx:hx+1];c=iz[t[0]]*(1-p-q)+iz[t[1]]*p+iz[t[2]]*q;k=(p>=-1e-6)&(q>=-1e-6)&(p+q<=1+1e-6)&(c>zb[s])
        if cut is not None and cut[m['mat'][i]] is not None and k.any(): # see-through texture
            a_=cut[m['mat'][i]];U=m['uv'][t];uu=(U[0]*((1-p-q)*iz[t[0]])[...,None]+U[1]*(p*iz[t[1]])[...,None]+U[2]*(q*iz[t[2]])[...,None])/c[...,None];k&=a_[((1-uu[...,1])*a_.shape[0]).astype(int)%a_.shape[0],(uu[...,0]*a_.shape[1]).astype(int)%a_.shape[1]]>.4
        if k.any():zb[s][k]=c[k];T[s][k]=i;B[s][k]=np.stack([(p*iz[t[1]]/c)[k],(q*iz[t[2]]/c)[k]],-1)
    yy,xx=np.mgrid[:px,:px]+.5;ray=-d[None,None]*F*px+r*(xx-px/2)[...,None]-u*(yy-px/2)[...,None];return T,B,C,ray/np.linalg.norm(ray,axis=2,keepdims=True)
def cloud(m,n=160000):
    "Points all over the surface, for the shadow maps."
    p=m['v'][m['f']];a=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1);g=np.random.default_rng(1);i=np.searchsorted(np.cumsum(a)/a.sum(),(np.arange(n)+.5)/n).clip(0,len(a)-1);u,v=g.random((2,n));k=u+v>1;u[k],v[k]=1-u[k],1-v[k];return p[i,0]+(p[i,1]-p[i,0])*u[:,None]+(p[i,2]-p[i,0])*v[:,None]
def shade_maps(c,N=260):
    o=(c.min(0)+c.max(0))/2;h=np.linalg.norm(np.ptp(c,0))/2*1.04;M=[]
    for d in RD:
        r=unit(np.cross([.01,.02,1.],d));u=np.cross(d,r);q=c-o;x=((q@r/h+1)*N/2).astype(int).clip(0,N-1);y=((q@u/h+1)*N/2).astype(int).clip(0,N-1);z=q@d;j=np.argsort(z);b=np.full((N,N),-1e9,'f');b[y[j],x[j]]=z[j];M.append((r.astype('f'),u.astype('f'),d.astype('f'),cv.dilate(b,np.ones((3,3)))))
    return o.astype('f'),float(h),N,M
def lit(P,n,sm):
    "Matt light at the points P with normals n, shadows included; and how open the place is."
    o,h,N,M=sm;n=n.astype('f');q=(P-o+n*h*.012).astype('f');k=len(q);W_=2048;pad=-k%W_;q=np.concatenate([q,np.zeros((pad,3),'f')]);L=np.zeros((k,3),'f');A=np.zeros(k,'f');W=0;J=np.random.default_rng(5).random((2,k+pad),'f')*2.4-1.2
    for j,((r,u,d,b),w) in enumerate(zip(M,RW)):
        s=np.roll(J,j*977,1);x=(q@r.astype('f')/h+1)*N/2-.5+s[0];y=(q@u.astype('f')/h+1)*N/2-.5+s[1];e=cv.remap(b,x.reshape(-1,W_),y.reshape(-1,W_),cv.INTER_NEAREST,borderMode=cv.BORDER_CONSTANT,borderValue=-1e9).ravel()
        c=n@d.astype('f');s=((q@d.astype('f')>e-h*.012)[:k])*np.float32(1);cc=np.maximum(c,0);L+=(cc*s)[:,None]*w.astype('f');g=.4+.6*np.minimum(cc,1);A+=s*g;W=W+g
    return L,A/W
def original(k):
    "The game's own model out of the setup's copy: one corner per vertex, a texture number per triangle."
    D=R/f'morrowind/originals/{k}';V=[];U=[];Q=[];G=[];mt=[];name=[]
    for l in open(D/f'{k}.mtl'):
        a=l.split(None,1)
        if a and a[0]=='newmtl':name.append(a[1].strip());mt.append(None)
        elif a and a[0]=='map_Kd':mt[-1]=a[1].strip()
    c=0
    for l in open(D/f'{k}.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x) for x in a[1:4]])
        elif a[0]=='vt':U.append([float(x) for x in a[1:3]])
        elif a[0]=='vn':Q.append([float(x) for x in a[1:4]])
        elif a[0]=='usemtl':c=name.index(a[1])
        elif a[0]=='f':G.append([c]+[int(y or 1)-1 for x in a[1:4] for y in x.split('/')])
    G=np.array(G);I=G[:,1:].reshape(-1,3,3);v=np.array(V)[I[...,0]];fn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);fn/=np.maximum(1e-12,np.linalg.norm(fn,axis=1,keepdims=True));n=np.array(Q)[I[...,2]] if Q else np.repeat(fn[:,None],3,1);bad=(n*fn[:,None]).sum(-1)<.05;n=np.where(bad[...,None],fn[:,None],n);T=[]
    for x in mt:t=cv.imread(str(D/x),-1) if x else None;t=np.full((8,8,3),128,'u1') if t is None else t;t=cv.cvtColor(t,cv.COLOR_GRAY2BGR) if t.ndim==2 else t;T.append(t)
    return dict(v=v.reshape(-1,3),uv=np.array(U)[I[...,1]].reshape(-1,2),n=n.reshape(-1,3),f=np.arange(len(G)*3).reshape(-1,3),mat=G[:,0]),T
tone=lambda x:np.clip((lambda y:np.where(y<.0031308,12.92*y,1.055*np.maximum(y,1e-9)**(1/2.4)-.055))((lambda x:x*(2.51*x+.03)/(x*(2.43*x+.59)+.14))(x*.66)),0,1)
def sheets(k,q):
    o=[]
    for s in('','_n','_spec'):
        t=cv.imread(str(R/f'out/textures/remake/{k}{s}.png'));f=1
        while t.shape[0]*f>1.4*q:f/=2
        t=cv.resize(t,None,fx=f,fy=f,interpolation=cv.INTER_AREA) if f<1 else t;o.append(t.astype('f')[:,:,::-1]/255)
    return o
def picture(m,tex,sm,lo,eye,at,w,maps=False):
    px=int(S*SS);T,B,C,ray=draw(m,eye,at,w,px,[t[:,:,3]/255 if t.shape[2]>3 else None for t in tex] if 'mat' in m else None);on=T>=0;t=m['f'][T[on]];b=B[on];b=np.column_stack([1-b.sum(1),b]).astype('f');mix=lambda a:(lambda a:a[t[:,0]]*b[:,:1]+a[t[:,1]]*b[:,1:2]+a[t[:,2]]*b[:,2:])(a.astype('f'));P=mix(m['v']);n=mix(m['n']);n/=np.linalg.norm(n,axis=1,keepdims=True);uv=mix(m['uv'])
    id_=T[on];FV=m['v'][m['f']];FU=m['uv'][m['f']];v=FV;e1=v[:,1]-v[:,0];e2=v[:,2]-v[:,0];q=FU;a=q[:,1]-q[:,0];c=q[:,2]-q[:,0];D=a[:,0]*c[:,1]-a[:,1]*c[:,0];D=np.where(abs(D)<1e-14,1e-14,D)[:,None];tu=(e1*c[:,1:]-e2*a[:,1:])/D;tv=(e2*a[:,:1]-e1*c[:,:1])/D;tu=tu[id_].astype('f');tv=tv[id_].astype('f')
    tu-=n*(tu*n).sum(1,keepdims=True);tv-=n*(tv*n).sum(1,keepdims=True);tu/=np.maximum(1e-9,np.linalg.norm(tu,axis=1,keepdims=True));tv/=np.maximum(1e-9,np.linalg.norm(tv,axis=1,keepdims=True))
    def pick(s,k=slice(None),edge=cv.BORDER_REPLICATE):
        H,W=s.shape[:2];q=uv[k];x=(q[:,0]*W-.5).astype('f');y=((1-q[:,1])*H-.5).astype('f')
        if edge==cv.BORDER_WRAP:x%=W;y%=H
        return np.concatenate([cv.remap(s,x[None,i:i+30000],y[None,i:i+30000],cv.INTER_LINEAR,borderMode=edge)[0].reshape(-1,3) for i in range(0,len(q),30000)]) if len(q) else np.zeros((0,3),'f')
    if 'mat' in m: # an original: colour only, as the game shows it
        col=np.zeros((len(uv),3),'f');g=m['mat'][T[on]]
        for i,s_ in enumerate(tex):k_=g==i;col[k_]=pick(s_[:,:,:3].astype('f')[:,:,::-1]/255,k_,cv.BORDER_WRAP)
        nm=np.full_like(col,.5);nm[:,2]=1;sp=np.zeros_like(col);sp[:,1]=.85;sp[:,2]=1
    else:col,nm,sp=map(pick,tex)
    nt=nm*2-1;N=tu*nt[:,:1]-tv*nt[:,1:2]+n*np.maximum(.05,nt[:,2:]);N/=np.linalg.norm(N,axis=1,keepdims=True);metal,rough,ao=sp[:,:1],np.clip(sp[:,1:2],.05,1),sp[:,2:]
    im=np.zeros((px,px,3),'f');fl=~on;ql=px//4;rf=cv.resize(ray.astype('f'),(ql,ql),interpolation=cv.INTER_AREA).reshape(-1,3);G=C+rf*((lo-C[2])/np.minimum(rf[:,2],-1e-3))[:,None] # the floor, under the thing too
    g=lit(G,np.broadcast_to(np.array([0,0,1.]),G.shape),sm)[0].reshape(ql,ql,3);g=cv.GaussianBlur(g,(0,0),1.6);im[fl]=(cv.resize(g,(px,px),interpolation=cv.INTER_CUBIC)*FLOOR)[fl]
    q=np.zeros((px,px),bool);q[::2,::2]=True;hk=q[on];hm=on[::2,::2].astype('f');fr=free(n) # shadows at half size, spread by the mask; normals stay sharp
    l_,a_=lit(P[hk],n[hk],sm);y=np.zeros(hm.shape+(4,),'f');y[hm>0]=np.column_stack([l_/np.maximum(fr[hk],.02),a_]);y=cv.GaussianBlur(y,(0,0),.7)/np.maximum(1e-4,cv.GaussianBlur(hm,(0,0),.7))[...,None];o_=cv.dilate(hm,np.ones((3,3)));y[o_==0]=0;y=np.where(hm[...,None]>0,y,cv.dilate(y,np.ones((3,3))));yy_,xx_=np.nonzero(on);y=np.concatenate([cv.remap(y,(xx_[i:i+30000]/2).astype('f')[None],(yy_[i:i+30000]/2).astype('f')[None],cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)[0] for i in range(0,len(xx_),30000)]) if len(xx_) else np.zeros((0,4),'f');A=y[:,3];L=fr*y[:,:3];Ln=(free(N)-fr)*y[:,:3]
    under=.5-.5*N[:,2:];L=np.maximum(L+Ln,.25*L)+under*FLOOR*3.2*A[:,None]+.04;V=-ray[on].astype('f');base=np.where(col<.04045,col/12.92,((col+.055)/1.055)**2.4);nv=np.clip((N*V).sum(1,keepdims=True),0,1);Rf=2*nv*N-V
    f0=.04*(1-metal)+base*metal;c0=np.array([-1,-.0275,-.572,.022],'f');c1=np.array([1,.0425,1.04,-.04],'f');rr=rough*c0+c1;a4=np.minimum(rr[:,:1]**2,np.exp2(-9.28*nv))*rr[:,:1]+rr[:,1:2];AB=(-1.04*a4+rr[:,2:3],1.04*a4+rr[:,3:4])
    so=np.clip((nv+A[:,None])**2-1+A[:,None],0,1)*ao;so=np.maximum(so,.25*A[:,None])
    full=lambda x,bg=.045:down(np.where(on[...,None],put(x),bg));down=lambda i:cv.resize(i.astype('f'),(S,S),interpolation=cv.INTER_AREA)
    def put(x):z=np.zeros((px,px,3),'f');z[on]=x;return z
    im[on]=base*(1-metal)*L*(.35+.65*ao)+(f0*AB[0]+AB[1])*shine(Rf,rough)*so;o=[np.uint8(255*tone(down(im)))]
    if maps:
        clay=.17*L;h=np.stack([np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)/np.maximum(1e-12,np.linalg.norm(v[:,(i+1)%3]-v[:,(i+2)%3],axis=1)) for i in range(3)],1);dist=(b*h[id_]).min(1)/(w*1.06/px)
        line=.8*np.clip(1.2-dist,0,1)[:,None];wire=clay*.6*(1-line)+line*np.array([1.,.5,.12]);bg=.045
        o.append([np.uint8(255*np.clip(i,0,1)) for i in(tone(full(clay)),tone(full(wire)),full(col,.17),full(nm,.17),full(np.repeat(rough,3,1),.17),full(np.repeat(metal,3,1),.17))])
    return o
def reach(v,d,at,w):
    "How far the points v go in a picture of draw(): 1 = its edge."
    d=unit(d);r=unit(np.cross([0,0,1.],d));q=v-np.asarray(at)-d*w*F*1.06;z=-(q@d)/(2*F);return max(abs(q@r/z).max(),abs(q@np.cross(d,r)/z).max())
def views(m,lo,hi):
    "Four cameras: whole, whole from the other side, two close. Long things: the two stretches with most work in them."
    e=hi-lo;c=(lo+hi)/2;D=np.linalg.norm(e);o=np.argsort(e);long=e[o[2]]>2.6*e[o[1]];thin=e[2]<.25*max(e[:2]);V=[((-.5,-1,.45),c,D*.98),((.6,-.8,.75),c,D*.98)] if not thin else [((-.25,-.45,1),c,D*.98),((.5,-.6,.8),c,D*.98)]
    if long:
        V=[(d,c,D*.84*(lambda z:z/.93 if z>.96 else 1)(reach(m['v'],d,c,D*.84))) for d,_,_ in V];x=m['v'][m['f']].mean(1)[:,o[2]];w=max(.2*e[o[2]],1.15*e[o[1]]);s=np.linspace(lo[o[2]]+w*.45,hi[o[2]]-w*.45,41);n=np.array([((x>y-w/2)&(x<y+w/2)).sum() for y in s])/1.;i=int(n.argmax());far=np.where(abs(s-s[i])>w*.9,n,-1);j=int(far.argmax())
        for y,d in((s[i],V[0][0]),(s[j],V[1][0])):
            a=c.copy();a[o[2]]=y;k=abs(m['v'][:,o[2]]-y)<w/2
            if k.any():q=m['v'][k];z=(q.min(0)+q.max(0))/2;z[o[2]]=y;a=z
            V.append((d,a,w*1.25))
    else:V+=[((-.35,-1,.55),c+np.array([0,0,.12*e[2]]),D*.46),((.7,1,.7) if not thin else (.3,.9,.7),c,D*.98)]
    return V
def one(a):
    k,out=a;t0=time.time();m=dict(np.load(R/f'props/{k}/art/mesh.npz'));v=m['v'];lo,hi=v.min(0),v.max(0);W=views(m,lo,hi);out.mkdir(parents=True,exist_ok=True)
    w=lambda s,i,q=78:(out/f'{k}{s}.webp').write_bytes(cv.imencode('.webp',i[:,:,::-1],[cv.IMWRITE_WEBP_QUALITY,q])[1].tobytes());tex=sheets(k,S*SS),sheets(k,S*SS*2.5);sm=shade_maps(cloud(m))
    e=np.sort(hi-lo);h=2*(e[2]>2.6*e[1]) # which view shows the sheets: the close one for long things
    for i,(d,c,z) in enumerate(W):
        p=picture(m,tex[i>1],sm,lo[2]-.0006,d,c,z,i==h);w(f'_{i}' if i else '',p[0])
        if i==h:T=[cv.resize(x,(480,480),interpolation=cv.INTER_AREA) for x in p[1]];w('_maps',np.vstack([np.hstack(T[:3]),np.hstack(T[3:])]),74)
    if (R/f'morrowind/originals/{k}/{k}.obj').exists():
        o,t=original(k);sm=shade_maps(cloud(o));z0=o['v'][:,2].min()-.0006
        for i,(d,c,z) in enumerate(W):w(f'_old{i or ""}',picture(o,t,sm,z0,d,c,z)[0])
    return k,len(m['f']),time.time()-t0
def front(a):
    "Only the first picture of the remake and of the original: the page needs these two of every model first."
    k,out=a;t0=time.time();m=dict(np.load(R/f'props/{k}/art/mesh.npz'));v=m['v'];lo,hi=v.min(0),v.max(0);d,c,z=views(m,lo,hi)[0];w=lambda s,i:(out/f'{k}{s}.webp').write_bytes(cv.imencode('.webp',i[:,:,::-1],[cv.IMWRITE_WEBP_QUALITY,78])[1].tobytes())
    w('',picture(m,sheets(k,S*SS),shade_maps(cloud(m)),lo[2]-.0006,d,c,z)[0]);o,t=original(k);w('_old',picture(o,t,shade_maps(cloud(o)),o['v'][:,2].min()-.0006,d,c,z)[0]);return k,len(m['f']),time.time()-t0
def before(a):
    "Only the original, for a model that nobody has made yet."
    k,out=a;f=out/f'{k}_old.webp'
    if f.exists():return k,0,0.
    t0=time.time()
    try:o,t=original(k);v=o['v'];d,c,z=views(o,v.min(0),v.max(0))[0];f.write_bytes(cv.imencode('.webp',picture(o,t,shade_maps(cloud(o)),v[:,2].min()-.0006,d,c,z)[0][:,:,::-1],[cv.IMWRITE_WEBP_QUALITY,78])[1].tobytes())
    except Exception as e:return f'{k} {e!r}',0,0.
    return k,len(o['f']),time.time()-t0
def quiet():
    "Below everything else that runs."
    if os.name=='nt':
        import ctypes;h=ctypes.windll.kernel32;h.GetCurrentProcess.restype=ctypes.c_void_p;h.SetPriorityClass(ctypes.c_void_p(h.GetCurrentProcess()),0x4000)
    else:os.nice(10)
if __name__=='__main__':
    opt=dict(x[2:].split('=') for x in sys.argv[1:] if '=' in x);jobs=lambda n:int(opt.get('jobs',0)) or core.many(n);late=lambda:'until' in opt and time.strftime('%H%M')>=opt['until'] # --jobs=5 --until=1235
    if '--left' in sys.argv: # every model of data/batches.json without a remake
        import json;L=[k for b in json.loads((R/'data/batches.json').read_text()) if not (R/f'data/made/{b["id"]}.json').exists() for g in b['groups'] for k in g]
        with Pool(jobs(len(L)),initializer=quiet) as P:
            for r in P.map(before,[(k,R/'pics') for k in L]):print('%s %d tris %.1fs'%r,flush=True)
        sys.exit()
    a=[x for x in sys.argv[1:] if x[0]!='-'];A=core.props();W=[k for k in A if k in a or A[k]['file'][:-3] in a];out=R/('work/photo' if '-t' in sys.argv else 'pics')
    def fresh(k): # pictured since it was painted
        f=out/f'{k}_old3.webp';t=R/f'out/textures/remake/{k}.png';return '--new' in sys.argv and f.exists() and f.stat().st_mtime>t.stat().st_mtime
    W=[k for k in W if not fresh(k)]
    with Pool(jobs(len(W)),initializer=quiet) as P:
        for i in range(0,len(W),40):
            if late():print('stopped by the clock');break
            for r in P.map(front if '--front' in sys.argv else one,[(k,out) for k in W[i:i+40]]):print('%s %d tris %.1fs'%r,flush=True)
