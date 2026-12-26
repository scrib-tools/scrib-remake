"""export.py BATCH|NAME... [--check] : the finished models in the files each game reads, in out/games/<game>/. Needs what prep.py, shade.py and paint.py left; no game, no Blender.

openmw-pbr  OpenMW with Wareya's PBR shaders: _n or _nh (normals, height in alpha), _spec red metal, green roughness, blue shade
openmw      OpenMW as it is: shade in the colour, _spec = shine colour with its sharpness in alpha
mge-xe      Morrowind's own engine with MGE XE: shade in the colour, far levels inside the model
Normals point as DirectX has them (green down). NAME_dist.nif is OpenMW's far model. Every model carries a simple shape to bump into."""
import json,re,sys,time
from pathlib import Path
R=Path(__file__).resolve().parent.parent;sys.path[:0]=[str(R/'pipe')];import numpy as np,cv2 as cv,nif,dds,far
OUT=R/'out/games';GAMES=('openmw-pbr','openmw','mge-xe');M=nif.M
LEVELS=(.004,.015)   # how far a far level may leave the shape, as a share of the model's size: most prop outlines keep their look (tried on ten models)
PIXEL=1440/(2*np.tan(np.radians(30)))   # a level is used from where its error is one pixel: 1440 lines, 60 degrees high
SHOWS=7.             # mean difference of a pixel from which a level counts as seen to change
LAST=7500.           # game units: MGE XE takes the level that holds 8192 (NifConverter.cpp:436), so the last one starts before that
SHADE=.6             # how much of the soft shade goes into the colour where a game has no place for it
POM=.04              # OpenMW's depth of a height map, in widths of the sheet (parallax.glsl:4)
LIVE=json.loads((R/'data/live.json').read_text())
def gone(k):
    "What a model would lose in the game if ours took its place, or None."
    return LIVE['lost'].get(k)
def tex(n):
    s=nif.new('NiSourceTexture',file=f'textures\\remake\\{n}.dds',mip=1);return nif.new('NiTexturingProperty',maps=[dict(tex=s)]+[None]*6)
def shape(m,name,props=(),**k):
    if max(len(m['v']),len(m['f']))>65535:raise ValueError(f'{name}: more than 65,535 corners or triangles in one shape')
    d=dict(v=(m['v']/M).astype('<f4'),n=None if not props else m['n'].astype('<f4'),uv=None if not props else np.stack([m['uv'][:,0],1-m['uv'][:,1]],1).astype('<f4')[None],f=m['f']);return nif.new('NiTriShape',name=name,flags=4,props=list(props),data=nif.new('NiTriShapeData',mesh=d),**k)
def looks(k):return [tex(k),nif.new('NiMaterialProperty',flags=1,shine=0.)]
def solid(m,name):
    "The shape to bump into: at most about 300 triangles, no small pieces, no sheet."
    d=np.linalg.norm(np.ptp(m['v'],0));q=dict(m,uv=np.zeros((len(m['v']),2)));q,_=far.fewer(q,min(.03*d,.02+.004*d),least=60);return nif.new('RootCollisionNode',flags=3,kids=[shape(q,name)])
def differs(m,q,C,S):
    "How far two levels look apart at S pixels: mean difference of a pixel (0..255), the worst of six sides."
    import core
    box=(m['v'].min(0),m['v'].max(0));o=0.
    for d in((0,-1,.3),(0,1,.3),(-1,0,.3),(1,0,.3),(-.3,-.4,1),(.3,.4,-1)):
        a,b=[cv.GaussianBlur(core.look(x,S=S,d=d,color=C,box=box),(0,0),.7).astype('f') for x in(m,q)];on=(np.abs(a-58).max(2)>3)|(np.abs(b-58).max(2)>3);o=max(o,float(np.abs(a-b)[on].mean()))
    return o
def levels(m,C):
    "Far levels: [(mesh, metres from which it may be used)]. Each is looked at in the size it has on the screen from there; what shows is taken back."
    d=float(np.linalg.norm(np.ptp(m['v'],0)));o=[(m,0.)]
    for e in LEVELS:
        c=cv.resize(C,(256,256) if e>.01 else (1024,1024),interpolation=cv.INTER_AREA).astype('f');S=min(128,int(1/e))
        for f in(1.,.6,.36,.2,.1):
            q,_=far.fewer(m,e*f*d,small=True)
            if differs(m,q,c,S)<SHOWS:break
        else:continue
        if len(q['f'])<.8*len(o[-1][0]['f']):o.append((q,e*d*PIXEL))
    return o
