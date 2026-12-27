"""The outside of a Hlaalu house as a kit, on the same grid of 256 units as the rooms. kit.py = checks every end of every piece and both houses.

A piece is drawn with the grid line at y = 0, the street at -y, its middle at x = 0, z as in the room (floor 5). The outer face lies F = 24 past the grid line.
Along a wall every cell is a BAY (192 wide: plain, door, window, step of the parapet) and, on the cell's border, a PIER (64: plain or buttress). At a corner of the house
the corner piece takes the pier's place. FILL (96) lengthens a house whose shell is longer than its rooms. In height three bands that overlap: foot, wall, roof edge.
Every end of every piece of a band has one and the same outline, light and texture place (`hug`): any piece fits beside any other. Wear is not in a piece: masks() makes it for a house."""
import os,sys,json,collections;from pathlib import Path;import numpy as np
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/'pipe/tiles')]
import outside as O,house_model as M,hlaalu as H
from house_model import DOOR,WIN,WR,WH,GROUND,FL,put,minus,prism,slot,facing
from shape import Tile,beam,end,wave,unit
F=24.;BAY,PIER,FILL=192.,64.,96.;LEG=32.;LOW,HIGH=341.,390.;S=128.        # S = the scans repeat every 128 units
noise,soft=O.noise,O.soft
LIGHT=bool(os.environ.get('HL_LIGHT'));ST=12. if LIGHT else 3.                # LIGHT: the same pieces with few triangles, relief left to the sheets' height
class Run:
    "Ground line of a piece at the wall's face: places p, ways out n, texture place u (units), hug = 0 at both ends (outline shared by all pieces) .. 1 inside. One step more at each end, for the light; `cut` takes it off."
    def __init__(s,P,u0,u1,cut):
        P=np.array(P,float);l=H.run(P);L=l[-1];k=int(round(L/ST));k+=k%2;t=np.linspace(0,L,k+1)
        if LIGHT:t=np.concatenate([a+(b-a)*np.arange(m)/m for a,b,m in((a,b,max(1,int(np.ceil((b-a)/ST-.01)))) for a,b in zip(l[:-1],l[1:]) if b-a>1e-6)]+[[L]])
        h=t[1];Q=np.stack([np.interp(t,l,P[:,i]) for i in(0,1)],1);a,b=unit(P[1]-P[0]),unit(P[-1]-P[-2])
        Q=np.concatenate([[Q[0]-a*h],Q,[Q[-1]+b*h]]);t=np.concatenate([[-h],t,[L+h]]);d=np.gradient(Q,axis=0);d[[0,1]]=a;d[[-1,-2]]=b;d=unit(d);s.p,s.n,s.t=Q,np.stack([d[:,1],-d[:,0]],1),t
        # texture runs at its own pace at the ends and makes up the difference in between
        e=lambda x:np.minimum(soft((x-h)/9),soft((L-h-x)/9));m=e((t[1:]+t[:-1])/2);g=np.diff(t)+(u1-u0-L)*m*np.diff(t)/(m*np.diff(t)).sum();s.u=u0+np.concatenate([[0],np.cumsum(g)])-g[0]
        s.hug=np.minimum(soft((t-1.01*h)/16),soft((L-1.01*h-t)/16));s.cut=cut
    def lay(s,T,m,pz,v,push=None,both=None,size=256.):
        "Rows (out of the face, height), each a number or one a column. push = unevenness that ends at the borders, both = the part every piece has there too (by height only)."
        V=np.array([np.stack([s.p[:,0]+s.n[:,0]*a,s.p[:,1]+s.n[:,1]*a,0*s.t+z],-1) for a,z in pz])
        k=(push(V)*s.hug if push else 0)+(both(V[...,2]) if both else 0);V[...,:2]+=s.n*np.broadcast_to(k,V.shape[:2])[...,None]
        T.grid(m,V,np.stack(np.broadcast_arrays((s.u/128)[None],np.asarray(v,float)[:,None]/size),-1),s.cut,flip=True)                  # rows go up outside, over the top and down behind
def straight(w,phase=0.,to=None):return Run([(-w/2,-F),(w/2,-F)],phase-w/2,phase+(w/2 if to is None else to),[((1.,0,0),w/2),((-1.,0,0),w/2)])
def round_(P,rad):return [tuple(p) for p in np.concatenate([[P[0]],*[_arc(P[i-1],P[i],P[i+1],r) for i,r in zip(range(1,len(P)-1),rad)],[P[-1]]])]
def _arc(a,b,c,r):
    a,b,c=[np.array(x,float) for x in(a,b,c)];u,v=unit(a-b),unit(c-b);t=np.arccos(np.clip(u@v,-1,1));p,q=b+u*r/np.tan(t/2),b+v*r/np.tan(t/2);m=b+unit(u+v)*r/np.sin(t/2);k=(3 if r<20 else 8) if LIGHT else max(4,int(r*.8));e0,e1=p-m,q-m;return [m+(e0*np.sin((1-f)*(np.pi-t))+e1*np.sin(f*(np.pi-t)))/np.sin(np.pi-t) for f in np.linspace(0,1,k)]
