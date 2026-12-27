"""dry.py [NAME...]: shapes only, no Blender: triangle counts, box against the original, one grey picture of all. Several at once."""
import sys,time,io,contextlib,cv2 as cv,numpy as np
from concurrent.futures import ProcessPoolExecutor as Pool
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core,fit
A=core.props()
def one(k):
    try:
        with contextlib.redirect_stdout(io.StringIO()):ns=core.load(k,A[k])
        m=core.mesh(ns);o=core.ORIG.get(k);v=m['v'];off=np.concatenate([(v.min(0)-o['min'])*1000,(v.max(0)-o['max'])*1000]).round().astype(int).tolist();e=v.max(0)-v.min(0);d=(-.25,-.45,1) if e[2]<.25*max(e[:2]) else (-.5,-1,.45);d=A[k].get('eye',d);p=core.look(m,S=330,d=d);bad=int(((p[...,2]>1.7*p[...,1]+20)).sum());cv.putText(p,f'{k} {len(m["f"])}',(4,14),0,.4,(255,255,255),1)
        return p,f'{k} {len(m["f"])} tris (was {o["triangles"]}) off {off}'+(f' INSIDE OUT {bad}' if bad>25 else '')+(' OFF' if fit.of(k,v,o) else '')
    except Exception as x:
        import traceback;return np.zeros((330,330,3),'u1'),f'{k} FAILED {traceback.format_exc()[-400:]}'
if __name__=='__main__':
    W=[k for k in A if not sys.argv[1:] or any(a in k or a==A[k]['file'][:-3] for a in sys.argv[1:])]
    with Pool(core.many(len(W))) as P:R=list(P.map(one,W))
    r=[a for a,_ in R];print('\n'.join(b for _,b in R));c=min(8,len(r));r+=[np.zeros_like(r[0])]*(-len(r)%c);cv.imwrite(str(core.R/'work/dry.jpg'),np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
