"""The outside of Dralcea Arethi's house as somebody would build it (sketch, dense meshes): a foot of field stone, mud bricks under earth plaster, beam ends that carry a mat and a clay ledge, a coped parapet with wooden spouts,
limed borders, stone steps, an awning. Same frame and same outline as house_model.py. MASKS: what the plaster shader needs at every corner: (plaster gone, limed, dirt)."""
import sys;import numpy as np,cv2 as cv
import house_model as M;import hlaalu as H;from house_model import X0,X1,Y,DOOR,WIN,WR,WH,FL,GROUND,R,put,minus,prism,slot,ring,facing,slab,top
from shape import Tile,unit,beam,end,line,wave
BUT=(-66,293);BZ=257.;SPOUT=((505,-1),(-292,1));N3={}
import os;STEP=9. if os.environ.get('HL_LIGHT') else 3.        # light: the versions for the game (light.py)
def noise(p,lo,hi,seed,n=26):
    "Waves of lo to hi units, about -1.5..1.5."
    k=(lo,hi,seed)
    if k not in N3:g=np.random.default_rng(seed);d=unit(g.normal(size=(n,3)));N3[k]=(d*(2*np.pi/np.exp(g.uniform(np.log(lo),np.log(hi),n)))[:,None],g.uniform(0,6.28,n))
    K,f=N3[k];p=np.asarray(p,'f');o=np.zeros(p.shape[:-1],'f')
    for a,b in zip(K.astype('f'),f):o+=np.cos(p@a+b)
    return o/np.sqrt(n/2)
soft=H.soft
SPOTS=[(545,-262,26,60,60,46,1.25),(330,-280,212,34,20,22,.95),(392,-280,60,46,20,16,.9),(110,-280,30,40,20,18,.95),(-20,-280,216,26,20,16,.85),(-336,-262,96,40,40,60,1.0),(567,-60,70,30,90,34,1.05),(567,120,190,30,60,24,.95),(230,-280,318,46,20,14,.85),(470,-280,316,34,20,12,.8)]
def doorway(p):
    "Distance from the door's arch line (0 on the middle line of the arch, in units of radius)."
    x,z=p[...,0]-DOOR[0],p[...,2]-156.9;return np.where(z>0,np.hypot(x,z),np.abs(x))
def pane(p):
    x,z=p[...,0]-WIN[0],p[...,2]-WIN[1];return np.hypot(x,np.maximum(0,np.abs(z)-(WH-WR)))
def bare(p):
    "Where the plaster has come off: 0 nowhere .. 1 surely; the edge lies at .5."
    b=np.zeros(p.shape[:-1])
    for x,y,z,a,b_,c,s in SPOTS:b=np.maximum(b,s*np.exp(-(((p[...,0]-x)/a)**2+((p[...,1]-y)/b_)**2+((p[...,2]-z)/c)**2)))
    b=b*(.86+.30*noise(p,16,60,3))+.10*noise(p,7,18,4)*(b>.15);front=p[...,1]<-Y+14
    return b*np.where(front,soft((doorway(p)-100)/12)*soft((pane(p)-60)/12),1.)
def MASKS(p):
    x,y,z=p[...,0],p[...,1],p[...,2];front=y<-Y+14;b=bare(p)
    lime=np.where(front,np.maximum(soft((101-doorway(p))/4),soft((51-pane(p))/4)),0.)
    for a in BUT:lime=np.maximum(lime,np.where((y<-Y-3)&(z<248)&(z>4)&(np.abs(x-a)<19),soft((np.abs(x-a)-11.5)/2)*.8,0))
    s=noise(np.stack([x,y,z*.10],-1),5,22,8);d=.55*np.exp(-np.maximum(z,0)/17.)+.45*np.exp(-np.maximum(0,252-z)/12.)*(z<252)+.30*np.clip(noise(np.stack([x,y,z*.12],-1),10,50,9),0,2)*np.exp(-np.maximum(0,252-z)/80.)*(z<253)+np.where(z>286,.38*np.clip(noise(np.stack([x,y,z*.12],-1),8,40,10)+.25,0,2)*np.exp(-np.maximum(0,top(x)-z)/45.),0)+.30*((z>283)&(z<300))
    for a,sg in SPOUT:d+=np.where(np.sign(y)==sg,1.25*np.exp(-((x-a)/(9+np.maximum(0,320-z)*.06))**2)*(z<330)*np.clip(.75+.4*s,0,1.4),0)
    d+=np.where(front,.75*(np.exp(-((x-WIN[0]-34)/6)**2)+np.exp(-((x-WIN[0]+34)/6)**2))*soft((66-z)/4)*np.exp(-np.maximum(0,66-z)/26.)*np.clip(.7+.5*s,0,1.4),0)
    for a in np.arange(X0+50,X1-40,52.):d+=np.where(np.abs(y)>Y-14,.70*np.exp(-((x-a)/4.5)**2)*(z<252)*np.exp(-np.maximum(0,252-z)/(22+18*np.abs(np.sin(a*1.7))))*np.clip(.7+.6*s,0,1.5),0)
    return np.clip(np.stack([b,lime,d],-1),0,1.5)
