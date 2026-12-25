"""beside.py NAME...: old beside new, two cameras and a close look, one picture per prop in compare/."""
import sys,cv2 as cv,numpy as np
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
C=core.R/'compare';C.mkdir(exist_ok=True)
for k in sys.argv[1:]:
    d=core.R/'props'/k;n=len(np.load(d/'art/mesh.npz')['f']);r=[]
    for f,s in(('old0',f'Morrowind, {core.ORIG[k]["triangles"]} triangles'),('new0',f'remade, {n} triangles'),('old1',''),('new1',''),('new2','close')):
        a=cv.resize(cv.imread(str(d/f'{f}.png')),(560,560),interpolation=cv.INTER_AREA);cv.putText(a,s,(12,26),0,.6,(235,235,235),1,cv.LINE_AA);r.append(a)
    cv.imwrite(str(C/f'{k}.jpg'),np.hstack(r),[1,90]);print('compare',C/f'{k}.jpg')
