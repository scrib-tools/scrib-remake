# Standing lamps and lanterns. The flame is not modelled. Paper, skin and coloured glass are painted solid; the clear panes of light_com_lantern are left open, the candle shows.
_WAX=dict(tan=(206,192,146),aqua=(76,124,138),black=(50,47,44),red=(136,60,62),green=(82,112,88),purple=(124,94,120))
_w=lambda t,**k:dict(wax=dict(fn='wax',tone=_WAX[t]),wick=dict(fn='wick'),**k)
_sh=['drip0','drip1','drip2','wax','wick']
_L=lambda fn,fin,size=1024,share=(),**p:dict(fn=fn,size=size,p=p,fin=fin,share=[*share,*_sh])
_I=dict(fn='iron',tone='lamp',rust=.32,ham=.8)
_K=dict(fn='iron',tone='worn',rust=.30,ham=.8)
_R=dict(fn='iron',tone='dark',rust=.40,ham=1.)
_P=dict(tan=dict(tone=(212,160,116),red=(134,36,24)),blue=dict(tone=(96,184,200),red=(20,92,124),gold=(150,206,206)),red=dict(tone=(236,104,104),red=(170,16,26),gold=(240,150,120)))
_pa=lambda t,z,**k:dict(dict(fn='lampion',z=z,**_P[t]),**k)
_tas=lambda t:dict(fn='rope',tone=tuple(int(.62*a+.38*b) for a,b in zip(_P[t]['red'],_P[t]['tone'])),r=20.,strands=9,pitch=900.)
_SK=dict(zip(('01','02','03','04','05','06','07'),(((44,96,186),(118,200,232)),((186,84,52),(222,166,92)),((190,54,64),(230,132,122)),((104,50,150),(182,128,206)),((158,142,40),(222,222,112)),((36,146,112),(118,220,172)),((30,46,176),(60,140,214)))))
_bug=dict(fn='chitinz',tone=(76,66,48),dark_=(26,22,18),pitch=46.,h=1.2,rimc=(150,126,84),rough=.42)
_wd=lambda t,**k:dict(fn='wood',tone=t,**k)
PROPS={
 **{f'light_de_lamp_{i}':_L('lamp',_w(c,iron=_I),dz=z,share=['bar']) for i,c,z in(('05','purple',-83),('02','aqua',-46),('06','black',-112),('07','aqua',-46),('04','green',-91.5),('08','red',-79),('09','black',-112))},
 **{f'light_paper_lantern_{i}':_L('lampaper',dict(iron=dict(fn='iron',tone='dark',rust=.10,ham=.6),band=dict(fn='cast',tone='dark',orn=(('scroll',26.,1.6),),rust=.06),paper=_pa(c,(-222,94),n=6,ph=.5236,rim=8.,signs=50.),cord=dict(fn='rope',tone=(100,82,56),r=11.,strands=3,pitch=44.))) for i,c in(('01','tan'),('02','blue'),('off','tan'))},
 **{f'light_de_lantern_{i}':_L('jar',_w(c,iron=_I,glass=g)) for i,c,g in(('06','tan',dict(fn='panes',tone=(176,140,98),dark_=(78,40,24),z=(-378,-107))),('02','aqua',dict(fn='panes',tone=(150,182,174),dark_=(36,54,52),z=(-378,-107),seed=5)))},
 **{f'light_com_lantern_{i}':_L('stable',dict(_w('tan',iron=dict(_I,tone='rusty3'),wood=_wd(t,k=2.6)),wax=dict(fn='wax',tone=(214,180,112))),share=['post','brace']) for i,t in(('02','olive'),('01','brown'))},
 **{n:_L('stand1',_w('tan',iron=_R),share=['leg','strut','petal']) for n in('light_com_lamp_01','light_lamp_burnedout')},
 'light_com_lamp_02':_L('stand2',_w('tan',iron=_R),share=['leg','arm','cup','cdrip']),
 **{f'light_de_lantern_{i}':_L('lantern',dict(iron=_K,paper=_pa(c,(-391,-178),c=(52,0)))) for i,c in(('08','blue'),('12','red'))},
 'light_mh_rope_lantern':_L('lantern',dict(iron=_K,rope=dict(fn='rope',tone=(84,68,46),r=28.,strands=3,pitch=120.),paper=_pa('tan',(-3337,-3017.5),rim=22.)),size=2048,s=1.5,dz=-2750.5,cx=0),
 **{f'light_de_lantern_{i}':_L('spindle',dict(iron=_K,paper=_pa(c,(-408,-188),c=(52,0)),tassel=_tas(c))) for i,c in(('04','tan'),('09','blue'),('13','red'))},
 **{f'light_de_lantern_{i}':_L('house',dict(iron=_K,wood=_wd('weath' if c=='blue' else 'red',k=3.),roofw=_wd('weath' if c=='blue' else 'red',k=2.4,boards=('face',46.,.5)),paper=_pa(c,(-476,-182),c=(-52,0),rim=3.,gold=_P[c]['red'],**(dict(tone=(218,160,108)) if c=='tan' else dict(tone=(222,122,112)) if c=='red' else {}))),share=['cor','bv','bh','bx','by']) for i,c in(('05','tan'),('10','blue'),('14','red'))},
 **{f'light_ashl_lantern_{i}':_L('pod',dict(skin=dict(fn='veined',lo=a,hi=b,wid=.085),shell=_bug,cord=dict(fn='rope',tone=(78,64,44),r=21.,strands=3,pitch=70.)),share=['rib']) for i,(a,b) in _SK.items()},
 **{f'light_de_lantern_{i}':_L('hexa',dict(iron=_K,paper=_pa(c,(-430,-186),c=(-47,0),n=6,ph=.5236,rim=10.)),share=['foot','post']) for i,c in(('01','tan'),('07','blue'),('11','red'))},
 'light_buglamp_01':_L('scoop',dict(shell=dict(fn='hull'))),
 'light_redware_lamp':_L('oil',dict(clay=dict(fn='clay',tone=(168,106,64),rough=.62,mottle=.05,body_=(186,124,80)))),
}
for _k in('light_de_lantern_05','light_de_lantern_10','light_de_lantern_14','light_com_lantern_01','light_com_lantern_02'):PROPS[_k]['lum']=1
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
def tur(name,kind,pts,n=28,fr=W,k=2,fil=1.4,corner=34,tol=None,**a):
 pts=[*pts,pts[0]] if a.pop('close',0) else pts;Q=smoothline(pts,corner,k,fil);R=Q[:,0].max();Q=dpk_(Q,tol or .0035*max(np.ptp(Q[:,1]),1.3*R));lathe(name,kind,[tuple(q) for q in Q],min(n,int(8+1.7*R**.5)),fr,**a)
