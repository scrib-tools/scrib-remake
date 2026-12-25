_w=lambda t,**k:dict(dict(fn='grainy',tone=t),**k)
_F=lambda fn,fin,size=1024,**p:dict(fn=fn,size=size,p=p,fin=fin)
_bu=lambda **k:dict(dict(fn='burr',tone='swirl',scan='Wood066',polish=.6),**k)
_sw=dict(top=_bu(k=1.9,deg=8,fig=30.),wood=_bu(k=2.6,deg=9,fig=36.))
_old=dict(top=_w('old',k=2.,streak=.17),wood=_w('old',k=2.8,streak=.18,var=.07))
_co=dict(top=_w('tabl2',k=2.,streak=.17),wood=_w('tabl3',k=2.6,streak=.18,var=.07))
_dk=_w('drift',k=2.2,streak=.18,var=.10)
PROPS={
 'furn_de_stool_01':_F('stool1',_old),'furn_stool_01':_F('stool1',_old),'furn_com_barstool':_F('barst',_co),
 'furn_de_stool_02':_F('stool2',_old),'furn_com_stool_02':_F('stool3',dict(top=_w('spoon',k=2.4,streak=.13,var=.10),wood=_w('spoon',k=2.8,streak=.14,var=.06))),
 'furn_com_bench_02':_F('trestle',_co,e=(-830,824),r=872,t=938),'furn_com_stool_01':_F('trestle',_co,e=(-382,374),r=423,t=489),
 'furn_de_bench_01':_F('swirl1',_sw),'furn_de_bench_02':_F('swirl2',_sw),
 'furn_de_bench_03':_F('rustic',_old,W=((-1131,11,273),(-591,33,268),(404,-14,302),(1137,-4,264)),hw=(191,201,198,190),h=23.),
 'furn_de_bench_04':_F('rustic',_old,W=((-574,11,250),(-155,33,241),(579,-4,242)),hw=(191,201,190),h=20.),
 'furn_de_ex_bench_01':_F('exb',dict(top=_w('weath',k=1.8),wood=_w('weath',k=2.2))),
 'furn_com_bench_01':_F('white',dict(top=dict(fn='limed',tone='chalk',edge=58.,half=(1143,207)),wood=dict(fn='limed',tone='chalk',k=2.2,half=(9999,9999)))),
 'furn_com_chair_01':_F('chair1',dict(wood=_w('cherry',k=2.8,polish=.5),panel=dict(fn='fieldwood',tone='cherry',k=2.2,F=((-318,-112,300,575),(-104,104,300,575),(112,318,300,575)),pitch=92.,ground=.5),cloth=dict(fn='damask_',tone=(94,101,128)))),
 'furn_com_chair_02':_F('chair2',dict(wood=_w('tabl2',k=3.),canvas=dict(fn='cloth',tone=(96,84,60),k=2.4),cord=dict(fn='rope',tone=(100,86,58),r=5.,pitch=22.))),
 'furn_de_lecturn':_F('lect',dict(wood=_bu(k=2.6,deg=9,fig=36.),base=dict(fn='medallion',tone='swirl',scan='Wood066',polish=.6,c=(0,70),half=(190,150)))),
 'furn_chieftains_chair':_F('chief',dict(wood=_dk,leg=dict(fn='fieldwood',tone='drift',k=2.6,F=tuple((a-38,a+38,-530,-180) for a in(-383,365,64,732)),pitch=70.,h=3.,ground=.6),panel=dict(fn='norse',tone='drift',k=2.,box=(-392,392,70,1050),knot=(3,4),band=.034,red=(92,29,22),ground=.95,h=11.),fur=dict(fn='fur')),2048),
}
#SHAPES
M=dict(furn_de_bench_03=[('y',((-122,1002,43,18,20),(104,959,77,26,29))),('x',((-991,12,58,18,20),(-377,20,75,18,23),(411,20,38,20,26),(976,-16,56,13,18))),('y',((-108,-991,56,21,24),(119,-965,64,26,30))),('z',((-325,-1120,-169,38,33),(-256,-1120,-168,60,50),(14,-1006,-112,34,26),(268,-922,-68,36,32))),('z',((-325,-1106,170,42,36),(-264,-1106,170,64,55),(22,-972,116,37,32),(264,-920,92,30,26))),('z',((-325,1120,-183,38,33),(-256,1120,-184,60,50),(14,1006,-127,34,26),(268,922,-83,36,31))),('z',((-325,1106,156,42,36),(-264,1106,155,64,55),(22,972,101,37,31),(264,920,78,30,26)))],
 furn_de_bench_04=[('y',((-122,460,50,16,17),(104,421,79,23,25))),('x',((-449,12,63,18,17),(35,20,78,18,20),(436,-16,62,13,15))),('y',((-108,-450,62,18,20),(119,-426,68,23,26))),('z',((-270,-564,-169,34,33),(-210,-564,-168,53,50),(24,-462,-112,30,26),(246,-388,-68,32,32))),('z',((-270,-551,170,37,36),(-217,-552,170,58,55),(31,-433,116,33,32),(242,-386,92,26,26))),('z',((-270,564,-183,34,33),(-210,564,-184,53,50),(24,462,-127,30,26),(246,388,-83,32,31))),('z',((-270,551,156,37,36),(-217,552,155,58,55),(31,433,101,33,31),(242,386,78,26,26)))],
 furn_de_stool_02=[('z',((-282,-156,168,28,28),(-237,-156,168,42,42),(-10,-140,156,28,28),(126,-104,130,28,28),(261,-45,58,28,28))),('z',((-282,-158,-172,28,28),(-237,-158,-172,42,42),(-89,-153,-176,28,28),(126,-95,-132,28,28),(261,-46,-59,28,28))),('z',((-282,146,-176,28,28),(-237,146,-176,43,41),(-10,131,-128,28,28),(126,100,-111,28,28),(261,53,-64,28,28))),('z',((-282,144,170,28,28),(-237,144,170,42,42),(-98,139,140,28,28),(126,103,122,28,28),(261,50,59,28,28)))],
 furn_de_lecturn=[('x',((-427,-207,552,57,21),(416,-207,552,57,21))),('x',((-601,129,652,18,16),(-202,148,636,36,30),(205,148,636,36,30),(600,129,652,18,16))),('x',((-601,233,715,19,18),(-202,248,698,36,32),(205,248,698,36,32),(600,232,715,20,18))),('x',((-601,-240,578,16,14),(-202,-252,566,32,24),(205,-252,566,32,24),(600,-240,578,18,14))),('y',((-307,-339,512,20,27),(-98,-374,544,44,28),(156,-419,633,38,26),(322,-454,754,22,14))),('y',((-307,339,512,20,27),(-98,374,544,44,28),(156,419,633,38,26),(322,454,754,22,14)))])