def corner_run(g=0.):f=F+g;return Run(round_([(-LEG,-f),(F+g,-f),(F+g,LEG)],[52.5]),96.,160.,[((-1.,0,0),LEG),((0,1.,0),LEG)])
RUNS=dict(bay=lambda:straight(BAY),pier=lambda:straight(PIER,128.),fill=lambda:straight(FILL,144.,80.),fill_l=lambda:straight(FILL,208.,80.),corner=corner_run)
# ---- the three bands
FZ=np.array([-142,-105,-70,-40,-20,-10.]) if LIGHT else np.arange(-142,-9,2.6)
def foot_on(T,r):
    r.lay(T,'foot',[(4.5*(-10-a)/100,a) for a in FZ],FZ,both=None,push=(lambda V:.8*noise(V,40,110,11)-.3) if LIGHT else lambda V:.8*noise(V,40,110,11)+3.4*O.scan_height('old_stone_wall',r.u[None]+0*V[...,2],V[...,2],S)*1.-2)
    pr=[(-1.5,-11.5),(1.8,-11.8),(3.6,-10.6),(4.5,-8.2),(4.3,-5.5),(2.8,-3.4),(0,-2),(-4,-.8),(-9,.4),(-13,1.4)];r.lay(T,'earth',pr,H.run(pr),lambda V:.7*noise(V,16,50,12)+.35*noise(V,6,14,13))
def foot(kind):
    T=Tile();g=9.
    if kind=='corner':r=corner_run(g)
    elif kind=='pier_but':r=Run(round_([(-32,-F-g),(-23,-F-g),(-23,-F-78),(23,-F-78),(23,-F-g),(32,-F-g)],[4,7,7,4]),96.,288.,[((1.,0,0),32.),((-1.,0,0),32.)])
    else:r=RUNS[kind]();r.p=r.p-[0,g]
    foot_on(T,r);return T
WZ=np.concatenate([[-4],np.arange(0,265,12.),[268.5]]) if LIGHT else np.concatenate([[-4],np.arange(0,269,1.5)])
rows=lambda Z:np.interp(Z,WZ,.35*np.sin(WZ/43.))                       # the outline at an end: a hand-made wall, by height only
lumps=lambda V:1.5*noise(V,70,190,1)+.55*noise(V,18,46,2)
def split(T,mat,field,new):
    "The part of a material where field(places) > 0 becomes another material; triangles are cut along the line."
    K=np.concatenate([np.concatenate(a) for a in T.m.pop(mat)],1).reshape(-1,3,8);d=field(K[:,:,:3]);d=np.where(np.abs(d)<1e-6,1e-6,d);k=(d>0).sum(1);o={0:[K[k==0]],1:[K[k==3]]};w=(k>0)&(k<3);Q,e=K[w],d[w]
    lone=np.where((e>0).sum(1)==1,np.argmax(e>0,1),np.argmax(e<=0,1));q=np.arange(len(Q));a,b,c=[Q[q,(lone+i)%3] for i in range(3)];x,y,z=[e[q,(lone+i)%3] for i in range(3)];p,r=a+(b-a)*(x/(x-y))[:,None],a+(c-a)*(x/(x-z))[:,None]
    for side in(0,1):f=(x>0)==(side==1);o[side].append(np.stack([a,p,r],1)[f]);g=~f;o[side]+=[np.stack([p,b,c],1)[g],np.stack([p,c,r],1)[g]]
    for side,m in((0,mat),(1,new)):
        A=np.concatenate(o[side]).reshape(-1,8)
        if len(A):T.add(m,A[:,:3],A[:,3:6],A[:,6:])
# where the plaster is gone, by variant: (place along, height, half width, half height)
BARE=dict(a=[(-48,14,46,30),(52,226,26,14)],b=[(34,40,40,34),(18,92,20,18)],c=[(-30,150,24,20),(46,8,40,15),(-62,232,24,12)],d=[(10,30,72,52),(-34,120,34,34),(56,214,34,24),(-70,206,18,16)],corner_a=[(20,24,27,30)],corner_b=[(27,44,30,52),(14,96,18,24),(30,226,20,17)])
def gone(r,name):
    "Field on the run's own places: > 0 = plaster gone."
    k=len(name);n0=60+7*k+ord(name[-1])
    def f(V,t):
        P=np.stack([t,0*t,V[...,2]],-1);b=0*t
        for x,z,a,c in BARE[name]:
            if a:b=np.maximum(b,1.25*np.exp(-.55*(((t-x)/a)**2+((V[...,2]-z)/c)**2)))
        return b*(.90+.34*noise(P,16,60,n0))+(.075*noise(P,7,18,n0+1)+.05*noise(P,2.6,6,n0+2))*(b>.2)-.72
    return f