def dpk_(Q,t):
 "Outline without the points that lie within t mm of the line."
 if len(Q)<3:return Q
 a,b=Q[0],Q[-1];e=b-a;L=np.linalg.norm(e);d=np.abs(e[0]*(Q[:,1]-a[1])-e[1]*(Q[:,0]-a[0]))/L if L>1e-6 else np.linalg.norm(Q-a,axis=1);i=int(d.argmax())
 return np.array([a,b]) if d[i]<t else np.vstack([dpk_(Q[:i+1],t)[:-1],dpk_(Q[i:],t)])
def cand(i,x,y,z0,z1,r,wk,n=18,seed=1,drips=3,foot=5.,taper=0.,lean=5.):
 "Candle with a burnt hollow, runs of wax and a wick up to wk; the rim is a little higher on one side."
 globals()['TOL']=(.35,)*4 # lathe() leaves it at 999, and turn() would then drop the shoulder of the candle
 g=np.random.default_rng(seed);f=[(k,g.uniform(0,6.3),g.uniform(.4,1)/k) for k in(2,3,5)];s=lambda t,q:1+.035*sum(a*cos(k*t+v) for k,v,a in f)*(1 if q>r*.35 else 0);h=min(.16*r+3,8.);b=len(V)
 if r<20:lathe(f'wax{i}','wax',[(0,z0),(r*(1+taper)+foot,z0),(r*(1+taper)+foot*.6,z0+1.5*foot),(r*(1+taper*.5)+.2,(z0+z1)/2),(r,z1-1.8*h),(r*.94,z1-.4*h),(r*.80,z1),(r*.5,z1-h*.8),(0,z1-1.6*h)],min(n,int(8+1.3*r**.5)),Fr((x,y,0)),dent=.02,seed=3)
 else:
  with part(f'wax{i}'):turn('t','wax',runs([(0,z0),(r*(1+taper)+foot,z0)],[(r*(1+taper)+foot,z0),(r*(1+taper)+foot*.7,z0+foot),(r*(1+taper)+.5,z0+2.6*foot),(r*(1+taper*.4),(z0+z1)/2),(r,z1-2*h)],[(r,z1-2*h),(r*.95,z1-.5*h),(r*.80,z1)],[(r*.80,z1),(r*.52,z1-h*.8),(r*.2,z1-1.6*h),(0,z1-1.7*h)],n=2),Fr((x,y,0)),min(n,int(8+1.3*r**.5)),shape=s,tol=.15+.004*r)
 lathe(f'wick{i}','wick',[(0,z1-2*h),(min(2.2,r*.13),z1-2*h),(min(1.7,r*.1),wk-1.5),(0,wk)],5,Fr((x,y,0)))
 w=min(4.6,.16*r+1.)
 for j in range(drips):a=.7+j*2.1;m=(.34,.66,.22)[j];rr=r*(1+taper*.4);q=[(x+q_*cos(a+u),y+q_*sin(a+u),zz) for q_,zz,u in((r*.82,z1-.3*h,0),(r-.3*w,z1-2.*h,.02),(rr-.1*w,z1-(z1-z0)*m*.6,.05),(rr+.1*w,z1-(z1-z0)*m,.04))];rod(f'drip{j}_{i}','wax',curve(q,2),[w*.6,w*.9,w,w*.9,w*.9,w*1.2,w*1.1],5,up=(cos(a),sin(a),0))
