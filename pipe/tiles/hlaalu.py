"""The Hlaalu house: its parts, and the tiles cut out of it. Frame of a part: the tile as Morrowind places it, wall faces at -118, border at +-128, floor -123, ceiling 123.
How it is built: a skin of dark clay that runs into the ceiling without an edge, below it a bench of pale clay with two tied rods; between the two clays a raked joint. Three tied poles stand where
two tiles meet: the middle one goes to the hub, the outer ones over to the next posts. Reed mats on laths, a floor laid in rings round the hub.
What must stay, from the old tiles: wall faces, floor, ceiling, door opening, places of posts and ribs on the borders.
Whatever crosses a border is drawn whole, in the frame of its post or hub, by both tiles, and cut there."""
import numpy as np
from shape import Tile,beam,wave,end,line,unit
B,W,F,C=128.,118.,-123.,123.
BOX=[((1,0,0),B),((-1,0,0),B),((0,1,0),B),((0,-1,0),B)]
LOW=-56.;RAD=44.                                             # the bench's edge at a post; the round corner of a room
fold=lambda t:np.abs((t+np.pi/4)%(np.pi/2)-np.pi/4)          # angle from the nearest quarter: texture round a hub and back, so every tile finds it the same at its border
run=lambda q:np.concatenate([[0],np.cumsum(np.hypot(*np.diff(np.asarray(q,float),axis=0).T))])
soft=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
class Plan:
    "A stretch of wall in plan, from border to border and one column beyond: p = places of the wall face, n = way into the room, s = place along it in units of texture (whole sheets of 256 from border to border), hug = 0 at the border, mid = 0 at the posts and 1 between, corner = 1 in a round corner."
    def __init__(o,p,n,s,mid,corner,off=0.,back=False):o.p,o.n,o.s,o.mid,o.corner,o.off=np.array(p,float),np.array(n,float),np.array(s,float),mid,corner,off;L=o.L=o.s[-2];o.hug=soft(np.minimum(np.abs(o.s),np.abs(L-o.s))/48)*(not back);o.u=np.minimum(np.abs(o.s),np.abs(L-o.s)) if back else o.s
    def at(o,p,z):p,z=np.broadcast_arrays(np.asarray(p,float)+o.off,np.asarray(z,float));return np.stack([o.p[:,0]+o.n[:,0]*p,o.p[:,1]+o.n[:,1]*p,z],-1)
def turned(side,q):c,s=[(1,0),(0,1),(-1,0),(0,-1)][side];return np.asarray(q,float)@np.array([[c,s],[-s,c]])
def straight(side):
    a=np.arange(-13,14)*B/12;return Plan(turned(side,np.stack([a,0*a-W],1)),turned(side,np.stack([0*a,0*a+1],1)),a+B,np.abs(np.sin((a+B)/256*np.pi)),0*a)
def round_corner():
    "Along -x from the border, round the corner, along -y to the other border."
    m=18;a=np.linspace(B,RAD-W,m+1);d=a[0]-a[1];t=np.linspace(np.pi,1.5*np.pi,15)[1:-1];P=[(-W,B+d)]+[(-W,y) for y in a]+[(RAD-W+RAD*np.cos(x),RAD-W+RAD*np.sin(x)) for x in t]+[(x,-W) for x in a[::-1]]+[(B+d,-W)]
    N=[(1,0)]*(m+2)+[(-np.cos(x),-np.sin(x)) for x in t]+[(0,1)]*(m+2);s=run(P);s=(s-s[1])/(s[-2]-s[1])*512;e=np.abs(s-256);return Plan(P,N,s,np.abs(np.sin(s/512*np.pi)),soft(1.6-e/50))
def column():
    "Round the free end of a wall at (+, +): at both borders it is a wall 10 units behind its face."
    t=np.linspace(1.5*np.pi+np.pi/20,np.pi-np.pi/20,13);n=np.stack([np.cos(t),np.sin(t)],1);k=np.linspace(-1,11,13);return Plan(np.zeros((13,2))+B,n,k*6.4,0*t,0*t,B-W,True)
def sheet(T,mat,L,p,z,v,size=256.):
    "Rows (p from the wall face, z) of a wall, facing the room."
    V=L.at(p,z);n=np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1));T.grid(mat,V,np.stack(np.broadcast_arrays(L.u[None]/size,v),-1),BOX,flip=(n[...,:2]*L.n).sum()<0)