def wall(kind,bare=None):
    """kind: bay, door, window, pier, corner, fill, fill_l. bare = a set of places where the plaster is gone: the mud bricks lie 2.6 units (4 cm) behind a broken edge."""
    T=Tile();r=RUNS[dict(door='bay',window='bay').get(kind,kind)]();Z=WZ if not(bare and LIGHT) else np.concatenate([np.linspace(a,b,5)[:-1] for a,b in zip(WZ[:-1],WZ[1:])]+[WZ[-1:]]);push=lumps
    if bare:
        q=np.arange(0,len(r.t)-.9,.25 if LIGHT else .5);fine=lambda a:np.stack([np.interp(q,np.arange(len(r.t)),a[:,i]) for i in range(a.shape[1])],1) if a.ndim==2 else np.interp(q,np.arange(len(r.t)),a);r.p,r.n,r.t,r.u,r.hug=[fine(a) for a in(r.p,unit(r.n),r.t,r.u,r.hug)];r.n=unit(r.n)
        mid=(r.t.min()+r.t.max())/2;t=r.t-mid+(24 if kind=='corner' else 0);g=gone(r,bare);wide=soft(np.minimum(r.t-r.t.min(),r.t.max()-r.t)/12-.5);G=lambda V:g(V,np.broadcast_to(t[None],V.shape[:2]))*1.+(wide-1)*2
        push=lambda V:lumps(V)-soft(G(V)/.035+.0)*(2.6-.9*brick(np.broadcast_to(r.u[None],V.shape[:2]),V[...,2]))
        V0=np.array([np.stack([r.p[:,0],r.p[:,1],0*r.t+a],-1) for a in Z]);B0=G(V0)
    r.lay(T,'earth',[(float(np.interp(a,WZ,[4.2*max(0,1-max(0,b)/262)**1.5 for b in WZ])),a) for a in Z],Z,push,rows)
    if bare:
        from scipy.interpolate import RegularGridInterpolator as I;f=I((Z,r.u),B0,bounds_error=False,fill_value=-1.);T.m['earth']=[[np.concatenate(a)] for a in T.m['earth']];uv=T.m['earth'][2][0];val=f(np.stack([uv[:,1]*256,uv[:,0]*128],-1)).reshape(-1,3);split(T,'earth',lambda _:val-.034,'brick')
    f=lambda V:(V[...,1]<0).all(1)&(np.abs(V[...,0])<(60 if kind=='window' else 80.5 if LIGHT else 90)).any(1)
    if kind=='window':
        r_=lambda V:np.hypot(V[...,0],np.maximum(0,np.abs(V[...,2]-WIN[1])-(WH-WR)));split(T,'earth',lambda V:48.6+.9*noise(V,18,50,81)-r_(V),'trim');q=slot(6)[:-1]
        w=prism(np.stack([(WR+14)*q[:,1],WIN[1]+q[:,0]+(WR+14)*q[:,2]],1));[minus_(T,m,w,f) for m in('trim','earth')];Q=Tile();O.window_border(Q);put(T,fit_uv(Q),(-WIN[0],256,0))
    if kind=='door':
        split(T,'earth',lambda V:np.minimum(94.5,92.6+.9*noise(V,18,50,82))-np.where(V[...,2]>156.9,np.hypot(V[...,0],V[...,2]-156.9),np.abs(V[...,0]))-9*(V[...,2]<60),'trim');t=np.linspace(0,np.pi,13);w=prism(np.concatenate([[(-80,-9),(80,-9)],np.stack([80*np.cos(t),156.9+80*np.sin(t)],1)]));[minus_(T,m,w,f) for m in('trim','earth')];Q=Tile();O.door_border(Q);put(T,fit_uv(Q),(-DOOR[0],256,0))
    return T
def minus_(T,m,w,f):
    rest={k:v for k,v in T.m.items() if k!=m};T.m={m:T.m[m]} if m in T.m else {};minus(T,w,f);T.m.update(rest)
def brick(u,z):return O.scan_height('clay_block_wall',u,z,S)
def edge(kind,h0=LOW,h1=None):
    "Mat, clay ledge, parapet, coping, the parapet's back down to the roof. h0, h1 = the crest at the left and the right end."
    T=Tile();r=RUNS[kind]();h1=h0 if h1 is None else h1;x=r.p[:,0];P0=np.c_[r.p,0*x];tp=h0+(h1-h0)*soft((x+72)/144) if h1!=h0 else 0*x+h0
    rag=(1.1*noise(P0,3,9,21)+.9*noise(P0,30,70,22))*r.hug;pr=[(-2,267.6),(19,267.6),(21,268.2),(21.6,269.4),(21.2,270.8),(19,271.8),(9,272.6)];r.lay(T,'reed',[(p+rag*(p>12),z) for p,z in pr],H.run(pr),size=128.)
    pr=[(12,271.8),(16.5,271.6),(18.6,272.8),(19.4,275.4),(19,278.6),(17,281.4),(13.5,283.6),(9,285.6),(5.6,288),(3.7,290.8),(2.6,294),(1.9,297.5),(1.6,301)]
    # ledge and parapet are ONE surface: two that meet here showed an open joint
    n=len(pr);f=np.linspace(0,1,7 if LIGHT else 24)[1:];z=lambda V:V[...,2];k=lambda V:soft((z(V)-291)/26)*(1-soft((z(V)-(tp-44))/24))
    r.lay(T,'earth',pr+[(1.6-.6*a,301+(tp-16-301)*a) for a in f],np.concatenate([H.run(pr),H.run(pr)[-1]+f*70]),lambda V:(1-soft((z(V)-291)/26))*(.45*noise(V,30,90,14)+.22*noise(V,7,16,15))+k(V)*lumps(V))
    pr=[(-1,-17),(3.4,-16.4),(5.4,-14.6),(6.1,-11.4),(5.7,-8.2),(4.2,-6.),(3.6,-4),(2.6,-.4),(-.4,2.2),(-5,3.4),(-10,3.2),(-14.5,1.4),(-17.5,-2.4),(-18.6,-8),(-19,-15)];r.lay(T,'trim',[(p,tp+z) for p,z in pr],H.run(pr),lambda V:.5*noise(V,30,90,16)+.22*noise(V,6,15,17))
    r.lay(T,'earth',[(-19,(tp-15)*(1-k)+ROOF*k-4*k) for k in(0,.5,1.)],[0,8,16.]);return T
