_w=lambda t,**k:dict(dict(fn='grainy',tone=t),**k)
_F=lambda fn,fin,size=1024,**p:dict(fn=fn,size=size,p=p,fin=fin)
_bu=lambda **k:dict(dict(fn='burr',tone='swirl',scan='Wood066',polish=.6),**k)
_sw=dict(top=_bu(k=1.5,deg=8),wood=_bu(k=2.4,deg=9,fig=40.))
_old=dict(top=_w('old',k=1.9),wood=_w('old',k=2.8),ring=dict(fn='endgrain',tone='old',c=(0,0),pitch=13.,r0=230))
_we=dict(top=_w('weath',k=1.7),wood=_w('weath',k=2.2))
_co=dict(top=_w('tabl2',k=1.9),wood=_w('tabl2',k=2.6))
_ch=dict(top=_w('cherry',k=1.7,polish=.6),wood=_w('cherry',k=2.8,polish=.5),frieze=dict(fn='fieldwood',tone='cherry',k=2.6,F=tuple((-1190+i*340,-1190+i*340+320,300,426) for i in range(7)),pitch=108.,ground=.55),ends=dict(fn='fieldwood',tone='cherry',k=2.6,F=((-590,-200,300,426),(-190,190,300,426),(200,590,300,426)),pitch=108.,ground=.55))
_ST=((-334,-16,-376,212),(16,334,-376,212))
_LO=((-392,-16,-376,212),(16,392,-376,212))
_FR=lambda a:tuple((-a+i*2*a/5,-a+(i+1)*2*a/5-6,274,428) for i in range(5))
_db=lambda P=_ST,a=372,arc=None:dict(top=_w('old',k=2.),post=_w('old',k=3.),rail=_w('old',k=2.6),panel=dict(fn='fieldwood',tone='old',k=2.4,F=P,pitch=140.,h=3.4,ground=.42,arc=arc),frieze=dict(fn='fieldwood',tone='old',k=2.8,F=_FR(a),pitch=130.,h=2.6,ground=.5,arc=arc))
_cb=dict(top=_w('tabl2',k=2.),post=_w('tabl2',k=3.),rail=_w('tabl2',k=2.6),panel=_w('barp',k=1.7),frieze=_w('tabl2',k=2.6))
_AR=(114,-114,486,135)
_CP=((-352,-40,-376,212),(40,352,-376,212))
_dc=_db(_CP,352,_AR);_dc['panel2']=dict(_dc['panel'],arc=None,F=((130,436,-376,212),(-436,-130,-376,212)));_dc['frieze2']=dict(_dc['frieze'],arc=None,F=((122,284,274,428),(290,450,274,428),(-284,-122,274,428),(-450,-290,274,428)))
_cc=dict(_cb,panel2=_cb['panel'],frieze2=_cb['frieze'])
_fe=dict(fn='iron',tone='ebony',rust=.2)
PROPS={
 'furn_de_bar_01':_F('bar',_db(_LO,452),n=1),'furn_com_bar_01':_F('bar',_cb,n=1),
 'furn_de_bar_02':_F('bar',_db(),n=2),'furn_de_bar_04':_F('bar',_db(),n=2),'furn_com_bar_04':_F('bar',_cb,n=2),'furn_com_bar_02':_F('bar',_cb,n=2),
 'furn_de_bar_05':_F('bar',_db(),n=5),'furn_com_bar_05':_F('bar',_cb,n=5),
 'furn_de_bar_03':_F('bar3',_dc),'furn_com_bar_03':_F('bar3',_cc),'furn_com_bar_06':_F('bar3',_cc),'furn_de_bar_06':_F('bar3',_dc),
 'active_de_bar_door':_F('door',dict(top=_w('old',k=2.),iron=_fe)),'active_com_bar_door':_F('door',dict(top=_w('tabl2',k=2.),iron=_fe)),
 'furn_de_table_02':_F('drum',_old),
 'furn_de_table_07':_F('swirl',_sw,2048,m='furn_de_table_07',L=((-1527,0),(-1514,-380),(-1151,-683),(-411,-621),(0,-603),(411,-621),(1151,-683),(1514,-380),(1527,0)),z=(343,417),only=(2,3,4),legs=(874,)),
 'furn_de_table_03':_F('swirl',_sw,2048,m='furn_de_table_03',L=((-1593,0),(-1479,-320),(-1023,-577),(-365,-716),(0,-720),(365,-716),(1023,-577),(1479,-320),(1593,0)),z=(417,504),only=(4,5,6),legs=()),
 'furn_de_table_09':_F('swirl',_sw,1024,m='furn_de_table_09',L=((-811,0),(-811,-334),(-538,-604),(0,-590),(525,-604),(811,-334),(811,0)),z=(341,414),only=(2,3),legs=(388,)),
 'furn_de_table_08':_F('round8',_sw),
 'furn_de_table_01':_F('fan',_old,k=0),'furn_table_01':_F('fan',_old,k=1),'furn_de_table_06':_F('stump',_old),
 'furn_de_table_05':_F('t05',_old),'furn_de_table_04':_F('t04',_old,2048),
 'furn_de_ex_table_02':_F('ex',_we,1024,m='furn_de_ex_table_02',P=((362,-841,825,154,24,428),(8,-805,897,172,24,428),(-333,-897,854,155,25,428)),dz=0),
 'furn_de_ex_table_03':_F('ex',_we,2048,m='furn_de_ex_table_03',P=((358,-1275,1227,155,25,452),(4,-1239,1298,172,25,452),(-337,-1332,1255,155,25,452)),dz=24),
 'furn_com_table_05':_F('c05',_co),'furn_com_table_03':_F('c03',_co),'furn_com_table_04':_F('c04',_co,2048),
 'furn_com_table_01':_F('c01',_ch,2048),'furn_com_table_02':_F('c02',dict(top=dict(fn='limed',tone='lime',edge=95.,half=(1250,625)),wood=dict(fn='limed',tone='lime',k=2.2,half=(9999,9999)),iron=dict(fn='iron',tone='black',rust=.45)),2048),
 'furn_table10':_F('t10',dict(top=_w('beam',k=1.7),wood=_w('beam',k=2.4)),2048),
 'furn_woodbar_01':_F('beam_',dict(wood=_w('beam',k=2.))),
 'furn_spinningwheel_01':_F('spin1',dict(wood=_w('spinb',k=2.6,streak=.34),base=_w('spinb',k=2.,streak=.34),disc=dict(fn='endgrain',tone='spind',c=(-264,242),ax='y',pitch=26.,r0=170),yarn=dict(fn='rope',tone=(196,192,176),r=4.,pitch=20.))),
 'furn_spinwheel00':_F('spin0',dict(wood=_w('beam',k=2.6),d1=dict(fn='endgrain',tone='old',c=(-36,568),ax='z',pitch=20.,r0=200),d2=dict(fn='endgrain',tone='old',c=(-138,-1085),ax='z',pitch=20.,r0=200),iron=dict(fn='iron',tone='black',rust=.6),yarn=dict(fn='rope',tone=(190,160,118),r=8.,pitch=30.)),2048),
 'furn_de_loom_01':_F('loom',dict(wood=_w('loomw',k=2.6),rug=dict(fn='rug',half=(420,425),c=(14,178),field=(92,30,22),gold=(146,98,50),rust=(112,46,30)),rug2=dict(fn='rug',half=(420,300),c=(14,-60),ax=2,field=(92,30,22),gold=(146,98,50),rust=(112,46,30)),yarn=dict(fn='rope',tone=(150,92,48),r=12.,pitch=30.)),2048),
}
for _k in PROPS: # broad wood: OpenMW gets a height map, twice as deep as measured
    if _k.startswith(('furn_com_table', 'furn_de_table', 'furn_com_bar', 'active_com_bar', 'furn_de_bar')):PROPS[_k]['relief']=2