def skin(T,L):
    "Bench, joint and wall, one above the other."
    s,g,mid,co=L.s/L.L*2*np.pi*L.L/256,L.hug,L.mid,L.corner
    h=LOW-(11 if co.any() else 15)*mid**1.5;bump=g*(.9*np.sin(2*s+1)+.8*np.sin(3*s+3)+.55*np.sin(5*s+5)+.3*np.sin(8*s+2));jz=g*(.7*np.sin(4*s+.4)+.5*np.sin(7*s+2)+.3*np.sin(11*s+4))
    def face(z):
        "The clay above the joint: how far it stands from the wall face. In a round corner it swells into a bracket for the rib."
        hand=.55*np.sin(4*s+z/11+1.3*np.sin(z/29))+.45*np.sin(7*s-z/9+2)+.4*np.sin(10*s+z/7+np.sin(3*s));k=np.clip((z-58)/65,0,1);w=soft((z+14)/50)**1.3*(1-soft((z-38.6)/3.6));e=np.abs(L.s-L.L/2)*.924
        return 2.5+(52-16*co)*(1-np.cos(np.pi/2*k))+1.2*np.sin(z/23)+g*np.clip((92-z)/60,0,1)*bump+g*hand+(co>0)*23*w*np.cos(np.pi/2*np.clip(e/(17+21*w),0,1))**1.5
    foot=np.array([(29,F-2),(31,F+8),(30.5,F+26)]);edge=np.array([(28.5,-22),(25.5,-9),(20,-2.5),(13,-.5),(8,.6),(5.6,2.)]);lip=np.array([(1.9,5),(1.7,8.5),(1.75,11.6),(1.3,13.3),(.2,14.3),(-4.,14.6)])
    p=[a+0*s for a,_ in foot]+[a+bump*.9 for a,_ in edge]+[a+face(h+z) for a,z in lip];z=[b+0*s for _,b in foot]+[h+b for _,b in edge]+[h+b+jz*min(1,b/11) for _,b in lip];p,z=np.array(p),np.array(z);p[1:3]+=bump*.9;c=np.array([*foot[:,0],*edge[:,0],4.4,4.2,4.2,3.8,2.7,0]);d=np.array([*foot[:,1],*(LOW+edge[:,1]),*(LOW+lip[:,1])]);sheet(T,'lime',L,p,z,run(np.stack([c,d],1))[:,None]/256)
    q=[(-3.6,14.1),(-3.9,15.4),(-3.6,16.7)];sheet(T,'grout',L,np.array([a+face(h+b) for a,b in q]),np.array([h+b+jz for _,b in q]),np.array([0,1.3,2.6])[:,None]/256)
    z=np.array([h+b+jz for b in(16.3,16.6,17.8,20.5)]+[(h+20.5+jz)*(1-k)+23*k for k in np.linspace(0,1,9)[1:]]+[x+0*s for x in(28,32.5,36,38.4,39.6,40.8,42.2,46,52,58,64,72,80,88,96,104,112,118,C)]);d=np.zeros(len(z));d[:3]=-4.,-1.,-.2
    sheet(T,'clay',L,np.array([face(a)+b for a,b in zip(z,d)]),z,z/256+.5)
    # two bent rods along the bench's edge, tied
    for i,(pp,dz,r) in enumerate(((25,-2.,2.1),(20.8,0.,1.8))):Q=L.at(pp+bump*.9,h+dz);beam(T,'rail',Q,r,r,wave(i+1,.25,L.s,8,np.pi/2,g),BOX,sides=8,square=0.,u=L.u,v0=.1*i)
    n=int(round(L.L/42.667));Q=L.at(22.9+bump*.9,h-.9)
    for k in range(n):
        i=int(np.argmin(np.abs(L.s-(k+.5)*L.L/n)));d=Q[i+1]-Q[i-1];tie(T,Q[i],d,(*L.n[i],0),4.9,3.4,3,2.)
def cord(T,Q,out,d,u,r=1.15,cut=()):
    "Rope that lies on something: only its outer side. out = away from what it lies on, d = across the rope."
    a=np.radians([-105,-38,38,105]);P=np.stack([Q+r*(np.cos(x)*out+np.sin(x)*d) for x in a]);n=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));T.grid('rope',P,np.stack(np.broadcast_arrays(np.asarray(u)[None]/24,np.arange(4)[:,None]*.075),-1),[*BOX,*cut],flip=(n*out).sum()<0)
