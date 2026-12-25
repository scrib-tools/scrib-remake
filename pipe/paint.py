"""paint.py [NAME...]: paints props whose shape is written by prep.py; leaves the game's files in out/ (base colour, _n with DirectX green, _spec with R metal, G roughness, B occlusion)."""
import sys,os,json,time,types,functools,numpy as np,cv2 as cv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent));import core
sys.path.insert(0,str(core.KIT));OUT=core.R/'out';A=core.props()
def one(k):
    t=time.time();c=A[k];d=core.R/'props'/k;os.chdir(d);ns={'__name__':'painter'}
    for f in (core.KIT/'painter.py',core.R/'pipe/finish.py',*[q for q in [core.R/'pipe/more'/c['file']] if q.exists()]):exec(compile(f.read_text(encoding='utf8'),f.name,'exec'),ns)
    on=np.load('art/Body_on.npy');pl=np.load('art/Body_place.npy');lo=float(pl[on][:,2].min())
    if not Path('art/Body_ao.npy').exists():np.save('art/Body_ao.npy',np.where(on,1.,0).astype('f2'));print('NO SHADE BAKED for',k,'(dry)')
    np.save('art/Body_near.npy',on);P0=ns['Piece'].__init__
    def init(s,*a):P0(s,*a);s.floor=lo;s.tall=float(pl[on][:,2].max())-lo
    ns['Piece'].__init__=init;own={}
    for q,v in c['fin'].items():v=dict(v);fn=v.pop('fn');v={('boards_' if x=='boards' else x):y for x,y in v.items()};own[q]=functools.partial(ns[fn],**v)
    def write(root,name,c_,r,m,h,ao,depth=7.,slope=None,**_):
        w=on&(m<.5) # what is not metal keeps the original's mean colour, a little deeper: the shine of real surfaces makes them paler
        if w.sum()>.55*on.sum():
            import tones
            u=c_[w].mean(0);O=np.asarray(tones.old(k),'f');S_=float(__import__('os').environ.get('SHEEN','0'));tl=np.power(np.maximum(O,1)/255,2.2).mean();O=.9*O if not S_ else O*(max(tl-S_,.55*tl)/tl)**(1/2.2);g=np.clip(O/np.maximum(u,1),.55 if S_ else .72,1.12);g=np.full(3,g.mean(),'f') if c.get('lum') else g;g=np.ones(3,'f') if c.get('own') else g;z=c_*g;l=z[w].mean();y=z.mean(2,keepdims=True);y2=l*(np.maximum(y,.5)/l)**1.18;c_=np.where(w[...,None],(z+(z-y)*.10)*y2/np.maximum(y,.5),c_)
        s=OUT/'textures/remake';s.mkdir(parents=True,exist_ok=True);dy,dx=np.gradient(cv.GaussianBlur(h.astype('f'),(0,0),.62));N=np.dstack([-dx*depth+slope[...,0],-(dy*depth+slope[...,1]),np.ones_like(dx)]);N/=np.linalg.norm(N,axis=2,keepdims=True);b=lambda a:np.uint8(np.rint(255*np.clip(a,0,1)))
        cv.imwrite(str(s/f'{k}.png'),np.uint8(np.clip(c_,0,255))[:,:,::-1]);cv.imwrite(str(s/f'{k}_n.png'),np.uint8(np.rint(127.5+127.5*N))[:,:,::-1]);cv.imwrite(str(s/f'{k}_spec.png'),np.dstack([b(ao),b(r),b(m)])) # stored BGR: B ao, G rough, R metal
        L=c_[on].mean(0);print(k,'painted, mean colour',L.round().tolist(),'rough %.2f'%r[on].mean(),'%.1fs'%(time.time()-t),flush=True)
    ns['write_set']=write;ns['see_through']=ns['lit']=lambda *a:None;ns['sheet']('Body',[1],own)
def safe(k):
    import io,contextlib,traceback
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b):one(k)
        return next(l for l in b.getvalue().splitlines() if 'mean colour' in l)
    except Exception:return f'{k} FAILED '+traceback.format_exc()[-500:]
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as Pool
    a=sys.argv[1:];W=[k for k in A if not a or k in a or A[k]['file'][:-3] in a];W.sort(key=lambda k:-A[k].get('size',1024))
    with Pool(min(4,core.many(len(W)))) as P:R=list(P.map(safe,W));print('\n'.join(R));sys.exit(any('FAILED' in r for r in R))