#SHAPES
def vloft(*a,**k):loft(*a,**dict(dict(grain='v'),**k))
M=dict(furn_de_table_07=[('z',((-417,-874,629,63,83),(-356,-874,552,109,75),(225,-874,300,56,38),(377,-874,110,82,35))),('z',((-417,-874,-629,62,83),(-356,-874,-552,109,74),(225,-874,-301,56,39),(377,-874,-110,82,36))),('y',((-688,868,380,57,4),(-572,873,251,74,39),(-331,873,122,88,44),(0,873,69,88,50),(318,873,113,88,44),(566,873,248,74,38),(684,868,380,57,4))),('y',((-690,-870,380,56,4),(-573,-874,248,72,38),(-324,-874,113,86,44),(-6,-874,69,86,50),(324,-874,122,86,44),(566,-874,251,72,39),(682,-870,380,56,4))),('x',((-822,-2,89,47,46),(-442,-2,280,78,38),(1,-2,342,104,51),(428,-2,289,78,39),(823,-2,92,47,48)))],
 furn_de_table_05=[('x',((-274,-261,70,20,24),(-106,-296,132,34,30),(228,-306,188,30,30))),('z',((-443,446,-374,44,56),(-372,445,-374,69,86),(-250,330,-346,37,46),(104,249,-327,41,52),(363,232,-233,26,32))),('z',((-443,-427,-379,44,55),(-372,-427,-379,68,85),(-192,-335,-340,34,40),(12,-280,-281,38,47),(363,-214,-238,26,32))),('z',((-443,434,379,34,43),(-372,434,379,53,66),(-260,373,317,43,53),(166,268,244,42,54),(363,220,238,26,32))),('z',((-443,-440,384,48,60),(-372,-440,384,74,92),(-36,-300,270,39,48),(166,-244,242,32,40),(363,-227,242,25,32))),('x',((-245,239,166,20,20),(105,255,172,23,24),(269,259,148,29,30))),('y',((-315,238,94,24,20),(58,272,107,35,30),(252,280,86,20,16))),('y',((-263,-278,65,20,17),(-69,-248,64,35,30),(227,-268,82,24,20)))],
 furn_de_ex_table_02=[('z',((-453,658,-484,78,70),(111,588,-388,88,79),(406,552,-312,54,48))),('z',((-453,-766,-472,72,60),(6,-648,-382,80,72),(406,-510,-314,54,48))),('z',((-453,780,470,80,72),(-166,676,388,90,82),(406,518,349,54,49))),('z',((-453,-662,408,82,74),(26,-544,364,66,60),(406,-508,364,54,48))),('y',((-540,568,369,45,45),(554,518,369,44,45))),('y',((-540,-526,366,44,44),(555,-514,366,45,44))),('x',((-571,-350,119,24,27),(58,-386,186,30,34),(553,-377,206,24,28))),('x',((-515,364,182,26,30),(-30,372,216,24,28),(599,361,162,30,34)))],
 furn_de_table_04=[('x',((-843,-372,144,24,26),(-376,-442,196,30,34),(364,-442,231,24,28),(843,-424,206,28,32))),('z',((-488,1082,-478,56,50),(-406,1082,-477,86,78),(-268,938,-452,46,42),(136,836,-434,52,47),(430,814,-349,32,29))),('z',((-488,-1064,-477,54,50),(-406,-1064,-477,86,77),(-202,-950,-442,42,36),(30,-880,-388,47,42),(430,-798,-348,32,28))),('z',((-488,1082,496,42,39),(-406,1082,496,66,60),(-278,1005,440,48,42),(207,874,374,54,48),(430,814,368,32,28))),('z',((-488,-1064,496,60,54),(-406,-1064,496,92,84),(-25,-888,393,48,44),(207,-820,368,40,36),(430,-798,368,32,28))),('x',((-823,364,207,26,30),(-338,436,241,24,28),(403,436,186,30,34),(864,388,216,22,26))),('y',((-363,-856,182,27,28),(117,-902,144,24,24),(368,-856,87,31,32))),('y',((-426,840,124,28,30),(-209,912,120,33,34),(369,868,167,23,24)))],
 furn_de_ex_table_03=[('z',((-428,1062,-488,78,70),(136,890,-392,88,80),(430,854,-315,54,49))),('z',((-428,-1108,-476,72,60),(30,-990,-385,80,72),(430,-852,-318,54,49))),('z',((-428,1142,468,80,72),(-142,978,384,90,82),(430,820,346,54,48))),('z',((-428,-1004,405,82,74),(50,-886,362,66,60),(430,-850,362,54,48))),('y',((-562,870,394,44,44),(576,820,394,44,44))),('y',((-563,-869,390,45,44),(576,-856,390,44,44))),('x',((-917,-358,144,24,26),(-376,-403,196,30,34),(364,-416,231,24,28),(843,-397,206,28,32))),('x',((-823,352,207,26,30),(-338,426,241,24,28),(403,426,186,30,34),(864,378,216,22,26)))],
 furn_de_table_03=[('z',((-504,-862,-610,58,80),(-430,-862,-536,102,72),(272,-862,-293,53,37),(456,-862,-92,77,50))),('z',((-504,-862,608,59,80),(-430,-862,533,102,72),(272,-862,290,53,37),(456,-862,89,77,50))),('z',((-504,862,-610,61,80),(-430,862,-536,106,72),(272,862,-293,55,37),(456,862,-92,80,50))),('z',((-504,862,608,61,80),(-430,862,533,106,72),(272,862,290,55,37),(456,862,89,80,50))),('y',((-667,856,460,54,4),(-554,862,295,70,38),(-322,861,139,84,44),(-2,861,76,84,52),(306,861,128,84,44),(546,862,292,70,38),(660,856,460,54,4))),('y',((-669,-858,460,52,4),(-556,-862,292,68,38),(-315,-862,128,80,44),(-8,-862,76,80,52),(312,-862,139,80,44),(545,-862,295,68,38),(658,-858,460,52,4))),('x',((-811,-2,102,40,62),(-436,-3,334,67,52),(1,-3,409,89,67),(422,-3,345,67,52),(812,-2,106,40,64)))],
 furn_de_table_08=[('z',((-411,-9,-597,61,80),(-351,-10,-526,106,72),(230,-9,-294,55,38),(382,-10,-120,80,34))),('z',((-411,-593,-18,78,62),(-351,-522,-18,71,106),(230,-290,-18,36,55),(382,-113,-18,33,80))),('x',((-645,-24,371,54,3),(-536,-18,246,70,45),(-306,-18,111,84,50),(-12,-18,67,84,56),(294,-18,120,84,50),(518,-18,249,70,45),(626,-24,371,54,3))),('y',((-657,-6,385,54,3),(-548,-10,252,70,38),(-318,-10,118,84,42),(-24,-10,74,84,48),(282,-10,126,84,43),(506,-10,255,70,38),(614,-6,385,54,3)))],
 furn_de_table_09=[('z',((-414,-375,-558,62,74),(-354,-375,-489,108,66),(224,-375,-266,56,34),(374,-374,-98,82,32))),('z',((-414,-375,557,62,74),(-354,-375,489,108,66),(224,-375,266,56,34),(374,-374,98,82,32))),('y',((-610,382,376,56,4),(-506,388,248,74,38),(-293,388,120,88,44),(0,388,68,88,50),(282,388,112,88,44),(502,388,246,74,38),(606,382,376,56,4))),('y',((-611,-370,376,56,4),(-508,-376,246,72,38),(-288,-376,112,86,44),(-6,-376,68,86,50),(287,-376,120,86,44),(500,-376,248,72,38),(604,-370,376,56,4)))],
 furn_com_table_05=[('z',((-396,328,328,53,52),(368,314,314,51,50))),('z',((-396,-316,325,51,53),(368,-302,310,50,52)))],
 furn_com_table_03=[('z',((-396,574,590,69,68),(383,420,432,50,50))),('z',((-396,-584,586,67,70),(383,-428,430,49,51)))])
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
def rack(m,only=None,**a):
 for i,(ax,R_) in enumerate(M[m]):
  if only is None or i in only:stick(f'm{i}','wood',ax,R_,seed=i+3,**a)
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
def cut4(L,a,b):
 "Part of an outline between two directions (degrees, less than 180 apart) from its middle."
 na=(sin(radians(a)),-cos(radians(a)));nb=(-sin(radians(b)),cos(radians(b)));return clip_(clip_(L,na,-.8),nb,-.8)