def tie(T,c,d,x,rx,ry,turns,pitch,sides=10):
    "Rope wound round something thin: middle c, along d, half widths rx (towards x) and ry; one line from the first turn to the last."
    d=unit(np.array(d,float));x=np.array(x,float);x=unit(x-d*(x@d));y=np.cross(d,x);t=np.linspace(0,2*np.pi*turns,turns*sides+1);k=(np.abs(np.cos(t))**3+np.abs(np.sin(t))**3)**(-1/3);o=((rx*k*np.cos(t))[:,None]*x+(ry*k*np.sin(t))[:,None]*y);cord(T,np.array(c)+o+((t/(2*np.pi)-turns/2)*pitch)[:,None]*d,unit(o),np.broadcast_to(d,o.shape),t*(rx+ry)/2)
def pole(T,Q,r0,r1,seed,up,mat='timber',v0=0.,sides=12,rough=.5,steps=4,cut=()):
    Q=line(Q,steps);u=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]);beam(T,mat,Q,r0+(r1-r0)*u/u[-1],r0+(r1-r0)*u/u[-1],wave(seed,rough,u,sides),[*BOX,*cut],sides=sides,square=0.,u=u,v0=v0,up=up)
MID=[(12,-64),(11.6,-20),(12,20),(14,56),(27,84),(58,103),(118,111),(180,112),(222,110)]        # the middle pole: way from the wall face, height; it ends inside the hub
class Post:
    "Where two tiles meet at a wall: w = place on the wall face, o = way into the room (0..3 = +x +y -x -y)."
    def __init__(p,w,o):p.w=np.array(w,float);p.o=np.array([(1,0),(0,1),(-1,0),(0,-1)][o],float);p.s=np.array([-p.o[1],p.o[0]])
    def __call__(p,a,q,z):return np.array([*(p.w+p.o*a+p.s*q),z])
def middle(T,P,to='hub'):
    "to = 'hub', or the length of an arch that goes along the border to a post on the other side."
    if to=='hub':Q=[P(a,0,z) for a,z in MID]
    else:A=[(a,z) for a,z in MID[:6]];Q=[P(a,0,z) for a,z in A]+[P(to/2,0,107)]+[P(to-a,0,z) for a,z in A[::-1]]
    pole(T,Q,8.6,7.2 if to=='hub' else 8.6,40,(*P.s,0),v0=.13)
TIES=((-46,4,0),(30,5,0),(52,3,1))                                                           # height, turns, how much wider
def bound(T,P):
    "The ropes round the three poles of a wall: flat turns, for the round end of a wall has to meet them."
    t=np.radians(np.linspace(-25,205,21));k=(np.abs(np.cos(t))**3+np.abs(np.sin(t))**3)**(-1/3)
    for z,n,e in TIES:
        q,a=(21.7+e)*k*np.cos(t),(10.5+e)*k*np.sin(t);Q=np.stack([P(10.5+b,c,z) for b,c in zip(a,q)]);o=unit(np.stack([P(b,c,0)-P(0,0,0) for b,c in zip(a/10.5**2,q/21.7**2)]));u=run(np.stack([q,a],1));u=np.abs(u-u[10])
        for i in range(n):h=np.array([0,0,(i-(n-1)/2)*2.3]);cord(T,Q+h,o,np.broadcast_to([0,0,1.],o.shape),u)
def bound_column(T):
    t=np.linspace(np.pi-np.pi/16,1.5*np.pi+np.pi/16,11);o=np.stack([np.cos(t),np.sin(t),0*t],1);u=np.minimum(np.abs(t-np.pi),np.abs(t-1.5*np.pi))*31
    for z,n,e in TIES:
        for i in range(n):cord(T,np.array([B,B,z+(i-(n-1)/2)*2.3])+o*(31+e),o,np.broadcast_to([0,0,1.],o.shape),u)
def arch(T,A,Z,seed,v0=.2):
    "Pole from one bundle over to the next: A, Z = its two feet, each a list of places from the bench up to where it leaves the wall."
    a,b=A[-1],Z[-1];d=unit(b-a);top=[(a+(b-a)*f)*[1,1,0]+[0,0,z] for f,z in((.13,91),(.30,101),(.5,104.5),(.70,101),(.87,91))];pole(T,A+top+Z[::-1],7.4,7.4,seed,(-d[1],d[0],0),v0=v0);return (a+b)/2*[1,1,0],np.array([-d[1],d[0],0])
def outer(P,q):
    "Foot of the pole beside the middle one, q = +-1: on which side."
    return [P(a,q*b,z) for a,b,z in((10,13.3,-64),(9.6,12.8,-10),(12,14.5,44),(23,27,74))]