def models(k,m,L):
    "File (without .nif) -> root, for each game."
    c=[] if k in LIVE['nobump'] else [solid(m,k+' solid')];x=[nif.new('NiStringExtraData',size=7,text='NCO')] if k in LIVE['nobump'] else [None];root=lambda kids:nif.new('NiNode',name=k,flags=12,extra=x[0],kids=kids);o=dict(openmw={'':root([shape(m,k,looks(k))]+c)},mge={})
    if len(L)>1:o['openmw']['_dist']=nif.new('NiNode',name=k,flags=12,kids=[shape(L[-1][0],k,looks(k))])
    p=looks(k)
    if len(L)>1 and not k.startswith('w_'): # what is held in the hand stays one plain shape
        a=[s/M for _,s in L];a[-1]=min(a[-1],LAST);a=np.minimum.accumulate(a[::-1])[::-1];v=m['v']/M;body=nif.new('NiLODNode',name=k+' levels',flags=12,centre=(v.min(0)+v.max(0))/2,ranges=np.array([[s,e] for s,e in zip(a,[*a[1:],1e6])],'f4'),kids=[shape(q,f'{k} level {i}',p) for i,(q,_) in enumerate(L)])
    else:body=shape(m,k,p)
    o['mge']['']=root([body]+c);return o
def height(N,on,px,times):
    "Height of every texel out of its normals, as the shaders want it: .5 is the surface. px = texels to a millimetre is not needed: slopes are in texels already."
    v=N.astype('f4')/127.5-1;z=np.maximum(v[...,2],.2);gx=np.where(on,-v[...,0]/z,0);gy=np.where(on,-v[...,1]/z,0);S=len(N);w=2*np.pi*np.fft.fftfreq(S)[:,None];u=2*np.pi*np.fft.rfftfreq(S)[None];q=u*u+w*w;q[0,0]=1;h=np.fft.irfft2((-1j*u*np.fft.rfft2(gx)-1j*w*np.fft.rfft2(gy))/q*(1-np.exp(-q*12.**2)),(S,S));return np.clip(.5+times*h/S/POM,0,1)
def sheets(k,on,ao,relief=0):
    "File (without .dds) -> (picture, kind, how) for each game."
    T=R/'out/textures/remake';rd=lambda s:cv.imread(str(T/f'{k}{s}.png'))[:,:,::-1];c,n,s=rd(''),rd('_n'),rd('_spec');lin=(c/255.)**2.2;met,rough,sh=s[...,0]/255,s[...,1]/255,s[...,2]/255
    f=1-SHADE*(1-sh);f=np.minimum(f/f[on].mean(),1.15);cs=np.uint8(255*np.clip(lin*f[...,None],0,1)**(1/2.2)+.5)
    # shine of the plain shaders: Blinn-Phong with the strength that keeps its light the same for every roughness, (n+8)/8 (Real-Time Rendering, 4th ed., 9.8)
    p=np.clip(2/np.maximum(rough,.06)**4-2,1,255);F=.04+(lin-.04)*met[...,None];g=np.dstack([np.clip(F*((p+8)/8*sh)[...,None],0,1),p/255]);g=np.uint8(255*g+.5)
    if relief:nn=(f'{k}_nh',(np.dstack([n,np.uint8(255*height(n,on,0,relief)+.5)]),'BC3','normal'))
    else:nn=(f'{k}_n',(n,'BC5','normal'))
    a={nn[0]:nn[1]};return dict([('openmw-pbr',{k:(c,'BC1','colour'),**a,f'{k}_spec':(s,'BC1','data')}),('openmw',{k:(cs,'BC1','colour'),**a,f'{k}_spec':(g,'BC3','data')}),('mge-xe',{k:(cs,'BC1','colour')})])
def place(k):
    import core
    return (core.ORIG.get(k) or {}).get('model',f'x\\{k}.nif').replace('\\','/')[:-4].lower()
def one(a):
    k,c=a;t=time.time();A=R/'props'/k/'art'
    try:
        m=dict(np.load(A/'mesh.npz'));L=levels(m,cv.imread(str(R/f'out/textures/remake/{k}.png')));X=models(k,m,L);S=sheets(k,np.load(A/'Body_on.npy'),None,c.get('relief',0));p=place(k)
        for g in GAMES:
            for s in('','_dist'):(OUT/g/'meshes'/f'{p}{s}.nif').unlink(missing_ok=True)
            for s,r in X['mge' if g=='mge-xe' else 'openmw'].items():f=OUT/g/'meshes'/f'{p}{s}.nif';f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(nif.dump(r))
            for s in('_n','_nh','_spec'):(OUT/g/f'textures/remake/{k}{s}.dds').unlink(missing_ok=True)
        done={}
        for g in GAMES:
            for n,(x,kd,h) in S[g].items():
                f=OUT/g/f'textures/remake/{n}.dds';i=(n,id(x),kd)
                if i in done:f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(done[i])
                else:dds.write(f,x,kd,h);done[i]=f.read_bytes()
        return k,check(k,c),f"{k}: {' > '.join(str(len(q['f'])) for q,_ in L)} triangles, {time.time()-t:.1f}s"
    except Exception as e:return k,[f'{k}: {type(e).__name__} {e}'],''
