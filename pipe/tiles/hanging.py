"""A woven wall hanging that fits the flat part of a Hlaalu wall (128 units between bench and ceiling curve; Morrowind's furn_de_tapestry_13 is 220 long).
Its frame is that one's: origin on the pole, 12 units off the wall face, +y = into the room, z up. hanging.py = the sheet alone, as a picture."""
import sys;from pathlib import Path;import numpy as np
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/'pipe/tiles')]
from shape import Tile,beam,end,wave;import hlaalu as H
W,L=84.,110.                                                   # cloth: width, length
def hanging():
    T=Tile();u=np.linspace(0,1,43);x=(u-.5)*W;fold=lambda k:(1.5*np.sin(u*2*np.pi*3.2+.6)+.8*np.sin(u*2*np.pi*5.7+2))*k
    # over the pole (radius 2.3) and down: (y, z, how much of the folds)
    a=np.linspace(np.pi*1.05,0,8);pr=[(-2.8,-9,0),(-2.9,-4,0)]+[(2.9*np.cos(t),2.9*np.sin(t),0) for t in a]+[(2.9-1.6*np.sin(k*np.pi/2),-L*k,H.soft(k*3)) for k in np.linspace(.04,1,16)]
    P=np.stack([np.stack([x*(1-.012*np.sin(np.pi*max(0,-z)/L)),y+fold(k),0*x+z-.8*k*np.sin(u*2*np.pi*1.5+1)*(-z/L)],-1) for y,z,k in pr]);l=H.run([(y,z) for y,z,_ in pr]);T.grid('cloth_w',P,np.stack(np.broadcast_arrays(u[None],1-(l/l[-1])[:,None]),-1),flip=True)
    q=np.stack([np.linspace(-W/2-9,W/2+9,8),np.zeros(8),0*np.zeros(8)],-1);l=H.run(q);e=beam(T,'rail',q,2.3,2.3,wave(31,.25,l,8),sides=8,square=0.,u=l);[end(T,'rings',e[i],flip=i==0,size=8.) for i in(0,-1)]
    for s in(-1,1):                                            # a peg in the wall under each end of the pole, its tip turned up
        c=s*(W/2+4.5);q=np.array([(c,-14,-4.2),(c,-6,-4.),(c,1,-3.7),(c,3.6,-2.4),(c,4.4,.6)],float);l=H.run(q);e=beam(T,'timber',q,1.5,1.5,wave(33+s,.15,l,8),sides=8,square=0.,u=l,up=(1,0,0));end(T,'rings',e[-1],size=8.)
    # fringe: tufts of yarn along the lower hem
    n=42;t=(np.arange(n)+.5)/n;g=np.random.default_rng(8);bx=(t-.5)*W;by=2.9-1.6+np.interp(t,u,fold(1));bz=np.interp(t,u,P[-1,:,2])
    for i in range(n):
        d=g.uniform(5.2,7.);q=np.array([(bx[i],by[i],bz[i]+.4),(bx[i]+g.normal(0,.3),by[i]+.2,bz[i]-d*.5),(bx[i]+g.normal(0,.6),by[i],bz[i]-d)]);beam(T,'rope',q,[.35,.6,.45],[.35,.6,.45],np.zeros((3,5)),sides=4,square=0.,size=24.,up=(0,1,0))
    return T
def weave(N=1024):
    "Colour (0..255), height (0..1): linked diamonds in steps of a knot, as on Morrowind's own, dark red and brown with ochre lines and a blue-black border."
    g=np.random.default_rng(12);C,Q=128,168;y,x=np.mgrid[:Q,:C];wine,rust,brown,night,ochre,teal=[np.array(c,float) for c in((88,34,28),(118,56,36),(56,36,28),(26,30,40),(164,120,62),(48,72,72))]
    a=np.zeros((Q,C,3))+wine;cx,cy=C/2-12,(Q-40)/3;u=(x-12)%cx-cx/2+.5;v=(y-20)%cy-cy/2+.5;d=np.abs(u)/(cx/2)+np.abs(v)/(cy/2);k=((x-12)//cx+(y-20)//cy)%2==0        # stepped by itself: one value a knot
    a[d>1.02]=brown;a[(d>.90)&(d<=1.02)]=ochre;a[(d>.62)&(d<=.70)]=rust;a[(d<=.62)&k]=night;a[(d<=.62)&~k]=rust*.8;a[(d>.34)&(d<=.44)]=ochre*.85;a[d<=.2]=teal;a[(d>1.55)]=teal*.9
    e=np.minimum(np.minimum(x,C-1-x),np.minimum(y,Q-1-y));side=np.minimum(x,C-1-x);a[(side<12)]=night;z=np.where(np.minimum(y,Q-1-y)<20,1,0)==1;a[z]=rust*.9;yy=np.minimum(y,Q-1-y)
    a[z&(yy<4)]=night;a[z&((yy==6)|(yy==16))]=ochre;a[z&(yy>8)&(yy<14)&((x//4+yy//2)%3==0)]=teal;a[(side>=4)&(side<8)&((y//5)%3==0)&~z]=wine;a[(side==11)&~z]=ochre*.8
    a*=1+g.normal(0,.05,(Q,1,1))+g.normal(0,.07,(Q,C,1));a=a*(1+.10*np.sin(y/Q*9+1)[...,None])                         # yarn dyed in batches, knot by knot
    i=np.arange(N);r,c=i*Q//N,i*C//N;fy,fx=(i*Q/N)%1,(i*C/N)%1;A=a[r][:,c];h=np.sqrt(np.clip(np.sin(np.pi*fy)[:,None]*np.sin(np.pi*fx)[None],0,1));h=h*(1+.12*g.normal(0,1,(Q,C)))[r][:,c];wear=np.clip(H.soft((np.sin(i/170.)[:,None]*np.sin(i/210.+1)[None]-.35)*1.6),0,1)
    A=A*(.55+.5*h[...,None]);A=A*(1-.22*wear[...,None])+22*wear[...,None];h=np.clip(h*.8,0,1);return np.clip(A,0,255),h
def sheets(write,folder):
    "write = dds.write."
    a,h=weave();n=np.dstack([-(np.roll(h,-1,1)-np.roll(h,1,1))*1.1,-(np.roll(h,-1,0)-np.roll(h,1,0))*1.1,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);write(folder/'cloth_w.dds',a,'BC1','colour');write(folder/'cloth_w_spec.dds',np.dstack([0*h,0*h+228,150+105*np.clip(h*1.4,0,1)]),'BC1','data');write(folder/'cloth_w_nh.dds',np.dstack([n*127.5+127.5,h*255]),'BC3','normal')
if __name__=='__main__':
    import cv2 as cv;a,_=weave();cv.imwrite(str(R/'work/tiles/hang_ours.jpg'),cv.resize(a[...,::-1].astype('u1'),(570,768),interpolation=cv.INTER_AREA));T=hanging();print({m:sum(len(v) for v in q[0])//3 for m,q in T.m.items()});v=np.concatenate([np.concatenate(q[0]) for q in T.m.values()]);print(v.min(0).round(1),v.max(0).round(1))