def crossing(T,c,d,z=108.):
    "Ropes where an arch goes under the rib to the hub; d = along that rib."
    e=np.array([-d[1],d[0],0]);tie(T,[*c[:2],z],e,d,9.3,12.6,3,2.4,14);tie(T,[*c[:2],z],d,e,9.6,12.6,3,2.4,14)
def roof(T,x,y):
    "Reed mats on laths round the hub (x, y): two fields in this tile, their reeds across the laths; the laths go from rib to rib like the threads of a web."
    h=np.array([x,y],float);sx,sy=-np.sign(h);far=np.array([-x,-y]);T.solid.append((x,y,26.,92.))
    for k,(c,ax) in enumerate(((np.array([-x,y]),np.array([sx,0])),(np.array([x,-y]),np.array([0,sy])))):
        dg=unit(np.array([sx,sy]));m=unit(ax+dg);e=np.array([-m[1],m[0]]);V=np.array([[*h,C],[*c,C],[*far,C]]);V=V if np.cross(V[1]-V[0],V[2]-V[0])[2]<0 else V[[0,2,1]];T.tris('reed',V,np.tile([0,0,-1.],(3,1)),np.stack([(V[:,:2]-h)@m/128+.3*k,(V[:,:2]-h)@e/128+.21*k],-1))
        side=dg-ax*(dg@ax)
        for j,r in enumerate((50,78,106,134,162,190,218)):
            p,q=h+ax*r+unit(side)*3.2,h+dg*r*1.06
            if np.abs(q-h).max()>205 and r>200:continue
            pole(T,[[*(p+(q-p)*f),119.9] for f in(0,.35,.7,1.02)],2.5,2.1,j*8+k,(0,0,1),'rail',.07*(j+3*k),7,.3,2)
def boss(T,x,y):
    "The hub where eight ribs meet: turned, with two grooves, and a flower of eight petals cut into its face."
    pr=[(31,C),(32.5,118),(33,108),(32,104),(29.5,102.5),(29.5,101),(32,99.5),(32.5,95.5),(30.5,92.5),(28,91.5),(26.5,93.5),(25,95),(22,93),(16,89.5),(10,88),(8.5,89.5),(7,91),(5.5,88.5),(3,87),(1.2,86.8)];t=np.linspace(0,2*np.pi,65);r=np.array([[a*(1+(.06 if 12<a<27 else 0)*np.cos(8*t)) for a,_ in pr]])[0]
    z=np.array([b+(5.5 if 8.6<a<24 else 0)*np.abs(np.cos(4*t)) for a,b in pr]);V=np.stack([x+r*np.cos(t),y+r*np.sin(t),z],-1);n=np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1));T.grid('plank',V,np.stack(np.broadcast_arrays(run(pr)[:,None]/128,fold(t)[None]*30/128),-1),BOX,flip=n[-4,:,2].mean()>0);q=V[-1];c=np.array([x,y,86.7]);v=np.stack([np.broadcast_to(c,(64,3)),q[1:],q[:-1]],1).reshape(-1,3);T.tris('plank',v,np.broadcast_to((0,0,-1.),v.shape),np.zeros((len(v),2))+[.45,.1],BOX)
RINGS=[0.,25.,56.,90.,121.,157.,188.,224.,256.,290.,322.,360.]
def half(P,m,k):
    "Outline P without what lies beyond m*x = k."
    d=P@m-k;o=[]
    for i in range(len(P)):
        j=(i+1)%len(P)
        if d[i]<=0:o.append(P[i])
        if d[i]*d[j]<0:o.append(P[i]+(P[j]-P[i])*d[i]/(d[i]-d[j]))
    return np.array(o).reshape(-1,2)
