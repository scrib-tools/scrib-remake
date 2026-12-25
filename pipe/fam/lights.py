_w=lambda t,**k:dict(dict(fn='wood',tone=t),**k)
_g=lambda t,**k:dict(dict(fn='grainy',tone=t,streak=.34),**k)
_L=lambda fn,fin,size=1024,**p:dict(fn=fn,size=size,p=p,fin=fin)
_I=dict(fn='iron',tone='lamp',rust=.32,ham=.8)
_BR=dict(fn='bronze',tone='old_bronze',rust=.14,dots=((62,22,3.4,1.3),(158,24,3.2,1.2)),lines=((74,1.6,.8),(36,1.6,.8)))
_BOWL=dict(bronze=_BR,trim=dict(fn='iron',tone='worn',rust=.10,ham=.5),ash=dict(fn='ash'),plain=dict(fn='iron',tone='old_bronze',rust=.14,ham=.8))
_LAMP=lambda t,d:dict(_L('lamp',dict(iron=_I,wax=dict(fn='wax',tone=t),wick=dict(fn='wick')),dz=d),share=['bar'])
PROPS={
 'light_de_lamp_01':_LAMP((200,186,140),0),'light_de_lamp_03':_LAMP((128,48,46),-78),
 'light_de_lantern_03':_L('lantern',dict(iron=dict(_I,rust=.08),paper=dict(fn='paper',tone=(226,178,126),red=(150,78,44),c=(52,0),z=(-391,-178),half=(83,121)))),
 'light_sconce00':_L('sconce00',dict(_BOWL,wood=_g('brown',k=2.8),plate=_g('brown',k=2.2))),
 'light_tikitorch00':dict(_L('tikitorch',dict(_BOWL,wood=_g('brown',k=3.))),share=['strap']),
 'light_tikilamp':dict(_L('tikilamp',dict(_BOWL,pole=dict(fn='iron',tone='old_bronze',rust=.18,ham=1.))),share=['strap']),
 'light_sconce10':_L('sconce10',dict(iron=dict(fn='iron',tone='black',rust=.75,ham=1.2),wood=_g('brown',k=4.),wrap=dict(fn='wrap',c=(-2,-267),pitch=13.,z0=226.,burnt=306.),cord=dict(fn='rope',tone=(112,88,60),r=2.6,strands=2,pitch=14.))),
 'light_torch10':dict(_L('torch10',dict(iron=dict(_I,rust=.42),wood=_w('weath',k=4.),ash=dict(fn='ash',k=.25))),share=['prong']),
}
#SHAPES
def ribbon(name,kind,L,phi=0.,n=2,sides=8,pw=3.):
 "Flat bar that stays square to the axis: rows (distance from the axis, z, turn, half width across, half thickness)."
 Q=curve(L,n) if n>1 else np.array(L,float);f=phi+Q[:,2];Pt=np.stack([Q[:,0]*np.cos(f),Q[:,0]*np.sin(f),Q[:,1]],1);th=np.linspace(0,2*pi,sides+1)+pi/sides;e=lambda c:np.sign(c)*np.abs(c)**(2/pw);C,S_=e(np.cos(th)),e(np.sin(th));o=[]
 for i in range(len(Q)):
  d=unit(Pt[min(i+1,len(Q)-1)]-Pt[max(i-1,0)]);T_=np.array([-sin(f[i]),cos(f[i]),0]);x=unit(T_-d*(T_@d));y=np.cross(d,x);o.append(Pt[i]+(Q[i,3]*C)[:,None]*x+(Q[i,4]*S_)[:,None]*y)
 rings(name,kind,o,grain='v')