def rounded(P,rad):
    "Closed line through corners P, each rounded by its radius."
    P=np.array(P,float);o=[]
    for i,r in enumerate(rad):
        a,b,c=P[i-1],P[i],P[(i+1)%len(P)];u,v=unit(a-b),unit(c-b);t=np.arccos(np.clip(u@v,-1,1));d=r/np.tan(t/2);p,q=b+u*d,b+v*d;m=b+unit(u+v)*r/np.sin(t/2);k=max(3,int(r*np.pi/2/2.5));e0,e1=p-m,q-m
        for f in np.linspace(0,1,k):w=e0*np.sin((1-f)*(np.pi-t))+e1*np.sin(f*(np.pi-t));o.append(m+w/np.sin(np.pi-t))
    return np.array(o)
def even(P,step):
    "The line in even steps, closed: places, way out, length."
    P=np.concatenate([P,P[:1]]);l=H.run(P);n=int(l[-1]/step);s=np.linspace(0,l[-1],n+1);Q=np.stack([np.interp(s,l,P[:,i]) for i in(0,1)],1);d=np.roll(Q[:-1],-1,0)-np.roll(Q[:-1],1,0);N=np.stack([d[:,1],-d[:,0]],1);N/=np.linalg.norm(N,axis=1,keepdims=True);return Q,np.concatenate([N,N[:1]]),s
def wrap(T,m,L,pz,v,push=None):
    "Rows (p out of the line, z), each a number or one a column, all round the house."
    P,N,l=L;V=np.array([np.stack([P[:,0]+N[:,0]*p,P[:,1]+N[:,1]*p,0*l+z],-1) for p,z in pz])
    if push is not None:V[...,:2]+=N*push(V)[...,None]
    n=round(l[-1]/256*4)/4;T.grid(m,V,np.stack(np.broadcast_arrays((l/l[-1]*n)[None],np.asarray(v,float)[:,None]/256),-1),flip=(np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1))[...,:2]*N).sum()<0)
def lumps(V):return 1.5*noise(V,70,190,1)+.55*noise(V,18,46,2)-2.6*soft((bare(V)-.44)/.12)
def scan_height(name,l,z,size=140.):
    a=cv.imread(str(next((R/f'work/tiles/scan/{name}').glob('displacement*'))),cv.IMREAD_UNCHANGED).astype('f');a=a if a.ndim==2 else a[...,0];a=cv.resize(a,(512,512),interpolation=cv.INTER_AREA);lo,hi=np.percentile(a,(2,98));a=np.clip((a-lo)/(hi-lo),0,1);return a[(-(np.asarray(z)/size*512)).astype(int)%512,(np.asarray(l)/size*512).astype(int)%512]
def foot(T):
    "Field stone laid in clay, all round and round the buttresses, with a coping of plaster."
    g=9;P=[(X0-g,-Y-g)]
    for b in BUT:P+=[(b-23,-Y-g),(b-23,-Y-78),(b+23,-Y-78),(b+23,-Y-g)]
    P+=[(X1+g,-Y-g),(X1+g,Y+g),(X0-g,Y+g)];rad=[60]+[4,7,7,4]*len(BUT)+[60,60,60];L=even(rounded(P,rad),2.6);l=L[2];z=np.arange(-142,-9,2.6);n=round(l[-1]/256*4)/4;s=l/l[-1]*n*256
    wrap(T,'foot',L,[(4.5*(-10-a)/100,a) for a in z],z,lambda V:3.4*scan_height('old_stone_wall',s[None]+0*V[...,2],V[...,2])-2+.8*noise(V,40,110,11))
    pr=[(-1.5,-11.5),(1.8,-11.8),(3.6,-10.6),(4.5,-8.2),(4.3,-5.5),(2.8,-3.4),(0,-2),(-4,-.8),(-9,.4),(-13,1.4)];wrap(T,'earth',L,pr,H.run(pr),lambda V:.7*noise(V,16,50,12)+.35*noise(V,6,14,13))