def knot(name,z,r=20.,x=0.,y=0.,h=20.):tur(name,'rope',[(5,z-h),(r*.62,z-h*.85),(r*.9,z-h*.55),(r*.84,z-h*.38),(r,z-h*.05),(r*.88,z+h*.28),(r*.8,z+h*.5),(r*.55,z+h*.85),(5,z+h)],12,Fr((x,y,0)),k=2,corner=60)
def ngon(name,kind,L,n=6,ph=0.,b=4.,c=(0,0),close=True,grain='u'):
 "Body with n flat sides and bevelled corners: rows (distance of the corners, z); ph = direction of the first corner."
 o=[]
 for r,z in L:
  P_=np.array([(c[0]+r*cos(ph+k*2*pi/n),c[1]+r*sin(ph+k*2*pi/n)) for k in range(n)]);q=[]
  for k in range(n):
   for m in(k-1,(k+1)%n):d=P_[m]-P_[k];l=np.linalg.norm(d);q.append(P_[k]+d/max(l,1e-6)*min(b,.3*l))
  q.append(q[0]);o.append([(*a,z) for a in q])
 rings(name,kind,o,close,grain=grain)
def bow(cx,top,r,t,s=1.,a0=-52,**k):
 "Iron ring standing over a lantern, open at the foot."
 a=np.radians(np.linspace(a0,180-a0,19));rod('ring','iron',np.stack([cx+(r-t)*np.cos(a),0*a,top-r+(r-t)*np.sin(a)],1),t*(1+.10*np.cos(a*2)),8,1.18,up=(0,1,0))
def sm(L,n=3):return [tuple(q[:2]) for q in curve([(*a,0) for a in L],n)]
def lampaper():
 b=[(98,-286),(103,-284),(103,-276),(99,-272),(99,-236),(103,-232),(103,-222)];ngon('band0','band',b,b=7);ngon('band1','band',[(z_[0]-20,z_[1]) for z_ in[(103,92),(107,96),(107,104),(103,108),(103,144),(107,148),(107,156),(103,158)]],b=6)
 ngon('paper','paper',sm([(100,-223),(126,-198),(150,-163),(172,-112),(181,-45),(174,8),(153,44),(122,72),(84,94)],2),b=9)
 for i,(r,z) in enumerate(((152,-162),(182,-45),(154,42))):ngon(f'hoop{i}','iron',[(r-3,z-3.5),(r+1.5,z-3),(r+1.5,z+3),(r-3,z+3.5)],b=9)
 rod('stem','iron',[(4,-2,150),(4,-2,215),(4,-2,262)],5.,8);ngon('roof','iron',[(120,240),(133,238),(135,242),(133,246),(100,253),(70,262),(40,273),(18,283),(10,286)],b=6);tur('knob','iron',[(0,266),(17,267),(20,274),(16,284),(8,290),(0,292)],12)
 rod('loop','cord',curve([(4,-4,280),(-12,-4,330),(-34,-4,385),(-46,-4,430),(-34,-4,464),(11,-4,476),(56,-4,464),(68,-4,430),(56,-4,385),(34,-4,330),(18,-4,280)],2),10.5,8,up=(0,1,0));tur('tie','cord',[(6,286),(20,289),(22,299),(17,309),(6,312)],12,Fr((4,-4,0)))
 fitbox()
def jar():
 cx=-46;fr=Fr((cx,0,0))
 tur('tray','iron',[(0,-408),(96,-409),(108,-411),(119,-405),(122,-396),(118,-388),(104,-381),(92,-376),(88,-371),(80,-371),(78,-378),(0,-380)],36,fr,k=1)
 lathe('glass','glass',[(86.5,-379),(85,-330),(82,-280),(79,-230),(75.5,-170),(71,-108),(66,-108),(70,-170),(74,-230),(77,-280),(80,-330),(80.5,-377)],28,fr,orient=False)
 tur('rim','iron',[(63,-119),(72,-119),(78,-112),(79,-102),(75,-94),(68,-86),(62,-87),(61,-100),(61,-112)],28,fr,close=1)
 for s in(-1,1):
  L=[(s*91,-392),(s*88.5,-330),(s*83,-240),(s*78.5,-160),(s*76,-104),(s*70,-60),(s*60,-20),(s*48,8)];limb(f'bail{s}','iron',[(cx+x,0,z,12,4.) for x,z in L],n=1,sides=8,up=(1,0,0),wob=.02,pw=5.)
  limb(f'side{s}','iron',[(cx,s*(r+2.5),z,8,3) for r,z in((86,-385),(82,-280),(76,-170),(72,-104))],n=1,sides=6,up=(0,1,0),wob=.02,pw=5.);stud(f'rivet{s}',Fr((cx+s*79.5,0,-103),(0,1,0),(0,0,1)) if s>0 else Fr((cx+s*79.5,0,-103),(0,-1,0),(0,0,1)),5.5,3.5,'iron')
 rod('grip','iron',curve([(cx-49,0,6),(cx-40,0,17),(cx-22,0,25),(cx,0,27),(cx+22,0,25),(cx+40,0,17),(cx+49,0,6)],2),[7,7.5,8.5,9,9,9,9,9,9,9,8.5,7.5,7],8)
 cand(0,cx-2,0,-379,-191,34,-176,20,foot=3.);fitbox()