def vloft(*a,**k):loft(*a,**dict(dict(grain='v'),**k))
def sec_(a,b,sides,pw,k):
 "One planar outline: oval (pw 2 to 5) or, with pw None, a rectangle with bevelled edges."
 if pw is None:
  c=min(7.,.3*min(a,b));q=np.array([(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c),(-a+c,-b)]);return q[:,0],q[:,1]
 th=np.linspace(0,2*pi,sides+1)+(pi/sides if pw>3 else 0);f=lambda c:np.sign(c)*np.abs(c)**(2/pw);u,v=f(np.cos(th)),f(np.sin(th));u=u/np.abs(u).max();v=v/np.abs(v).max();return a*k*u,b*k*v
def herm_(R_,k):
 "Smooth rows between measured ones, by their distance along the axis, without running past them."
 s=R_[:,0];h=np.diff(s)[:,None];D_=np.diff(R_,axis=0)/h;m=np.zeros_like(R_);m[0],m[-1]=D_[0],D_[-1];w=np.sign(D_[:-1])*np.sign(D_[1:])>0;m[1:-1]=np.where(w,2*D_[:-1]*D_[1:]/np.where(w,D_[:-1]+D_[1:],1),0);o=[R_[0]]
 for i in range(len(R_)-1):
  for t in np.arange(1,k+1)/k:o.append((2*t**3-3*t*t+1)*R_[i]+(t**3-2*t*t+t)*h[i]*m[i]+(3*t*t-2*t**3)*R_[i+1]+(t**3-t*t)*h[i]*m[i+1])
 o=np.array(o);o[:,0]=np.concatenate([[s[0]],*[s[i]+np.arange(1,k+1)/k*h[i] for i in range(len(h))]]);return o
def stick(name,kind,ax,R_,sides=12,pw=2.6,k=3,wob=.05,seed=0,bev=4.,fr=W):
 "Hewn post or arm with sections square to an axis, straight from the measured rows (s, middle, middle, half, half): feet stand flat."
 R_=np.array([q for q in R_ if min(q[3:])>0],float);Q=herm_(R_,k) if k>1 and len(R_)>2 else R_.copy();Q[:,3:]=np.maximum(Q[:,3:],2.5);g=np.random.default_rng(seed);kk=1-wob*g.uniform(0,1,sides);kk=np.append(kk,kk[0]);e=np.sign(Q[-1,0]-Q[0,0]);o=[]
 def ring(q,d=0.):
  u,v=sec_(max(q[3]-d,1.),max(q[4]-d,1.),sides,pw,1. if pw is None else kk*(1-.4*wob*g.uniform(0,1)));s=np.full(len(u),q[0]);P={'x':(s,q[1]+u,q[2]+v),'y':(q[1]+u,s,q[2]+v),'z':(q[1]+u,q[2]+v,s)}[ax];return fr(*P)
 b=min(bev,.4*Q[0,3:].min());b2=min(bev,.4*Q[-1,3:].min());q0=Q[0].copy();q0[0]+=e*b;q1=Q[-1].copy();q1[0]-=e*b2
 rings(name,kind,[ring(Q[0],b),ring(q0),*[ring(q) for q in Q[1:-1]],ring(q1),ring(Q[-1],b2)],grain='v')
