"""ROUGH house round the rooms of Dralcea Arethi: tiles inside, one outer skin 48 cm from the room faces, door and window as single pieces through the whole wall. Room frame (house.py)."""
import sys,json;from pathlib import Path;import numpy as np
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/'pipe/tiles'),str(R/'work/tiles')]
import hlaalu as H;from shape import Tile,clip,unit,beam
CELL="Balmora, Dralcea Arethi's House";FL=5.;GROUND=-49.
X0,X1,Y=-344.,568.,280.                                         # outer wall faces: the old foundation's edge
DOOR=(-192.,-256.);WIN=(64.,138.);WR,WH=24.,46.                 # door; window: middle (x, z), half width, half height
WINDOWS=[(0,64.),(0,320.),(1,-128.)]                            # turn of the wall (0 street, 1 left), place along it: middles of the kit's bays. The hill covers the back and the rear left, a neighbour stands at the right
OPEN=95.                                                        # degrees the door stands open
def put(T,q,at,turn=0):
    for m,x in q.turned(turn).m.items():v,n,u=[np.concatenate(a) for a in x];T.add(m,v+np.asarray(at,float),n,u)
def minus(T,planes,where):
    "Takes a prism (planes (normal, distance), inside = all below) out of the triangles for which where(corners) holds."
    for m,x in T.m.items():
        K=np.concatenate([np.concatenate(a) for a in x],1).reshape(-1,3,8);w=where(K[:,:,:3]);rest=K[w];o=[K[~w]]
        for n,k in planes:
            if len(rest):n=np.asarray(n,float);o.append(clip(rest,-n,-k));rest=clip(rest,n,k)
        K=np.concatenate(o).reshape(-1,8);T.m[m]=[[K[:,:3]],[K[:,3:6]],[K[:,6:]]]
def prism(P):
    "Planes of a convex outline (x, z), counter-clockwise, along y."
    o=[]
    for a,b in zip(P,np.roll(P,-1,0)):
        d=b-a
        if np.hypot(*d)>1e-6:n=unit(np.array([d[1],0,-d[0]]));o.append((n,n[0]*a[0]+n[2]*a[1]))
    return o
def on_wall(turn,at):
    "(R, t): the standard window (middle WIN, wall towards -y) -> its place: p @ R.T + t."
    c,q=[(1,0),(0,1),(-1,0),(0,-1)][turn];A=np.array([[c,q,0],[-q,c,0],[0,0,1.]]);return A,np.array([(at,-256,0),(-320,at,0)][turn],float)-A@[WIN[0],-256,0]
def slot(n=16):
    "The window's outline, once round from below, as (centre z, dx, dz) on radius 1."
    t=np.linspace(-np.pi/2,1.5*np.pi,4*n+1);s=np.sin(t);return np.stack([np.where(np.abs(s)<1e-9,0,np.sign(s))*(WH-WR),np.cos(t),s],1)
def ring(Q,pr,cx,cz,along=None):
    "Sheet round an opening: pr = (radius, y), rows; Q = outline."
    return np.stack([np.stack([cx+r*Q[:,1],0*Q[:,0]+y,cz+Q[:,0]+r*Q[:,2]],-1) for r,y in pr])
def facing(T,m,V,uv,to):
    n=np.cross(np.gradient(V,axis=0),np.gradient(V,axis=1));T.grid(m,V,uv,flip=(n*to(V)).sum()<0)