def stable():
 cx=-32;m=lambda h,z:(h,h,z,cx,0)
 loft('foot','wood',[m(97,-502),m(100,-499),m(100,-474),m(97,-470),m(90,-466),m(90,-452),m(87,-450)],3.)
 for a in(-1,1):
  for b in(-1,1):loft(f'post{a}{b}','iron',[(12,12,-456,cx+a*76,b*76),(12,12,-300,cx+a*76,b*76),(12,12,-150,cx+a*76,b*76)],2.6,grain='v')
 for i in range(4):
  c,s=cos(i*pi/2),sin(i*pi/2);u=np.array((-s,c,0));o=np.array((cx+76*c,76*s,0));Z=np.array((0,0,1.));limb(f'brace{i}','iron',[(*(o-u*70+Z*-452),5,2.6),(*(o+Z*-311),5,2.6),(*(o+u*70+Z*-168),5,2.6)],n=1,sides=6,up=(c,s,0),wob=.03,pw=4.)
 loft('eave','wood',[m(84,-176),m(94,-175),m(98,-171),m(98,-152),m(95,-147),m(88,-143),m(74,-133),m(60,-120),m(48,-107),m(41,-97),m(38,-93),m(38,-86),m(34,-82),m(20,-76),m(8,-73)],3.5)
 rod('bail','iron',curve([(cx-29,0,-88),(cx-36,0,-40),(cx-46,0,14),(cx-49,0,26),(cx-40,0,36),(cx,0,45),(cx+40,0,36),(cx+49,0,26),(cx+46,0,14),(cx+36,0,-40),(cx+29,0,-88)],2),6.4,8,up=(0,1,0))
 tur('cup','iron',[(0,-456),(26,-455),(31,-449),(44,-440),(54,-431),(52,-429),(40,-436),(0,-440)],20,Fr((cx,0,0)),k=1);cand(0,cx-3,0,-442,-290,33,-274,20,foot=4.);fitbox()
def stand1():
 rod('pole','iron',[(0,0,-1893),(0,0,-1862),(0,0,-1812),(0,0,-1775),(0,0,-1740),(0,0,-1500),(0,0,-1380),(0,0,-1215),(0,0,-1130),(0,0,-1108),(0,0,-1085),(0,0,-800),(0,0,-560),(0,0,-520),(0,0,-496)],[2,11,23,15,13,12.5,13,13,14,27,14,13,15,26,48],8)
 tur('dish','iron',[(0,-512),(34,-511),(56,-502),(80,-486),(100,-472),(115,-460),(113,-456),(98,-464),(76,-477),(50,-484),(0,-484)],32,k=1)
 for i in range(4):
  c,s=cos(i*pi/2),sin(i*pi/2);v=lambda L:[(r*c,r*s,z,a,b) for r,z,a,b in L]
  limb(f'leg{i}','iron',v([(6,-1758,8,7),(60,-1790,9,7),(140,-1862,10,7.5),(196,-1930,11,8),(222,-1951,12,8.5),(248,-1948,12,8),(268,-1926,11,7),(277,-1900,9,5),(276,-1890,6,3)]),n=1,sides=8,up=(0,0,1),wob=.03,pw=4.)
  limb(f'strut{i}','iron',v([(216,-1936,9,6.5),(150,-1748,9.5,6.5),(80,-1548,9.5,6.5),(18,-1372,9.5,6.5),(24,-1330,9,6),(50,-1282,9,5.5)]),n=1,sides=8,up=(c,s,0),wob=.03,pw=4.)
  limb(f'petal{i}','iron',v([(46,-1290,8.5,5.5),(56,-1266,8.5,5),(60,-1244,8.5,5),(60,-1222,8.5,5),(55,-1203,8,5),(45,-1191,8,5),(33,-1194,7,5),(19,-1214,6,4.5)]),n=1,sides=6,up=(c,s,0),wob=.03,pw=4.)
 for i,z in enumerate((-1372,-1222)):tur(f'collar{i}','iron',[(12,z-11),(22,z-10),(27,z-4),(27,z+4),(22,z+10),(12,z+11)],16,k=1)
 cand(0,-1,-1,-486,-284,34,-264,20,foot=6.);fitbox()