def sweep(name,kind,P,prof,ends=(0,0)):
 "Moulding: closed section (outward, z) along a path in x, y; outward is to the right of the path. ends = how far the mitre runs on per mm outward."
 P=np.asarray(P,float);D_=[unit(P[min(i+1,len(P)-1)]-P[max(i-1,0)]) for i in range(len(P))];pr=np.array([*prof,prof[0]],float);o=[]
 for i,(p,d) in enumerate(zip(P,D_)):
  n_=np.array([d[1],-d[0]]);m=-ends[0] if i==0 else ends[1] if i==len(P)-1 else 0;xy=p+pr[:,:1]*(n_+m*d);o.append(np.column_stack([xy,pr[:,1]]))
 rings(name,kind,o,grain='v')
def bx(d0,d1,z0,z1,b=3.):return [(d0,z0),(d1-b,z0),(d1,z0+b),(d1,z1-b),(d1-b,z1),(d0,z1)]
def wall(i,P,ends=(0,0),s='',stiles=()):
 sweep(f'panel{i}','panel'+s,P,[(-26,-440),(0,-440),(0,262),(-26,262)]);sweep(f'low{i}','rail',P,[(-26,-472),(22,-472),(22,-404),(12,-392),(0,-388),(-26,-388)],ends);sweep(f'up{i}','rail',P,[(-26,226),(0,226),(9,232),(12,262),(-26,262)],ends)
 sweep(f'frieze{i}','frieze'+s,P,[(-26,258),(32,258),(38,264),(56,436),(56,444),(-26,444)],ends);sweep(f'bead{i}','rail',P,[(20,252),(46,252),(50,258),(46,266),(20,266)],ends)
 for j,(x,y,ux,uy,h) in enumerate(stiles):
  F_=Fr((x,y,-88),(ux,uy,0),(0,0,1));block(f'stile{i}{j}','rail',(-h,-302,-10),(h,316,13),4,fr=F_)
def post(n_,x,y,big=1):
 if big==1:
  vloft('post'+n_,'post',[(76,76,-472,x,y),(76,76,440,x,y)],22);sg=(1 if x>0 else -1,1 if y>0 else -1);vloft('foot'+n_,'rail',[(82,82,-472,x+sg[0]*4,y+sg[1]*4),(82,82,-428,x+sg[0]*4,y+sg[1]*4),(76,76,-416,x,y)],24);vloft('col'+n_,'rail',[(76,76,238,x,y),(83,83,246,x,y),(83,83,262,x,y),(76,76,270,x,y)],24)
 else:a,b=(28,36) if big==0 else (36,28);vloft('post'+n_,'post',[(a,b,-472,x,y),(a,b,440,x,y)],6)
_SQ=[(-457.2,-457.2),(457.2,-457.2),(457.2,457.2),(-457.2,457.2)]
def bar(n):
 planks('top','top',_SQ,441,471.8,(-458,-160,150,458),ang=0,gap=.6,b=6)
 if n==1:
  wall(0,[(-457,-371),(457,-371)],stiles=((0,-371,1,0,16),));wall(1,[(457,371),(-457,371)],stiles=((0,371,-1,0,16),))
  for i,(x,y) in enumerate(((-428,-393),(428,-393),(428,393),(-428,393))):post(str(i),x,y,0)
 else:
  y1=371 if n==5 else 457;e=1 if n==5 else 0
  wall(0,[(-371,-371),(371,-371)],(1,1),stiles=((0,-371,1,0,16),));wall(1,[(371,-371),(371,y1)],(1,e),stiles=((371,0,0,1,16),));wall(2,[(-371,y1),(-371,-371)],(e,1),stiles=((-371,0,0,-1,16),))
  if n==5:wall(3,[(371,371),(-371,371)],(1,1),stiles=((0,371,-1,0,16),))
  for i,(x,y) in enumerate(((-360,-360),(360,-360))+(((360,360),(-360,360)) if n==5 else ())):post(str(i),x,y)
  if n==2:post('b0',-393,428,-1);post('b1',393,428,-1)
