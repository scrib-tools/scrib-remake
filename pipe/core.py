"""Shape of one prop in plain Python: the tool's kit.py (its bpy-free half) with our own mesh, texture places and glb writer. Millimetres, the game's pivot, z up."""
import sys,os,json,types,struct,importlib.util,numpy as np,cv2 as cv
from pathlib import Path
R=Path(__file__).resolve().parent.parent;KIT=R/'tool/kit';sys.path[:0]=[str(R/'pylib'),str(KIT)]
import mapbox_earcut
_m=types.ModuleType('mathutils');_g=types.ModuleType('mathutils.geometry');_m.Vector=lambda t:np.array(t,float);_m.geometry=_g
def _tess(loops):
    P=np.array([[*q][:2] for l in loops for q in l],np.float64);e=np.cumsum([len(l) for l in loops]).astype(np.uint32);return mapbox_earcut.triangulate_float64(P,e).reshape(-1,3).tolist()
_g.tessellate_polygon=_tess;sys.modules.setdefault('mathutils',_m);sys.modules.setdefault('mathutils.geometry',_g)
_o=R/'morrowind/originals/models.json';ORIG=json.loads((_o if _o.exists() else R/'data/models.json').read_text()) # without the game only sizes are known: shapes build, paint does not
def props():
    P={}
    for f in sorted((R/'pipe/fam').glob('*.py')):
        g={'__name__':'props'};src=f.read_text(encoding='utf8');head=src.split('#SHAPES',1)[0];exec(compile(head,f.name,'exec'),g)
        for k,v in g['PROPS'].items():P[k]=dict(v,file=f.name)
    return P
def load(name,cfg):
    """Runs the family's shape; returns the kit's namespace with V, F, U, S filled and islands packed."""
    d=R/'props'/name;(d/'art').mkdir(parents=True,exist_ok=True);old=os.getcwd()
    (d/'model.json').write_text(json.dumps(dict(name=name,sheets={'Body':cfg.get('size',1024)},tolerance=[cfg.get('tol',.35)]*4,density=cfg.get('density',{}),share=cfg.get('share',[]),clear=['Body'] if cfg.get('clear') else [],glow={})))
    os.chdir(d)
    try:
        ns={'__name__':'shape'}
        for f in (KIT/'kit.py',R/'pipe/geo.py',R/'pipe/fam'/cfg['file']):exec(compile(f.read_text(encoding='utf8'),f.name,'exec'),ns)
        o=ORIG.get(name) or ORIG.get(cfg.get('like',''),{});ns['P']=types.SimpleNamespace(name=name,**cfg.get('p',{}));ns['BOX']=(np.array(o['min'])*1000,np.array(o['max'])*1000)
        ns['start'](0);ns[cfg['fn']]();ns['TABLE']=ns['pack'](gap=cfg.get('gap',4))
    finally:os.chdir(old)
    return ns
def mesh(ns,sharp=38.):
    """Triangles with split normals, one vertex per (corner, uv, normal)."""
    V=np.array(ns['V'])/1000;uv=np.array(ns['places'](ns['TABLE']));T=[];C=[];s=0
    for q in ns['F']:
        for j in range(1,len(q)-1):T.append((q[0],q[j],q[j+1]));C.append((s,s+j,s+j+1))
        s+=len(q)
    T=np.array(T);C=np.array(C);n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);A=np.linalg.norm(n,axis=1);ok=A>1e-12;T,C,n,A=T[ok],C[ok],n[ok],A[ok];f=n/A[:,None]
    who=[[] for _ in V]
    for i,t in enumerate(T):
        for a in t:who[a].append(i)
    N=np.zeros((len(T),3,3));cs=np.cos(np.radians(sharp))
    for i,t in enumerate(T):
        for c,a in enumerate(t):k=[j for j in who[a] if f[j]@f[i]>cs];w=(f[k]*A[k][:,None]).sum(0);N[i,c]=w/max(1e-12,np.linalg.norm(w))
    K=np.concatenate([V[T].reshape(-1,3),uv[C].reshape(-1,2),N.reshape(-1,3)],1);_,first,inv=np.unique(np.round(K,5),axis=0,return_index=True,return_inverse=True);K=K[first]
    return dict(v=K[:,:3],uv=K[:,3:5],n=K[:,5:]/np.maximum(1e-9,np.linalg.norm(K[:,5:],axis=1,keepdims=True)),f=inv.reshape(-1,3))
def raster(m,N):
    """Place (mm), direction and mask of every texel, from the mesh's own texture places."""
    pl=np.zeros((N,N,3),'f');di=np.zeros((N,N,3),'f');on=np.zeros((N,N),bool);X=m['uv']*[N,-N]+[0,N]-.5
    for t in m['f']:
        a,b,c=X[t];lo=np.maximum(0,np.floor(np.minimum(np.minimum(a,b),c)-1).astype(int));hi=np.minimum(N-1,np.ceil(np.maximum(np.maximum(a,b),c)+1).astype(int))
        d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d)<1e-9 or (hi<lo).any():continue
        y,x=np.mgrid[lo[1]:hi[1]+1,lo[0]:hi[0]+1];u=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/d;w=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/d;e=.75*np.array([np.linalg.norm(c-b),np.linalg.norm(c-a),np.linalg.norm(b-a)])/abs(d)
        k=(1-u-w>-e[0])&(u>-e[1])&(w>-e[2]);inside=(1-u-w>=0)&(u>=0)&(w>=0);s=np.s_[lo[1]:hi[1]+1,lo[0]:hi[0]+1];k&=inside|~on[s]
        if not k.any():continue
        B=np.stack([1-u-w,u,w],-1)[k];pl[s][k]=B@m['v'][t]*1000;di[s][k]=B@m['n'][t];on[s]|=k
    di/=np.maximum(1e-6,np.linalg.norm(di,axis=2,keepdims=True));return pl,di,on