def wall(T):
    L=even(rounded([(X0,-Y),(X1,-Y),(X1,Y),(X0,Y)],[55]*4),3.);z=np.concatenate([[-4],np.arange(0,262,3.)]);wrap(T,'earth',L,[(4.2*(1-max(0,a)/262)**1.5,a) for a in z],z,lumps);return L
def eave(T,L):
    "Beam ends, two laths, the mat's edge, the clay ledge on it; then the parapet and its coping."
    g=np.random.default_rng(3);P,N,l=L
    for s in(-1,1):
        for k,x in enumerate(np.arange(X0+50,X1-40,52.)):
            r=g.uniform(5.6,7.);o=g.uniform(21,28);q=np.array([[x+g.normal(0,.8),s*(Y-10),BZ],[x,s*(Y+4),BZ-.2],[x+g.normal(0,.5),s*(Y+14),BZ-.5],[x+g.normal(0,.8),s*(Y+o),BZ-1+g.normal(0,.6)]]);u=np.array([0,14,24,14+o]);e=beam(T,'timber',q,r,r*.97,wave(100+k+(s>0)*40,.6,u,12),sides=12,square=.05,u=u+g.uniform(0,99),v0=g.random());end(T,'rings',e[-1],flip=s<0,size=18.)
            t=np.linspace(0,2*np.pi,15);pr=[(r+5.5,1.5),(r+4.5,3.2),(r+2.6,4.2),(r+.6,3.6),(r-1,2)];V=np.stack([np.stack([x+a*np.cos(t)*(1+.05*np.sin(3*t+k)),0*t+s*(Y+b+1.),BZ+a*np.sin(t)],-1) for a,b in pr]);facing(T,'earth',V,V[...,[0,2]]/256,lambda V:np.broadcast_to([0,s*1.,0],V.shape))
        for y,z,r in((17,BZ+8.4,2.5),(7,BZ+8.4,2.3)):
            x=np.linspace(X0+34,X1-34,40);q=np.stack([x,s*(Y+y+.8*np.sin(x/37+y)),z+.5*np.sin(x/52+s)],-1);e=beam(T,'rail',q,r,r,wave(int(y)+5,.3,x-x[0],8),sides=8,square=0.,u=x-x[0],v0=.2);[end(T,'rings',e[i],flip=i==0,size=9.) for i in(0,-1)]
    rag=1.1*noise(np.c_[P,0*l],3,9,21)+.9*noise(np.c_[P,0*l],30,70,22);pr=[(-2,267.6),(19,267.6),(21,268.2),(21.6,269.4),(21.2,270.8),(19,271.8),(9,272.6)];V=np.array([np.stack([P[:,0]+N[:,0]*(p+rag*(p>12)),P[:,1]+N[:,1]*(p+rag*(p>12)),z+.35*noise(np.c_[P,0*l],5,14,23)],-1) for p,z in pr]);n=round(l[-1]/128);T.grid('reed',V,np.stack(np.broadcast_arrays(H.run(pr)[:,None]/128+.13,(l/l[-1]*n)[None]),-1),flip=(np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1))[...,:2]*N).sum()<0)
    pr=[(12,271.8),(16.5,271.6),(18.6,272.8),(19.4,275.4),(19,278.6),(17,281.4),(13.5,283.6),(9,285.6),(5,288.4),(4.2,289.6),(3.9,292.5),(1.4,293.4),(.6,294.6),(1.,298),(1.6,301)];wrap(T,'earth',L,pr,H.run(pr),lambda V:.45*noise(V,30,90,14)+.22*noise(V,7,16,15))
    tp=top(P[:,0]);f=np.linspace(0,1,24);wrap(T,'earth',L,[(1.6-.6*k,300+(tp-16-300)*k) for k in f],300+f*70,lumps)
    pr=[(-1,-17),(3.4,-16.4),(5.4,-14.6),(6.1,-11.4),(5.7,-8.2),(4.2,-6.),(3.6,-4),(2.6,-.4),(-.4,2.2),(-5,3.4),(-10,3.2),(-14.5,1.4),(-17.5,-2.4),(-18.6,-8),(-19,-24)];wrap(T,'trim',L,[(p,tp+z) for p,z in pr],H.run(pr),lambda V:.5*noise(V,30,90,16)+.22*noise(V,6,15,17))
    x=np.linspace(X0+15,X1-15,90);y=np.linspace(-Y+15,Y-15,50);A,B=np.meshgrid(x,y);V=np.stack([A,B,top(A)-14+0*A],-1);V[...,2]+=1.6*noise(V,40,140,18)+.5*noise(V,14,30,19);facing(T,'earth',V,V[...,:2]/256,lambda V:np.broadcast_to([0,0,1.],V.shape))