def floor(T,x,y,seed,walls=(),opening=(),behind=(),middle=None):
    """Slabs laid in rings round the hub (x, y), worn round at the edges, dirt in the joints. A quarter of the rings lies in the tile. The slabs on its two sides are the same in all four quarters; the others follow the seed.
    walls: sides with a bench, which hides slabs; opening: sides without a hub, where the slabs end in a straight joint. behind: like walls, but only for the slabs across a border, where the next tile has a bench. All as (axis, sign).
    middle: for a tile with two hubs, (axis, sign) of the other hub: the rings end in a straight joint half way to it."""
    a=np.linspace(-B,B,5);X,Y=np.meshgrid(a,a)
    if not middle or middle[1]>0:T.grid('grout',np.stack([X,Y,0*X+F-1.1],-1),np.stack([X/256+.5,Y/256+.5],-1),flip=True)
    q0=[(1,1),(-1,1),(-1,-1),(1,-1)].index((-int(np.sign(x)),-int(np.sign(y))));j=1.15
    def slab(i,e0,e1,g,quarter,across=False):
        r0,r1=RINGS[i],RINGS[i+1];w=lambda b,r,t:r+(1.*np.sin(4*round(r/44)*t+b)+.6*np.sin(4*round(r/20)*t+2*b) if b>1 else 0.);m=max(2,int((e1-e0)*r1/10))
        t=np.linspace(e0+j/r1,e1-j/r1,m+1);o=w(i+1,r1,t)-j;out=np.stack([o*np.cos(t),o*np.sin(t)],1)
        if i:t=np.linspace(e0+j/r0,e1-j/r0,m+1)[::-1];o=w(i,r0,t)+j;inn=np.stack([o*np.cos(t),o*np.sin(t)],1)
        else:inn=np.array([[j,j]])*1.4
        mid=lambda A,Z:[A+(Z-A)*f+g.normal(0,.35,2) for f in(.33,.66)] if i else [];Q=np.array([*out,*mid(out[-1],inn[0]),*inn,*mid(inn[-1],out[0])]);dz,tl,uv0,an=g.normal(0,.4),g.normal(0,.006,2),(g.integers(0,4,2)+.5)/4,g.uniform(0,6.28)
        k=[(1,0),(0,1),(-1,0),(0,-1)][quarter];M=np.array([[k[0],k[1]],[-k[1],k[0]]]);Q=Q@M;tl=tl@M;ro=np.array([[np.cos(an),-np.sin(an)],[np.sin(an),np.cos(an)]]);c=Q.mean(0);hid=[(Q[:,ax]+(x,y)[ax])*sg>W-28 for ax,sg in [*walls,*(behind if across else ())]]
        if i==0:t=np.arange(-1,10)*np.pi/16;e=np.stack([np.cos(t),np.sin(t)],1)@M;V=np.array([np.c_[e*a+[x,y],0*t+F+b] for a,b in((.01,.25),(10,.25),(20,.2),(22.3,0),(23.4,-.6),(23.7,-1.6))]);f=fold(t);T.grid('stone',V,np.array([.37,.62])+np.array([.01,10,20,22.3,23.4,23.7])[:,None,None]/256*np.stack([np.cos(f),np.sin(f)],-1),BOX,flip=np.cross(V[2,4]-V[1,4],V[1,5]-V[1,4])[2]<0);return
        if any(v.all() for v in hid):return
        for ax,sg in opening:n=np.zeros(2);n[ax]=sg;Q=half(Q,n,B-j-(x,y)[ax]*sg)
        if middle:n=np.zeros(2);n[middle[0]]=middle[1];Q=half(Q,n,B-j)
        if len(Q)<3 or np.ptp(Q,0).min()<9:return
        c0,c=c,Q.mean(0);V=[];thin=min(1,np.ptp(Q,0).min()/16)*(.45 if any(((Q[:,ax]+(x,y)[ax])*sg).max()>B-j-.01 for ax,sg in opening) else 1)
        for ins,h in((0,-1.6),(.25,-.75),(.9,-.2),(2.2,0),(None,.1)):dl=np.linalg.norm(Q-c,axis=1,keepdims=True);q=Q+(c-Q)*np.minimum(.8,thin*ins/np.maximum(dl,1e-6)) if ins is not None else Q+(c-Q)*.999;V.append(np.c_[q+[x,y],F+dz+h+(q-c0)@tl])
        V=np.array(V);V=np.concatenate([V,V[:,:1]],1);n=np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1));T.grid('stone',V,((V[...,:2]-[x,y]-c0)@M.T@ro)/256*.8+uv0,BOX,flip=n[2:4,:,2].mean()<0)
    slab(0,0,np.pi/2,np.random.default_rng(seed),q0)
    for i in range(1,len(RINGS)-1):
        g=np.random.default_rng(700+i);n=max(2,round(np.pi/2*(RINGS[i]+RINGS[i+1])/2/43));st=np.pi/2/n;e0,e1=-st*g.uniform(.3,.7),0.;e1=e0+st*g.uniform(.86,1.14);own=np.random.default_rng(1000*seed+i)
        for k in(0,1):slab(i,e0,e1,np.random.default_rng(800+i),(q0+k)%4,True)                  # the slab across the border, once at each side of the quarter
        cuts=np.linspace(e1,np.pi/2+e0,n);cuts[1:-1]+=own.uniform(-.16,.16,max(0,n-2))*st
        for a,b in zip(cuts[:-1],cuts[1:]):slab(i,a,b,own,q0)