ROOF=326.
def roof(w=256.,h=256.,phase=0.):
    "A field of the flat roof, level at its borders; it runs under the backs of the parapets."
    T=Tile();ax=lambda w:(lambda n:np.arange(-n-1,n+2)*(w/2/n))(int(round(w/20)));A,B=np.meshgrid(ax(w),ax(h));k=soft((w/2-11-np.abs(A))/22)*soft((h/2-11-np.abs(B))/22);P=np.stack([A,B,0*A],-1);V=P+np.stack([0*A,0*A,ROOF+k*(1.6*noise(P,40,140,18)+.5*noise(P,14,30,19))],-1)
    T.grid('earth',V,(V[...,:2]+[phase,0])/[128,256],[((1.,0,0),w/2),((-1.,0,0),w/2),((0,1.,0),h/2),((0,-1.,0),h/2)],flip=True);return T
# ---- loose parts
def beams(n=5,seed=3):
    "Beam ends with their clay collars and the two poles on them, n to a strip, every 51.2 units: five are a cell."
    T=Tile();g=np.random.default_rng(seed);BZ=O.BZ;w=51.2*n/2
    for k in range(n):
        x=51.2*(k-(n-1)/2);r=g.uniform(5.6,7.);o=g.uniform(21,28);q=np.array([[x+g.normal(0,.8),-F+10,BZ],[x,-F-4,BZ-.2],[x+g.normal(0,.5),-F-14,BZ-.5],[x+g.normal(0,.8),-F-o,BZ-1+g.normal(0,.6)]]);u=np.array([0,14,24,14+o]);e=beam(T,'timber',q,r,r*.97,wave(100+k+10*seed,.6,u,12),sides=12,square=.05,u=u+g.uniform(0,99),v0=g.random());end(T,'rings',e[-1],flip=True,size=18.)
        t=np.linspace(0,2*np.pi,15);V=np.stack([np.stack([x+a*np.cos(t)*(1+.05*np.sin(3*t+k)),0*t-(F+b+1.),BZ+a*np.sin(t)],-1) for a,b in[(r+5.5,1.5),(r+4.5,3.2),(r+2.6,4.2),(r+.6,3.6),(r-1,2)]]);facing(T,'earth',V,V[...,[0,2]]/[128,256],lambda V:np.broadcast_to([0,-1.,0],V.shape))
    for y,z,r in((17,BZ+8.4,2.5),(7,BZ+8.4,2.3)):
        x=np.linspace(-w,w,4*n+1);q=np.stack([x,-(F+y+.8*np.sin(x/w*np.pi*2+y)*np.cos(x/w*np.pi/2)),z+0*x],-1);e=beam(T,'rail',q,r,r,wave(int(y)+5,.3,x+w,8,hug=np.cos(x/w*np.pi/2)),sides=8,square=0.,u=x+w,v0=.2);[end(T,'rings',e[i],flip=i==0,size=9.) for i in(0,-1)]
    return T
def fit_uv(T):
    "Parts drawn for sheets 256 wide: ours are 128."
    for m in('earth','trim','foot'):
        if m in T.m:T.m[m][2]=[a*[2.,1.] for a in T.m[m][2]]
    return T
def moved(f,at,then=None):
    T=Tile();q=Tile();f(q);put(T,fit_uv(q),at);then and then(T);return T
def buttress():return moved(lambda q:O.fin(q,0,17.5,[(-M.Y+4,246),(-M.Y-6,245),(-M.Y-12,238),(-M.Y-15,215),(-M.Y-20,170),(-M.Y-30,118),(-M.Y-46,62),(-M.Y-60,24),(-M.Y-67,4),(-M.Y-69,-6)],6.5,'earth',60),(0,256,0),lambda T:split(T,'earth',lambda V:np.where((V[...,1]<-F-3)&(V[...,2]<247),np.abs(V[...,0])-11.6+.5*noise(V,18,50,83),-1.),'trim'))
def spout():
    a,b=O.SPOUT,O.top;O.SPOUT,O.top=((0,-1),),lambda x:np.asarray(LOW)
    try:return moved(O.spouts,(0,256,0))
    finally:O.SPOUT,O.top=a,b
LOOSE=dict(beams=beams,beams2=lambda:beams(2,4),buttress=buttress,spout=spout,steps=lambda:moved(O.steps,(-DOOR[0],256,0)),awning=lambda:moved(O.awning,(-DOOR[0],256,0)),sill=lambda:moved(O.sill,(-WIN[0],256,0)))
BANDS={**{'foot_'+k:(lambda k=k:foot(k)) for k in('bay','pier','pier_but','corner','fill','fill_l')},**{'wall_'+k:(lambda k=k:wall(k)) for k in('bay','door','window','pier','corner','fill','fill_l')},**{'wall_bay_'+k:(lambda k=k:wall('bay',k)) for k in 'abcd'},**{'wall_corner_'+k:(lambda k=k:wall('corner','corner_'+k)) for k in 'ab'},
 **{f'edge_{k}':(lambda k=k:edge(k)) for k in('bay','pier','corner','fill','fill_l')},'edge_bay_high':lambda:edge('bay',HIGH),'edge_pier_high':lambda:edge('pier',HIGH),'edge_up':lambda:edge('bay',LOW,HIGH),'edge_down':lambda:edge('bay',HIGH,LOW)}
