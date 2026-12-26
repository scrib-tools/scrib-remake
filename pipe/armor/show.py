"""Public pictures of a finished piece, like those of the props (pipe/photo.py), and one of the bend test: pics/NAME*.webp."""
import json,sys
import numpy as np,cv2 as cv,folders
from concurrent.futures import ProcessPoolExecutor as Pool
sys.path[:0]=[str(folders.ROOT/'pipe'),str(folders.SRC)];import core,levels
J=levels.J;K=J['name'];OUT=folders.ROOT/'pics'
def job(what):
    if what=='photo':import photo;core.ORIG[K]=dict(min=J['box'][0],max=J['box'][1],triangles=J['triangles'],model=J['original']);return photo.one((K,OUT))
    import bend;r,i=bend.one(what);return i
def main():
    P=('bow','twist','side','stride')
    with Pool(5) as p:o=list(p.map(job,('photo',*P)))
    I=np.vstack([np.hstack(o[1:3]),np.hstack(o[3:5])]);(OUT/f'{K}_bend.webp').write_bytes(cv.imencode('.webp',cv.resize(I,None,fx=.6,fy=.6,interpolation=cv.INTER_AREA),[cv.IMWRITE_WEBP_QUALITY,80])[1].tobytes());print(o[0],sorted(f.name for f in OUT.glob(K+'*')))
if __name__=='__main__':main()