def clip_(L,n_,c):
 L=np.asarray(L,float);o=[];n_=np.asarray(n_,float)
 for i in range(len(L)):
  a,b=L[i],L[(i+1)%len(L)];da,db=a@n_-c,b@n_-c
  if da<=0:o.append(a)
  if da*db<0:o.append(a+(b-a)*da/(da-db))
 return np.array(o)
def fit_(L,x0,x1,y0,y1):L=np.asarray(L,float);lo,hi=L.min(0),L.max(0);return (L-lo)/(hi-lo)*np.array([x1-x0,y1-y0])+np.array([x0,y0])
def board(name,kind,L,z0,z1,b=5.,ang=0.,warp=None,seed=0,step_=230.,mid=False):
 "Flat board from an outline, grain at angle ang; warp(x,y) lifts it."
 L=np.asarray(L,float);keep=[i for i in range(len(L)) if np.linalg.norm(L[i]-L[i-1])>3.];L=L[keep]
 if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))<0:L=L[::-1]
 if warp:
  o=[]
  for i in range(len(L)):
   p,q=L[i],L[(i+1)%len(L)];n_=max(1,int(np.linalg.norm(q-p)//step_));o+=[p+(q-p)*j/n_ for j in range(n_)]
  L=np.array(o)
 L=np.vstack([L,L[:1]]);I=inset_(L,b);w=warp or (lambda x,y:0*x);q=lambda M_,z:np.stack([M_[:,0],M_[:,1],z+w(M_[:,0],M_[:,1])],1);ca,sa=cos(radians(ang)),sin(radians(ang));g=np.random.default_rng(seed+50);of=g.uniform(-300,300,2)
 uv=lambda M_:np.stack([M_[:,0]*ca+M_[:,1]*sa,-M_[:,0]*sa+M_[:,1]*ca],1)+of
 h=z1-z0;R_=[q(I,z0),q(L,z0+(h*.45 if mid else b)),q(L,z1-(h*.45 if mid else b)),q(I,z1)]
 with part(name):
  full('w',kind,R_,grain='u',even=True)
  for z,m in((z0,'a'),(z1,'b')):poly(m,kind,q(I[:-1],z),uv(I[:-1]))
def planks(name,kind,L,z0,z1,cuts,ang=0.,gap=1.2,seed=0,jit=0.,**a):
 "An outline sawn into boards along ang at the places cuts (mm across the grain)."
 n_=np.array([-sin(radians(ang)),cos(radians(ang))]);g=np.random.default_rng(seed)
 for i in range(len(cuts)-1):
  P=clip_(clip_(L,n_,cuts[i+1]-gap),-n_,-(cuts[i]+gap))
  if len(P)<3 or np.ptp(P@n_)<14:continue
  d=g.uniform(0,jit) if jit else 0;board(f'{name}{i}',kind,P,z0-g.uniform(0,jit),z1-d,ang=ang,seed=seed*9+i,**a)
def circ(rx,ry,n_,ph=0.):return [(rx*cos(a),ry*sin(a)) for a in np.linspace(0,2*pi,n_+1)[:-1]+ph]
def sqleg(n_,R_,**a):stick(n_,'wood','z',R_,sides=12,pw=3.2,k=2,wob=.05,**a)
def lerp_(a,b,t):return a+(b-a)*t
def slat(n_,kind,L,t0,t1,b=4.,ax='y',up=1):
 "Board standing upright, from its outline (across, z) between t0 and t1 along ax; up: the grain runs up."
 L=np.asarray(L,float)
 if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))<0:L=L[::-1]
 L=np.vstack([L,L[:1]]);I=inset_(L,b);q=lambda A,t:np.stack([A[:,0],np.full(len(A),float(t)),A[:,1]] if ax=='y' else [np.full(len(A),float(t)),A[:,0],A[:,1]],1);g=I[:-1,::-1] if up else I[:-1]
 with part(n_):
  full('w',kind,[q(I,t0),q(L,t0+b),q(L,t1-b),q(I,t1)],grain='u',even=True)
  poly('a',kind,q(I[:-1],t0),g);poly('b',kind,q(I[:-1],t1),g)
def pyr(n_,kind,p,ax,sg,h,a=60,b=60):
 "Square head of a through tenon: a low pyramid."
 p=np.array(p,float);N_=np.zeros(3);N_[ax]=sg;U_=np.array((0,1.,0)) if ax==0 else np.array((1.,0,0));loft(n_,kind,[(a,b,-6),(a,b,h*.25),(a*.80,b*.80,h*.5),(6,6,h)],b=3,fr=Fr(p,U_,np.cross(N_,U_)))