PIECES={**BANDS,'roof':roof,'roof_fill':lambda:roof(FILL,phase=176.),**LOOSE};MADE={}
def piece(k):
    if k not in MADE:MADE[k]=PIECES[k]()
    return MADE[k]
# ---- a house = a plan
class Plan:
    """nx x ny cells, the middle of the first cell at (x, y). front, back, left, right: a letter a cell, as seen from outside, left to right: . plain, D door, W window. but = borders with a buttress: (side, number of the border).
    hump = (first, last) cell of the high parapet on the long sides, its steps included; fill = one filler at the +x end; spouts = (side, place along it from the middle of its first cell)."""
    def __init__(s,at,nx,ny,front,back=None,left=None,right=None,but=(),hump=None,fill=False,spouts=(),awning=False,spots=(),wear=1.,seed=1):
        s.at,s.nx,s.ny,s.but,s.hump,s.fill,s.spouts,s.wear,s.seed=np.array(at,float),nx,ny,set(but),hump,fill,spouts,wear,seed;s.sides=dict(front=front,right=right or '.'*ny,back=back or '.'*nx,left=left or '.'*ny);s.awning=awning;s.L=[];s.bare=dict(spots);s.build()
    def frame(s,side):
        "(turn, function place along the side from its first cell's middle -> (x, y) of the grid line)"
        x0,y0=s.at;e=FILL if s.fill else 0;X=x0+256*(s.nx-1);Y=y0+256*(s.ny-1);return dict(front=(0,lambda a:(x0+a,y0-128)),right=(3,lambda a:(X+128+e,y0+a)),back=(2,lambda a:(X-a,Y+128)),left=(1,lambda a:(x0-128,Y-a)))[side]
    def add(s,name,side,a,z=0.):k,f=s.frame(side);s.L.append((name,(*f(a),z),k,side))
    def build(s):
        s.opens=[];g=np.random.default_rng(s.seed);w=s.wear   # wear 0 = kept, 1 = ordinary, 2 = poor: how many walls have lost plaster, and which variants
        pick=lambda name,key:name+('_'+s.bare[key] if key in s.bare else '' if s.bare else '_'+str(g.choice(list('abc') if w<1.5 else list('bdd'))) if name=='wall_bay' and g.random()<.45*w else '_'+str(g.choice(['a','b'] if w<1.5 else ['b'])) if name=='wall_corner' and g.random()<.45*w else '')
        for side,cells in s.sides.items():
            n=len(cells);long=side in('front','back')
            for i,c in enumerate(cells):
                a=256.*i;s.add('foot_bay',side,a);s.add(pick('wall_'+{'D':'door','W':'window'}.get(c,'bay'),(side,i)),side,a);j=i if side!='back' else n-1-i;kind='bay'
                if s.hump and long:
                    lo,hi=s.hump
                    if lo<j<hi:kind='bay_high'
                    elif j in(lo,hi):kind='up' if (j==lo)==(side!='back') else 'down'
                s.add('edge_'+kind,side,a)
                if c=='D':s.add('steps',side,a);s.opens.append(('D',side,a));s.awning and s.add('awning',side,a)
                if c=='W':s.add('sill',side,a);s.opens.append(('W',side,a))
                if long:s.add('beams',side,a)
                if i<n-1:
                    b=(side,i+1) in s.but;s.add('foot_pier'+('_but' if b else ''),side,a+128);s.add('wall_pier',side,a+128);b and s.add('buttress',side,a+128)
                    s.add('edge_pier'+('_high' if s.hump and long and s.hump[0]<=min(j,n-1-(i+1) if side=='back' else i+1) and max(j,n-1-(i+1) if side=='back' else i+1)<=s.hump[1] else ''),side,a+128)
            m=256.*(n-1)
            if s.fill and long:
                k,a='fill' if side=='front' else 'fill_l',m+96+48 if side=='front' else -96-48;[s.add(f'{b}_{k}',side,a) for b in('foot','wall','edge')];s.add('beams2',side,m+128+48 if side=='front' else -128-48)
            c=m+128+(FILL if s.fill and side=='front' else 0);[s.add(pick('wall_corner',(side,'end')) if b=='wall' else b+'_corner',side,c) for b in('foot','wall','edge')]
        for i in range(s.nx):
            for j in range(s.ny):s.L.append(('roof',(*(s.at+[256*i,256*j]),0.),0,'top'))
        if s.fill:[s.L.append(('roof_fill',(s.at[0]+256*(s.nx-1)+128+48,s.at[1]+256*j,0.),0,'top')) for j in range(s.ny)]
        for side,a in s.spouts:s.add('spout',side,a)
    def tile(s):
        T=Tile()
        for n,at,k,_ in s.L:put(T,piece(n),at,k)
        return T
    def meshes(s):
        "material -> (mesh, tint at every corner), all pieces in their places."
        o=collections.defaultdict(lambda:[[],[],[],[],[]])
        for n,at,k,_ in s.L:
            c,q=[(1,0),(0,1),(-1,0),(0,-1)][k];Q=np.array([[c,q,0],[-q,c,0],[0,0,1.]])
            for m,(a,t) in tinted(n).items():e=o[m];b=sum(len(x) for x in e[0]);e[0].append(a['v']@Q.T+np.array(at));e[1].append(a['n']@Q.T);e[2].append(a['uv']);e[3].append(a['f']+b);e[4].append(t)
        return {m:(dict(v=np.concatenate(v),n=np.concatenate(n),uv=np.concatenate(u),f=np.concatenate(f)),np.concatenate(t)) for m,(v,n,u,f,t) in o.items()}
