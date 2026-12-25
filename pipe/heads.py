"""heads.py FAMILY|NAME... : close coloured pictures of the interesting end of weapons, no Blender, work/heads.jpg. NAME:y0:y1 picks the stretch."""
import sys,cv2 as cv,numpy as np
from concurrent.futures import ProcessPoolExecutor as Pool
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
A=core.props()
def one(a):
    k,*r=a.split(':');m=dict(np.load(core.R/'props'/k/'art/mesh.npz'));t=cv.imread(str(core.R/f'out/textures/remake/{k}.png')).astype('f');v=m['v'];y1=float(r[1])/1000 if r else v[:,1].max();e=np.ptp(v,0);y0=float(r[0])/1000 if r else y1-max(1.4*e[0],.16*e[1])
    f=m['f'];c=v[f].mean(1)[:,1];m['f']=f[(c>y0-.1*(y1-y0))&(c<y1+.1*(y1-y0))];lo,hi=v.min(0),v.max(0);w=v[(v[:,1]>=y0-.02)&(v[:,1]<=y1+.02)];lo=w.min(0);hi=w.max(0);lo[1],hi[1]=y0,y1
    p=core.look(m,S=560,d=(-.35,-.25,1),color=t,box=(lo,hi));cv.putText(p,a,(4,14),0,.45,(255,255,255),1);return p
if __name__=='__main__':
    W=[b for a in sys.argv[1:] for b in ([k for k in A if A[k]['file'][:-3]==a] or [a])]
    with Pool(core.many(len(W))) as P:r=list(P.map(one,W))
    c=min(5,len(r));r+=[np.zeros_like(r[0])]*(-len(r)%c);cv.imwrite(str(core.R/'work/heads.jpg'),np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]),[1,90])