def check(k,c):
    "Reads the written files back. Returns what is wrong with them."
    import core
    bad=[];w=lambda s:bad.append(f'{k}: {s}');p=place(k);e=core.ORIG[k];lo,hi=np.array(e['min']),np.array(e['max']);tol=np.maximum(.003,.02*(hi-lo));relief=c.get('relief',0)
    for g in GAMES:
        for s in('','_dist'):
            f=OUT/g/'meshes'/f'{p}{s}.nif'
            if not f.exists():
                if not s:w(f'{g}: no model')
                continue
            t=nif.load(f.read_bytes());Q=[(b,y) for b,y in nif.walk(t)];see=[(b,y) for b,y in Q if not any(q['type']=='RootCollisionNode' for q in y)];n=[len(b['data']['mesh']['f']) for b,_ in see];near=see[0][0]['data']['mesh'] if len(see)==1 else next(b['data']['mesh'] for b,y in see if len(b['data']['mesh']['f'])==max(n))
            if s and max(n)>.8*T0:w(f'{g}: the far model has {max(n)} of {T0} triangles')
            if not s:
                T0=max(n);v=near['v']*M
                if (np.abs(v.min(0)-lo)>tol).any() or (np.abs(v.max(0)-hi)>tol).any():w(f'{g}: size or place is off')
                if (k in LIVE['nobump'])==any(q['type']=='RootCollisionNode' for q in nif.order(t)):w(f'{g}: shape to bump into')
            for b,_ in see:
                x=b['data']['mesh'];l=np.linalg.norm(x['n'],axis=1);q=[m['tex']['file'] for r in b['props'] if r['type']=='NiTexturingProperty' for m in r['maps'] if m]
                if q!=[f'textures\\remake\\{k}.dds'] or not (OUT/g/q[0].replace('\\','/')).exists():w(f'{g}: names the wrong picture {q}')
                if not np.isfinite(x['v']).all() or (abs(l-1)>.02).mean()>.01 or x['uv'].min()<-.001 or x['uv'].max()>1.001 or x['f'].max()>=len(x['v']):w(f'{g}: broken corners')
            for z in nif.order(t):
                if z['type']=='NiLODNode':
                    r=z['ranges']
                    if len(r)!=len(z['kids']) or r[0,0]!=0 or (r[1:,0]!=r[:-1,1]).any() or not(r[-1,0]<8192<r[-1,1]) or (np.diff([len(b['data']['mesh']['f']) for b in z['kids']])>=0).any():w(f'{g}: levels')
        want={'':'BC1'} if g=='mge-xe' else {'':'BC1',('_nh' if relief else '_n'):('BC3' if relief else 'BC5'),'_spec':'BC1' if g=='openmw-pbr' else 'BC3'}
        for s in('','_n','_nh','_spec'):
            f=OUT/g/f'textures/remake/{k}{s}.dds'
            if (s in want)!=f.exists():w(f'{g}: {f.name} '+('is missing' if s in want else 'should not be there'))
            elif s in want:
                i=dds.info(f)
                if not i or i[3]!=want[s] or i[0]!=i[1] or i[2]!=int(np.log2(i[0]))+1:w(f'{g}: {f.name} is not whole: {i}')
    return bad
def main():
    import core;from concurrent.futures import ProcessPoolExecutor as Pool
    A=core.props();a=[x for x in sys.argv[1:] if x[0]!='-'];K=[k for k in A if k in a or A[k]['file'][:-3] in a];no=[k for k in K if gone(k)];K=[k for k in K if k not in no];bad=[]
    if not K and not no:sys.exit('nothing of that name')
    with Pool(core.many(len(K) or 1)) as P:
        for k,b,t in P.map(one,[(k,A[k]) for k in K]):bad+=b;print(t or b[0],flush=True)
    print(f'{len(K)} models for {len(GAMES)} games, {len(no)} left out because the original carries '+', '.join(sorted({x for k in no for x in gone(k)}) or ['nothing'])+f', {len(bad)} faults');print('\n'.join(bad[:40]));sys.exit(bool(bad))
if __name__=='__main__':main()