def spouts(T):
    for x,s in SPOUT:
        z=float(top(np.array(x)))-9;a=np.linspace(-np.pi*1.02,.06,13);V=[]
        for r,rev in((7.5,0),(5.6,1)):V.append(np.stack([np.stack([x+r*np.cos(a),0*a+s*(Y+q),z-q*.10+r*np.sin(a)*(1.)],-1) for q in(-26,-4,18,34,50)]))
        for W,to in((V[0],lambda V:V-(np.array([x,0,z-1.])*[1,0,1]+V*[0,1,0])),(V[1],lambda V:-(V-(np.array([x,0,z-1.])*[1,0,1]+V*[0,1,0])))):facing(T,'timber',W,np.stack(np.broadcast_arrays(np.linspace(0,.6,5)[:,None],np.linspace(0,.18,13)[None]),-1),to)
        W=np.stack([V[0][-1],V[1][-1]]);facing(T,'timber',W,W[...,[0,2]]/128,lambda V:np.broadcast_to([0,s*1.,0],V.shape));W=np.stack([np.stack([V[0][:,i],V[1][:,i]]) for i in(0,-1)])
        for w in W:facing(T,'timber',w,w[...,[1,0]]/128,lambda V:np.broadcast_to([0,0,1.],V.shape))
def fin(T,x,w,L2,rim,mat='earth',seed=0,base=8.):
    "A buttress: back along the line (y, z), flat face between two raised borders."
    L=line([(0,*p) for p in L2],7)[:,1:];s=H.run(L);n0=int(s[-1]/STEP);q=np.linspace(0,s[-1],n0);L=np.stack([np.interp(q,s,L[:,i]) for i in(0,1)],1);d=np.gradient(L,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);n=np.stack([d[:,1],-d[:,0]],1);n*=np.sign((n*[-1,.5]).sum(1))[:,None]
    pr=[(-w,None),(-w,-9),(-w-.2,-4),(-w+.7,-1.2),(-w+2.4,0),(-w+rim-1.6,.1),(-w+rim-.2,-.6),(-w+rim+.6,-2.2),(-w+rim+2,-2.6)];pr+=[(a,-2.6) for a in np.linspace(-w+rim+4,w-rim-4,7)]+[(-a,b) for a,b in pr[::-1]];V=[]
    for a,b in pr:
        if b is None:v=np.stack([0*q+x+a,0*q-Y+base,np.minimum(L[:,1],L[0,1]-3)],-1)
        else:v=np.stack([0*q+x+a,L[:,0]+n[:,0]*b,L[:,1]+n[:,1]*b],-1)
        V.append(v)
    V=np.array(V);h=.5*noise(V,30,80,30+seed)+.22*noise(V,7,16,31+seed);V[1:-1,:,1:]+=n[None]*h[1:-1,:,None]*.8;V[1:-1,:,0]+=np.sign(np.array([a for a,_ in pr[1:-1]]))[:,None]*.35*h[1:-1];u=H.run([(a,0 if b is None else b) for a,b in pr]);facing(T,mat,V,np.stack(np.broadcast_arrays(u[:,None]/256,-q[None]/256),-1),lambda V:np.stack([(V[...,0]-x)/w,-.6+0*V[...,0],.4+0*V[...,0]],-1))
def surround(T,Q,pr,c,seed,mat='trim'):
    l=H.run(np.stack([60*Q[:,1],Q[:,0]+60*Q[:,2]],1));s=np.linspace(0,l[-1],int(l[-1]/STEP));Q=np.stack([np.interp(s,l,Q[:,i]) for i in range(3)],1);V=ring(Q,pr,*c);o=V-V.mean(0,keepdims=True);h=.28*noise(V,30,80,seed)+.16*noise(V,6,15,seed+1);k=np.array([1. if y<-Y+2 else 0 for _,y in pr])[:,None]
    V[...,1]-=h*k;facing(T,mat,V,np.stack(np.broadcast_arrays(s[None]/256,H.run(pr)[:,None]/256),-1),lambda V:np.array([c[0],-Y-16,0.])*[1,1,0]+V*[0,0,1]-V)