def glb(m,path,tex,alpha=None,emissive=None):
    """One mesh, y up, base colour by relative URI (the game's importer reads nothing else)."""
    y=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1).astype('<f4');v=y(m['v']);n=y(m['n']);uv=np.stack([m['uv'][:,0],1-m['uv'][:,1]],1).astype('<f4');f=m['f'].astype('<u2' if len(v)<65535 else '<u4');b=b'';view=[];acc=[]
    for a,t,ty,tg in((v,5126,'VEC3',34962),(n,5126,'VEC3',34962),(uv,5126,'VEC2',34962),(f.reshape(-1),5123 if f.dtype==np.dtype('<u2') else 5125,'SCALAR',34963)):
        view.append(dict(buffer=0,byteOffset=len(b),byteLength=a.nbytes,target=tg));acc.append(dict(bufferView=len(view)-1,componentType=t,count=len(a),type=ty,**(dict(min=a.min(0).tolist(),max=a.max(0).tolist()) if len(acc)<1 else {})));b+=a.tobytes();b+=b'\0'*(-len(b)%4)
    mat=dict(name=Path(path).stem,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0.,roughnessFactor=1.))
    if alpha:mat.update(alphaMode=alpha)
    J=json.dumps(dict(asset=dict(version='2.0',generator='scrib-remake'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name=Path(path).stem,mesh=0)],meshes=[dict(primitives=[dict(attributes=dict(POSITION=0,NORMAL=1,TEXCOORD_0=2),indices=3,material=0)])],materials=[mat],textures=[dict(source=0,sampler=0)],samplers=[dict(wrapS=33071,wrapT=33071)],images=[dict(uri=tex)],accessors=acc,bufferViews=view,buffers=[dict(byteLength=len(b))])).encode();J+=b' '*(-len(J)%4)
    Path(path).parent.mkdir(parents=True,exist_ok=True);Path(path).write_bytes(struct.pack('<4sII',b'glTF',2,28+len(J)+len(b))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(b),b'BIN\0')+b)
def look(m,S=420,d=(-.5,-1,.45),color=None,box=None,cull=False):
    """Quick picture without Blender: orthographic, one sun, grey or with a painted sheet."""
    d=np.array(d,float);d/=np.linalg.norm(d);r=np.cross([0,0,1.],d);r/=np.linalg.norm(r);u=np.cross(d,r);v=m['v'];lo,hi=(box if box is not None else (v.min(0),v.max(0)));c=(np.array(lo)+hi)/2;s=S*.94/np.linalg.norm(np.array(hi)-lo);X=np.stack([(v-c)@r*s+S/2,S/2-(v-c)@u*s],1);Z=(v-c)@d;zb=np.full((S,S),-1e9);im=np.full((S,S,3),58,'f');L=np.array([-.45,-.55,.7]);L/=np.linalg.norm(L);F=np.array([.9,-.3,.25]);F/=np.linalg.norm(F)
    for t in m['f']:
        a,b,e=X[t];D=(b[0]-a[0])*(e[1]-a[1])-(b[1]-a[1])*(e[0]-a[0])
        if abs(D)<1e-9 or(cull and D>0):continue
        l=np.maximum(0,np.floor(X[t].min(0)).astype(int));h=np.minimum(S-1,np.ceil(X[t].max(0)).astype(int))
        if (h<l).any():continue
        y,x=np.mgrid[l[1]:h[1]+1,l[0]:h[0]+1];p=((x-a[0])*(e[1]-a[1])-(y-a[1])*(e[0]-a[0]))/D;q=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/D;k=(p>=-1e-6)&(q>=-1e-6)&(p+q<=1+1e-6);z=Z[t[0]]*(1-p-q)+Z[t[1]]*p+Z[t[2]]*q;w=np.s_[l[1]:h[1]+1,l[0]:h[0]+1];k&=z>zb[w]
        if not k.any():continue
        B=np.stack([1-p-q,p,q],-1)[k];n=B@m['n'][t];n/=np.maximum(1e-6,np.linalg.norm(n,axis=1,keepdims=True));zb[w][k]=z[k];back=D>0
        sh=.30+.75*np.clip(n@L,0,1)+.22*np.clip(n@F,0,1);base=np.array([170,172,175.])
        if color is not None:U=B@m['uv'][t];H=color.shape[0];base=color[np.clip(((1-U[:,1])*H).astype(int),0,H-1),np.clip((U[:,0]*H).astype(int),0,H-1)]*1.25
        im[w][k]=np.clip((base if not back else np.array([60,60,230.]))*sh[:,None],0,255)
    return np.uint8(im)
def many(n):
    "How many to run at once: few while a game runs, so its measurements stay true."
    import subprocess as sp
    busy=os.name=='nt' and 'bevyrrowind' in sp.run(['tasklist'],capture_output=True,text=True).stdout.lower()
    return min(2 if busy or (R/'work/SLOW').exists() else 6,os.cpu_count() or 2,max(1,n))