def corner():
    "in_hlaalu_room_corner: walls at -x and -y, open to +x and +y, the hub at the corner (+, +)."
    T=Tile();floor(T,B,B,1,walls=((0,-1),(1,-1)));skin(T,round_corner());P,Q=Post((B,-W),1),Post((-W,B),0)
    for q in(P,Q):middle(T,q);bound(T,q)
    c,d=arch(T,outer(P,1),outer(Q,-1),50);r0=246*np.sqrt(2)-RAD*(np.sqrt(2)-1);e=np.sqrt(.5);pole(T,[[B-(r0-p)*e,B-(r0-p)*e,z] for p,z in((5.5,33),(8,48),(18,67),(42,88),(88,104),(150,114.5),(230,114.5),(r0-24,111))],8.8,7.,60,(-e,e,0),v0=.3)
    crossing(T,c,np.array([e,e,0]),109.5);roof(T,B,B);boss(T,B,B);return T
def door2():
    "in_hlaalu_room_door2: wall at -x, open to -y (hub at (+, -)) and to +x, the doorway in +y between a wall post and the free end of a wall."
    T=Tile();floor(T,B,-B,2,walls=((0,-1),),opening=((1,1),),behind=((1,1),));skin(T,straight(3));skin(T,column());bound_column(T);P,Q,R=Post((-W,-B),0),Post((-W,B),0),Post((B,W),3)
    for q in(P,Q):bound(T,q)
    middle(T,P);middle(T,R);middle(T,Q,235.)
    e=np.sqrt(.5);foot=lambda p,z:np.array([B-(10+p)*e,B-(10+p)*e,z]);c,d=arch(T,outer(P,1),[foot(a,z) for a,z in((11,-64),(10.8,-10),(13,44),(30,74))],51,.37)
    A=outer(Q,-1);a=A[-1];h=np.array([B,-B,0.]);v=h-a*[1,1,0];l=np.linalg.norm(v);v/=l;pole(T,A+[a*[1,1,0]+v*p+[0,0,z] for p,z in((22,90),(66,105),(126,114),(206,114.5),(l-24,111))],7.8,7.,61,(-v[1],v[0],0),v0=.41);k=((c-a)*[1,1,0])@v;crossing(T,a*[1,1,0]+v*k,v,109.5)
    pole(T,[(-B+24,B,118.),(-40,B,118.),(40,B,118.),(B-24,B,118.)],5.,5.,70,(0,1,0),v0=.6,sides=10,rough=0.)
    roof(T,B,-B);boss(T,B,-B);return T
def door1():
    "in_hlaalu_room_door1: wall at -x, open to +y and to +x (hub at (+, +)), the doorway in -y between a wall post and the free end of a wall."
    T=Tile();floor(T,B,B,5,walls=((0,-1),),opening=((1,-1),),behind=((1,-1),));skin(T,straight(3));K=Tile();skin(K,column());bound_column(K)
    for m,q in K.turned(1).m.items():T.add(m,*[np.concatenate(a) for a in q])
    P,Q,R=Post((-W,B),0),Post((-W,-B),0),Post((B,-W),1)
    for q in(P,Q):bound(T,q)
    middle(T,P);middle(T,R);middle(T,Q,235.);e=np.sqrt(.5);foot=lambda p,z:np.array([B-(10+p)*e,(10+p)*e-B,z]);c,d=arch(T,outer(P,-1),[foot(a,z) for a,z in((11,-64),(10.8,-10),(13,44),(30,74))],53,.37)
    A=outer(Q,1);a=A[-1];h=np.array([B,B,0.]);v=h-a*[1,1,0];l=np.linalg.norm(v);v/=l;pole(T,A+[a*[1,1,0]+v*p+[0,0,z] for p,z in((22,90),(66,105),(126,114),(206,114.5),(l-24,111))],7.8,7.,62,(-v[1],v[0],0),v0=.41);crossing(T,a*[1,1,0]+v*(((c-a)*[1,1,0])@v),v,109.5)
    pole(T,[(-B+24,-B,118.),(-40,-B,118.),(40,-B,118.),(B-24,-B,118.)],5.,5.,70,(0,1,0),v0=.6,sides=10,rough=0.);roof(T,B,B);boss(T,B,B);return T