def door_border(T):
    Q=H.path(40);Q=np.stack([Q[:,1],Q[:,2],Q[:,3]],1);o=-Y;surround(T,Q,[(61.5,-265.),(61.8,-267),(64,-267.5),(64.2,o+4),(65.4,o-3),(68,o-7.4),(72,o-9),(75.6,o-7.6),(77,o-5),(78,o-4.4),(79.4,o-5.8),(82,o-7.4),(86.4,o-7.2),(89,o-4.6),(90,o-.5),(90.4,o+6)],(DOOR[0],128.),40)
def window_border(T):
    o=-Y;surround(T,slot(24),[(WR+1,-265.),(WR+1.3,o+4),(WR+2.4,o-3),(WR+5,o-6.6),(WR+9,o-7.6),(WR+12,o-5.8),(WR+13,o-3.8),(WR+14,o-4),(WR+16.5,o-5.8),(WR+20,o-5),(WR+22,o-1.5),(WR+22.4,o+6)],WIN,42)
def sill(T):
    x,z=WIN[0],WIN[1]-WH-24;slab(T,'plank',(x-41,-Y-17,z-4.4),(x+41,-Y+3,z),7,1.1,128.)
    for s in(-1,1):q=np.array([[x+s*27,-Y+4,z-8.5],[x+s*27,-Y-6,z-8.6],[x+s*27,-Y-14.5,z-8.4]]);e=beam(T,'timber',q,3.4,3.9,wave(50+s,.3,np.array([0,10,19.]),10),sides=10,square=.25,u=np.array([0,10,19.]));end(T,'rings',e[-1],flip=True,size=11.)
def door_window(T):door_border(T);window_border(T);sill(T)
def steps(T):
    g=np.random.default_rng(12);x=DOOR[0];y=-Y;h=(FL-GROUND)/4
    def course(z,a,b,k):
        c=np.concatenate([[x-70],x-70+140*np.sort(np.clip((np.arange(1,k)+g.uniform(-.22,.22,k-1))/k,0,1)),[x+70]])
        for i in range(k):slab(T,'stone',(c[i]+.45,a+g.normal(0,.7),z-6.2),(c[i+1]-.45,b,z+g.normal(0,.35)),int(g.integers(999)),1.7,256.)
    slab(T,'stone',(x-69,y-5,FL-9),(x+69,-255.4,FL),1,2.)
    for k in range(3):
        z=FL-h*(k+1)+(0 if k else 1);f=y-14-28*(k+.35);course(z,f-3.5,y+2 if k==0 else f+30,(3,3,4)[k]);L=np.linspace(x-69,x+69,60);Z=np.linspace(GROUND-12,z-5.6,9);A,B=np.meshgrid(L,Z);V=np.stack([A,0*A+f,B],-1);V[...,1]-=2.6*scan_height('old_stone_wall',A,B);facing(T,'foot',V,V[...,[0,2]]/256,lambda V:np.broadcast_to([0,-1.,0],V.shape))
    for s in(-1,1):fin(T,x+s*82,11.5,[(y+4,84),(y-6,82),(y-14,72),(y-24,50),(y-42,28),(y-66,12),(y-88,3),(y-100,-2),(y-107,-11),(y-109,-30),(y-110,-75)],5.2,'earth',50+s)