def stand2():
 fr=Fr((1,-33,0));dm=lambda z,r,h:[(12,z-h),(r*.62,z-h*.62),(r*.93,z-h*.22),(r,z),(r*.93,z+h*.22),(r*.62,z+h*.62),(12,z+h)]
 rod('pole','iron',[(1,-33,z) for z in(-1899,-1860,-1812,-1778,-1735,-1500,-1100,-700,-560,-474,-430,-376)],[2,14,25,28,17,13,12.5,13,15,24,15,1.5],10)
 for i,z in enumerate((-680,-1610)):tur(f'knob{i}','iron',dm(z,33,64),16,fr,k=2,fil=1.,corner=60)
 for i in range(3):
  a=(-30.6+120*i if i!=1 else 90)*pi/180 if i<2 else 210.6*pi/180;c,s=cos(a),sin(a);v=lambda L,o=(1,-33):[(o[0]+r*c,o[1]+r*s,z,a_,b_) for r,z,a_,b_ in L]
  limb(f'leg{i}','iron',v([(4,-1716,8,8),(70,-1733,9,8.5),(150,-1762,9.5,9),(196,-1786,9.5,9),(218,-1816,9.5,9),(240,-1890,10,9),(258,-1946,11,10),(276,-1970,15,12),(286,-1986,19,13),(286,-2004,19,13)]),n=1,sides=8,up=(0,0,1) if 0 else (c,s,0),wob=.03,pw=4.)
  a=(30+120*i)*pi/180 if i<2 else -pi/2;c,s=cos(a),sin(a);limb(f'arm{i}','iron',v([(2,-554,9,8),(50,-548,9,8),(96,-528,9,8),(126,-494,9,8),(154,-452,9,7.5),(178,-438,9,7),(190,-440,9,6)]),n=1,sides=8,up=(0,0,1),wob=.03,pw=4.)
  x,y=((166,62),(-160,62),(1,-223))[i];f=Fr((x,y,0));tur(f'cdrip{i}','iron',[(0,-484),(5,-474),(10,-452),(15,-434)],12,f,k=1)
  with part(f'cup{i}'):
   t=np.linspace(0,2*pi,25);G=[]
   for r,z,q in((.6,-438,0),(20,-436,0),(40,-429,.10),(58,-417,.20),(59,-414,.20),(40,-422,.10),(26,-427,0),(.6,-428,0)):k_=1+q*np.cos(4*t);G.append(np.stack([x+r*k_*np.cos(t)*.9,y+r*k_*np.sin(t)*.9,z+6*q/.2*np.cos(4*t)],1))
   full('c','iron',G,even=True)
  cand(i,x,y,-430,(-227,-235,-265)[i],24,(-205,-213,-227)[i],16,seed=i+1,foot=3.,drips=2)
 fitbox()
def frame(name,kind,S,cx):S=S+S[:1];rings(name,kind,[np.array([(cx+a*h,b*h,z) for h,z in S]) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],False,grain='v')
def lantern():
 cx=getattr(P,'cx',52);s=getattr(P,'s',1.);d=getattr(P,'dz',0.);m=lambda h,z:(h*s,h*s,z*s+d,cx,0);S=lambda L:[(h*s,z*s+d) for h,z in L]
 loft('paper','paper',[m(83,-394),m(92.6,-339),m(102.4,-285),m(112,-231),m(121,-174)],.6)
 for a in(-1,1):
  for b in(-1,1):n=f'{a}{b}';loft('post'+n,'iron',[(q*s,q*s,z*s+d,cx+a*u*s,b*v*s) for q,z,u,v in((10.5,-402,82,84),(10,-285,103.5,105),(10.5,-160,126,127))],2.6*s,grain='v');rod('hip'+n,'iron',[(cx+a*q*s,b*q*s,z*s+d) for q,z in[(147,-151),(115,-139),(84,-119),(63,-101),(46,-80),(33,-62)]],np.array([4,5,5,5,5,4.4])*s,6)
 frame('hoop1','iron',S([(106,-254),(130,-250),(133,-247),(133,-237),(130,-234),(106,-230)]),cx);frame('hoop2','iron',S([(90,-336),(113,-332),(116.5,-329),(116.5,-319),(113,-316),(90,-312)]),cx)
 loft('roof','iron',[m(118,-176),m(146,-168),m(152,-164),m(152,-157),m(148,-153),m(134,-149),m(115,-142),m(96,-130),m(79,-117),m(63,-103),m(50,-88),m(38,-72),m(30,-62),m(27,-60)],3.*s)
 loft('tray','iron',[m(88,-389),m(100,-391),m(103,-395),m(103,-403),m(99,-407),m(74,-418),m(46,-432),m(27,-446),m(17,-460)],3.*s);loft('spike','iron',[m(16.5,-456),m(16,-464),m(11,-486),m(6,-515),m(.9,-547)],.5,grain='v')
 body('cap','iron',S([(0,-64),(24,-64)]),S([(24,-64),(26,-58),(22,-52)]),S([(22,-52),(0,-50)]),n=16,fr=Fr((cx,0,0)));bow(cx,40*s+d,79.5*s,11.5*s)
 if s>1:rod('rope','rope',[(-4,-4,z) for z in np.linspace(-2690,45,12)],28,10);tur('knot','rope',[(20,-2780),(34,-2774),(47,-2750),(50,-2722),(42,-2700),(49,-2680),(46,-2658),(33,-2644),(20,-2642)],16,Fr((-4,0,0)),k=2,corner=60)
 fitbox()