def window():
    "One piece: clay roll and splay on the room's side, wood frame with bars, green glass, roll on the street side."
    T=Tile();Q=slot();l=H.run(np.stack([WR*Q[:,1],Q[:,0]+WR*Q[:,2]],1));i,o=-246.,-Y;c=np.array([WIN[0],0,WIN[1]])
    for m,pr in(('lime',[(WR+21,i-3),(WR+20.5,i+4),(WR+17.5,i+8.5),(WR+12.5,i+10),(WR+8,i+8),(WR+5,i+2),(WR+2.5,i-6),(WR+1,i-13)]),('lime',[(WR+1,i-19),(WR+1.5,o+5),(WR+4,o-2),(WR+8,o-6),(WR+13,o-7),(WR+18,o-5),(WR+21,o-1),(WR+21.5,o+4)])):
        V=ring(Q,pr,*WIN);facing(T,m,V,np.stack(np.broadcast_arrays(l[None]/256,H.run(pr)[:,None]/256),-1),lambda V:V-np.stack([c[0]+(WR+13)*Q[:,1]+0*V[...,0],0*V[...,0]+(i-7 if pr[0][1]>-262 else o+7),c[2]+Q[:,0]+(WR+13)*Q[:,2]+0*V[...,0]],-1))
    pr=[(WR+1.5,i-12),(WR-4.5,i-12),(WR-5,i-12.5),(WR-5,i-19.5),(WR-4.5,i-20),(WR+1.5,i-20)];V=ring(Q,pr,*WIN);facing(T,'plank',V,np.stack(np.broadcast_arrays(l[None]/128,H.run(pr)[:,None]/128),-1),lambda V:np.stack([WIN[0]-V[...,0],2*(V[...,1]-(i-16)),0*V[...,0]],-1))
    for a,b in(((0,-WH+2),(0,WH-2)),((-WR+2,20),(WR-2,20)),((-WR+2,-20),(WR-2,-20))):P=np.linspace([WIN[0]+a[0],i-16,WIN[1]+a[1]],[WIN[0]+b[0],i-16,WIN[1]+b[1]],3);beam(T,'plank',P,1.7,2.6 if a[0]==0 else 1.7,np.zeros((3,9)),sides=8,square=.6,up=(0,1,0) if a[0]==0 else (0,0,1))
    P=np.stack([WIN[0]+(WR-3)*Q[:,1],0*Q[:,0]+i-16,WIN[1]+Q[:,0]+(WR-3)*Q[:,2]],-1)
    for s in(1,-1):v=np.stack([np.broadcast_to([WIN[0],i-16+.4*s,WIN[1]],(len(P)-1,3)),*((P[1:]+[0,.4*s,0],P[:-1]+[0,.4*s,0]) if s>0 else (P[:-1]+[0,.4*s,0],P[1:]+[0,.4*s,0]))],1).reshape(-1,3);T.tris('glass',v,np.tile([0,s,0.],(len(v),1)),v[:,[0,2]]/96)
    return T
def outdoor():
    "The street side of the doorway: from the door leaf out to a fat roll; joins the jamb tile."
    T=Tile();Q=H.path();Q=np.stack([Q[:,1],Q[:,2],Q[:,3]],1);o=-Y;pr=[(61.5,-265.),(61.8,-267),(64,-267.5),(64.3,o+5),(67,o-3),(72,o-8),(79,o-10),(86,o-8),(90.5,o-3),(91.5,o+4)];V=ring(Q,pr,DOOR[0],128.);l=H.run(np.stack([80*Q[:,1],Q[:,0]+80*Q[:,2]],1));facing(T,'lime',V,np.stack(np.broadcast_arrays(l[None]/256,H.run(pr)[:,None]/256),-1),lambda V:np.array([DOOR[0],o-14,100.])-V);return T
def slab(T,m,a,b,seed,r=1.6,size=256.,faces='x'):
    "Block with worn edges between two corners."
    a,b=np.array(a,float),np.array(b,float);c,h=(a+b)/2,(b-a)/2;g=np.random.default_rng(seed);w=lambda n:np.concatenate([[-1],np.linspace(-1,1,n),[1]])
    for ax in range(3):
        for s in(1,-1):
            u,v=[k for k in range(3) if k!=ax];i=np.array([-h[u],-h[u]+r,h[u]-r,h[u]]);j=np.array([-h[v],-h[v]+r,h[v]-r,h[v]]);I,J_=np.meshgrid(i,j,indexing='ij');e=((np.abs(I)>h[u]-r*.5)|(np.abs(J_)>h[v]-r*.5));V=np.zeros((4,4,3));V[...,u]=I;V[...,v]=J_;V[...,ax]=s*(h[ax]-.45*r*e);V[...,u]-=np.sign(I)*.45*r*(np.abs(I)>h[u]-r*.5);V[...,v]-=np.sign(J_)*.45*r*(np.abs(J_)>h[v]-r*.5);V=V+c;facing(T,m,V,(V[...,[u,v]]-c[[u,v]])/size+g.random(2),lambda V:np.broadcast_to(np.eye(3)[ax]*s,V.shape))