def lamp():
 d=P.dz
 L=[(12.5,-384,4.9,8.4,8.4),(12.2,-470,4.05,8.2,8.2),(12.2,-560,3.2,8.2,8.2),(12.4,-650,2.4,8.4,8.4),(13,-745,1.65,8.8,8.6),(14.6,-846,1.,9.4,8.8),(19,-960,.52,10.5,9),(27,-1090,.22,13,9.2),(39,-1240,.06,16.5,9.6),(56,-1407,0,18.5,10),(82,-1520,0,14,10),(108,-1614,0,10.5,10),(130,-1700,0,18,10),(200,-1786,0,27,10.5),(296,-1824,0,35,11),(380,-1810,0,27,10),(364,-1745,0,19,9.4),(300,-1690,0,16,9),(205,-1650,0,12,9),(106,-1610,0,8.5,8.6)]
 for i in range(4):ribbon(f'bar{i}','iron',[(r,z+d,t,a,b) for r,z,t,a,b in L],i*pi/2,sides=6,pw=3.4)
 for i in range(2):block(f'tie{i}','iron',(-110,-8.4,-1623+d+i*1.2),(110,8.4,-1604+d-i*1.2),3,fr=Fr((0,0,0),(cos(i*pi/2),sin(i*pi/2),0),(-sin(i*pi/2),cos(i*pi/2),0)))
 body('knot','iron',[(0,-634+d),(20,-634+d)],[(20,-634+d),(25,-628+d),(25,-618+d),(20,-612+d)],[(20,-612+d),(0,-612+d)],n=16)
 body('dish','iron',[(0,-404+d),(21,-404+d)],[(21,-404+d),(27,-396+d),(24,-386+d),(27,-376+d),(42,-366+d),(61,-356+d)],[(61,-356+d),(66,-342+d),(66.5,-333+d)],[(66.5,-333+d),(63,-333+d)],[(63,-333+d),(60,-344+d),(48,-350+d)],[(48,-350+d),(0,-350+d)],n=28,k=2)
 g=np.random.default_rng(5);f=[(k,g.uniform(0,6.3),g.uniform(.4,1)/k) for k in(2,3,5)];s=lambda t,q:1+.035*sum(a*cos(k*t+v) for k,v,a in f)*(1 if q>9 else 0);x,y,r,z,zb=-2,-2,34,-157+d,-352+d
 with part('candle'):turn('t','wax',runs([(0,zb),(r+7,zb)],[(r+7,zb),(r+6,zb+7),(r+1,zb+20),(r,zb+90),(r-1,z-14)],[(r-1,z-14),(r-3,z-4),(r-8,z)],[(r-8,z),(r-18,z-4),(8,z-11),(0,z-12)],n=2),Fr((x,y,0)),20,shape=s,tol=.1)
 lathe('wick','wick',[(0,z-15),(2.4,z-15),(1.9,z+18),(0,z+20)],6,Fr((x,y,0)))
 for j in range(4):a=.7+j*1.7;m=(.34,.62,.22,.8)[j];q=[(x+rr*cos(a+w),y+rr*sin(a+w),zz) for rr,zz,w in((r-7,z-3,0),(r-.5,z-16,.02),(r+1,z-(z-zb)*m*.6,.05),(r+1.6,z-(z-zb)*m,.04))];rod(f'drip{j}','wax',curve(q,2),[3,4.4,4.6,4.2,4.2,5.4,5.6],6,up=(cos(a),sin(a),0))
def frame(name,kind,S,cx):
 "Square hoop from its section (half size, z), closed."
 S=S+S[:1];rings(name,kind,[np.array([(cx+a*h,b*h,z) for h,z in S]) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],False,grain='v')