def between(T):
    "The field between two hubs at (+-, -): a pole from hub to hub on the border, the same from both sides; one mat, its laths from rib to rib."
    x=np.array([-B+24,-70.,0,70,B-24]);Q=np.stack([x,0*x-B,111+1.5*np.cos(x/104*np.pi/2)],1);beam(T,'timber',Q,8.2,8.2,np.zeros((5,13)),BOX,sides=12,square=0.,u=np.abs(x),v=lambda t:np.abs((t+np.pi/2)%(2*np.pi)-np.pi)*8.2,v0=.55)
    V=np.array([(-B,-B,C),(-B,B,C),(B,B,C),(-B,-B,C),(B,B,C),(B,-B,C)]);T.tris('reed',V,np.tile([0,0,-1.],(6,1)),np.stack([(V[:,1]+B)/128+.3,V[:,0]/128+.21],-1))
    for j,r in enumerate((50,78,106,134,162,190)):s=(-1)**j;pole(T,[[s*(B-3.2)*f,-B+r+.8*np.sin(4*f+j),119.9] for f in(-1,-.4,.3,1)],2.5,2.1,90+j,(0,0,1),'rail',.13*j,7,.3,2)
def side():
    "in_hlaalu_room_side: wall at +y, open on the three other sides, hubs at (+-, -)."
    T=Tile();floor(T,B,-B,3,walls=((1,1),),middle=(0,-1));floor(T,-B,-B,4,walls=((1,1),),middle=(0,1));skin(T,straight(2));P,Q=Post((-B,W),3),Post((B,W),3)
    for q in(P,Q):middle(T,q);bound(T,q)
    arch(T,outer(P,1),outer(Q,-1),52,.11);between(T)
    for x in(-B,B):boss(T,x,-B);T.solid.append((x,-B,26.,92.))
    return T
def path(n=20,foot=F):
    "The door opening: up, round, down. Returns places (y, z) on radius 1 as (centre y, centre z, dy, dz)."
    a=np.linspace(np.pi,0,n+1);up=[(0,z,-1,0) for z in np.linspace(foot,20,6)];return np.array(up+[(0,28.9,np.cos(t),np.sin(t)) for t in a]+[(0,z,1,0) for z in np.linspace(20,foot,6)])
def jamb():
    "in_hlaalu_doorjamb_load: wall across the border at x = 0 with an arched opening in a fat roll of pale clay, the joint round it; the room lies at -x."
    T=Tile();X=-12.1;Q=path();n=len(Q);l=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(Q[:,:2]+78*Q[:,2:],axis=0).T))]);ring=lambda pr:np.stack([np.stack([0*Q[:,0]+x,Q[:,0]+r*Q[:,2],Q[:,1]+r*Q[:,3]],-1) for r,x in pr])
    for m,pr in(('lime',[(90.6,X+4.4),(90.4,X-.4),(89.6,X-1.6),(87.6,X-3.4),(84,X-7.6),(79.6,X-10.2),(74.6,X-10.9),(70.4,X-9.5),(67.4,X-6),(65.4,X-1),(64,4.),(61.5,9.)]),('grout',[(92.8,X+4),(91.6,X+4.2),(90.4,X+4)])):T.grid(m,ring(pr),np.stack(np.broadcast_arrays(l[None]/256,run(pr)[:,None]/256),-1),BOX,flip=True)
    G=ring([(92.4,X+4.4),(92.6,X+.9),(93.2,X+.1),(94,X)]);o=G[-1].copy();o[:,1]=np.clip(np.where(np.abs(Q[:,3])>.55,G[-1][:,1]*1.9,np.sign(Q[:,2])*140),-140,140);o[:,2]=np.where(np.abs(Q[:,3])>.3,C,o[:,2]);P=np.concatenate([G,o[None]]);T.grid('clay',P,np.stack([P[...,1]/256,P[...,2]/256+.5],-1),[*BOX,((0,0,1),C)]);return T
def board(T,mat,y0,y1,z0,z1,x0,x1,v0,b=.55,top=None,turn=False,seed=0):
    "Board standing in the door: front face towards -x, edges rounded, its head cut to the arch."
    n=9 if top else 2;Y=np.array([y0,y0+b*.35,y0+b,y1-b,y1-b*.35,y1]);X=np.array([x0+b,x0+b*.3,x0,x0,x0+b*.3,x0+b]);Z=np.linspace(0,1,n);k=(lambda y:z1) if not top else top;P=np.zeros((n+1,8,3));Yf=np.concatenate([[y0],Y,[y1]]);Xf=np.concatenate([[x1],X,[x1]])
    for i in range(n+1):
        for j in range(8):zt=k(Yf[j]);z=[z0+(zt-b-z0)*Z[i] if i<n else zt][0];P[i,j]=(Xf[j]+(b*.8 if i==n else 0),Yf[j],z)
    a=Yf/128+v0;uv=np.stack(np.broadcast_arrays(P[...,2]/128+seed*.37,a[None]),-1);uv=uv if not turn else np.stack([P[...,1]/128+seed*.37,P[...,2]/128+v0],-1);T.grid(mat,P,uv)