SHEETS=dict(earth='plaster',trim='limed',brick='brick',foot='field');TINT={}
def tinted(name):
    "A piece's meshes with their vertex colour: dirt and tone, the same at every end (a function of height there)."
    if name in TINT:return TINT[name]
    o={};band=name.split('_')[0];g=dict(foot=1,wall=2,edge=3).get(band,4);half=PIER/2 if 'pier' in name else FILL/2 if 'fill' in name else BAY/2
    for m,a in piece(name).done().items():
        v=a['v'];x,y,z=v.T
        if 'corner' in name:h=np.minimum(x+LEG,LEG-y)
        elif name=='roof':h=128-np.maximum(np.abs(x),np.abs(y))
        else:h=half-np.abs(x)
        h=soft(h/22) if band in('foot','wall','edge') or 'roof' in name else np.ones(len(v));at=np.stack([x,y,z],-1)+ord(name[-1])*37.
        st=noise(at*[1,1,.10],5,22,8);run=noise(at*[1,1,.12],8,40,10);d=0*z
        if m in('earth','trim','brick'):
            if band=='wall':
                d=.55*np.exp(-np.maximum(z,0)/17.)+.45*np.exp(-np.maximum(0,252-z)/12.)+h*.30*np.clip(run,0,2)*np.exp(-np.maximum(0,252-z)/80.)
                if 'corner' not in name and 'fill' not in name:c=x+(128 if 'pier' in name else 0);q=(c+102.4)/51.2;i=np.round(q);d+=h*.70*np.exp(-((q-i)*51.2/4.5)**2)*np.exp(-np.maximum(0,252-z)/(22+18*np.abs(np.sin(i*1.7))))*np.clip(.7+.6*st,0,1.5)
                if name=='wall_window':d+=.75*(np.exp(-((x-34)/6)**2)+np.exp(-((x+34)/6)**2))*soft((66-z)/4)*np.exp(-np.maximum(0,66-z)/26.)*np.clip(.7+.5*st,0,1.4)
            if band=='edge':d=h*.38*np.clip(run+.25,0,2)*np.exp(-np.maximum(0,LOW+20-z)/45.)*(z>286)+.30*np.exp(-np.maximum(0,z-284)/9.)*(z>283)
            if band=='buttress' or band=='steps':d=.5*np.exp(-np.maximum(z+10,0)/17.)
            if band=='foot':d=.35+0*z
        if m=='foot':d=.45*np.exp(-np.maximum(0,z+75)/25.)+.0*z
        tone=1+h*(.05*noise(at,50,150,6)+.025*noise(at*[1,1,.6],18,45,7));dirt=np.clip(d,0,1)[:,None]*.72;t=(1-dirt)*tone[:,None]+dirt*np.array([.30,.27,.22]);o[m]=(a,np.clip(t/1.2,0,1) if m in SHEETS else np.ones((len(v),3))) # our four sheets are 1.2 times too light: a tint can only darken
    TINT[name]=o;return o
ARETHI=dict(at=(-192,-128),nx=3,ny=2,front='DWW',left='.W',but=[('front',1),('front',2)],hump=(0,2),fill=True,spouts=[('front',656),('left',128)],awning=True,spots={('front','end'):'b',('right',0):'c',('back',1):'a'})
ATHREN=dict(at=(-384,-128),nx=4,ny=2,front='DW.W',right='.W',but=[('front',2),('front',3)],hump=(1,3),spouts=[('front',-60)],seed=32)
# ---- the check
def rims(name):
    "Corners on the ends of a piece: material, place, light, texture."
    o=[];c=name.startswith(('foot_corner','wall_corner','edge_corner'));w=BAY/2 if 'pier' not in name and 'fill' not in name else PIER/2 if 'pier' in name else FILL/2;roof_=name.startswith('roof');ends=[(0,-LEG),(1,LEG)] if c else [(0,-w),(0,w)]
    if roof_:h=FILL/2 if 'fill' in name else 128.;ends=[(0,-h),(0,h),(1,-128.),(1,128.)]
    for ax,k in ends:
        m,v,l,u=[],[],[],[]
        for a,q in piece(name).done().items():f=q['f'];e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);on=np.abs(q['v'][:,ax]-k)<.02;i=np.unique(e[on[e].all(1)]);m+=[a]*len(i);v.append(q['v'][i]);l.append(q['n'][i]);u.append(q['uv'][i])
        o.append((np.array(m),np.concatenate(v),np.concatenate(l),np.concatenate(u)))
    if LIGHT and worn(name):      # fewer corners on the end than the plain wall: they must lie ON its outline; then the outline stands for them
        for e,(m,v,l,u) in enumerate(o):
            V,L,U_=profile(name,e);I=lambda A:np.stack([np.interp(v[:,2],V[:,2],A[:,i]) for i in range(A.shape[1])],1);far_=np.abs(I(V)-v).max();turn_=np.degrees(np.arccos(np.clip((unit(I(L))*l).sum(1),-1,1))).max();d=I(U_)-u;tex=np.abs(d-np.round(d)).max()
            if far_>.03 or turn_>1 or tex>.002 or v[:,2].min()>V[0,2]+.01 or v[:,2].max()<V[-1,2]-.01:print('  end',e,'of',name,'leaves the outline: place',far_.round(3),'light',turn_.round(2),'texture',tex.round(4))
            else:o[e]=(np.array(['earth']*len(V)),V,L,U_)
    return o