def lantern():
 cx=52;m=lambda h,z:(h,h,z,cx,0)
 loft('paper','paper',[m(83,-394),m(92.6,-339),m(102.4,-285),m(112,-231),m(121,-174)],.6)
 for a in(-1,1):
  for b in(-1,1):n=f'{a}{b}';loft('post'+n,'iron',[(10.5,10.5,-402,cx+a*82,b*84),(10,10,-285,cx+a*103.5,b*105),(10.5,10.5,-160,cx+a*126,b*127)],2.6,grain='v');h=[(147,-151),(115,-139),(84,-119),(63,-101),(46,-80),(33,-62)];rod('hip'+n,'iron',[(cx+a*q,b*q,z) for q,z in h],[4,5,5,5,5,4.4],6)
 frame('hoop1','iron',[(106,-254),(130,-250),(133,-247),(133,-237),(130,-234),(106,-230)],cx);frame('hoop2','iron',[(90,-336),(113,-332),(116.5,-329),(116.5,-319),(113,-316),(90,-312)],cx)
 loft('roof','iron',[m(118,-176),m(146,-168),m(152,-164),m(152,-157),m(148,-153),m(134,-149),m(115,-142),m(96,-130),m(79,-117),m(63,-103),m(50,-88),m(38,-72),m(30,-62),m(27,-60)],3.)
 loft('tray','iron',[m(88,-389),m(100,-391),m(103,-395),m(103,-403),m(99,-407),m(74,-418),m(46,-432),m(27,-446),m(17,-460)],3.);loft('spike','iron',[m(16.5,-456),m(16,-464),m(11,-486),m(6,-515),m(.9,-547)],.5,grain='v')
 body('cap','iron',[(0,-64),(24,-64)],[(24,-64),(26,-58),(22,-52)],[(22,-52),(0,-50)],n=16,fr=Fr((cx,0,0)))
 t=np.radians(np.linspace(-52,232,19));rod('ring','iron',np.stack([cx+68*np.cos(t),0*t,-41+68*np.sin(t)],1),11.5+1.2*np.cos(t*2),8,1.18,up=(0,1,0))
def bowl():
 body('bowl','bronze',[(0,1),(58,2)],[(58,2),(72,5),(80,11)],[(80,11),(80,30)],[(80,30),(84,50),(90.5,81)],[(90.5,81),(86,82.5)],[(86,82.5),(83,70)],[(83,70),(0,70)],n=28,k=1)
 body('trim','trim',[(76,10),(81,10)],[(81,10),(86,15),(86.5,20),(86,25),(81,30)],[(81,30),(76,30),(76,10)],n=28,k=1)
 g=np.random.default_rng(2);t=np.linspace(0,2*pi,17);R=[(84.5,68),(66,73),(42,77),(20,80)];G=[np.stack([r*np.cos(t),r*np.sin(t),np.append(q:=z+(g.uniform(-3,3,16) if r<84 else np.zeros(16)),q[0])],1) for r,z in R]
 with part('bed',orient=False):full('b','ash',G,flat=np.array(G)[:,:,:2]);poly('c','ash',G[-1][:-1],G[-1][:-1][:,:2])
 for i in range(8):a=i*2.4+.4;r=(14,60,40,62,34,56,48,20)[i];s=g.uniform(8,14);b=g.uniform(0,6.3);c=np.array((r*cos(a),r*sin(a),79+s*.15));v=np.array((cos(b),sin(b),g.uniform(-.3,.4)))*s*1.35;limb(f'coal{i}','ash',[(*(c-v),s*.5,s*.42),(*(c-v*.2),s*.92,s*.74),(*(c+v),s*.55,s*.5)],n=1,sides=6,up=(0,0,1),wob=.22,seed=i+4)
 for i in range(4):
  ribbon(f'strap{i}','plain',[(83.4,36,0,14,2.4),(85,46,0,14,2.4),(92,79,0,14,2.4),(94,112,0,13,2.4),(93.6,142,0,14,2.4),(93.6,170,0,14,2.2)],i*pi/2,n=1,pw=6.)
  for z,r in((57,88.6),):fr=Fr((r*cos(i*pi/2),r*sin(i*pi/2),z),(-sin(i*pi/2),cos(i*pi/2),0),(0,0,1));stud(f'rivet{i}',fr,5.4,3.2,'plain',8)
 lathe('ring','bronze',[(95.4,143),(98,143),(100,145),(100,170),(98,172),(95.4,172),(94.6,170),(94.6,145),(95.4,143)],28)
def collar(r,z0,z1,kind='plain'):h=z1-z0;body('collar',kind,[(0,z0),(r-3,z0)],[(r-3,z0),(r+1,z0+.12*h),(r-2,z0+.26*h)],[(r-2,z0+.26*h),(r-3,z0+.5*h),(r-2,z0+.72*h)],[(r-2,z0+.72*h),(r+3,z0+.84*h),(r+3,z1)],[(r+3,z1),(0,z1)],n=20,k=2)
def tikitorch():
 bowl();collar(21,-36,5);limb('pole','wood',[(0,0,-1494,15.4,15.4),(4,-3,-1130,15.4,15.8),(-3,2,-760,16,15.4),(3,3,-380,15.4,16),(0,0,-30,16.4,16.4)],sides=12,wob=.05,seed=3,pw=2.2)
