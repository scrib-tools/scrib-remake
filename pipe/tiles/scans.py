"""Sheets of the redesign from real scans, complete PBR: colour, normal (DirectX green), _spec = metal / roughness / shade, _h = height (16 bit). scans.py [NAME...]
Every sheet is two copies of one scan, one turned and moved, mixed where the height decides: no repeat shows on a long wall."""
import sys;from pathlib import Path;import numpy as np,cv2 as cv
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/'pipe/tiles')];from stuff import cloud,step
S=R/'work/tiles/scan';O=R/'out/textures/remake/hlaalu'
#          scan, sheet in mm, size of one scan on it in mm, texels, grain to turn (quarters), wanted mean colour, how far towards it
SET=dict(clay=('clay_plaster',3657.6,1828.8,4096,0,(92,77,56),.9),lime=('patterned_clay_plaster',3657.6,1828.8,4096,0,(124,108,80),.85),stone=('rock_surface',3657.6,1828.8,4096,0,(72,67,55),.8),reed=('bamboo_wall',1828.8,1828.8,4096,1,(100,84,54),1.),
 timber=('rough_wood',1828.8,914.4,4096,1,(70,63,51),.7),rail=('rough_wood',1828.8,914.4,2048,1,(100,90,66),.8),plank=('rough_wood',1828.8,914.4,4096,1,(66,53,38),.85),grout=('dirt_floor',3657.6,1828.8,2048,0,(48,41,30),.9),rope=('Rope001',160.,160.,1024,0,(104,86,56),.7))
RELIEF=dict(clay=(2.2,2.6),lime=(1.3,1.),stone=(1.4,1.3))      # how much stronger than the scan: colour contrast, slopes
ROUGH=dict(timber=(.55,.53),rail=(.55,.53),plank=(.55,.51))          # the scan is of varnished wood (0.51); dry old timber is about 0.8: times, plus
def load(k,key):
    f=next((p for p in sorted((S/k).iterdir()) if key in p.name.lower().replace('nor_gl','normalgl') and 'normaldx' not in p.name.lower()),None)
    if f is None:return None
    a=cv.imread(str(f),cv.IMREAD_UNCHANGED);a=a[...,:3][...,::-1] if a.ndim==3 else a;return a.astype('f')/(65535 if a.dtype==np.uint16 else 255)