def door():
    "in_hlaalu_loaddoor_01: arched plank door, hung in the jamb; seen from -x."
    T=Tile();R=61.5;arc=lambda r:(lambda y:28.9+np.sqrt(max(0,r*r-y*y)));Y=np.linspace(-56,56,6);g=.35
    for i in range(5):board(T,'plank',Y[i]+g,Y[i+1]-g,F+1.2,0,-1.6,3.4,.13*i,top=arc(R-3),seed=i)
    Q=path(foot=F+1.2);pr=[(54.5,-1.),(54.8,-3.3),(55.6,-4.3),(59.6,-4.4),(60.9,-3.6),(61.2,-1.),(61.2,4.4)];G=np.stack([np.stack([0*Q[:,0]+x,Q[:,0]+r*Q[:,2],Q[:,1]+r*Q[:,3]],-1) for r,x in pr[::-1]]);l=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(Q[:,:2]+58*Q[:,2:],axis=0).T))]);T.grid('plank',G,np.stack(np.broadcast_arrays(l[None]/128,np.arange(len(pr))[:,None]*.02+.81),-1),flip=True)
    for j,z in enumerate((-112,-60,38)):
        h=12;w=min(54.6,54.6);board(T,'plank',-w,w,z,z+h,-4.7,-1.,.3+.2*j,turn=True,b=.8,seed=j+2)
        for y in np.linspace(-48,48,7):stud(T,(-4.7,y,z+h/2),1.7 if abs(y)<47 else 2.1)
    lock(T);return T
def stud(T,at,r):
    t=np.linspace(0,2*np.pi,11);P=np.stack([np.stack([0*t+at[0]-h,at[1]+k*np.cos(t),at[2]+k*np.sin(t)],-1) for h,k in((-.5,r),(.25,r),(.8,r*.72),(1.15,r*.05))]);T.grid('iron',P,np.stack([P[...,1]/40,P[...,2]/40],-1),flip=False)
def lock(T):
    "Iron plate with a waisted outline, a ring that hangs from a boss, a keyhole cover."
    y0,z0=37.4,-12.5;t=np.linspace(0,2*np.pi,41);r=lambda t:np.stack([(8.6+1.7*np.cos(4*t))*np.cos(t),20.6*np.sin(t)*(1+.06*np.cos(6*t))],-1);P=[]
    for x,k in((-3.9,1.),(-5.2,1.),(-5.8,.93),(-5.8,.8),(-5.4,.76),(-5.4,.05)):q=r(t)*k;P.append(np.stack([0*t+x,y0+q[:,0],z0+q[:,1]],-1))
    P=np.array(P);T.grid('iron',P,np.stack([P[...,1]/40,P[...,2]/40],-1));stud(T,(-5.4,y0,z0-8),3.4);stud(T,(-5.4,y0,z0+9),2.4)
    a=np.linspace(0,2*np.pi,25);R=7.6;c=np.array([-7.6,y0,z0-8-R+1.2]);b=np.linspace(0,2*np.pi,9);P=np.stack([np.stack([c[0]+1.05*np.sin(b)+0*x,c[1]+(R+1.05*np.cos(b))*np.cos(x),c[2]+(R+1.05*np.cos(b))*np.sin(x)],-1) for x in a]);T.grid('iron',P,np.stack(np.broadcast_arrays(a[:,None]*.2,b[None]*.03),-1))
TILES=dict(in_hlaalu_room_corner=corner,in_hlaalu_room_door2=door2,in_hlaalu_room_door1=door1,in_hlaalu_room_side=side,in_hlaalu_doorjamb_load=jamb,in_hlaalu_loaddoor_01=door)
if __name__=='__main__':
    for k,f in TILES.items():
        q=f().done();V=np.concatenate([m['v'] for m in q.values()]);bad=sum(int(((np.cross(m['v'][m['f'][:,1]]-m['v'][m['f'][:,0]],m['v'][m['f'][:,2]]-m['v'][m['f'][:,0]])*m['n'][m['f']].mean(1)).sum(1)<0).sum()) for m in q.values());print('INSIDE OUT',bad) if bad else 0;print(k,sum(len(m['f']) for m in q.values()),'triangles',V.min(0).round(1),V.max(0).round(1),{a:len(m['f']) for a,m in q.items()})