def awning(T):
    x0,x1=DOOR[0]-86,DOOR[0]+86;y0,z0,y1,z1=-Y-25,BZ-7.5,-Y-128,206;n=9;u=np.linspace(0,1,73);v=np.linspace(0,1,30);U,V_=np.meshgrid(u,v);sag=7*np.sin(np.pi*V_)+5*np.sin(np.pi*U)**2*V_+2.6*np.abs(np.sin(np.pi*U*4))**.7*(1-V_)**2;W=np.stack([x0+(x1-x0)*U,y0+(y1-y0)*V_,z0+(z1-z0)*V_-sag],-1);W[...,2]+=.5*noise(W,14,40,60)
    hem=np.linspace(0,1,9)[1:];dr=13*(.72+.28*np.abs(np.cos(np.pi*u*n)));E=np.stack([W[-1]+np.stack([0*u,-1.2*np.sin(k*3)+1.5*np.sin(u*40)*k,-dr*k],-1) for k in hem]);W=np.concatenate([W,E])
    for i in range(n):a=slice(i*8,i*8+9);[T.grid('cloth_b' if i in(1,7) else 'cloth_a',W[:,a]+[0,0,.35*s],np.stack([W[:,a,0]/64,np.arange(len(W))[:,None]/14+0*W[:,a,0]],-1),flip=(s>0)) for s in(1,-1)]
    for s,x in((-1,x0+4),(1,x1-4)):
        q=line([(x+s*2,y1+10,GROUND-14),(x+s*1,y1+7,60),(x,y1+4,150),(x-s*.5,y1+3,z1+9)],5);uu=H.run(q);e=beam(T,'rail',q,3.6-.7*uu/uu[-1],3.6-.7*uu/uu[-1],wave(71+s,.35,uu,9),sides=9,square=0.,u=uu,up=(0,1,0));end(T,'rings',e[-1],size=10.)
        tie_(T,(x,y1+3.6,z1-1),(0,0,1),3.6,4)
    q=np.stack([np.linspace(x0-8,x1+8,12),0*np.zeros(12)+y1+.5,z1-1.2-5*0*np.zeros(12)],-1);uu=H.run(q);e=beam(T,'rail',q,2.4,2.4,wave(77,.3,uu,8),sides=8,square=0.,u=uu);[end(T,'rings',e[i],flip=i==0,size=8.) for i in(0,-1)]
def tie_(T,c,d,r,turns,pitch=2.):
    d=unit(np.array(d,float));x=unit(np.cross(d,[.3,.9,.1]));y=np.cross(d,x);t=np.linspace(0,2*np.pi*turns,turns*12+1);o=np.cos(t)[:,None]*x+np.sin(t)[:,None]*y;Q=np.array(c)+o*(r+.7)+((t/(2*np.pi)-turns/2)*pitch)[:,None]*d;beam(T,'rope',Q,1.05,1.05,np.zeros((len(Q),7)),sides=6,square=0.,u=t*r,size=24.,up=tuple(d))
def outside():
    T=Tile();foot(T);L=wall(T);q=slot(6)[:-1];f=lambda V:(V[...,1]<-255).all(1);W=np.stack([WIN[0]+(WR+14)*q[:,1],WIN[1]+q[:,0]+(WR+14)*q[:,2]],1);minus(T,prism(W),f)
    t=np.linspace(0,np.pi,13);minus(T,prism(np.concatenate([[(DOOR[0]-80,-9),(DOOR[0]+80,-9)],np.stack([DOOR[0]+80*np.cos(t),156.9+80*np.sin(t)],1)])),f)
    eave(T,L);spouts(T);door_window(T);steps(T);awning(T)
    for i,x in enumerate(BUT):fin(T,x,17.5,[(-Y+4,246),(-Y-6,245),(-Y-12,238),(-Y-15,215),(-Y-20,170),(-Y-30,118),(-Y-46,62),(-Y-60,24),(-Y-67,4),(-Y-69,-6)],6.5,'earth',60+i)
    return T
def ghosts():
    "Remade props that stand outside: (name, place of the foot, turn)."
    return [('contain_urn_03',(WIN[0]+72,-Y-34,GROUND),.4),('contain_urn_01',(WIN[0]+172,-Y-34,GROUND),2.),('contain_com_basket_01',(DOOR[0]-116,-Y-60,GROUND),.7),('furn_de_ex_bench_01',(350,-Y-42,GROUND),0.),('misc_pot_redware_01',(WIN[0]-24,-Y-9,WIN[1]-WH-24),.2),('light_paper_lantern_01',(DOOR[0]+66,-Y-112,150),0.)]
def write(save,sketch=True):
    import json,time;t0=time.time();T=outside() if sketch else None;sketch and save('outside',T.done(),MASKS);J=R/'work/tiles/house';o={};L=[];U=64/.9144
    for i,(k,at,a) in enumerate(ghosts()):
        z=np.load(R/f'props/{k}/art/mesh.npz');c,s=np.cos(a),np.sin(a);A=np.array([[c,s,0],[-s,c,0],[0,0,1]]);v=z['v']*U;v=v-[0,0,v[:,2].min()] if 'lantern' not in k else v;o.update({f'{i}_v':v@A+np.array(at),f'{i}_n':z['n']@A,f'{i}_uv':z['uv'],f'{i}_f':z['f']});L.append((k,str(R/f'out/textures/remake/{k}.png')))
    np.savez(J/'dressing.npz',**o);(J/'dressing.json').write_text(json.dumps(L));print('dressing',round(time.time()-t0,1),'s')