def make(n):
    k,mm,one,N,turn,want,far=SET[n];t=int(round(mm/one));s=N//t;L={}
    for key in('diffuse','normalgl','rough','ao','displacement'):
        a=load(k,'color' if key=='diffuse' and k[0].isupper() else key)
        if a is None:continue
        if key in('rough','ao','displacement') and a.ndim==3:a=a[...,0]
        a=cv.resize(np.ascontiguousarray(a),(s,s),interpolation=cv.INTER_AREA);L[key]=np.ascontiguousarray(np.tile(a,(t,t)+(1,)*(a.ndim-2)))
    c,nr,ro,h=L['diffuse'],L['normalgl']*2-1,L['rough'],L['displacement'];ao=L.get('ao',np.ones_like(ro))
    def spin(a,q):return np.ascontiguousarray(np.rot90(a,q))
    def vec(v,q):
        for _ in range(q%4):v=np.stack([-v[...,1],v[...,0],v[...,2]],-1)         # quarter turn to the left: x -> y
        return v
    lo,hi=np.percentile(h[::8,::8],(1,99));h=np.clip((h-lo)/(hi-lo+1e-9),0,1)
    if t>1:
        roll=lambda a:np.roll(a,(int(.37*s),int(.21*s)),(0,1));B=[roll(spin(a,2)) for a in(c,ro,ao,h)];nb=roll(vec(spin(nr,2),2));m=step(cloud(N//4,71+len(n),2,9 if n!='timber' else 14,p=1.2).astype('f'),-.45,.45);m=cv.resize(m,(N,N),interpolation=cv.INTER_LINEAR);m=step(m*1.6-.3+.55*(B[3]-h),.25,.75);M=m[...,None]
        c=c+(B[0]-c)*M;ro=ro+(B[1]-ro)*m;ao=ao+(B[2]-ao)*m;h=h+(B[3]-h)*m;nr=nr+(nb-nr)*M
    pop,deep=RELIEF.get(n,(1.,1.));nr[...,:2]*=deep;lum=c.mean(-1,keepdims=True);soft=cv.resize(cv.resize(lum,(32,32),interpolation=cv.INTER_AREA),(N,N),interpolation=cv.INTER_CUBIC)[...,None];c=c*np.clip(1+(pop-1)*(lum/soft-1),.3,2)
    if turn:c,ro,ao,h=[spin(a,turn) for a in(c,ro,ao,h)];nr=vec(spin(nr,turn),turn)
    nr/=np.linalg.norm(nr,axis=-1,keepdims=True);c=c*(np.array(want,'f')/255/c.reshape(-1,3).mean(0,dtype='f8'))**far
    if n in('clay','lime'):
        # what living in the room adds: smoke under the roof, dirt at the foot, rubbed lighter where hands and backs touch; wide and faint
        y=np.linspace(0,1,N,endpoint=False)[:,None].astype('f');w=cv.resize(cloud(N//8,5,2,7),(N,N),interpolation=cv.INTER_LINEAR);z=y+.05*w;c*=(1-(.34 if n=='clay' else 0)*step(z,.34,.02)-.22*step(z,.90,1.)+.05*w*.6)[...,None]
    if n=='stone':
        g=np.random.default_rng(4);T=np.repeat(np.repeat(g.normal(0,1,(4,4,2)),N//4,0),N//4,1).astype('f');c*=(1+.11*T[...,:1])*np.stack([1+.02*T[...,1],1+0*T[...,1],1-.03*T[...,1]],-1)
    k0,k1=ROUGH.get(n,(1.,0.));ro=ro*k0+k1
    b=lambda a:np.uint8(np.rint(255*np.clip(a,0,1)));w=lambda e,a:cv.imwrite(str(O/f'{n}{e}.png'),a,[cv.IMWRITE_PNG_COMPRESSION,1]);w('',b(c)[...,::-1]);w('_n',b(np.stack([nr[...,0],-nr[...,1],nr[...,2]],-1)*.5+.5)[...,::-1]);w('_spec',np.dstack([b(ao),b(ro),b(0*ro)]));cv.imwrite(str(O/f'{n}_h.png'),np.uint16(h*65535))
    return f'{n}: {k}, {N/mm:.2f} texels/mm, colour {(c.reshape(-1,3).mean(0,dtype='f8')*255).round().tolist()}, roughness {ro.mean():.2f}'
def both(n):return outer(n) if n in OUT else make(n)
#            scan, wanted mean colour, (contrast, slopes, roughness times, plus)
OUT=dict(plaster=('plaster_clean',(150,123,87),(1.25,1.5,.35,.62)),limed=('plaster_clean',(180,157,118),(1.1,1.3,.35,.60)),brick=('clay_block_wall',(122,94,64),(1.15,1.5,.35,.62)),field=('old_stone_wall',(112,97,74),(1.15,1.3,.35,.60)))
def outer(n,N=2048,light=1.2):
    "Sheets of the outside: 128 units (1.83 m) wide, 256 high. Upper copy and turned lower copy mixed where the height decides; made `light` times lighter in linear light, because the pieces' tint can only darken."
    k,want,(pop,deep,k0,k1)=OUT[n];L={}
    for key in('diffuse','normalgl','rough','displacement'):
        a=load(k,key)
        if a is None:continue
        a=a[...,0] if key in('rough','displacement') and a.ndim==3 else a;a=cv.resize(np.ascontiguousarray(a),(N,N),interpolation=cv.INTER_AREA);L[key]=np.ascontiguousarray(np.tile(a,(2,1)+(1,)*(a.ndim-2)))
    c,nr,ro,h=L['diffuse'],L['normalgl']*2-1,L['rough'],L['displacement'];lo,hi=np.percentile(h[::8,::8],(1,99));h=np.clip((h-lo)/(hi-lo+1e-9),0,1)
    if n in('plaster','limed'):                                                                # nothing in them that knows up from down
        t=lambda a:np.roll(np.rot90(a,2),(int(.37*N),int(.21*N)),(0,1));B=[t(a) for a in(c,ro,h)];nb=t(nr)*[-1,-1,1];m=cv.resize(cloud(N//2,91,2,7,p=1.2).astype('f'),(N,2*N),interpolation=cv.INTER_LINEAR);m=step(m*1.1+.5+.25*(B[2]-h),-.1,1.1);M=m[...,None];c=c+(B[0]-c)*M;ro=ro+(B[1]-ro)*m;h=h+(B[2]-h)*m;nr=nr+(nb-nr)*M
    nr=nr.astype('f')
    if n in('plaster','limed'):                                                                # wide dents would show the repeat: they come from the pieces, the sheet keeps the grain
        g=np.ascontiguousarray(nr[...,:2]);w_=cv.resize(cv.GaussianBlur(np.tile(cv.resize(g,(N//8,2*N//8),interpolation=cv.INTER_AREA),(3,3,1)),(0,0),5)[2*N//8:4*N//8,N//8:2*N//8],(N,2*N),interpolation=cv.INTER_LINEAR);nr[...,:2]=g-.75*w_
    nr[...,:2]*=deep;nr/=np.linalg.norm(nr,axis=-1,keepdims=True);flat=.95 if n in('plaster','limed') else .3                                              # how much of the scan's own wide stains goes: tone comes from the pieces
    blur=lambda a:cv.resize(cv.GaussianBlur(np.tile(a[::16,::16],(3,3,1)),(0,0),3.2 if n in('plaster','limed') else 5)[2*N//16:4*N//16,N//16:2*N//16],(N,2*N),interpolation=cv.INTER_LINEAR)
    c=np.ascontiguousarray(c,dtype='f4');low=blur(c);c=c*(low.reshape(-1,3).mean(0)/np.maximum(low,.02))**flat;lum=c.mean(-1,keepdims=True);c=c*np.clip(1+(pop-1)*(lum/lum.mean()-1),.3,2)
    lin=lambda x:np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4);c=lin(np.clip(c,0,1));c=c*(lin(np.array(want)/255.)*light/c.reshape(-1,3).mean(0,dtype='f8'));c=np.clip(c,0,1);c=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
    ro=ro*k0+k1;ao=1-.35*np.clip(cv.GaussianBlur(h,(0,0),24,borderType=cv.BORDER_REFLECT)-h,0,1);b=lambda a:np.uint8(np.rint(255*np.clip(a,0,1)));w=lambda e,a:cv.imwrite(str(O/f'{n}{e}.png'),a,[cv.IMWRITE_PNG_COMPRESSION,1]);w('',b(c)[...,::-1]);w('_n',b(np.stack([nr[...,0],-nr[...,1],nr[...,2]],-1)*.5+.5)[...,::-1]);w('_spec',np.dstack([b(ao),b(ro),b(0*ro)]));cv.imwrite(str(O/f'{n}_h.png'),np.uint16(np.clip(h,0,1)*65535))
    return f'{n}: {k}, {N/1828.8:.2f} texels/mm, roughness {ro.mean():.2f}'
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as P
    with P(3) as p:
        for r in p.map(both,sys.argv[1:] or [*SET,*OUT]):print(r,flush=True)