def bar3():
 a=lambda r,t0,t1,n_:[(114+r*cos(radians(t)),-114+r*sin(radians(t))) for t in np.linspace(t0,t1,n_)]
 L=[(457.2,-457.2),(457.2,457.2),(114,457.2)]+a(571.2,90,180,15)[1:]+[(-457.2,-457.2)]
 for i,(q0,q1,g_) in enumerate(((-45,45,90),(45,135,0),(135,180,90),(180,225,0))):
  P=cut4(L,q0,q1) if i<2 else None
 A=clip_(L,(1/2**.5,1/2**.5),-.6);B=clip_(L,(-1/2**.5,-1/2**.5),-.6);planks('ta','top',A,441,471.8,(-460,-230,0,230,460),ang=0,gap=.6,b=6,seed=1);planks('tb','top',B,441,471.8,(-460,-230,0,230,460),ang=90,gap=.6,b=6,seed=2)
 wall(0,[(457,371),(114,371)],s='2');wall(1,a(485,90,180,13),stiles=((-229,229,-.7071,-.7071,2),));wall(2,[(-371,-114),(-371,-457)],s='2')
 for i,t in enumerate((90,180)):
  x,y=a(487,t,t,1)[0];u=(-sin(radians(t)),cos(radians(t)));vloft(f'mid{i}','post',[(20,13,-472),(20,13,262)],4,fr=Fr((x,y,0),(u[0],u[1],0),(-u[1],u[0],0)) if 0 else (lambda X,Y,Z,x=x,y=y,u=u:np.stack(np.broadcast_arrays(x+X*u[0]-Y*u[1],y+X*u[1]+Y*u[0],Z),-1)))
 vloft('post0','post',[(56,56,-472,-188,208),(56,56,440,-188,208)],16);post('1',428,393,0);post('2',-393,-428,-1);block('strip','post',(429,-457,-472),(457,-429,440),3)
def hinge(i,x):
 L=mirror_([(50,16),(50,-40),(34,-70),(27,-175),(30,-440),(34,-485),(46,-520),(30,-560),(12,-590),(0,-616)][:-1])+[(0,-616)]
 L=[(50,16),(50,-40),(34,-70),(26,-175),(29,-440),(34,-485),(46,-522),(30,-565),(0,-616),(-30,-565),(-46,-522),(-34,-485),(-29,-440),(-26,-175),(-34,-70),(-50,-40),(-50,16)]
 for s in(-1,1):board(f'hin{i}{s}','iron',[(x+a,b) for a,b in L],27 if s>0 else -36,36 if s>0 else -27,b=3)
 for j,y in enumerate((-30,-120,-300,-460)):
  for s in(-1,1):stud(f'nail{i}{j}{s}',Fr((x,y,s*35),(1,0,0),(0,s,0)),11,1.3,'iron',7)
def door():
 for i,(a,b) in enumerate(((-457.2,-232),(-230,-4),(-2,228),(230,457.2))):block(f'plank{i}','top',(a,-1159.6+(i%2)*3,-28),(b,-17-(i%3)*3,28),5)
 for i,x in enumerate((-244,244)):hinge(i,x)
def drum():
 t=np.linspace(0,2*pi,17)[:-1];g=np.random.default_rng(5);planks('top','top',[(515.5*cos(a+.2),517.5*sin(a+.2)) for a in np.linspace(0,2*pi,29)[:-1]],393,444,(-520,-300,-90,140,330,520),ang=0,b=8)
 o=[]
 for r,z in((228,-444),(262,-428),(312,-376),(318,-340),(306,-328),(120,-322)):o.append([(8+r*(1+.02*(i%2))*cos(a),22+r*(1+.02*(i%2))*sin(a),z) for i,a in enumerate(np.linspace(0,2*pi,17))])
 rings('base','wood',np.array(o),grain='v')
 for i in range(6):
  t=radians(30+60*i+(7,-5,4,-8,6,-3)[i]);u=(cos(t),sin(t));fr=lambda X,Y,Z,u=u:np.stack(np.broadcast_arrays(8+X*u[0]-Y*u[1],22+X*u[1]+Y*u[0],Z),-1)
  stick(f'rib{i}','wood','z',((-345,264,0,46,134),(-270,266,0,38,86),(-150,262,0,34,58),(0,262,0,33,52),(170,264,0,34,60),(290,270,0,38,92),(362,276,0,44,136),(396,280,0,48,152)),sides=10,pw=3.6,k=2,seed=i,fr=fr)
def hewn_(L,a=.10):
 "Corners cut by hand: each corner of the outline becomes three points, the edges between stay straight."
 L=[np.array(q,float) for q in L];C=[tuple(L[0])]
 for p0,q,p1 in zip(L,L[1:],L[2:]):
  s=min(a*2,.4);u=q+(p0-q)*min(s,90/np.hypot(*(p0-q)));v=q+(p1-q)*min(s,90/np.hypot(*(p1-q)));C+=[tuple(u),tuple(.5*q+.25*(u+v)),tuple(v)]
 return C+[tuple(L[-1])]
def swirl(m,L,z,only,legs):
 L=list(L);C=hewn_(L);C=C+[(x,-y) for x,y in C[::-1]][1:-1];x=[q[0] for q in C];C=fit_(C,min(q[0] for q in L),max(q[0] for q in L),min(q[1] for q in L),-min(q[1] for q in L));board('top','top',C,z[0],z[1],b=15,mid=True)
 for i,(ax,R_) in enumerate(M[m]):
  if ax!='z':
   j=[q for q in R_ if min(q[3:])>0];stick(f'arch{i}','wood',ax,R_,sides=12,pw=2.6,k=3,wob=.03,seed=i);continue
  stick(f'leg{i}','wood',ax,R_,sides=12,pw=2.6,k=5,wob=.03,seed=i)
  for x in legs:stick(f'leh{i}','wood',ax,[(q[0],x,*q[2:]) for q in R_],sides=12,pw=2.6,k=5,wob=.03,seed=i+5)
def circ(rx,ry,n_,ph=0.):return [(rx*cos(a),ry*sin(a)) for a in np.linspace(0,2*pi,n_+1)[:-1]+ph]
def round8():
 C=circ(967,967,40)
 for i in range(4):board(f'top{i}','top',cut4(C,i*90,i*90+90),354,411,b=8,ang=(0,90,0,90)[i],seed=i)
 for i,(ax,R_) in enumerate(M['furn_de_table_08']):
  stick(f'leg{i}','wood',ax,R_,sides=12,k=5 if ax=='z' else 3,wob=.03,seed=i)
  if ax=='z':stick(f'leh{i}','wood',ax,[(z,-9,-y-27 if i==0 else y,a,b) if i==0 else (z,-x-31,y,a,b) for z,x,y,a,b in R_],sides=12,k=5,wob=.03,seed=i+9)
def warp_(T,z0,R_):
 "Height of a warped round top: measured at the rim by direction, z0 in the middle."
 T=sorted(T);a=np.array([q[0] for q in T],float);z=np.array([q[1] for q in T],float);return lambda x,y:(np.interp(np.degrees(np.arctan2(y,x)),a,z,period=360)-z0)*np.clip(np.hypot(x,y)/R_,0,1)**2
