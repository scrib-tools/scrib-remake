"""Writes .dds pictures with all their smaller sizes, in plain numpy: BC1 (colour), BC3 (colour and one more channel), BC5 (two channels, for normals)."""
import struct,numpy as np,cv2 as cv
def _blocks(a):
    h,w=a.shape[:2];a=np.pad(a,((0,-h%4),(0,-w%4))+((0,0),)*(a.ndim-2),mode='edge');h,w=a.shape[:2];return a.reshape(h//4,4,w//4,4,-1).transpose(0,2,1,3,4).reshape(-1,16,a.shape[2] if a.ndim>2 else 1).astype('f4')
def _565(c):q=np.rint(np.clip(c,0,255)*np.array([31,63,31],'f4')/255).astype(np.uint16);return q[:,0]<<11|q[:,1]<<5|q[:,2]
def _rgb(q):return np.stack([(q>>11&31)*255/31,(q>>5&63)*255/63,(q&31)*255/31],1).astype('f4')
def _bc1(a):
    "RGB blocks to 8 bytes each: ends on the main axis of the block's colours, then once the best ends for the chosen steps."
    B=_blocks(a[...,:3]);m=B.mean(1);D=B-m[:,None];C=np.einsum('nij,nik->njk',D,D);x=np.ptp(B,axis=1)+1e-3
    for _ in range(6):x=np.einsum('nij,nj->ni',C,x)+1e-6;x/=np.linalg.norm(x,axis=1,keepdims=True)
    t=np.einsum('nij,nj->ni',D,x);e0=m+x*t.max(1,keepdims=True);e1=m+x*t.min(1,keepdims=True);best=None
    for r in range(2):
        q0,q1=_565(e0),_565(e1);s=q0<q1;q0,q1=np.where(s,q1,q0),np.where(s,q0,q1);p0,p1=_rgb(q0),_rgb(q1);d=p0-p1;l=np.maximum((d*d).sum(1),1e-6);k=np.clip(np.rint(np.einsum('nij,nj->ni',B-p1[:,None],d)/l[:,None]*3),0,3);k[q0==q1]=3;w=k/3;err=((p1[:,None]+d[:,None]*w[...,None]-B)**2).sum((1,2))
        if best is None:best=[err,q0,q1,k]
        else:
            b=err<best[0]
            for i,v in enumerate((err,q0,q1,k)):best[i]=np.where(b[:,None] if v.ndim>1 else b,v,best[i])
        if r<1:
            u=1-w;aa,bb,ab=(w*w).sum(1),(u*u).sum(1),(w*u).sum(1);det=aa*bb-ab*ab;ok=det>1e-3;det=np.where(ok,det,1);A=np.einsum('ni,nij->nj',w,B);U=np.einsum('ni,nij->nj',u,B);e0=np.where(ok[:,None],(A*bb[:,None]-U*ab[:,None])/det[:,None],p0);e1=np.where(ok[:,None],(U*aa[:,None]-A*ab[:,None])/det[:,None],p1)
    code=np.array([1,3,2,0],np.uint32)[best[3].astype(int)];o=np.zeros(len(B),[('a','<u2'),('b','<u2'),('i','<u4')]);o['a'],o['b']=best[1],best[2];o['i']=(code<<(2*np.arange(16,dtype=np.uint32))).sum(1,dtype=np.uint32);return o
def _bc4(a):
    B=np.rint(_blocks(a)[:,:,0]);hi=B.max(1);lo=B.min(1);s=np.rint((B-lo[:,None])/np.maximum(hi-lo,1)[:,None]*7).astype(int);code=np.array([1,7,6,5,4,3,2,0],np.uint64)[s];code[hi==lo]=0;bits=(code<<(3*np.arange(16,dtype=np.uint64))).sum(1,dtype=np.uint64);return hi.astype(np.uint64)|lo.astype(np.uint64)<<np.uint64(8)|bits<<np.uint64(16)
def encode(a,kind):
    if kind=='BC1':return _bc1(a).tobytes()
    o=np.zeros(((a.shape[0]+3)//4*((a.shape[1]+3)//4),2),'<u8')
    if kind=='BC3':o[:,0]=_bc4(a[...,3]);o[:,1]=_bc1(a).view('<u8')
    else:o[:,0]=_bc4(a[...,0]);o[:,1]=_bc4(a[...,1])
    return o.tobytes()
def write(path,a,kind,how='data'):
    "a: rows from the top, RGB(A), 0..255. how: colour is averaged as light, normals are kept at length one."
    h,w=a.shape[:2];x=a.astype('f4');x=np.concatenate([(x[...,:3]/255)**2.2,x[...,3:]],2) if how=='colour' else x;L=[];n=0
    while 1:
        y=x
        if how=='colour':y=np.concatenate([255*np.clip(x[...,:3],0,1)**(1/2.2),x[...,3:]],2)
        elif how=='normal':v=x[...,:3]/127.5-1;v/=np.maximum(np.linalg.norm(v,axis=2,keepdims=True),1e-6);y=np.concatenate([127.5+127.5*v,x[...,3:]],2)
        L.append(encode(y,kind));n+=1
        if max(x.shape[:2])==1:break
        x=cv.resize(x,(max(1,x.shape[1]//2),max(1,x.shape[0]//2)),interpolation=cv.INTER_AREA);x=x.reshape(*x.shape[:2],-1)
    four=dict(BC1=b'DXT1',BC3=b'DXT5',BC5=b'ATI2')[kind];head=struct.pack('<4s7I44x',b'DDS ',124,0xA1007,h,w,len(L[0]),0,n)+struct.pack('<2I4s5I',32,4,four,0,0,0,0,0)+struct.pack('<5I',0x401008,0,0,0,0);path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(head+b''.join(L))
def info(path):
    "Width, height, number of sizes and kind; None when the file is not whole."
    b=path.read_bytes();h,w=struct.unpack_from('<2I',b,12);n=struct.unpack_from('<I',b,28)[0];k={b'DXT1':('BC1',8),b'DXT5':('BC3',16),b'ATI2':('BC5',16)}.get(b[84:88])
    return None if b[:4]!=b'DDS ' or not k or len(b)!=128+sum(max(1,((w>>i)+3)//4)*max(1,((h>>i)+3)//4)*k[1] for i in range(n)) else (w,h,n,k[0])
