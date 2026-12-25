"""prep.py [NAME...]: shape, texture places and the .glb of each prop (plain Python). Next: shade.py in Blender, paint.py, shots.py in Blender."""
import sys,json,time,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent));import core
from concurrent.futures import ProcessPoolExecutor as Pool
A=core.props()
def one(k):
    t=time.time();c=A[k];ns=core.load(k,c);m=core.mesh(ns);d=core.R/'props'/k/'art';N=c.get('size',1024);pl,di,on=core.raster(m,N)
    np.save(d/'Body_place.npy',pl);np.save(d/'Body_dir.npy',di.astype('f2'));np.save(d/'Body_on.npy',on);(d/'Body_ao.npy').unlink(missing_ok=True);np.savez(d/'mesh.npz',**m)
    rel=core.ORIG.get(k,{}).get('model',f'x\\{k}.nif').replace('\\','/');core.glb(m,core.R/'out/meshes'/(rel[:-4]+'.glb'),'../'*rel.count('/')+f'../textures/remake/{k}.png',c.get('alpha'));print(k,len(m['f']),'tris, sheet %.0f %% used'%(100*on.mean()),'%.1fs'%(time.time()-t),flush=True)
if __name__=='__main__':
    W=[q for q in A if not sys.argv[1:] or q in sys.argv[1:] or A[q]['file'][:-3] in sys.argv[1:]]
    with Pool(core.many(len(W))) as P:list(P.map(one,W))
