"""overview.py FAMILY...: all props of a family on one picture, old beside new in the same light, compare/FAMILY_all.jpg."""
import sys,cv2 as cv,numpy as np
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
A=core.props()
for f in sys.argv[1:]:
    r=[]
    for k in [k for k in A if A[k]['file'][:-3]==f]:
        d=core.R/'props'/k
        if not (d/'new0.png').exists():continue
        n=len(np.load(d/'art/mesh.npz')['f']);t=np.hstack([cv.resize(cv.imread(str(d/f'{w}0.png')),(320,320),interpolation=cv.INTER_AREA) for w in('old','new')]);cv.putText(t,f'{k}: {core.ORIG[k]["triangles"]} to {n} triangles',(6,16),0,.42,(240,240,240),1,cv.LINE_AA);t[:,-3:]=20;r.append(t)
    if r:
        r+=[np.zeros_like(r[0])]*(-len(r)%4);cv.imwrite(str(core.R/f'compare/{f}_all.jpg'),np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]),[1,88]);print('compare',f'{f}_all.jpg')