def check(s,say=6):
    "Every corner on an end needs a partner on another piece: place within .03, light within 1 degree, texture within .002 of a repeat."
    from scipy.spatial import cKDTree
    G,m,v,l,u=[],[],[],[],[];ids={}
    for i,(n,at,k,_) in enumerate(s.L):
        if n in LOOSE:continue
        c,q=[(1,0),(0,1),(-1,0),(0,-1)][k];Q=np.array([[c,q,0],[-q,c,0],[0,0,1.]])
        if n not in RIMS:RIMS[n]=rims(n)
        for a,b,e,f in RIMS[n]:G+=[i]*len(b);m+=[ids.setdefault(x,len(ids)) for x in a];v.append(b@Q.T+np.array(at));l.append(e@Q.T);u.append(f)
    G,m,v,l,u=np.array(G),np.array(m),np.concatenate(v),np.concatenate(l),np.concatenate(u);P=cKDTree(v).query_pairs(.03,output_type='ndarray');P=np.concatenate([P,P[:,::-1]]);P=P[(G[P[:,0]]!=G[P[:,1]])&(m[P[:,0]]==m[P[:,1]])];a,b=P.T
    light=(l[a]*l[b]).sum(1)>np.cos(np.radians(1));d=u[a]-u[b];tex=np.abs(d-np.round(d)).max(1)<=.002;has=np.zeros((3,len(v)),bool)
    has[0,a]=1;has[1,a[light]]=1;has[2,a[light&tex]]=1;name=np.array([n for n,*_ in s.L])[G];roof_=np.char.startswith(name,'roof');why=np.where(~has[0],'no partner',np.where(~has[1],'light',np.where(~has[2],'texture','')));under=roof_&(why=='no partner');why[under]='';names=list(ids)
    print(len(s.L),'pieces,',len(set(name)|{n for n,*_ in s.L}),'different; corners on ends',len(v),'faults',int((why!='').sum()),'(roof ends hidden under a parapet:',int(under.sum()),')')
    B=collections.defaultdict(list);[B[why[i],name[i],names[m[i]]].append(v[i].round(1).tolist()) for i in np.flatnonzero(why!='')]
    for k,p in sorted(B.items(),key=lambda x:-len(x[1]))[:say]:print('  ',*k,len(p),p[:3])
    return not (why!='').any()
RIMS={}
worn=lambda k:k[:5]=='wall_' and k[-2:] in('_a','_b','_c','_d')
def profile(k,e):
    "The outline every wall has at an end, by height: light in the piece's own frame, texture height, place out of the face."
    _,v,l,u=rims('wall_corner' if 'corner' in k else 'wall_bay')[e];i=np.argsort(v[:,2]);return v[i],l[i],u[i]
def hold(T,k):
    "The simplifier makes new light: at the ends it is the plain wall's again."
    for m,(v,n,u) in list(T.m.items()):
        v,n,u=[np.concatenate(a) for a in(v,n,u)]
        for e,(ax,c) in enumerate([(0,-LEG),(1,LEG)] if 'corner' in k else [(0,-BAY/2),(0,BAY/2)]):
            w=np.abs(v[:,ax]-c)<.02;V,L,_=profile(k,e);n[w]=unit(np.stack([np.interp(v[w,2],V[:,2],L[:,i]) for i in range(3)],1))
        T.m[m]=[[v],[n],[u]]
def one(k):
    T=PIECES[k]()
    if LIGHT and (k in LOOSE or worn(k)):
        T=reduce(T,.25 if k in LOOSE else .35)
        if worn(k):hold(T,k)
    return k,T,None
def reduce(T,err):
    "Fewer triangles: no surface moves more than err units. All materials at once, so that no crack opens between them."
    sys.path[:0]=[str(R/'pipe')];import far
    d=T.done();ms=list(d);b=0;v,u,f=[],[],[]
    for i,m in enumerate(ms):v.append(d[m]['v']/64*.9144);u.append(d[m]['uv']+[1000*i+500,0]);f.append(d[m]['f']+b);b+=len(v[-1])
    q,_=far.fewer(dict(v=np.concatenate(v),uv=np.concatenate(u),f=np.concatenate(f)),err*.9144/64,small=False);o=Tile();w=np.floor(q['uv'][q['f'][:,0],0]/1000).astype(int)
    for i,m in enumerate(ms):
        c=q['f'][w==i].ravel()
        if len(c):o.add(m,q['v'][c]*64/.9144,q['n'][c],q['uv'][c]-[1000*i+500,0])
    return o