def spindle():
 cx=52;m=lambda h,z:(h,h,z,cx,0);f=Fr((cx,1,0))
 loft('paper','paper',[m(86,-410),m(96,-354),m(105.5,-298),m(125,-186)],.6)
 frame('hoop1','iron',[(114,-204),(136,-205),(145,-199),(146.5,-190),(142,-180),(124,-168),(108,-166)],cx);frame('hoop2','iron',[(80,-393),(100,-392),(114,-401),(116.5,-409),(112,-417),(94,-425),(78,-424)],cx)
 loft('roof','iron',[m(122,-172),m(98,-150),m(72,-122),m(50,-99),m(33,-80),m(22,-64),m(17,-52),m(4,-46)],3.);loft('keel','iron',[m(3,-546),m(9,-532),m(16,-514),m(24,-498),m(42,-474),m(62,-450),m(84,-424)],3.)
 for a in(-1,1):
  for b in(-1,1):
   n=f'{a}{b}';loft('post'+n,'iron',[(9,9,-412,cx+a*88,b*88),(9,9,-300,cx+a*108,b*108),(9,9,-184,cx+a*128,b*128)],2.4,grain='v')
   rod('hip'+n,'iron',[(cx+a*q,b*q,z) for q,z in((124,-172),(98,-148),(72,-120),(50,-97),(33,-78),(20,-58))],[5,6,6,6,5.5,5],6);rod('kel'+n,'iron',[(cx+a*q,b*q,z) for q,z in((86,-424),(62,-452),(42,-476),(24,-500),(14,-520))],[6,6,6,5.5,4],6)
 bow(cx,60,70.5,11,a0=-58);tur('eye','iron',[(0,-54),(20,-53),(24,-46),(20,-38),(0,-36)],14,f)
 tur('bead','tassel',[(5,-522),(11,-526),(21,-540),(22,-552),(18,-564),(9,-574),(7,-582)],16,f);t=np.linspace(0,2*pi,33)
 with part('tassel'):full('t','tassel',[np.stack([cx+r*(1+q*np.cos(8*t))*np.cos(t),1+r*(1+q*np.cos(8*t))*np.sin(t),z+(4*np.cos(3*t)+3*np.cos(8*t) if z<-690 else 0*t)],1) for r,z,q in((.6,-575,0),(8,-577,0),(11,-590,.05),(13,-612,.08),(16,-645,.10),(19,-692,.12),(14,-688,.1),(.6,-682,0))],grain='v',even=True)
 fitbox()
def house():
 cx=-52;m=lambda h,z:(h,h,z,cx,0);loft('paper','paper',[m(115.5,-478),m(115.5,-330),m(115.5,-180)],.6)
 for a in(-1,1):
  for b in(-1,1):loft(f'cor{a}{b}','wood',[(12.5,12.5,-500,cx+a*116,b*116),(14,14,-497,cx+a*116,b*116),(14,14,-330,cx+a*116,b*116),(14,14,-168,cx+a*116,b*116)],2.6,grain='v')
 for i,(x,y) in enumerate(((-96,117),(-11,-117),(65,-42),(-169,46))):loft(f'bv{i}','wood',[(6.5,6.5,z,x,y) for z in(-472,-330,-186)],1.6,grain='v')
 k=0
 for z in(-183,-473):
  for b in(-1,1):e=148 if z>-300 else 134;limb(f'bx{k}','wood',[(cx-e,b*116,z,9.5,8.5),(cx,b*116,z,9.5,8.5),(cx+e,b*116,z,9.5,8.5)],n=1,sides=8,up=(0,1,0),wob=.04,seed=k,pw=5.);limb(f'by{k}','wood',[(cx+b*116,-e,z-1,9.5,8.5),(cx+b*116,0,z-1,9.5,8.5),(cx+b*116,e,z-1,9.5,8.5)],n=1,sides=8,up=(1,0,0),wob=.04,seed=k+5,pw=5.);k+=1
 for i,(q,z) in enumerate((((cx,116),-411),((cx,-116),-271))):limb(f'bh{i}','wood',[(cx+u,q[1]*1.008,z,7,6.5) for u in(-110,0,110)],n=1,sides=8,up=(0,1,0),wob=.03,pw=5.)
 for i,(q,z) in enumerate(((116,-410),(-116,-270))):limb(f'bh{i+2}','wood',[(cx+q*1.008,u,z,7,6.5) for u in(-110,0,110)],n=1,sides=8,up=(1,0,0),wob=.03,pw=5.)
 loft('roof','roofw',[m(128,-176),m(138,-177),m(141,-173),m(141,-166),m(137,-161),m(100,-141),m(62,-121),m(40,-109),m(28,-103)],3.)
 for a in(-1,1):
  for b in(-1,1):rod(f'hip{a}{b}','wood',[(cx+a*q,b*q,z) for q,z in((138,-161),(100,-140),(62,-120),(28,-101))],[5.5,6,6,5],6)
 loft('crown','iron',[m(44,-114),m(46,-109),m(42,-104),m(28,-92),m(22,-80),m(21,-70),m(17,-66)],3.);bow(cx+1.5,41,68.5,8.,a0=-56);fitbox()