_W1=((-180,334),(-154,331),(-129,340),(-103,350),(-77,337),(-51,334),(-26,347),(0,350),(26,347),(51,359),(77,328),(103,341),(129,350),(154,337))
def fan(k):
 C=fit_(circ(961,937,42),-961,961,-937,937);wp=warp_(_W1,344,950.);z0,z1=344,398
 if k==0:
  H=clip_(C,(1,0),-1);planks('left','top',H,z0,z1,(-2,190,400,590,780,965),ang=90,warp=wp,b=6,seed=1)
  for i in range(5):board(f'fan{i}','top',cut4(C,-90+36*i,-54+36*i),z0,z1,ang=-72+36*i,warp=wp,b=6,seed=i+20)
 else:
  o=np.array([-560,700.]) # the boards fan out from one side, as on the original
  a=[-93,-79,-65,-50,-33,-14,6]
  for i in range(6):
   na=np.array((sin(radians(a[i])),-cos(radians(a[i]))));nb=np.array((-sin(radians(a[i+1])),cos(radians(a[i+1]))));P=clip_(clip_(C,na,na@o-1),nb,nb@o-1) if 0<i<5 else clip_(C,nb,nb@o-1) if i==0 else clip_(C,na,na@o-1)
   board(f'fan{i}','top',P,z0,z1,ang=(a[i]+a[i+1])/2,warp=wp,b=6,seed=i+20)
 legs4('table_01')
def legs4(_):
 "Four branches that lean out, bend at the knee and fork under the top."
 for i in range(4):
  c,s=((1,0),(0,1),(-1,0),(0,-1))[i];fr=lambda X,Y,Z,c=c,s=s:np.stack(np.broadcast_arrays(-16+X*c-Y*s,-18+X*s+Y*c,Z),-1)
  stick(f'leg{i}','wood','z',((-412,688,0,64,62),(-352,676,0,74,70),(-250,628,0,48,46),(-110,560,0,42,44),(20,476,0,46,46),(150,390,0,42,42),(270,318,0,46,44),(356,272,0,52,50)),sides=11,pw=2.2,k=2,seed=i+2,fr=fr);stick(f'fork{i}','wood','z',((-40,520,0,24,24),(40,556,0,31,31),(140,600,0,32,31),(240,664,0,33,32),(364,690,0,36,33)),sides=9,pw=2.2,k=2,seed=i+7,fr=fr)
def stump():
 C=fit_(circ(931,907,42),-931,931,-907,907);T=((-180,324),(-154,312),(-129,299),(-103,318),(-90,328),(-77,333),(-51,342),(-26,354),(0,345),(26,348),(51,354),(77,354),(90,343),(103,330),(129,312),(154,342));wp=warp_(T,340,920.);z0,z1=344,398
 q=[(228*cos(a),2+228*sin(a)) for a in np.linspace(0,2*pi,25)]
 for i in range(6):
  P=[p for p in cut4(C,60*i,60*i+60) if np.hypot(*p)>40];a=np.radians(np.linspace(60*i+60-.3,60*i+.3,6));P=np.array(P);b=np.argsort((np.degrees(np.arctan2(P[:,1],P[:,0]))-60*i+20)%360);P=np.vstack([P[b],[(230*cos(t),2+230*sin(t)) for t in a]]);board(f'ring{i}','top',P,z0,z1,ang=60*i+120,warp=wp,b=6,seed=i,step_=400.)
 lathe('disc','ring',[(200,330),(226,336),(228,408),(222,416),(.5,416)],28,fr=lambda X,Y,Z:np.stack(np.broadcast_arrays(X,Y+2,Z),-1))
 n_=56;th=np.linspace(0,2*pi,n_+1);g=np.random.default_rng(4);k_=1+.03*g.uniform(-1,1,n_);k_=np.append(k_,k_[0]);o=[]
 for z,r,l in((-420,360,296),(-408,362,290),(-370,350,232),(-310,332,160),(-220,316,96),(-100,304,52),(60,296,28),(240,290,18),(352,292,12)):
  m=np.abs(np.cos(2*th))**1.6*(1-.25*(np.cos(4*th)<0));w_=.35*np.abs(np.cos(6*th+.8))**2;R_=(r+l*np.maximum(m,w_))*k_;o.append(np.stack([-2+R_*np.cos(th),R_*np.sin(th),np.full(n_+1,float(z))],1))
 rings('trunk','wood',o,grain='v')
def t05():
 L=fit_(smooth_([(-456,38),(-440,-200),(-428,-453),(-180,-474),(80,-481),(300,-466),(445,-453),(480,-280),(496,-99),(478,180),(445,447),(160,466),(-138,481),(-300,466),(-428,447),(-446,240),(-456,38)],2)[:-1],-456,496,-481,481);planks('top','top',L,350,418,(-482,-240,10,235,482),warp=lambda x,y:.022*x+.014*y-6*np.cos(x/150),b=7,step_=200);rack('furn_de_table_05')
def t04():
 L=fit_(smooth_([(-1272,-170),(-1217,-617),(-750,-600),(0,-579),(777,-643),(1227,-603),(1272,9),(1249,638),(700,625),(200,594),(-688,643),(-1221,604),(-1262,200),(-1272,-170)],2)[:-1],-1272,1272,-643,643)
 planks('top','top',L,394,452,(-645,-330,-20,318,645),warp=lambda x,y:32*np.clip(-x*y/(700*643),0,1.02)+6*np.sin(x/330),b=8);rack('furn_de_table_04')
def ex(m,P,dz):
 g=np.random.default_rng(6)
 for i,(cy,x0,x1,hy,hz,cz) in enumerate(P):
  L=[]
  for s in(-1,1):
   X=np.linspace(x0,x1,9)[::s*-1 if s>0 else 1];L+=[(x,cy+s*(hy+g.uniform(-9,9))) for x in X]
  L=np.array(L);L[0,0]+=g.uniform(0,22);L[-1,0]+=g.uniform(0,10);L=fit_(L,x0,x1,L[:,1].min(),L[:,1].max());board(f'plank{i}','top',L,cz-hz,cz+hz,b=8,warp=lambda x,y,i=i:5*np.sin(x/300+i*2)-4,seed=i)
 rack(m,sides=10,pw=2.8)
def sqleg(n_,R_,**a):stick(n_,'wood','z',R_,sides=12,pw=3.2,k=2,wob=.05,**a)
def c05():
 L=fit_(smooth_([(-486,0),(-486,-368),(-410,-465),(0,-465),(423,-465),(485,-368),(485,0),(485,366),(423,465),(0,465),(-410,465),(-485,366),(-486,0)],2)[:-1],-486,486,-465,465);planks('top','top',L,350,392,(-466,-235,-10,240,466),b=8)
 for i,(a,b) in enumerate((((-372,-372),(372,-350)),((-372,350),(372,372)))):block(f'ap{i}','wood',(a[0],a[1],274),(b[0],b[1],351),4)
 for i,s in enumerate((-1,1)):block(f'aq{i}','wood',(s*361-11,-350,276),(s*361+11,350,351),4)
 for i,(x,y,u,v) in enumerate(((328,328,314,314),(-316,325,-302,310),(334,-326,320,-311),(-310,-328,-296,-312))):sqleg(f'leg{i}',((-396,x,y,53,52),(-10,(x+u)/2,(y+v)/2,49,48),(368,u,v,51,50)),seed=i)
