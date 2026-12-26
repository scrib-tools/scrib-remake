"""Far levels of a finished piece, all on its one sheet, and the cloth split off as a file of its own. Leaves levels.npz: NAME_LEVEL_v/uv/n/f."""
import json,sys,time
from concurrent.futures import ProcessPoolExecutor as Pool
import numpy as np,folders
sys.path[:0]=[str(folders.ROOT/'pipe'),str(folders.ROOT/'project')];import far
W=folders.WORK;J=json.loads((folders.SRC/'piece.json').read_text(encoding='utf8'));LEVELS=(.003,.009,.022) # how far a far level may leave the shape, as a share of the piece's size
PIXEL=1440/(2*np.tan(np.radians(30)));SHOWS=9. # see project/export.py
def sub(m,k):
    "The triangles k as a mesh of their own."
    u,f=np.unique(m['f'][k],return_inverse=True);return dict(v=m['v'][u],uv=m['uv'][u],n=m['n'][u],f=f.reshape(-1,3))
def split():
    m=dict(np.load(W/'mesh.npz'));N,kind=json.loads((W/'parts.json').read_text());c=np.isin(kind,J['cloth']);assert len(c)==len(m['f']),'parts.json belongs to another mesh';return {'armor':sub(m,~c),'cloth':sub(m,c)} if c.any() else {'armor':m}
def level(a):
    m,e=a;import cv2 as cv,export,core;d=float(np.linalg.norm(np.ptp(m['v'],0)));C=cv.imread(str(folders.ROOT/f"out/textures/remake/{J['name']}.png"));C=cv.resize(C,(1024,1024) if e<.01 else (256,256),interpolation=cv.INTER_AREA).astype('f');S=min(160,int(1/e))
    for f in(1.,.6,.36,.2):
        q,_=far.fewer(m,e*f*d);s=export.differs(m,q,C,S)
        if s<SHOWS:break
    return q,s,f,e*d*PIXEL
def main():
    t=time.time();P=split();o={};jobs=[(k,i,m,e) for k,m in P.items() for i,e in enumerate(LEVELS,1)]
    with Pool(6) as pool:R=list(pool.map(level,[(m,e) for _,_,m,e in jobs]))
    for k,m in P.items():
        L=[(m,0.,1.,0.)]+[r for (j,_,_,_),r in zip(jobs,R) if j==k];print(k,' > '.join(f"{len(q['f'])}" for q,*_ in L),'triangles; differs',[round(float(s),1) for _,s,_,_ in L[1:]],'eased',[f for *_,f,_ in L[1:]],'from',[round(float(x),1) for *_,x in L[1:]],'m')
        for i,(q,*_) in enumerate(L):
            for a,x in q.items():o[f'{k}_{i}_{a}']=x
    np.savez(W/'levels.npz',**o);print('%.0f s'%(time.time()-t))
if __name__=='__main__':main()