def pod():
 lathe('skin','skin',sm([(4,-322),(34,-272),(62,-224),(105,-150),(144,-79),(166,-20),(167,22),(145,108),(112,150),(70,185),(22,226)],2),48)
 tur('tip','shell',[(.6,-379),(8,-366),(27,-328),(47,-290),(54,-266),(42,-262)],20);tur('crown','shell',[(66,186),(74,190),(60,208),(34,230),(14,244),(.6,250)],20)
 for i in range(4):
  c,s=cos(i*pi/2),sin(i*pi/2);limb(f'rib{i}','shell',[(r*c,r*s,z,a,b) for r,z,a,b in((4,-372,6,4),(33,-324,17,9),(60,-272,25,11),(78,-222,23,11),(118,-150,18,11),(148,-79,17,11),(166,-20,19,11),(167,24,21,11),(146,110,22,11),(112,154,25,11),(72,192,28,11),(30,232,18,9),(10,249,8,5))],n=1,sides=8,up=(c,s,0),wob=.05,seed=i,pw=2.6)
 a=np.linspace(0,2*pi,21);q=64*np.cos(a)*.7071;rod('loop','cord',np.stack([-3+q,1+q,292+66*np.sin(a)],1),21,8,up=(1,-1,0));fitbox()
def hexa():
 cx=-47;c=(cx,0);H=[(k*pi/3) for k in range(6)]
 ngon('base','iron',[(120,-472),(140,-476),(144,-470),(143,-462),(136,-452),(124,-436),(119,-429),(100,-426)],c=c,b=4.)
 for i in range(3):
  a=pi/2+i*2*pi/3;x,y=cos(a),sin(a);loft(f'foot{i}','iron',[(66,12,-452,0,124),(62,13,-468,0,126),(44,13,-480,0,131),(30,13,-493,0,140),(24,14,-505,0,147),(22,14,-514,0,150)],3.,fr=Fr((cx,0,0),(y,-x,0),(x,y,0)))
 ngon('paper','paper',[(82,-430),(90,-370),(99,-308),(107,-246),(114,-184)],c=c,b=.6)
 for k,a in enumerate(H):x,y=cos(a),sin(a);limb(f'post{k}','iron',[(cx+r*x,r*y,z,12,6.5) for r,z in((81,-432),(98,-308),(114.5,-180))],n=1,sides=8,up=(x,y,0),wob=.02,pw=5.)
 for i,(r,z) in enumerate(((86,-424),(113,-192))):ngon(f'hoop{i}','iron',[(r-6,z-7),(r+6,z-6),(r+7,z+5),(r-6,z+7)],c=c,b=5.)
 ngon('roof','iron',[(108,-192),(146,-190),(156,-182),(161,-172),(161,-155),(154,-148),(140,-143),(112,-134),(86,-120),(66,-104),(46,-92),(30,-86),(20,-84)],c=c,b=5.)
 for k,a in enumerate(H):x,y=cos(a),sin(a);rod(f'hip{k}','iron',[(cx+r*x,r*y,z) for r,z in((154,-148),(112,-133),(86,-119),(60,-100),(32,-86))],[5,5.5,5.5,5,4],6)
 bow(cx-1,50,77,12.,a0=-54);tur('eye','iron',[(0,-92),(30,-91),(34,-82),(28,-72),(0,-69)],16,Fr((cx,0,0)));fitbox()
def ringv(L,n=3):
 "Smooth closed ring from its points on one side (y>0), first and last in the plane y=0."
 A=[*L,*[(x,-y,z) for x,y,z in L[-2:0:-1]]];Q=curve([A[-2],A[-1],*A,A[0],A[1],A[2]],n);return Q[2*n:2*n+len(A)*n+1]
