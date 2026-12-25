"""close.py OUT NAME[:x0,y0,z0,x1,y1,z1]...: close coloured pictures without Blender, box in metres, work/OUT.jpg."""
import sys;sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent))
import core,cv2 as cv,numpy as np
R=[]
for a in sys.argv[2:]:
    k,_,b=a.partition(':');m=dict(np.load(core.R/'props'/k/'art/mesh.npz'));t=cv.imread(str(core.R/f'out/textures/remake/{k}.png')).astype('f');b=np.array(b.split(','),float).reshape(2,3) if b else None;R.append(core.look(m,S=560,color=t,box=None if b is None else (b[0],b[1])))
R+=[np.zeros_like(R[0])]*(-len(R)%min(4,len(R)));c=min(4,len(R));cv.imwrite(str(core.R/f'work/{sys.argv[1]}.jpg'),np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