def steps():
    T=Tile();n=4;h=(FL-GROUND)/(n+.0);y=-Y-4
    slab(T,'stone',(DOOR[0]-62,-Y-3,FL-12),(DOOR[0]+62,-255.4,FL),1)
    for k in range(n-1):slab(T,'stone',(DOOR[0]-70,y-26*(k+1)-(0 if k else 14),GROUND-20),(DOOR[0]+70,-Y+4,FL-h*(k+1) if k else FL-3),k+2)
    for s in(-1,1):wing(T,DOOR[0]+s*82,11,[(-Y+6,95),(-Y-12,88),(-Y-24,62),(-Y-36,40),(-Y-60,16),(-Y-84,-4),(-Y-98,-14),(-Y-104,-24),(-Y-105,-40),(-Y-105,-90)])
    return T
def wing(T,x,w,line,m='lime'):
    "A clay fin against the wall: its back runs along line (y, z); round across."
    from shape import line as smooth
    L=smooth([(0,*p) for p in line],4)[:,1:];d=np.gradient(L,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);n=np.stack([d[:,1],-d[:,0]],1);n*=np.sign((n*[-1,.6]).sum(1))[:,None];t=np.linspace(0,np.pi,11);V=[]
    for c,s in zip(np.cos(t),np.sin(t)):V.append(np.stack([0*L[:,0]+x+w*np.sign(c)*abs(c)**.6,L[:,0]+n[:,0]*(w*.75*abs(s)**.8-w*.75),L[:,1]+n[:,1]*(w*.75*abs(s)**.8-w*.75)],-1))
    V=np.array(V);side=lambda s:np.stack([0*L[:,0]+x+s*w,np.full(len(L),-Y+8.),np.minimum(L[:,1],L[0,1])],-1);V=np.concatenate([side(1)[None],V,side(-1)[None]]);q=H.run(np.stack([V[:,len(L)//2,0],V[:,len(L)//2,1]],1));facing(T,m,V,np.stack(np.broadcast_arrays(H.run(L)[None]/256,q[:,None]/256),-1),lambda V:np.stack([(V[...,0]-x)/w,-.5+0*V[...,0],.5+0*V[...,0]],-1))
def top(x):
    "The parapet's crest: low at the ends, a hump over the middle, as on the old house."
    s=H.soft;return 341+49*s((x+246)/146)*(1-s((x-344)/131))
def shell():
    T=Tile();r=55.;P=[];step=12.
    for (ax,ay),(bx,by),(cx,cy),a0 in(((X0+r,-Y),(X1-r,-Y),(X1-r,-Y+r),-90),((X1,-Y+r),(X1,Y-r),(X1-r,Y-r),0),((X1-r,Y),(X0+r,Y),(X0+r,Y-r),90),((X0,Y-r),(X0,-Y+r),(X0+r,-Y+r),180)):
        m=int(np.hypot(bx-ax,by-ay)/step);f=np.arange(m)/m;P+=[(ax+(bx-ax)*k,ay+(by-ay)*k) for k in f]+[(cx+r*np.cos(np.radians(a)),cy+r*np.sin(np.radians(a))) for a in a0+90*np.arange(8)/8]
    P=np.array(P+P[:1]);l=H.run(P);L=l[-1];d=np.roll(P[:-1],-1,0)-np.roll(P[:-1],1,0);N=np.stack([d[:,1],-d[:,0]],1);N/=np.linalg.norm(N,axis=1,keepdims=True);N=np.concatenate([N,N[:1]]);a=l/L*2*np.pi;tp=top(P[:,0])
    bump=lambda z:.9*np.sin(9*a+z/60)+.8*np.sin(14*a-z/41+2)+.5*np.sin(31*a+z/19+1.2*np.sin(z/33))+.4*np.sin(47*a-z/13)
    low=[(6,-140),(6.5,-60),(6,-30),(5,-8),(4.5,-2),(2.5,1.5),(.5,3.5)];wall=[(.5,3.5),(.2,14),*[(0,z) for z in range(35,240,22)],(.5,244),(2,250)];crown=[(2,250),(7,255),(13,260),(16.5,267),(17,274),(14.5,281),(9,286),(5,291),(2.5,300)]
    row=lambda q,k=1.:np.stack([np.stack([P[:,0]+N[:,0]*(p+k*bump(z)),P[:,1]+N[:,1]*(p+k*bump(z)),0*l+z],-1) for p,z in q]);out=lambda V:np.stack([V[...,0]-111,V[...,1]*1.6,0*V[...,0]],-1);n=round(L/256);u=l/L*n
    def lay(m,V,v):facing(T,m,V,np.stack(np.broadcast_arrays(u[None],np.asarray(v)[:,None]/256+.1),-1),out)
    lay('clay',row(low),H.run(low));lay('lime',row(wall),[z for _,z in wall]);lay('lime',row(crown),H.run(crown))
    V=[row([(2.5,300)])[0]];up=[(.35,2),(.7,2)];V+=[np.stack([P[:,0]+N[:,0]*(p+bump(300)),P[:,1]+N[:,1]*(p+bump(300)),300+(tp-303)*f],-1) for f,p in up]
    V+=[np.stack([P[:,0]+N[:,0]*(p+bump(300)*.7),P[:,1]+N[:,1]*(p+bump(300)*.7),tp+z],-1) for p,z in((2,-5),(0,-1),(-5,1),(-12,0),(-16,-4),(-17.5,-9),(-18,-22))];lay('lime',np.array(V),[300,320,340,355,360,365,372,378,384,397])
    x=np.linspace(X0+15,X1-15,50);y=np.linspace(-Y+15,Y-15,14);A,B=np.meshgrid(x,y);V=np.stack([A,B,top(A)-13+1.2*np.sin(A/47+B/31)-4*np.cos(B/Y*np.pi/2)*0],-1);facing(T,'clay',V,V[...,:2]/256,lambda V:np.broadcast_to([0,0,1.],V.shape));return T
def man(at,turn=0.):
    "A measure: 1.80 m."
    T=Tile();p=np.array([(0,0),(9,0),(9.5,6),(8,30),(9.5,58),(11,68),(9.5,80),(12,96),(13.5,102),(9,107),(4.2,109),(4.2,112),(6.4,115),(6.8,120),(5,124.5),(0,126)],float);t=np.linspace(0,2*np.pi,25);k=np.array([1,1,1,1,1,1,1,1,1,1,1.6,1.6,1.7,1.7,1.7,1])*.58;c,s=np.cos(turn),np.sin(turn);V=np.stack([np.stack([r*1.35*np.cos(t) if i<10 else r*np.cos(t),r*np.sin(t)*q*1.1,0*t+z],-1) for i,((r,z),q) in enumerate(zip(p,k))]);V=V@np.array([[c,s,0],[-s,c,0],[0,0,1]])+at;facing(T,'man',V,V[...,:2]*0,lambda V:V-(np.asarray(at)+[0,0,60]));return T
def leaf(angle):
    "The door, both sides, turned on its hinge into the room."
    D=H.door();b=Tile()
    for m,x in D.m.items():
        v,n,u=[np.concatenate(a) for a in x];b.add(m,v,n,u);v=(v*[-1,1,1]+[3.,0,0]).reshape(-1,3,3)[:,::-1].reshape(-1,3);b.add(m,v,(n*[-1,1,1]).reshape(-1,3,3)[:,::-1].reshape(-1,3),u.reshape(-1,3,2)[:,::-1].reshape(-1,2))
    a=np.radians(angle);c,s=np.cos(a),np.sin(a);M=np.array([[c,-s,0],[s,c,0],[0,0,1]]);h=np.array([-4.,-61.2,0]);o=Tile()
    for m,x in b.m.items():v,n,u=[np.concatenate(a) for a in x];o.add(m,(v-h)@M.T+h,n@M.T,u)
    return o
TILES=[('room_door1',(-192,-128),0),('room_corner',(320,-128),3),('room_side',(64,-128),2),('room_side',(64,128),0),('room_corner',(-192,128),1),('room_corner',(320,128),2),('doorjamb_load',(-192,-256),1)]
NY=-110.                                                        # the niche in the thick end wall: its middle, above the bed
def niche():
    "Arched niche with a sill board and two shelves, 95 units deep; 48 cm of wall stay behind it."
    T=Tile();h=38.;b=533.;a=np.linspace(np.pi,0,25);Q=np.array([(z,-1,0) for z in np.linspace(86,156,16)]+[(160,np.cos(t),np.sin(t)) for t in a]+[(z,1,0) for z in np.linspace(156,86,16)]);l=H.run(np.stack([h*Q[:,1],Q[:,0]+h*Q[:,2]],1))
    pr=[(h+15,441),(h+14.6,434),(h+12,430.4),(h+8,428.8),(h+4,430),(h+1.2,433.6),(h,440),(h,470),(h,500),(h,b)];V=np.stack([np.stack([0*Q[:,0]+x,NY+r*Q[:,1],Q[:,0]+r*Q[:,2]],-1) for r,x in pr]);V[6:,:,1]+=.5*np.sin(V[6:,:,0]/17)*np.sign(Q[:,1]);facing(T,'lime',V,np.stack(np.broadcast_arrays(l[None]/256,H.run(pr)[:,None]/256),-1),lambda V:np.array([415.,NY,140.])-V)
    y=np.linspace(NY-h-1,NY+h+1,9);z=np.linspace(80,h+162,12);A,B=np.meshgrid(y,z);facing(T,'lime',np.stack([0*A+b-.6*np.sin(A/9)*np.sin(B/13),A,B],-1),np.stack([A,B],-1)/256,lambda V:np.broadcast_to([-1.,0,0],V.shape))
    slab(T,'plank',(425,NY-h-17,81.5),(b,NY+h+17,86),21,1.2,128.)
    for z,w in((122,h),(155,h)):slab(T,'plank',(447,NY-w-1,z-3.4),(b,NY+w+1,z),int(z),.9,128.)
    return T
def niche_things():return [('contain_com_basket_01',(494,NY-16,86.),.3,.42),('misc_pot_redware_03',(480,NY+17,86.),1.,1.),('misc_pot_mottled_01',(503,NY+8,86.),.5,1.),('misc_pot_blue_01',(484,NY-20,122.),.2,1.),('misc_bowl_redware_01',(476,NY+3,122.),0.,1.),('misc_pot_green_01',(488,NY+22,122.),2.,1.),('misc_redware_vase',(482,NY-14,155.),0.,1.),('light_de_candle_09',(474,NY+14,155.),0.,1.)]
def rooms():
    T=Tile()
    for n,(x,y),k in TILES:put(T,H.TILES['in_hlaalu_'+n](),(x,y,128),k)
    return T
def house():
    a,b,c=rooms(),shell(),Tile();q=slot(6)[:-1];hole=prism(np.stack([WIN[0]+(WR+14)*q[:,1],WIN[1]+q[:,0]+(WR+14)*q[:,2]],1))
    def there(V,A,t):V=(V-t)@A;return (V[...,1]<-215).all(1)&(np.abs(V[...,0]-WIN[0])<60).any(1)&(V[...,2]>40).all(1)&(V[...,2]<235).all(1)
    for k,x in WINDOWS:A,t=on_wall(k,x);minus(a,[(A@n,d+(A@n)@t) for n,d in hole],lambda V:there(V,A,t))
    P=[(NY-46,83.),(NY+46,83.),(NY+46,160.)]+[(NY+46*np.cos(t),160+46*np.sin(t)) for t in np.linspace(0,np.pi,13)[1:]];minus(a,[(n[[1,0,2]],k) for n,k in prism(np.array(P))],lambda V:(V[...,0]>405).all(1)&(V[...,2]>60).all(1)&(V[...,2]<240).all(1)&(np.abs(V[...,1]-NY)<75).any(1));put(a,niche(),(0,0,0))
    f=lambda V:(V[...,1]<-255).all(1);minus(b,prism(np.stack([WIN[0]+(WR+14)*q[:,1],WIN[1]+q[:,0]+(WR+14)*q[:,2]],1)),f)
    t=np.linspace(0,np.pi,13);P=np.concatenate([[(DOOR[0]-80,-6),(DOOR[0]+80,-6)],np.stack([DOOR[0]+80*np.cos(t),156.9+80*np.sin(t)],1)]);minus(b,prism(P),f)
    [put(a,window(),on_wall(k,x)[1],k) for k,x in WINDOWS];put(b,outdoor(),(0,0,0));put(b,steps(),(0,0,0))
    for x in(-66,293):wing(b,x,17,[(-Y+4,338),(-Y-7,320),(-Y-9,290),(-Y-13,250),(-Y-20,190),(-Y-32,125),(-Y-50,62),(-Y-68,20),(-Y-74,4),(-Y-76,-10),(-Y-77,-40),(-Y-77,-110)])
    return a,b
def cap(T,ax,k):
    "Fills the cut wall: whatever neither the room's air nor the street's reaches in the plane ax = k. Cells of half a unit."
    import cv2 as cv;S=2;u=[i for i in(0,1) if i!=ax][0];seg=[]
    for m,x in T.m.items():
        if m in('glass','man'):continue
        t=np.concatenate(x[0]).reshape(-1,3,3)
        for a,b in((0,1),(1,2),(2,0)):pass
        d=t[:,:,ax]-k;w=(d.min(1)<0)&(d.max(1)>0)
        for q,e in zip(t[w],d[w]):
            p=[q[a]+(q[b]-q[a])*(e[a]/(e[a]-e[b])) for a,b in((0,1),(1,2),(2,0)) if (e[a]<0)!=(e[b]<0)]
            if len(p)==2:seg.append([(p[0][u],p[0][2]),(p[1][u],p[1][2])])
    o=np.array([-520. if u==1 else -480.,-170.]);W,Ht=[int(v*S) for v in((1040. if u==1 else 1200.),640.)];im=np.zeros((Ht,W),'u1')
    seg+=[((-292.,-139.5),(292.,-139.5)) if u==1 else ((X0-12,-139.5),(X1+12,-139.5))]
    for s in(np.array(seg)-o)*S:cv.line(im,*[tuple(int(round(v)) for v in p) for p in s],1,1)
    f=im.copy();seed=[(-505.,300.) if u==1 else (-470.,300.),(505.,300.) if u==1 else (700.,300.),(0.,60.) if u==1 else (60.,60.)]
    if u==1 and abs(k-DOOR[0])<60:seed.append((-272,100.))
    for p in seed:
        q=tuple(int(v) for v in(np.array(p)-o)*S)
        if f[q[1],q[0]]==0:cv.floodFill(f,None,q,2,flags=4)
    solid=(f!=2).astype('u1');solid=cv.morphologyEx(solid,cv.MORPH_OPEN,np.ones((3,3),'u1'));v=[]
    run_=None;rows=[]
    for j in range(Ht):
        e=np.flatnonzero(np.diff(np.concatenate([[0],solid[j],[0]]).astype(int)));rows.append(tuple(map(tuple,e.reshape(-1,2))))
    live={}
    for j,r in enumerate(rows+[()]):
        for x in list(live):
            if x not in r:v.append((x[0],live.pop(x),x[1],j))
        for x in r:live.setdefault(x,j)
    s=1 if ax==0 else -1;Q=np.array(v,float)/S;V=[]
    for a,c,b,e in Q:
        q=np.zeros((4,3));q[:,ax]=k;q[:,u]=np.array([a,b,b,a])+o[0];q[:,2]=np.array([c,c,e,e])+o[1];V.append(q[[0,1,2,0,2,3]])
    V=np.concatenate(V);n=np.zeros(3);n[ax]=1 if ax==0 else -1;T.add('cut',V,np.broadcast_to(n,V.shape),V[:,:2]*0);return len(Q)
def cutaway(T,ax,k,s):
    "Keeps s*x <= s*k on the axis ax and closes the cut."
    o=Tile();n=np.zeros(3);n[ax]=s
    for m,x in T.m.items():v,nn,u=[np.concatenate(a) for a in x];o.tris(m,v,nn,u,[(n,s*k)])
    cap(T,ax,k);o.m['cut']=T.m.pop('cut');return o
def things():
    "The cell's furniture without window and tapestries on the cut wall."
    import draw,room;L=draw.refs[CELL];draw.refs[CELL]=[x for x in L if 'in_hlaalu' not in x[0] and 'win_01' not in x[0] and not('tapestry' in x[0] and x[1][0]>420 and x[1][1]<0)];o=room.gather(CELL,True,True);draw.refs[CELL]=L;return o
def write(save):
    a,b=house();save('inner',a.done());save('outer',b.done());D=Tile();put(D,leaf(OPEN),(*DOOR,128),1);save('open',D.done());D=Tile();put(D,leaf(0),(*DOOR,128),1);save('closed',D.done())
    save('man_street',man((-60,-420,GROUND),.3).done());save('man_room',man((60,60,FL),.5).done())
    J=R/'work/tiles/house';t=things();np.savez(J/'things.npz',**{f'{i}_{k}':x for i,o in enumerate(t) for k,x in zip(('v','n','uv','f'),o[1:])});(J/'things.json').write_text(json.dumps([(Path(o[0]).stem,o[0]) for o in t]))
    def ground(n,k=None):
        K=np.load(J/'ground_hole.npz')['K'];K=K if k is None else clip(K,np.array([1.,0,0]),k);K=K.reshape(-1,8);T=Tile();T.add('grout',K[:,:3],K[:,3:6],K[:,6:]);save(n,T.done())
    ground('ground')
    for n,k in(('cut_window',WIN[0]+.3),('cut_door',DOOR[0]+.3)):
        ground('ground_'+n,k);T=Tile();put(T,a,(0,0,0));put(T,b,(0,0,0));q=cutaway(T,0,k,1.);save(n,q.done())
    T=Tile();put(T,a,(0,0,0));put(T,b,(0,0,0));save('cut_long',cutaway(T,1,0.3,-1.).done())
    n=lambda T:sum(len(np.concatenate(x[0]))//3 for x in T.m.values());print('inner',n(a),'outer',n(b),'triangles')
    o={};L=[];U=64/.9144
    for i,(k,at,a_,sz) in enumerate(niche_things()):z=np.load(R/f'props/{k}/art/mesh.npz');c,s=np.cos(a_),np.sin(a_);A=np.array([[c,s,0],[-s,c,0],[0,0,1]]);v=z['v']*U*sz;v=v-[*((v.min(0)+v.max(0))/2)[:2],v[:,2].min()];o.update({f'{i}_v':v@A+np.array(at),f'{i}_n':z['n']@A,f'{i}_uv':z['uv'],f'{i}_f':z['f']});L.append((k,str(R/f'out/textures/remake/{k}.png')))
    np.savez(J/'niche.npz',**o);(J/'niche.json').write_text(json.dumps(L))