def roundtop(rx,ry,z0,z1,cuts,ang=0,b=9,n_=30,**a):planks('top','top',circ(rx,ry,n_),z0,z1,cuts,ang=ang,b=b,**a)
def stool1():
 roundtop(286,272,270,319,(-290,-96,92,290),jit=1.)
 lathe('boss','wood',[(0,-322),(33,-322),(38,-316),(36,-200),(40,-40),(54,100),(86,205),(128,262),(128,272),(0,272)],16,grain='v')
 stick('finx','wood','z',[(z,-2,0,a,t) for z,a,t in((-319,210,15),(-300,206,16),(-174,158,20),(6,131,27),(157,131,36),(281,144,46))],pw=None,k=2)
 stick('finy','wood','z',[(z,-2,0,t,a) for z,a,t in((-319,210,15),(-300,206,16),(-174,158,20),(6,131,27),(157,131,36),(281,144,46))],pw=None,k=2)
def barst():
 roundtop(245,233,264,319,(-250,-80,82,250),jit=1.)
 R_=[(188,-320),(180,-272),(165,-215),(146,-171),(110,-152),(80,-132),(72,-105),(74,-40),(84,60),(100,130),(134,206),(166,268)];L=R_+[(-x,z) for x,z in R_[::-1]]
 slat('finx','wood',[(x+4,z) for x,z in L],-28,24,5);slat('finy','wood',[(y-2,z) for y,z in L],-24,29,5,ax='x')
 vloft('core','wood',[(44,42,-318,3,-2),(44,42,150,3,-2),(70,66,232,3,-2),(110,106,266,3,-2)],12)
def stool2():
 roundtop(257,245,205,282,(-262,-88,84,262),b=12,jit=1.)
 for i,(ax,R_) in enumerate(M['furn_de_stool_02']):
  R_=[(min(z,212),*q) for z,*q in R_];sqleg(f'leg{i}',R_,seed=i)
def stool3():
 roundtop(246,225,162,250,(-250,-78,84,250),b=14,jit=1.)
 for i,(x,y,u,v) in enumerate(((-198,-1,-124,-2),(106,-178,70,-114),(105,178,68,114))):stick(f'leg{i}','wood','z',((-250,x,y,45,46),(-236,x*.985,y*.985,48,48),(-60,(x*.55+u*.45),(y*.55+v*.45),43,43),(172,u,v,36,36)),sides=12,pw=2.3,k=2,wob=.06,seed=i)
def trestle():
 R_=[(133,253),(133,208),(140,196),(153,183),(140,170),(133,158),(133,-27),(140,-38),(153,-50),(140,-62),(133,-74),(133,-119),(140,-132),(153,-144),(153,-269),(69,-269),(69,-176),(60,-146),(44,-121),(19,-109),(16,-86),(-1,-63),(-1,13),(31,46),(-1,79),(-1,253)]
 for i,x in enumerate(P.e):
  for s in(-1,1):slat(f'end{i}{s}','wood',[(-2+s*(y+1.4),z) for y,z in R_],x-18,x+18,4,ax='x')
 for i,(a,b) in enumerate(((-91,-68),(67,91))):block(f'rail{i}','wood',(-P.r-4,a,178),(P.r,b,248),4)
 t=P.t;planks('top','top',[(-t,-197),(t,-197),(t,197),(-t,197)],245,269,(-198,-68,62,198),b=5,seed=2)
def flare(n_,s,ax,R_):
 "Board leg that spreads to its foot."
 stick(n_,'wood','z',[(z,(s*o if ax=='x' else 0),(s*o if ax=='y' else 0),(t if ax=='x' else w),(w if ax=='x' else t)) for z,o,w,t in R_],pw=None,k=3)
def swirl1():
 planks('top','top',[(-1145,-204),(1145,-204),(1145,204),(-1145,204)],270,317,(-205,2,205),b=9,seed=3)
 for i,s in enumerate((-1,1)):flare(f'leg{i}',s,'x',((-317,950,138,48),(-290,945,128,45),(-171,914,87,30),(60,892,62,22),(285,870,51,19)))
 limb('bow','wood',[(x,-2,z,a,b) for x,z,a,b in((-898,-86,17,24),(-674,22,25,34),(-421,172,32,56),(-200,238,38,68),(5,254,44,74),(210,240,38,68),(424,184,32,56),(686,25,25,34),(912,-86,17,24))],n=2,sides=10,pw=4.,wob=.03,seed=2)
def swirl2():
 planks('top','top',[(-191,-575),(191,-575),(191,575),(-191,575)],228,268,(-576,576),ang=90,b=9,seed=3)
 for i,s in enumerate((-1,1)):flare(f'leg{i}',s,'y',((-268,444,129,40),(-246,440,119,38),(-144,416,82,25),(50,395,58,18),(241,378,48,16)))
 limb('bow','wood',[(2,y,z,a,b) for y,z,a,b in((-400,31,17,26),(-218,169,25,38),(-100,200,28,54),(0,207,29,62),(100,200,28,54),(214,170,25,38),(398,31,17,26))],n=2,sides=10,pw=4.,wob=.03,seed=2,up=(1,0,0))