def c03():
 C=circ(974,974,42)
 for i in range(4):
  q=cut4(C,i*90,i*90+90);sx,sy=((1,1),(-1,1),(-1,-1),(1,-1))[i]
  if i%2==0:planks(f't{i}','top',q,352,395,tuple(sorted(sy*v for v in(-2,300,620,980))),ang=0,b=7,seed=i)
  else:planks(f't{i}','top',q,352,395,tuple(sorted(-sx*v for v in(-2,300,620,980))),ang=90,b=7,seed=i)
 for i,s in enumerate((-1,1)):block(f'ap{i}','wood',(-520,s*545-14,272),(520,s*545+14,353),4);block(f'aq{i}','wood',(s*545-14,-530,274),(s*545+14,530,353),4)
 for i,(sx,sy) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):sqleg(f'leg{i}',((-396,sx*578,sy*589,69,68),(0,sx*500,sy*510,56,56),(383,sx*424,sy*431,50,50)),seed=i)
def c04():
 planks('top','top',[(-1113,-573),(1113,-573),(1113,573),(-1113,573)],368,415,(-574,-345,-118,112,340,574),b=7,jit=1.5)
 for i,s in enumerate((-1,1)):block(f'rail{i}','wood',(-917,s*179-20,268),(913,s*179+20,369),4)
 block('low','wood',(-876,-49,20),(873,48,61),5);block('beam','wood',(-897,-26,-42),(894,23,113),5)
 R_=[(118,-415),(352,-415),(352,-372),(330,-300),(290,-214),(212,-176),(150,-120),(132,-53),(132,40),(132,134),(170,196),(248,232),(290,277),(312,330),(348,342),(348,388)];L=R_+[(-y,z) for y,z in R_[::-1]]+[(-112,-340),(-89,-285),(-40,-262),(40,-262),(89,-285),(112,-340)];L=L+L[:1]
 for i,x in enumerate((-828,824)):
  arch(f'end{i}','wood',x-28,x+28,L,4)
  for s in(-1,1):block(f'peg{i}{s}','wood',(x+(50 if x>0 else -62),s*0-16+0,-90) if s>0 else (x-(62 if x>0 else -50),-16,-90),((x+62) if x>0 else x-50,16,160) if s>0 else (x-50 if x>0 else x+62,16,160),4)
def c01():
 planks('top','top',[(-1305,-683),(1305,-683),(1305,683),(-1305,683)],446,496,(-684,-410,-140,135,405,684),b=9)
 for i,s in enumerate((-1,1)):
  P=[(-1250,-640),(1250,-640)] if s<0 else [(1250,640),(-1250,640)];sweep(f'fr{i}','frieze',P,[(-30,284),(0,284),(0,446),(-30,446)],(1,1));Q_=[(1250,-640),(1250,640)] if s>0 else [(-1250,640),(-1250,-640)];sweep(f'en{i}','ends',Q_,[(-30,284),(0,284),(0,446),(-30,446)],(1,1))
  for n_,K in(('m',[(-4,428),(10,428),(26,442),(30,447),(-4,447)]),('n',[(-4,280),(10,280),(10,294),(-4,298)])):sweep(f'{n_}a{i}','wood',P,K,(1,1));sweep(f'{n_}b{i}','wood',Q_,K,(1,1))
  block(f'sx{i}','wood',(-1140,s*543-26,-366),(1140,s*543+26,-274),5)
 for i,x in enumerate((-1143,0,1143)):
  block(f'sy{i}','wood',(x-26,-540,-366),(x+26,540,-274),5)
  for s in(-1,1):
   y=s*545;n_=f'{i}{s}';vloft('base'+n_,'wood',[(66,66,-496,x,y),(66,66,-196,x,y),(54,54,-178,x,y)],5);fr=lambda X,Y,Z,x=x,y=y:np.stack(np.broadcast_arrays(x+X,y+Y,Z),-1)
   lathe('col'+n_,'wood',[(54,-180),(56,-168),(50,-156),(46,-140),(50,20),(46,160),(48,172),(56,178),(56,188),(50,194),(54,212),(62,226)],18,fr=fr);vloft('cap'+n_,'wood',[(58,58,224,x,y),(66,66,234,x,y),(66,66,250,x,y),(52,52,262,x,y),(52,52,290,x,y)],4)
def c02():
 planks('top','top',[(-1250,-626),(1250,-624),(1250,624),(-1250,624)],404,469,(-627,-318,-6,308,626),b=7,jit=3)
 stick('low','wood','x',((-1031,-1,-36,87,26),(1048,-1,-36,87,26)),pw=None);a=dict(pw=None,k=1)
 for i,sx in enumerate((-1,1)):
  stick(f'cr{i}','wood','y',((-556,sx*1033,-35,42,83),(556,sx*1033,-35,42,83)),**a);stick(f'cl{i}','wood','y',((-522,sx*967,370,77,38),(522,sx*967,370,77,38)),**a);block(f'key{i}','wood',(sx*1088-14,-50,-150),(sx*1088+14,50,80),4)
  for s in(-1,1):
   stick(f'leg{i}{s}','wood','z',((-485,sx*1096,s*564,96,36),(436,sx*967,s*515,77,36)),**a);stud(f'peg{i}{s}',Fr((sx*1036,s*578,-36),(1,0,0),(0,0,s*-1)),30,42,'wood',8)
  x=sx*812;block(f'st{i}','iron',(x-76,-662,466),(x+76,662,480),3)
  for s in(-1,1):
   block(f'su{i}{s}','iron',(x-76,s*644-18 if s<0 else 630,388),(x+76,-630 if s<0 else 662,478),3)
   for j,y in enumerate((590,330,90)):
    for d in(-46,46):stud(f'nl{i}{s}{j}{d}',Fr((x+d,s*y,479),(1,0,0),(0,1,0)),13,6,'iron',7)
def t10():
 board('top','top',fit_(circ(1376,718,44),-1376,1373,-718,718),489,547,b=14,mid=True)
 for i,sx in enumerate((-1,1)):
  k=lambda z:sx*(645+(494-z)*.1355)-(8 if sx<0 else 0)*0+(-0 if sx<0 else 2)
  for s in(-1,1):stick(f'a{i}{s}','wood','z',[(z,k(z),s*y,t,h) for z,y,h,t in((-576,322,78,21),(-500,300,76,22),(-417,262,78,25),(-268,190,72,23),(-104,122,62,23),(29,92,58,24),(167,76,50,24),(338,66,44,22),(490,64,50,22))],sides=10,pw=5.,k=2,wob=.02,seed=i*2+s+1)
  for j,(z0,z1,h) in enumerate(((-190,-6,150),(150,230,100),(400,492,300))):stick(f'c{i}{j}','wood','y',((-h,k((z0+z1)/2),(z0+z1)/2,17,(z1-z0)/2),(h,k((z0+z1)/2),(z0+z1)/2,17,(z1-z0)/2)),pw=None,k=1)
 stick('bar','wood','x',((-812,3,-61,40,47),(0,3,-61,38,44),(786,3,-61,40,47)),sides=12,pw=2.2)
 for i,x in enumerate((-790,764)):0