def scoop():
 a=[(-300,0,-181),(-280,26,-188),(-208,58,-208),(-150,66,-210),(-106,46,-210),(-72,24,-206),(-62,0,-202)];b=[(-348,0,-158),(-318,48,-166),(-215,108,-182),(-122,128,-181),(-66,92,-180),(-32,44,-176),(-20,0,-172)]
 c=[(-378,0,-122),(-346,48,-130),(-226,126,-150),(-113,146,-151),(-46,104,-148),(-14,46,-142),(-4,0,-138)];d=[(-363,0,-97),(-332,44,-103),(-218,112,-114),(-122,130,-100),(-50,92,-74),(-10,38,-36),(6,0,-6)]
 e=[(-330,0,-84),(-304,38,-86),(-222,92,-94),(-132,110,-88),(-62,74,-60),(-14,26,-10),(8,0,22)];g=[(-290,0,-82),(-270,42,-82),(-226,68,-86),(-184,66,-82),(-160,44,-76),(-150,18,-72),(-148,0,-72)]
 e2=[(-318,0,-84),(-294,38,-86),(-220,84,-93),(-136,99,-89),(-74,66,-65),(-30,22,-26),(-8,0,6)]
 h=[(-296,0,-92),(-275,46,-92),(-228,72,-94),(-182,72,-92),(-154,48,-86),(-142,20,-82),(-140,0,-82)];k=[(-300,0,-140),(-280,50,-142),(-226,86,-146),(-180,82,-146),(-150,56,-144),(-140,24,-142),(-138,0,-142)];l=[(-262,0,-180),(-250,24,-181),(-222,42,-184),(-196,40,-184),(-180,28,-184),(-172,12,-184),(-170,0,-184)]
 mid=lambda u,v,t,o=0.:[tuple(np.array(p)*(1-t)+np.array(q)*t+np.array((0,(o if p[1] else 0),0))) for p,q in zip(u,v)]
 with part('shell',orient=False):
  G=[ringv(q)[::-1] for q in(a,mid(a,b,.5,6),b,mid(b,c,.5,5),c,mid(c,d,.5,5),d,mid(d,e,.5,4),e,e2,mid(e2,g,.45,-3),g,h,k,l)];full('s','shell',G,even=True)
  poly('u','shell',G[0][:-1][::-1],G[0][:-1][::-1][:,:2]);poly('v','shell',G[-1][:-1],G[-1][:-1][:,:2])
 limb('grip','shell',[(-138,0,-86,15,11),(-134,0,-48,14,11),(-122,0,-10,13.5,11.5),(-96,0,18,13.5,12),(-64,0,33,13.5,12),(-34,0,32,14,11.5),(-10,0,20,14.5,11),(4,0,4,12,9)],n=2,sides=10,up=(0,0,1),wob=.05,seed=2)
 fitbox()
def oil():
 r=lambda A,B,z,s:[(A,0,z),(A*.62-163*.38 if 0 else A+(-163-A)*.30,s*.62,z),(-200,s*.93,z),(-160,s,z),(-118,s*.90,z),(B-(B+163)*.20,s*.56,z),(B,0,z)]
 R=[[(-239,0,-120),(-224,36,-120),(-190,58,-120),(-160,64,-120),(-122,56,-120),(-92,34,-120),(-78,0,-120)],[(-243,0,-116),(-227,39,-116),(-191,62,-116),(-160,68,-116),(-120,60,-116),(-89,36,-116),(-74,0,-116)],[(-242,0,-107),(-226,37,-107),(-190,59,-107),(-160,65,-107),(-122,57,-107),(-92,35,-107),(-78,0,-107)],
  [(-286,0,-84),(-250,44,-86),(-200,84,-92),(-160,92,-94),(-112,82,-94),(-70,50,-94),(-52,0,-94)],[(-330,0,-60),(-276,42,-60),(-206,95,-64),(-160,101,-66),(-104,92,-66),(-58,56,-66),(-39,0,-66)],[(-366,0,-34),(-292,40,-38),(-206,97,-40),(-160,104,-40),(-102,94,-40),(-54,57,-40),(-35,0,-40)],
  [(-385,0,-19),(-362,26,-19),(-226,74,-20),(-160,92,-20),(-108,84,-20),(-66,52,-20),(-47,0,-20)],[(-378,0,-9),(-354,21,-9),(-222,58,-8),(-160,71,-6),(-116,64,-6),(-86,38,-8),(-74,0,-9)],[(-350,0,-5),(-330,13,-5),(-218,40,1),(-161,47,4),(-128,42,4),(-109,25,4),(-102,0,3)]]
 with part('pot'):G=[ringv(q,4) for q in R];full('p','clay',G,even=True);poly('u','clay',G[0][:-1],G[0][:-1][:,:2]);poly('v','clay',G[-1][:-1],G[-1][:-1][:,:2])
 f=Fr((-163,0,0));lathe('neck','clay',runs([(40,1),(38,8),(39,15),(44,20)],[(44,20),(46,24),(43,28),(37,28.5)],[(37,28.5),(31,26),(27,18),(26,8)],n=2)+[(0,8)],28,f)
 lathe('nose','clay',runs([(17,-14),(15,-7),(14,-1),(13.6,2)],[(13.6,2),(11,3.4),(7.5,2)],[(7.5,2),(6,-6),(0,-7)],n=2),16,Fr((-348,0,0)));
 limb('grip','clay',[(-84,0,-18,17,7),(-64,0,0,16,6.5),(-36,0,11,16,6.5),(-10,0,11,16.5,6.5),(5,0,2,17,6.5),(-2,0,-14,16.5,6.5),(-18,0,-32,16,6.5),(-36,0,-46,16.5,7),(-52,0,-58,17,8)],n=2,sides=10,up=(0,0,1),wob=.02,pw=3.);tur('bead','clay',[(47,2),(50,3.5),(50,6),(47,7.5),(44,5)],28,f,close=1,k=1);fitbox()
