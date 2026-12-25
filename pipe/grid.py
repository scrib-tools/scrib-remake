"""grid.py OUT SIZE COLS [-NAME...|+NAME...|LISTFILE:a:b]: originals (plain NAME) and remakes (+NAME) in one grid, work/OUT.jpg, up to 6 at once."""
import sys,cv2 as cv,numpy as np
from concurrent.futures import ProcessPoolExecutor as Pool
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core,origs
D=(-.5,-1,.62)
def one(a):
    k,S=a;n=k.lstrip('+')
    try:
        o=core.ORIG[n];b=(np.array(o['min']),np.array(o['max']))
        if k[0]=='+':m=dict(np.load(core.R/f'props/{n}/art/mesh.npz'));t=cv.imread(str(core.R/f'out/textures/remake/{n}.png')).astype('f');p=core.look(m,S=S,d=D,color=t,box=b)
        else:p=origs.one(k,S,D,True)
    except Exception as x:p=np.zeros((S,S,3),'u1');print(k,x)
    cv.putText(p,k[-26:],(3,11),0,.36,(255,255,255),1);return p
if __name__=='__main__':
    o,S,c,*W=sys.argv[1:];S=int(S);c=int(c);L=[]
    for w in W:
        if ':' in w:f,a,b=w.rsplit(':',2);L+=[l.strip() for l in open(core.R/f'work/{f}')][int(a)-1:int(b)]
        else:L.append(w)
    with Pool(min(6,core.many(9)*2)) as P:r=list(P.map(one,[(k,S) for k in L]))
    r+=[np.zeros_like(r[0])]*(-len(r)%c);cv.imwrite(str(core.R/f'work/{o}.jpg'),np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]),[1,92])