def beam_():
 stick('beam','wood','z',((-990.5,467,290,102,88),(-900,467,290,100,86),(-400,465,291,95,83),(200,469,289,97,84),(800,466,290,94,82),(1500,467,290,100,86),(1601.6,467,290,102,88)),sides=18,pw=5.,k=4,wob=.035,seed=3,bev=7)
def yfr(cx,cz):return lambda X,Y,Z:np.stack(np.broadcast_arrays(cx+X,Z,cz-Y),-1)
def zfr(cx,cy):return lambda X,Y,Z:np.stack(np.broadcast_arrays(cx+X,cy+Y,Z),-1)
def spin1():
 g=np.random.default_rng(8);n_=24;th=np.linspace(0,2*pi,n_+1)
 for i,(cx,rx,ry,h,L_) in enumerate(((-270,220,302,-196,((1,-288),(1,-270),(.93,-246),(.74,-222),(.56,-206),(.5,-196))),(382,108,242,-196,((1,-288),(1,-270),(.92,-246),(.72,-222),(.52,-204),(.46,-196))))):
  k_=1-.10*g.uniform(0,1,n_);k_[[0,n_//2]]=1;k_[[n_//4,n_//4+1,3*n_//4]]=1;k_=np.append(k_,k_[0]);rings(f'pad{i}','base',[np.stack([cx+rx*s*k_*np.cos(th),ry*s*k_*np.sin(th),np.full(n_+1,z+(0 if z<-285 else 6*np.sin(3*th+i)))],1) for s,z in L_],grain='u')
 stick('beam','wood','x',((-190,0,-258,150,26),(-60,0,-256,106,30),(150,0,-262,120,26),(300,0,-262,170,24)),sides=14,pw=4.,seed=3)
 for i,s in enumerate((-1,1)):
  stick(f'up{i}','wood','z',((-236,-270,s*132,58,48),(-150,-268,s*118,46,38),(20,-262,s*104,38,30),(150,-264,s*96,44,30),(235,-264,s*96,52,32),(262,-264,s*96,46,30)),sides=9,pw=2.8,k=1,seed=i)
  for d in(-1,1):stick(f'ho{i}{d}','wood','z',((236,-264+d*30,s*96,20,26),(262,-264+d*34,s*96,17,22),(287.5,-264+d*36,s*97,11,16)),sides=6,k=1,seed=i+d+4)
  stick(f'vp{i}','wood','z',((-236,374,s*140,42,40),(-120,366,s*128,28,28),(20,364,s*118,24,22),(100,364,s*116,34,22),(138,364,s*116,22,18)),sides=9,pw=2.6,k=1,seed=i+8)
 lathe('wheel','disc',[(.5,-26),(128,-26),(134,-32),(142,-38),(166,-38),(173,-33),(173.5,-20),(161,-12),(161,12),(173.5,20),(173,33),(166,38),(142,38),(134,32),(128,26),(.5,26)],30,fr=yfr(-264,242))
 lathe('hub','wood',[(.5,-150),(16,-148),(16,150),(18,170),(18,200),(.5,202)],12,fr=yfr(-264,242));stick('crank','wood','z',((6,-264,186,20,15),(60,-264,186,15,13),(200,-264,186,17,13),(257,-264,186,20,15)),sides=10,k=2);lathe('knob','wood',[(.5,170),(14,172),(15,215),(22,232),(24,290),(20,340),(12,362.6),(.5,363)],12,fr=yfr(-264,30))
 lathe('spool','wood',[(.5,-99),(48,-98),(53,-93),(53,-74),(46,-66),(35,-60),(35,56),(46,62),(53,68),(53,84),(48,89),(.5,90)],20,fr=yfr(362,73));lathe('yarn','yarn',[(34,-56),(43,-48),(45,-10),(44,30),(41,50),(34,54)],20,fr=yfr(362,73));lathe('axle','wood',[(.5,-148),(9,-147),(9,143),(.5,144)],8,fr=yfr(365,73))
 th=np.linspace(0,2*pi,33);rod('band','yarn',[(-264+161*cos(a),0,242+161*sin(a)) for a in np.linspace(radians(68),radians(68+230),20)],3.,5);rod('t1','yarn',[(-206,2,394),(80,2,247),(376,2,116)],2.2,5);rod('t2','yarn',[(-310,2,88),(-100,2,60),(60,2,45),(350,2,29)],2.2,5)
def disc_(n_,kind,fr):lathe(n_,kind,[(.5,-222),(0.6,-222)],4,fr=fr)
def spin0():
 # two grindstone-like wooden discs: axis x, grooved for the cord
 def dsc(n_,kind,c,tilt,h=65):
  ca,sa=cos(tilt),sin(tilt);fr=lambda X,Y,Z:np.stack(np.broadcast_arrays(c[0]+Z*ca+X*sa*0,c[1]+X,c[2]+Y+Z*sa),-1)
  lathe(n_,kind,[(.5,-h),(200,-h),(214,-h+5),(221.5,-h+14),(221.5,-22),(204,-12),(204,12),(221.5,22),(221.5,h-14),(214,h-5),(200,h),(.5,h)],36,fr=fr)
 dsc('d1','d1',(-36,568.5,0),0);
 t=radians(30);u=np.array((cos(t),0,sin(t)));v=np.array((-sin(t),0,cos(t)));fr=lambda X,Y,Z:np.stack(np.broadcast_arrays(-139.5+Z*v[0]+X*u[0],-1085+Y,-629.5+Z*v[2]+X*u[2]),-1)
 lathe('d2','d2',[(.5,-62),(200,-62),(214,-57),(221.5,-48),(221.5,-20),(204,-10),(204,10),(221.5,20),(221.5,48),(214,57),(200,62),(.5,62)],36,fr=fr)
 t=np.linspace(0,2*pi,41)
 with part('rim'):full('r','wood',[np.stack([np.full(41,x),568.5+r*np.cos(t),r*np.sin(t)],1) for r,x in((457,-160),(457,-124),(452,-114),(424,-114),(418,-120),(418,-165),(424,-171),(452,-171),(457,-160))],grain='u',even=True)
 for i in range(4):
  a=radians(13+45*i);c,s=cos(a),sin(a);rod(f'sp{i}','wood',[(-142.5,568.5-c*430,-s*430),(-142.5,568.5-c*215,-s*215),(-142.5,568.5,0),(-142.5,568.5+c*215,s*215),(-142.5,568.5+c*430,s*430)],[10,9,13,9,10],8)
 lathe('axle','wood',[(.5,-229),(38,-228),(42,-222),(42,-172),(56,-166),(56,-118),(42,-112),(42,-100),(.5,-100)],16,fr=lambda X,Y,Z:np.stack(np.broadcast_arrays(Z,568.5+X,Y),-1))
 block('foot','wood',(-286,454,-915),(286,683,-815),7);block('foot2','wood',(-240,480,-816),(-160,660,-796),4);stick('postw','wood','z',((-806,-200,568,20,62),(-500,-200,568,17,56),(57,-200,568,17,58)),pw=None,k=1)
 block('sill','wood',(-57,-460,-915),(57,456,-857),5);block('cross','wood',(-171,-532,-915),(171,-460,-843),5)
 rod('bow','iron',[(114*cos(a),-496,-846+80*sin(a)) for a in np.linspace(0,pi,13)],6.6,7);stick('arm','wood','y',((-1010,-100,-712,20,20),(-532,-6,-870,24,26)),sides=10,k=1)
 rod('cord','yarn',[(-43,490,53),(-60,30,-300),(-76,-497,-788),(-140,-800,-752),(-205,-1050,-700)],7.5,7);rod('cord2','yarn',[(-43,372,-60),(-62,-60,-420),(-78,-497,-792)],7.,7)
 for i,(a0,a1) in enumerate(((0,2*pi),)):
  with part('coil'):full('c','yarn',[np.stack([np.full(29,x-36),568.5+r*np.cos(np.linspace(0,2*pi,29)),r*np.sin(np.linspace(0,2*pi,29))],1) for r,x in((203,-9),(212,-6),(212,6),(203,9),(200,0),(203,-9))],grain='u',even=True)
def loom():
 g=lambda y:274-(y+249)*(286/854)
 Y=np.linspace(-262,618,7);X=(-407,434)
 def cl(n_,kind,P,t):
  P=np.asarray(P,float);o=np.concatenate([P,P[::-1]+np.asarray(t,float)*1.]);o=np.concatenate([o,o[:1]]);R_=[np.stack([np.full(len(o),x),o[:,0],o[:,1]],1) for x in X];rings(n_,kind,R_,grain='v')
 cl('rug','rug',[(y,g(y)-7*sin(pi*(y+262)/880)) for y in Y],(-2,-7));cl('rog','rug2',[(-236-280*s-14*sin(pi*s),190-259*s) for s in np.linspace(0,1,7)],(6,-4))
 S=lambda n_,ax,R_,**k:stick(n_,'wood',ax,R_,**dict(dict(sides=8,k=1,pw=2.4,wob=.07),**dict(k,k=1,sides=min(k.get('sides',8),9))))
 for i,(y,z,x0,x1,r) in enumerate(((-258,226,-540,531,30),(130,-132,-559,556,28),(589,-56,-559,556,30),(-323,604,-559,556,24))):S(f'bar{i}','x',((x0,y,z,r,r),((x0+x1)/2-60,y+4,z-4,r*.92,r*.92),(x1,y,z,r,r)))
 for i,(y,z,r) in enumerate(((588,-54,46),(-460,-188,60))):S(f'roll{i}','x',((-435 if i==0 else -657,y,z,r,r),(0,y,z,r*.96,r*.96),(456 if i==0 else 657,y,z,r,r)),sides=16,pw=2.)
 lathe('cloth1','rug2',[(60,-449),(100,-440),(107,-400),(107,410),(100,460),(60,469)],22,fr=lambda X,Y,Z:np.stack(np.broadcast_arrays(Z,-464+X*1.1,-173+Y),-1))
 for i,(y0,z0,a,b) in enumerate(((218,198,24,30),(190,130,33,30))):S(f'sl{i}','x',((-522-66*i,y0,z0,a,b),(12,y0,z0,a*.9,b*.9),(546+66*i,y0,z0,a,b)))
 stick('press','wood','x',((-533,-353,-216,80,40),(539,-353,-216,80,40)),pw=None,k=1)
 for s in(-1,1):
  c=lambda x:s*x+(10 if s>0 else -8)
  n_='r' if s>0 else 'l';S('up'+n_,'z',((-208,c(533),-172,40,120),(33,c(533),-176,38,110),(110,c(533),-250,38,74),(200,c(533),-292,37,44),(480,c(534),-298,34,38),(737,c(533),-294,37,37)),sides=12,k=2,pw=3.)
  S('br'+n_,'y',((-547,c(606),690,36,14),(-440,c(606),664,38,36),(-306,c(606),634,36,44),(-178,c(602),606,31,42),(96,c(599),592,30,40),(252,c(593),558,28,35),(381,c(592),556,25,29),(609,c(563),506,15,18)),sides=11)
  S('ft'+n_,'z',((-733,c(541),-726,36,96),(-690,c(541),-728,36,86),(-630,c(542),-662,34,62),(-540,c(550),-590,34,52),(-423,c(557),-540,35,52),(-250,c(558),-532,35,52),(-53,c(557),-532,34,52)),sides=11,k=3)
  S('fb'+n_,'z',((-737,c(437),768,34,28),(-690,c(441),748,33,32),(-600,c(455),650,33,42),(-500,c(480),572,33,42),(-411,c(492),530,31,46),(-230,c(496),575,31,54),(-1,c(494),560,30,62)),sides=11,k=3)
  S('fm'+n_,'z',((-733,c(529),-64,41,96),(-690,c(529),-84,40,88),(-610,c(531),-190,37,66),(-520,c(536),-300,37,56),(-442,c(536),-372,40,56),(-68,c(536),-376,41,58)),sides=11,k=3)
  S('r1'+n_,'y',((-691,c(568),-144,46,39),(60,c(568),-146,43,37),(824,c(568),-144,46,39)),k=4,pw=3.);S('r2'+n_,'y',((-649,c(568),-251,46,40),(60,c(568),-250,42,37),(780,c(568),-251,46,40)),k=4,pw=3.)
  S('kn'+n_,'y',((509,c(583),-191,40,50),(566,c(583),-191,42,56),(624,c(583),-191,38,48)));S('st'+n_,'y',((298,c(561),-296,18,22),(425,c(556),-318,18,26),(534,c(533),-398,18,22)),sides=8)
  S('hk'+n_,'y',((-245,c(548),400,27,44),(-190,c(552),420,23,36),(-120,c(575),510,18,28),(-7,c(581),541,17,21)),sides=8);S('pr'+n_,'z',((124,c(536),190,24,15),(420,c(536),318,22,14),(727,c(536),436,24,15)),sides=8)
 for i in range(12):
  x=-346+i*63;rod(f'wa{i}','yarn',[(x,-323,582),(x,214,216)],3.2,4)
def _p(f):return lambda:f(**{k:v for k,v in vars(P).items() if k!='name'})
bar,swirl,fan,ex=map(_p,(bar,swirl,fan,ex))