def tikilamp():
 bowl();collar(45,-36,5);body('pole','pole',[(0,-1450),(38,-1450)],[(38,-1450),(35,-1380),(30.5,-1200),(28,-1018)],[(28,-1018),(28,-382)],[(28,-382),(30,-240),(36,-33)],[(36,-33),(0,-33)],n=20,k=2)
 for z in(-1018,-382):body(f'band{z}','pole',[(26,z-9),(29,z-9)],[(29,z-9),(33,z-6),(33,z+6),(29,z+9)],[(29,z+9),(26,z+9),(26,z-9)],n=20,k=2)
 # cast foot: four lobes on a plate with cut corners
 N=48;t=np.linspace(0,2*pi,N+1);u=np.abs((t+pi/4)%(pi/2)-pi/4);edge=np.minimum(145/np.cos(u),246/(np.cos(u)+np.sin(u)));lobe=np.clip(1-u/(pi/4),0,1);o=[]
 for k,z in((.95,-1481),(1.,-1478),(1.,-1471)):o.append(np.stack([edge*k*np.cos(t),edge*k*np.sin(t),np.full(N+1,float(z))],1))
 for f,h,w in((.90,8,.75),(.74,33,.82),(.57,68,1.05),(.44,92,1.25),(.32,88,1.2),(.20,42,.6)):r=f*(edge*.6+145*.4);o.append(np.stack([r*np.cos(t),r*np.sin(t),-1470+4*(1-f)+h*(.10+.90*lobe**w)],1))
 rings('foot','pole',o,grain='u')
def sconce00():
 bowl();L=[(0,-186),(86,-114),(114,71),(43,100),(0,143),(-43,100),(-114,71),(-86,-114),(0,-186)];arch('plate','plate',-172,-143,L,6)
 limb('arm','wood',[(-150,0,-92,18,18),(-112,0,-95,19.5,19),(-76,0,-90,20,20),(-40,0,-66,20,20),(-12,0,-32,19,19),(0,0,0,18,18)],n=3,up=(0,0,1) if 0 else (0,1,0),sides=12,wob=.03,seed=4,pw=2.6)
 collar(21,-26,5);X=Fr((-144,0,-92),(0,1,0),(0,0,1));body('boss','plain',[(0,-2),(34,-2)],[(34,-2),(35,3),(31,6)],[(31,6),(26,7),(25,16),(22,19)],[(22,19),(0,19)],n=20,k=2,fr=X)
 for i,(y,z) in enumerate(((0,-158),(78,58),(-78,58),(0,108))):stud(f'nail{i}',Fr((-143,y,z),(0,1,0),(0,0,1)),7,4,'plain',8)