def rustic():
 W_=np.array(P.W,float);X=np.linspace(W_[0,0],W_[-1,0],7);f=herm_(np.column_stack([W_,P.hw]),4);y,z,h=[np.interp(X,f[:,0],f[:,i]) for i in(1,2,3)];g=np.random.default_rng(4).uniform(-3,3,14)
 e=np.array([0,1,1,1,1,1,0])*1.;L=[(a,b-c+d) for a,b,c,d in zip(X,y,h,g*e.repeat(1)[:7] if 0 else g[:7]*e)]+[(a,b+c+d) for a,b,c,d in list(zip(X,y,h,g[7:]*e))[::-1]]
 planks('top','top',L,-P.h,P.h,(-400,12,400),b=7,seed=5,gap=1.6,step_=190.,warp=lambda u,v:np.interp(u,f[:,0],f[:,2]))
 zt=min(z)-4
 for i,(ax,R_) in enumerate(M[P.name]):
  if ax=='z':sqleg(f'leg{i}',R_,seed=i+3)
  else:stick(f'bar{i}','wood',ax,R_,sides=9,pw=2.4,k=3,wob=.08,seed=i+3)
def exb():
 for i,(y0,y1,Q) in enumerate(((-7,254,((-1117,240),(20,234),(1128,241))),(-245,-9,((-1132,240),(10,226),(1132,240))))):
  Q=np.array(Q,float);X=np.linspace(Q[0,0],Q[-1,0],8);g=np.random.default_rng(i+2).uniform(-5,0,16);out=[(a,(y0 if i else y0)+(2.5 if not i else -g[k]*(0<k<7))) for k,a in enumerate(X)]+[(a,y1+(g[k+8]*(0<k<7) if not i else -1.)) for k,a in list(enumerate(X))[::-1]]
  board(f'top{i}','top',out,-24,24.5,b=8,warp=lambda u,v,Q=Q:np.interp(u,Q[:,0],Q[:,1]),seed=i)
 for i,(R_,B_) in enumerate(((((-265,992,2,86,214),(-240,989,2,82,210),(0,956,5,70,182),(222,920,8,59,154)),((-284,934,181,43,44),(0,922,181,40,41),(293,910,181,43,44))),(((-265,-996,-11,86,190),(-240,-992,-11,82,186),(0,-948,-7,74,164),(222,-896,-3,70,141)),((-293,-920,178,43,43),(0,-902,178,41,41),(277,-884,178,44,43))))):
  stick(f'leg{i}','wood','z',R_,sides=14,pw=5.,k=2,wob=.05,seed=i);stick(f'bar{i}','wood','y',B_,sides=10,pw=4.,k=2,wob=.05,seed=i+4)
def white():
 planks('top','top',[(-1143,-207),(1143,-207),(1143,207),(-1143,207)],260,317,(-208,-4,208),b=7,jit=2)
 for i,s in enumerate((-1,1)):
  stick(f'leg{i}','wood','z',((-317,s*1086-5,4,28,178),(262,s*1006-5,4,28,157)),pw=None,k=1)
  p=np.array((s*1052-4,4,-22.));q=np.array((s*622-4,4,290.));d=unit(q-p);l=np.linalg.norm(q-p);fr=Fr(p,d,(0,1,0));loft(f'brace{i}','wood',[(24,140,-14),(24,122,l+4)],b=5,fr=Fr(p,np.cross((0,1,0),d),(0,1,0)),grain='v')