def build(names=PIECES):
    "All pieces at once, four at a time."
    from concurrent.futures import ProcessPoolExecutor as E
    with E(4) as p:
        for k,T,_ in p.map(one,[k for k in names if k not in MADE]):MADE[k]=T
def any_order():
    "Stronger than the two houses: every end of every piece against one end of the plain bay, whatever stands beside it. Parapet ends: low or high."
    bad=0
    for band in('foot','wall','edge'):
        ref={}
        for n in BANDS:
            if not n.startswith(band):continue
            if n not in RIMS:RIMS[n]=rims(n)
            for e,(m,v,l,u) in enumerate(RIMS[n]):
                side=('corner' in n and e==1);t=v if not side else v@np.array([[0,1,0],[-1,0,0],[0,0,1.]]).T@np.diag([1,1,1.]);lt=l if not side else l@np.array([[0,1,0],[-1,0,0],[0,0,1.]]).T
                K=np.c_[t[:,1:],lt,(u[:,1])];K=K[np.lexsort(np.round(K,2).T)];key=int(round(v[:,2].max()));r=ref.setdefault(key,(n,K));ok=len(K)==len(r[1]) and __import__('scipy.spatial',fromlist=['cKDTree']).cKDTree(r[1]).query(K)[0].max()<.05
                if not ok:bad+=1;print('  end',e,'of',n,'differs from',r[0],len(K),len(r[1]))
        print(band,len(ref),'outline(s) for all ends:',sorted(ref))
    return not bad
def store(name,q):
    J=R/'work/tiles/house';o={};L=[]
    for i,(m,(a,t)) in enumerate(q.items()):o.update({f'{i}_{k}':a[k] for k in('v','n','uv','f')});o[f'{i}_c']=t;L.append((m if m[:5]=='cloth' else 'k_'+m,json.dumps(COLOUR[m]) if m in COLOUR else str(R/f'out/textures/remake/hlaalu/{SHEETS.get(m,m)}.png')))
    np.savez(J/f'{name}.npz',**o);(J/f'{name}.json').write_text(json.dumps(L))
COLOUR={}
def shelf():
    "All pieces in rows, for the picture of the kit."
    s=object.__new__(Plan);s.L=[];x=0;y=0
    for row in(['edge_bay','edge_bay_high','edge_up','edge_down','edge_pier','edge_pier_high','edge_corner','edge_fill'],['wall_bay','wall_bay_a','wall_bay_b','wall_bay_c','wall_bay_d','wall_door','wall_window'],['foot_bay','foot_pier','foot_pier_but','foot_corner','foot_fill','wall_pier','wall_corner','wall_corner_a','wall_corner_b','wall_fill','beams'],['buttress','steps','awning','sill','spout','beams2']):
        x=0
        for n in row:
            v=np.concatenate([np.concatenate(a[0]) for a in piece(n).m.values()]);lo,hi=v.min(0),v.max(0);s.L.append((n,(x-lo[0],0.,y-lo[2] if n[:4]!='edge' else y-258.),0,''));x+=hi[0]-lo[0]+46
        y-=dict(edge_bay=310,wall_bay=310,foot_bay=310).get(row[0],0)
    return s
def scene():
    "Everything the pictures need, into work/tiles/house: both houses, the shelf of pieces, the props outside."
    from house import save
    build();A,B=[Plan(**p) for p in(ARETHI,ATHREN)];COLOUR.update(cloth_a=[.158,.034,.016],cloth_b=[.342,.195,.061]);store('kit_a',A.meshes());store('kit_b',B.meshes());store('kit_c',Plan(**ATHREN,wear=2.).meshes());store('kit_d',Plan(**ATHREN,wear=0.).meshes());store('kit_all',shelf().meshes())
    O.write(save,False);T=Tile();D=(-384.,-256.)
    put(T,M.leaf(0),(*D,128),1);put(T,H.TILES['in_hlaalu_doorjamb_load'](),(*D,128),1)
    for side,i in(('front',1),('front',3),('right',1)):k,f=B.frame(side);w=M.window();c,q=[(1,0),(0,1),(-1,0),(0,-1)][k];x,y=f(256.*i);d=np.array([-M.WIN[0],256.]);put(T,w,(x+c*d[0]+q*d[1],y-q*d[0]+c*d[1],0),k)
    V=np.array([[(-2600,-2600,GROUND),(2600,-2600,GROUND)],[(-2600,2600,GROUND),(2600,2600,GROUND)]],float);T.grid('grout',V,V[...,:2]/256,flip=False);save('extra_b',T.done())
if __name__=='__main__':
    build();n=lambda T:sum(len(np.concatenate(x[0]))//3 for x in T.m.values());print({k:n(piece(k)) for k in PIECES});A,B=[Plan(**p) for p in(ARETHI,ATHREN)];ok=[any_order(),check(A),check(B)]
    if 'save' in sys.argv:store('kit_a',A.meshes());store('kit_b',B.meshes());store('kit_all',shelf().meshes())
    sys.exit(not all(ok))
