"""seen.py NAME...: quick coloured picture without Blender (painted sheet, one sun) next to the original's, work/seen.jpg."""
import sys,cv2 as cv,numpy as np
from concurrent.futures import ProcessPoolExecutor as Pool
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
A=core.props()
def long_(m,t,k,S=1500):
    "Things that lie along y: shown lying, tip to the right, seen a little from the side."
    v=m['v'];n=m['n'];r=lambda a:np.stack([a[:,1],-a[:,0],a[:,2]],1);p=core.look(dict(m,v=r(v),n=r(n)),S=S,d=(-.12,-.45,1),color=t);y=np.where((p!=58).any((1,2)))[0];return p[max(0,y[0]-16):y[-1]+4]
def one(k):
    m=dict(np.load(core.R/'props'/k/'art/mesh.npz'));t=cv.imread(str(core.R/f'out/textures/remake/{k}.png')).astype('f');e=np.ptp(m['v'],0);d=(-.25,-.45,1) if e[2]<.25*max(e[:2]) else (-.5,-1,.45);p=long_(m,t,k) if A[k].get('eye') else core.look(m,S=420,d=d,color=t);cv.putText(p,k,(4,14),0,.4,(255,255,255),1);return p
if __name__=='__main__':
    a=sys.argv[1:];W=[k for k in A if k in a or A[k]['file'][:-3] in a]
    with Pool(core.many(len(W))) as P:r=list(P.map(one,W))
    if A[W[0]].get('eye'):cv.imwrite(str(core.R/'work/seen.jpg'),np.vstack(r),[1,92]);print(np.vstack(r).shape);sys.exit()
    c=min(6,len(r));r+=[np.zeros_like(r[0])]*(-len(r)%c);cv.imwrite(str(core.R/'work/seen.jpg'),np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