def chair1():
 for i,s in enumerate((-1,1)):
  x=s*366;A=x-24.5;B_=x+24.5
  slat(f'back{i}','wood',[(268,-642),(384,-642),(384,626),(345,626),(338,420),(322,181),(309,-118),(300,-200),(268,-300)],A,B_,6,ax='x')
  slat(f'front{i}','wood',[(-369,-642),(-269,-642),(-269,40),(-369,40)],A,B_,6,ax='x')
  slat(f'side{i}','wood',[(-272,-122),(-272,-432),(-252,-405),(-225,-352),(-188,-306),(-139,-284),(202,-286),(228,-310),(252,-362),(272,-415),(306,-122)],x-18,x+18,5,ax='x',up=0)
  limb(f'arm{i}','wood',[(x,y,z,a,b) for y,z,a,b in((-430,42,30,44),(-404,48,52,52),(-366,54,60,54),(-318,48,53,48),(-250,41,48,43),(-130,47,42,41),(0,64,39,41),(150,102,36,38),(262,132,34,34),(350,150,33,30))],n=2,sides=12,pw=4.,wob=.02,seed=i,up=(1,0,0))
  pyr(f'peg{i}','wood',(x,-366,-380),1,-1,40,20,36)
  for j,(y,z) in enumerate(((-319,-180),(330,-180))):pyr(f'pin{i}{j}','wood',(x+s*22,y,z),0,s,14,15,15)
 for i,(a,b) in enumerate(((-304,-262),(296,338))):block(f'rail{i}','wood',(-346,a,-323),(346,b,-150),6)
 block('seat','wood',(-344,-322,-226),(344,318,-186),5)
 X_,Y_=np.linspace(-1,1,17),np.linspace(-1,1,13);so=lambda t:np.sign(t)*(1-(1-np.abs(t))**1.6);U_,V_=np.meshgrid(so(X_),so(Y_));e=(1-np.abs(U_)**7)*(1-np.abs(V_)**7);e=np.clip(e,0,1)**.45;gx,gy=344*U_*(1+.012*e),318*V_*(1+.012*e)-2;D_=.80+.20*(1-np.exp(-((U_/.6)**2+(V_/.6)**2)))
 with part('cushion'):
  for m,k in(('t',1),('b',-1)):full(m,'cloth',np.stack([gx,gy,-172+k*(52 if k>0 else 20)*e*(D_ if k>0 else 1)],-1),flat=np.stack([gx,gy],-1))
 L=[(x,180+66*(1-abs(x/346)**2.4)) for x in np.linspace(-346,346,15)];slat('panel','panel',L+[(346,612),(-346,612)],346,376,5)
 rod('lip','wood',[(x,344,z+6) for x,z in L],13,7);block('brow','wood',(-346,330,576),(346,372,612),5)
 fr=lambda x:(lambda X,Y,Z:np.stack(np.broadcast_arrays(x+X,344+Y,Z),-1))
 for i,x in enumerate((-324,-108,108,324)):
  z0=186+66*(1-abs(x/346)**2.4);lathe(f'col{i}','wood',[(16,z0),(17,z0+22),(12,z0+32),(10,z0+44),(12,z0+130),(10,464),(16,474),(18,492),(12,496)],8,fr=fr(x))
  if i<3:t=np.linspace(0,pi,9);rod(f'ar{i}','wood',[(x+108-108*cos(a),342,490+82*sin(a)) for a in t],12,6)
 block('capa','wood',(-424,336,606),(424,412,624),5);block('capb','wood',(-450,332,620),(450,432,642),7)
def chair2():
 for i,(m,y) in enumerate(((1,333),(1,-301),(-1,-333),(-1,301))):limb(f'leg{i}','wood',[(m*x,y,z,a,14.5) for x,z,a in((-258,-214,15),(-247,-170,17),(-196,-138,17),(-112,-102,16),(40,56,14),(182,203,14),(214,215,14),(243,221,12))],n=2,sides=8,pw=3.,wob=.05,seed=i)
 for i,s in enumerate((-1,1)):rod(f'foot{i}','wood',[(s*246,y,-217) for y in(-358,-355,-120,120,352,355)],[17,20,19,20,20,17],10,wob=.04,seed=i);rod(f'top{i}','wood',[(s*242,y,221) for y in(-350,-347,0,347,350)],[9,12,12,12,9],8)
 rod('axle','wood',[(0,y,10) for y in(-358,-355,0,355,358)],[12,14.5,14,14.5,12],10)
 for i,(x,y,z) in enumerate(((0,-317,10),(0,317,10),(246,-306,-217),(246,306,-217),(-246,-306,-217),(-246,306,-217))):
  for j in(-.5,.5):t=np.linspace(0,2*pi,10);r=22 if i>1 else 25;w=(j*8) if i>1 else j*7;rod(f'lash{i}{j}','cord',[(x+r*cos(a),y+(w if i>1 else np.sign(y)*20),z+r*sin(a)) for a in t],4.8,4,close=False)
 V_=np.linspace(-1,1,13);n_=19;o=[]
 for v in V_:
  ye=v*346;q=[];sag=40+5*(1-v*v);t=np.linspace(-1,1,n_);xs=t*243;zs=236-sag*(1-np.abs(t)**2.1)+1.5*np.sin(7*t+4*v);w=4*np.sin(9*t+1.)*(abs(v)==1)
  up_=[(x,ye+a,z) for x,z,a in zip(xs,zs,w)];ar=[(243+17*cos(a),ye,219+17*sin(a)) for a in np.linspace(1.2,-1.9,7)];lo_=[(x,ye+a,z-7) for x,z,a in list(zip(xs,zs,w))[::-1]][2:-2];al=[(-243-17*cos(a),ye,219+17*sin(a)) for a in np.linspace(-1.9,1.2,7)];o.append(up_+ar+lo_+al+up_[:1])
 rings('canvas','canvas',np.array(o)*np.array([1,356/350.1,1.]))
