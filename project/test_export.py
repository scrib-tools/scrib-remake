"""Tests of the .nif writer, the far levels and the .dds writer; needs neither the game nor the kit. The two sums belong to files that Greatness7's Rust library (github.com/Greatness7/tes3, e61ad14) read and wrote again with the same bytes."""
import hashlib,sys,tempfile
from pathlib import Path
R=Path(__file__).resolve().parent.parent;sys.path[:0]=[str(R/'pipe')];import numpy as np,nif,far,dds
def ball(n=24):
    a,b=np.meshgrid(np.arange(n+1)/n,np.arange(n//2+1)/(n//2));v=np.stack([np.cos(a*2*np.pi)*np.sin(b*np.pi),np.sin(a*2*np.pi)*np.sin(b*np.pi),-np.cos(b*np.pi)],-1).reshape(-1,3).round(6);w=n+1;f=np.array([t for i in range(n//2) for j in range(n) for t in((i*w+j,i*w+j+1,i*w+w+j+1),(i*w+j,i*w+w+j+1,i*w+w+j))]);return dict(v=v,n=v,uv=np.stack([a,b],-1).reshape(-1,2),f=f)
def plain():
    m=dict(v=np.array([[0,0,0],[8,0,0],[0,8,0],[0,0,8.]],'f4'),n=np.eye(4,3,dtype='f4'),uv=np.zeros((1,4,2),'f4'),f=np.array([[0,2,1],[0,1,3],[0,3,2],[1,2,3]]));t=nif.new('NiTexturingProperty',maps=[dict(tex=nif.new('NiSourceTexture',file='textures\\remake\\a.dds',mip=1))]+[None]*6);s=lambda n:nif.new('NiTriShape',name=n,flags=4,props=[t,nif.new('NiMaterialProperty',flags=1,shine=0.)],data=nif.new('NiTriShapeData',mesh=m));return m,s
def levels():
    m,s=plain();return nif.new('NiNode',name='a',flags=12,extra=nif.new('NiStringExtraData',size=7,text='NCO'),kids=[nif.new('NiLODNode',name='l',flags=12,centre=(1,2,3),ranges=np.array([[0,100],[100,1e6]],'f4'),kids=[s('near'),s('far')]),nif.new('RootCollisionNode',flags=3,kids=[nif.new('NiTriShape',name='c',flags=4,data=nif.new('NiTriShapeData',mesh=dict(m,n=None,uv=None)))])])
def skinned():
    m,s=plain();b=[nif.new('NiNode',name=n,flags=4) for n in('Bip01 Spine','Bip01 Neck')];r=nif.new('NiNode',name='Bip01',flags=12);x=s('Tri Chest 0');q=lambda i:dict(r=np.eye(3),t=(0,0,0),s=1.,centre=(0,0,0),radius=9.,i=np.array(i),w=np.full(len(i),1.));x['skin']=nif.new('NiSkinInstance',root=r,bones=b,data=nif.new('NiSkinData',bones=[q([0,1]),q([2,3])]));r['kids']=b+[x];return r
if __name__=='__main__':
    for t,h in((levels(),'b5f4d870d187cca1ae840f02a34a1d0493c5050bc82107678f0eb349d05c5a91'),(skinned(),'8bf94495d73cb514135636dcf3a3f324cf85e262fa0ef734c82d4bc1acf3bc06')):
        b=nif.dump(t)
        if '--write' in sys.argv:Path(sys.argv[-1],h+'.nif').write_bytes(b);print(h,hashlib.sha256(b).hexdigest());continue
        assert hashlib.sha256(b).hexdigest()==h,h;assert nif.dump(nif.load(b))==b
    m=ball();q,e=far.fewer(m,.05);assert len(q['f'])<.5*len(m['f']) and e<=.05 and (np.abs(np.linalg.norm(q['v'],axis=1)-1)<1e-4).all() and np.abs(np.ptp(q['v'],0)-2).max()<.1
    a=np.random.default_rng(1).integers(0,255,(64,32,4)).astype('u1')
    with tempfile.TemporaryDirectory() as d:
        for k in('BC1','BC3','BC5'):p=Path(d)/'a.dds';dds.write(p,a,k);assert dds.info(p)==(32,64,7,k)
        from PIL import Image
        f=np.zeros((16,16,3),'u1')+np.array([200,90,30],'u1');dds.write(p,f,'BC1','colour');assert np.abs(np.array(Image.open(p).convert('RGB')).astype(int)-f).max()<9
    print('export: ok')