def sconce10():
 c0=np.array((-8.,2,1));c1=np.array((-9.,-147,44));d=unit(np.array((0,-.955,.30)));x=np.array((1.,0,0));y=unit(np.cross(d,x));t=np.linspace(0,2*pi,33);e=lambda q:np.sign(q)*np.abs(q)**(2/2.7);C,S_=e(np.cos(t)),e(np.sin(t));o=[]
 for s,a,b in((-.01,28,22),(0,32,26),(.30,38.6,31.6),(.62,45.6,37.5),(.84,50.3,41.5),(.855,55,45.5),(.99,56.5,47),(1.,54.5,45),(1.,49,39.5),(.985,47.5,38),(.72,42,33.5)):o.append(c0+(c1-c0)*s+(a*C)[:,None]*x+(b*S_)[:,None]*y)
 rings('socket','iron',o,grain='u');limb('stem','wood',[(-8,-96,30,24,23),(-8,-140,48,22,21),(-6,-178,72,20,20),(-4,-214,108,19,19),(-4,-243,150,18.5,18.5),(-4,-257,190,18,18),(-3,-264,240,17,17)],n=3,sides=12,up=(1,0,0),wob=.07,seed=6)
 for i,L in enumerate((((-6,-248,146,5,5),(10,-254,152,6,6),(26,-268,164,5.6,5.4),(38,-277,177,4,4),(50,-289,187,1.2,1.2)),((-6,-198,78,6,6),(12,-200,74,6.6,6.4),(28,-205,73,5.4,5.2),(46,-212,82,4.2,4),(79,-219,86,1.2,1.2)))):limb(f'thorn{i}','wood',L,n=2,sides=7,up=(0,0,1),wob=.1,seed=i+2)
 for i,(a,z) in enumerate(((.4,118),(3.6,166))):limb(f'knag{i}','wood',[(-4+10*cos(a),-222-24*i+10*sin(a),z-4,8,8),(-4+20*cos(a),-222-24*i+20*sin(a),z+3,5,5)],n=1,sides=7,up=(0,0,1),seed=i)
 # canvas wound round the end: seven turns, each lapping over the one below
 pit=13.;k=.8;T=np.linspace(0,2*pi,25);R=lambda z:np.interp(z,[220,226,234,248,266,284,300,314,326,333,337],[20,24,28.5,33,36,36,33,28,19.5,11,3]);o=[]
 for i in range(9):
  for f,g_ in((.02,-.5),(.12,0.),(.92,.6)):
   z=226+(i+f)*pit;z_=np.minimum(z+(5+2.2*np.sin(i*2.3))*np.sin(T+k+.5*np.sin(i*1.7))*np.clip((336-z)/50,0,1),337.);o.append(np.stack([-2+(R(z_)+g_)*np.cos(T),-267+(R(z_)+g_)*np.sin(T),z_],1)) if z<333 else 0
 b=np.stack([-3+18*np.cos(T),-264+18*np.sin(T),0*T+221],1);rings('head','wrap',[b]+o,grain='u')
 for j,z in enumerate((231,236.5)):t=np.linspace(0,2*pi,19);q=np.stack([-3+(27.6+j*2)*np.cos(t),-265.5+(27.6+j*2)*np.sin(t),z+2*np.sin(t+j)],1);rod(f'cord{j}','cord',q,2.7,6)
def torch10():
 limb('shaft','wood',[(0,-1,-364,10.2,10.2),(1,0,-120,11.4,11),(0,0,121,12,12.6),(0,0,190,15.5,16),(0,0,228,20,20)],n=3,sides=12,wob=.05,seed=8)
 body('cup','iron',[(0,209),(26,209)],[(26,209),(31,213),(32,218)],[(32,218),(29.5,221),(29.5,227),(32,230)],[(32,230),(31,236),(25,239)],[(25,239),(0,239)],n=24,k=2)
 body('cone','iron',[(0,224),(24,224)],[(24,224),(33,250),(45,286)],[(45,286),(41.5,286)],[(41.5,286),(37,272)],[(37,272),(0,272)],n=24,k=2)
 lathe('ring','iron',[(44,273),(47,273),(49,275),(49,304),(47,306),(44,306),(43,304),(43,275),(44,273)],28)
 for i in range(5):a=i*2.4;r=(8,24,20,26,14)[i];limb(f'coal{i}','ash',[(r*cos(a)-9,r*sin(a),272,5,5),(r*cos(a),r*sin(a)+3,277,9,8),(r*cos(a)+10,r*sin(a)+5,275,5,4)],n=1,sides=6,up=(0,0,1),wob=.2,seed=i)
 with part('bed'):t=np.linspace(0,2*pi,17);G=[np.stack([r*np.cos(t),r*np.sin(t),np.full(17,float(z))],1) for r,z in((38,268),(38,274),(20,277))];full('b','ash',G,flat=np.array(G)[:,:,:2]+np.array([[[0,0]],[[0,0]],[[0,0]]]));poly('c','ash',G[-1][:-1],G[-1][:-1][:,:2]);poly('d','ash',G[0][:-1],G[0][:-1][:,:2])
 for i in range(4):ribbon(f'prong{i}','iron',[(46.4,240,0,5,2.2),(46,252,0,7,2.4),(42.6,274,0,10.5,2.4),(41,300,0,14,2.4),(43,318,0,11.6,2.3),(48,341,0,6.4,2.),(55,364,0,.8,.7)],i*pi/2,n=2,pw=5.)