def lect():
 T_=[(489,350),(-493,350),(-2,-500)];L=[]
 for i in range(3):
  p,a,b=[np.array(T_[k%3],float) for k in(i,i+2,i+1)];u,w=p+unit(a-p)*46,p+unit(b-p)*46
  for t in(0,.5,1):L.append((1-t)**2*u+2*t*(1-t)*p+t*t*w)
 L=fit_(np.array(L),-493,489,-500,358);C=L.mean(0);board('basea','base',L,-824,-768,b=8);board('baseb','base',C+(L-C)*.955,-770,-728,b=11);board('basec','base',C+(L-C)*.90,-730,-711,b=6)
 for i,(a,k) in enumerate(((-90.,1.),(34.3,1.13),(145.7,1.13))):
  c,s=cos(radians(a)),sin(radians(a));limb(f'leg{i}','wood',[(-2+c*r*k,15+s*r*k,z,h,w) for z,r,h,w in((-716,338,122,104),(-690,335,108,96),(-650,330,93,87),(-600,320,80,76),(-516,292,63,59),(-360,226,51,48),(-186,158,45,43),(20,92,40,40),(200,46,34,36),(330,20,28,32),(470,8,22,26))],n=1,sides=12,pw=3.2,wob=.03,seed=i,up=(-s,c,0),bev=.04)
 stick('hub','wood','z',((170,-2,18,34,34),(330,-2,22,38,38),(500,-2,32,42,42),(548,-2,40,40,44)),sides=12,pw=2.4,k=2,wob=.03)
 limb('spine','wood',[(-3,y,z,a,b) for y,z,a,b in((-386,378,9,24),(-374,424,15,34),(-346,462,20,42),(-300,488,23,46),(-194,502,25,46),(46,560,29,49),(249,662,22,42),(420,784,17,30),(470,809,13,24),(495,794,8,18))],n=2,sides=10,pw=3.,wob=.03,seed=3,up=(1,0,0))
 for i,(ax,R_) in enumerate(M['furn_de_lecturn']):stick(f'bar{i}','wood',ax,R_,sides=9,pw=2.6,k=3,wob=.05,seed=i)
