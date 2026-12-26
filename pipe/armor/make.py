"""make.py PIECE draft|full|levels|bend|games|pictures|pack [size] : one piece of armour, from its pattern to finished files. draft: half-size pattern, small sheet, a minute. full: what is handed in.
Order: pattern (hides laid flat) -> shape (one light shell and the parts that stand off it) -> paint -> levels and weights -> bend test -> files for the games -> pictures -> zips."""
import hashlib,importlib,json,os,subprocess as sp,sys,time
from pathlib import Path
if __name__=='__main__':os.environ['ARMOR_PIECE']=sys.argv[1];os.environ['CUIRASS_FULL']='0' if 'draft' in sys.argv else '1' # the painter takes the hides at the size the mesh was made with
import numpy as np,cv2 as cv,folders
sys.path[:0]=[str(folders.ROOT/'pipe'),str(folders.SRC),str(folders.ROOT/'pipe/armor')];import core,fast
W=folders.WORK;J=json.loads((folders.SRC/'piece.json').read_text(encoding='utf8'));K=J['name'];OUT=folders.ROOT/'out';ART=folders.ROOT/'props'/K/'art'
core.ORIG[K]=dict(min=J['box'][0],max=J['box'][1],triangles=J['triangles'],model=J['original'])
def cfg(size,full):return dict(fn='armor',file=str(folders.SRC/'shape.py'),size=size,gap=max(4,size//400),own=1,share=J['share'],p=dict(lod=0,full=full),density=J['density'])
def body():
    if not (W/'form.npz').exists():import body as b;b.make()
def build(size,full):
    body();ns=core.load(K,cfg(size,full));m=fast.mesh(ns,62.);import collections;n=collections.Counter()
    for q,s in zip(ns['F'],ns['S']):n[ns['isl'][s]['kind'] if s in ns['isl'] else str(s)]+=len(q)-2
    return ns,m,n
def dummy(low=128):
    "The body under it, as a tailor's dummy: for the shade and the pictures, never part of the model."
    Z=np.load(W/'form.npz');import body as form;A=np.arange(0,361,5);I=[i for i,v in enumerate(form.VS) if v<low][::2];a=np.radians(A);P=[]
    for i in I:v=form.VS[i];p=np.radians(max(0,(v-20)/2.2));r=Z['R'][i][A%360]-1.5;P.append(np.stack([np.sin(a)*np.cos(p)*r+form.CX,-np.cos(a)*np.cos(p)*r,min(v,20)+np.sin(p)*r],1))
    P=np.array(P)/1000;gu=np.gradient(np.concatenate([P[:,-3:-1],P,P[:,1:3]],1),axis=1)[:,2:-2];N=np.cross(gu,np.gradient(P,axis=0)).reshape(-1,3);N/=np.maximum(1e-9,np.linalg.norm(N,axis=1,keepdims=True));w=len(A);f=np.array([q for i in range(len(P)-1) for j in range(w-1) for q in((i*w+j,i*w+j+1,i*w+w+j+1),(i*w+j,i*w+w+j+1,i*w+w+j))]);return dict(v=P.reshape(-1,3),n=N,f=f,uv=np.full((len(N),2),.5))
def occlusion(m,pl,di,on,step=2):
    import photo;c=np.concatenate([photo.cloud(m,1500000),photo.cloud(dummy(),300000)]);o=(c.min(0)+c.max(0))/2;h=np.linalg.norm(np.ptp(c,0))/2*1.03;N=620;P=pl[::step,::step][on[::step,::step]]/1000;n=di[::step,::step][on[::step,::step]];A=np.zeros(len(P),'f');Q=np.zeros(len(P),'f')
    for i in range(46):
        z=1-2*(i+.5)/46;q=i*2.39996;s=np.sqrt(1-z*z);d=np.array([s*np.cos(q),s*np.sin(q),z]);r=photo.unit(np.cross([.01,.02,1.],d));u=np.cross(d,r);f=lambda a,j=0.:((a@r/h+1)*N/2+j).astype(int).clip(0,N-1)+N*((a@u/h+1)*N/2+j).astype(int).clip(0,N-1);b=np.full(N*N,-1e9);np.maximum.at(b,f(c-o),(c-o)@d);w=np.maximum(0,n@d).astype('f');X=P-o+n*.0022;A+=w*(X@d>b[f(X)]-.0016);Q+=w
    a=np.ones((pl.shape[0]//step,)*2,'f');k=on[::step,::step];a[k]=A/np.maximum(Q,1e-4);kk=cv.GaussianBlur(k.astype('f'),(0,0),1.);a=np.where(k,cv.GaussianBlur(a*k,(0,0),1.)/np.maximum(kk,1e-3),1.);return cv.resize(a.astype('f'),on.shape[::-1],interpolation=cv.INTER_LINEAR)
def paint_(m,size,full):
    import paint,dye,vanilla;vanilla.pictures(J['original'],K);pl,di,on=core.raster(m,size);ART.mkdir(parents=True,exist_ok=True)
    for n,x in(('place',pl),('dir',di.astype('f2')),('on',on)):np.save(ART/f'Body_{n}.npy',x)
    np.savez(ART/'mesh.npz',**m);key=hashlib.md5(np.round(m['v'],5).tobytes()+np.round(m['uv'],5).tobytes()+str(size).encode()).hexdigest();f=ART/'ao.key'
    if not((ART/'Body_ao.npy').exists() and f.exists() and f.read_text()==key):np.save(ART/'Body_ao.npy',occlusion(m,pl,di,on,2 if size>2048 else 1).astype('f2'));f.write_text(key)
    paint.A[K]=dict(cfg(size,full),fin=dye.FIN);paint.one(K);print('sheet %.0f %% used'%(100*on.mean()))
def parts(m,ns):
    "Name of the part of every triangle: the island's key up to its last mark, so all sides of a pouch are one part."
    V=np.array(ns['V'])/1000;T=[];N=[];s=0
    for q,key in zip(ns['F'],ns['S']):
        for j in range(1,len(q)-1):T.append((q[0],q[j],q[j+1]));N.append(key)
    T=np.array(T);A=np.linalg.norm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]),axis=1)>1e-12;N=[n for n,k in zip(N,A) if k];kind=[ns['isl'][n]['kind'] for n in N];return N,kind
def main():
    mode=sys.argv[2];size=int(sys.argv[3]) if len(sys.argv)>3 else (1024 if mode=='draft' else J['size']);full=mode!='draft';t=time.time()
    if mode in('draft','full'):
        body();c=W/('canvas.npz' if full else 'draft.npz')
        if not c.exists() or c.stat().st_mtime<(folders.SRC/'pattern.py').stat().st_mtime:sp.run([sys.executable,'-W','ignore',str(folders.SRC/'pattern.py')],env=dict(os.environ,PQ='3' if full else '1.5',PYTHONPATH=str(folders.ROOT/'pipe/armor')),check=True)
        ns,m,n=build(size,full);N,kind=parts(m,ns);print(len(m['f']),'triangles',dict(n.most_common()));np.savez(W/'mesh.npz',**m);(W/'parts.json').write_text(json.dumps([N,kind]));paint_(m,size,full);print('%.0f s'%(time.time()-t))
        C=cv.imread(str(OUT/f'textures/remake/{K}.png')).astype('f');box=(np.array(J['box'][0]),np.array(J['box'][1])+[0,0,.01]);cv.imwrite(str(W/'look.jpg'),np.hstack([fast.look(m,S=760,d=d,box=box,color=C) for d in((0,-1,.12),(0,1,.12),(-1,-.6,.25))]))
    elif mode=='levels':import levels,skin;levels.main();skin.main()
    elif mode=='bend':import bend;bend.main()
    elif mode=='games':import give;sys.exit(give.main())
    elif mode=='pack':import bundle;sys.exit(bundle.main())
    elif mode=='pictures':import show;show.main()
if __name__=='__main__':main()