def chief():
 for i,(x,y) in enumerate(((365,64),(-383,64),(365,732),(-383,732))):stick(f'leg{i}','leg','z',[(z,x,y,a,b) for z,a,b in((-603,95,58),(-585,111,69),(-572,96,60),(-543,65,42),(-500,55,40),(-339,51,40),(-215,52,41),(-164,60,43),(-138,86,56),(-112,111,69))],pw=None,k=1)
 for i,x in enumerate((-380,368)):stick(f'str{i}','wood','y',((78,x,-306,25,32),(400,x,-306,22,28),(732,x,-306,25,32)),pw=None,k=2)
 sq=[(-497,-62),(490,-62),(490,818),(-497,818)]
 for i,(z0,z1,d) in enumerate(((-120,-92,22),(-94,10,0),(8,38,16))):
  a=d;planks(f'seat{i}','wood',[(-497+a,-62+a),(490-a,-62+a),(490-a,818-a),(-497+a,818-a)],z0,z1,(-60+a-3,819) if i<2 else (-60,160,380,600,819),b=6)
 S_=lambda z:np.interp(z,(38,300,554,820,1070,1113),(492,466,442,446,462,451));Z=(36,170,300,430,554,690,820,950,1070,1100)
 out=[(-S_(z),z) for z in Z]+[(-436,1113),(436,1113)]+[(S_(z),z) for z in Z[::-1]];X=(-500,-232,4,238,500)
 for i in range(4):slat(f'bk{i}','wood',clip_(clip_(np.array(out[::-1]),np.array([1.,0]),X[i+1]-1.4),np.array([-1.,0]),-X[i]-1.4),-61+2*(i%2),44,6)
 for i,s in enumerate((-1,1)):limb(f'stile{i}','wood',[(s*(S_(z)-30),40,z,32,22) for z in(40,170,300,430,554,690,820,950,1070,1108)],n=1,sides=8,pw=5.,wob=.03,seed=i,up=(0,1,0))
 block('sill','wood',(-440,34,34),(440,63,74),6);block('lintel','wood',(-410,34,1052),(410,62,1106),6);slat('panel','panel',[(-405,66),(405,66),(405,1058),(-405,1058)],38,52,3)
 A=[]
 for a in np.linspace(0,pi,15):c,s=cos(a),sin(a);A.append((-394*c*(1+.02*sin(2*a)**2),0,1100+306*s**.86,27,46 if .12<a<3.02 else 44))
 A=[(x,y,z,(46 if abs(x)>300 else 34 if abs(x)>120 else 27),b) for x,y,z,_,b in A];limb('bow','wood',A,n=1,sides=9,pw=4.,wob=.03,seed=6,up=(0,1,0))
 for i,s in enumerate((-1,1)):
  T_=[(-s*24,s*18,1086),(s*6,s*20,1128),(s*40,s*22,1190),(s*18,s*18,1262),(-s*18,s*8,1306),(-s*30,0,1348),(-s*20,0,1385)];rod(f'stem{i}','wood',curve(T_,2),np.interp(np.linspace(0,1,13),(0,.3,.6,1),(34,26,20,20)),7,wob=.04,seed=i)
  B_=[(-s*14,s*8,1300),(s*30,s*12,1318),(s*72,s*14,1340),(s*110,s*12,1332),(s*128,s*10,1308),(s*116,s*8,1286),(s*98,s*7,1292)];rod(f'crl{i}','wood',curve(B_,2),np.interp(np.linspace(0,1,13),(0,.25,.7,1),(22,20,13,5)),6,wob=.04,seed=i+2)
  C_=[(s*10,s*6,1092),(s*60,s*8,1112),(s*140,s*8,1140),(s*216,s*7,1160),(s*272,s*5,1146),(s*296,s*3,1118)];rod(f'twg{i}','wood',curve(C_,2),np.interp(np.linspace(0,1,11),(0,.3,.7,1),(26,20,13,4)),6,wob=.04,seed=i+4)
  D_=[(s*122,s*10,1330),(s*160,s*8,1330),(s*205,s*4,1312)];rod(f'arm{i}t','wood',D_,[12,10,12],6)
 for i,s in enumerate((-1,1)):block(f'inn{i}','wood',(min(s*372,s*548),22,-60),(max(s*372,s*548),866,318),12)
 # fur: a hide over both arms and the seat, its front hanging down
 G_=np.random.default_rng(8)
 K=[(-618,-88),(-612,20),(-590,170),(-560,290),(-528,350),(-486,374),(-420,376),(-366,366),(-330,340),(-292,262),(-256,170),(-206,112),(-120,88),(-20,80),(90,82),(190,90),(256,108),(290,180),(306,280),(334,358),(384,388),(450,384),(500,372),(540,340),(560,240),(572,90),(582,-60),(588,-182)];K=curve([(x,0,z) for x,z in K],2)[:,[0,2]];K=np.array([q for i,q in enumerate(K) if i%2==0 or i<8 or i>len(K)-9 or q[1]>300])
 n_=len(K);j_=G_.uniform(-1,1,(n_,4));zig=np.where(np.arange(n_)%2,1.,-.4);ys=[0,60,220,400,580,750,885];o=[]
 hem=np.interp(K[:,0],(-618,-500,-350,-300,-21,280,340,430,541,588),(-88,-100,-40,-20,-42,18,0,-40,-80,-182));yf=np.interp(K[:,0],(-618,-500,-350,-230,-21,280,340,541,588),(886,962,958,858,850,866,952,950,872))
 def bump(x,y):return 7*np.sin(x*.021+y*.013)+5*np.sin(x*.043-y*.027+2)
 side=np.clip((np.abs(K[:,0]+15)-540)/60,0,1);low=np.clip((60-K[:,1])/200,0,1)*(side>0)
 zs=lambda y:np.interp(y,(0,350,600,765,886),(24,-14,20,28,0))
 for k,y in enumerate(ys):
  f=y/885;yy=y*yf/885;z=K[:,1]+bump(K[:,0],yy)*(1-low)-14*np.sin(pi*f)*(K[:,1]>200)+low*zs(y);x=K[:,0]*(1+.012*np.sin(pi*f));z=z+low*zig*13*(np.arange(n_)<3)+low*zig*13*(np.arange(n_)>n_-4);o.append(np.stack([x,yy*1.,z],1))
 top_=o[-1]
 for f,d in((.06,16),(.22,26),(.5,22),(.8,8),(1.,-6)):
  z=top_[:,2]+(np.minimum(hem,top_[:,2]-6)-top_[:,2])*f;z=z+(f==1.)*zig*16+(f==1.)*j_[:,0]*8;o.append(np.stack([top_[:,0]*(1-.03*f*side),top_[:,1]+d-10*f+j_[:,1]*2,z],1))
 o=np.array(o);du=np.gradient(o,axis=1);dv=np.gradient(o,axis=0);N_=np.cross(du,dv);N_/=np.maximum(np.linalg.norm(N_,axis=2,keepdims=True),1e-6);th=np.full(o.shape[:2]+(1,),20.);th[0]=th[-1]=0;I_=o-N_*th;R_=np.concatenate([o,I_[:,::-1],o[:,:1]],1);s1=np.concatenate([[0],np.linalg.norm(np.diff(R_[4],axis=0),axis=1).cumsum()]);s2=np.concatenate([[0],np.linalg.norm(np.diff(o[:,n_//2],axis=0),axis=1).cumsum()]);A_,Bb=np.meshgrid(s2,s1,indexing='ij')
 with part('fur'):full('w','fur',R_,flat=np.stack([A_,Bb],-1))
def fit_f(f):
 def g():f();fitbox(.05)
 return g
stool1,barst,stool2,stool3,trestle,swirl1,swirl2,rustic,exb,white,chair1,chair2,lect,chief=[fit_f(f) for f in(stool1,barst,stool2,stool3,trestle,swirl1,swirl2,rustic,exb,white,chair1,chair2,lect,chief)]
