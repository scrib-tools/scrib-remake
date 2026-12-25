# Candles, candlesticks and chandeliers. The wax colour comes from the original's texture; the flame is not modelled.
_WAX=dict(tan=(206,192,146),aqua=(76,124,138),black=(50,47,44),red=(136,60,62),green=(124,154,114),green3=(82,112,88),purple=(124,94,120),t8=(218,194,142),t4=(200,190,150))
_w=lambda t,**k:dict(wax=dict(fn='wax',tone=_WAX[t]),wick=dict(fn='wick'),**k)
_sh=['wax','wick','drip0','drip1','drip2']
_C=lambda fn,fin,size=1024,share=(),**p:dict(fn=fn,size=size,p=p,fin=fin,share=[*share,*_sh])
_I=lambda t='rusty3',**k:dict(dict(fn='iron',tone=t,rust=.40,ham=1.),**k)
def M(kind,z=None,n=8,col=None,**k):
 d=dict(kind=kind,n=n,**{'c':(0,0),**k})
 if z:d['z']=z
 if col:d['col']=col
 return d
def O(kind,r,n=8,col=None,**k):
 d=dict(kind=kind,r=r,n=n,side='t',**{'c':(0,0),**k})
 if col:d['col']=col
 return d
def F(base,tone,*mo,**k):return dict(dict(fn='pot',base=base,motifs=mo,tone=tone,mm=3.),**k)
_ag=lambda *mo,**k:F('iron',(158,157,158),*mo,**dict(dict(rust=.02,ham=.25,rough=.22),**k))
_teal=dict(tone=(92,118,114),deep=.45,glaze=.85,chip=.35,body_=(120,120,108))
_ora=dict(tone=(146,95,58),deep=.5,glaze=.7,chip=.35,body_=(168,112,72))
_cl=lambda d,*mo,**k:dict(F('clay',d['tone'],*mo,**{a:b for a,b in d.items() if a!='tone'}),**k)
_bug=_cl(dict(tone=(150,112,56),deep=.55,glaze=.5,chip=.35,body_=(168,130,80)),O('bug',(52,93),8,(44,28,12),k=.92,h=.3),O('line',(92,96),1,(60,34,18),k=.8),O('line',(47,51),1,(60,34,18),k=.8),O('line',(89,90.5),1,(196,150,84),k=.5))
_swl=_cl(dict(_teal,tone=(74,94,96)),O('vine',(50,94),1,(136,160,158),pitch=21.,k=.5,h=.5),O('mottle',(48,96),1,(34,46,50),k=.55,pitch=11.),O('line',(91,95),1,(120,140,138),k=.5))
_hour=lambda t,b:_C('hour',_w(t,band=dict(fn='leather',tone=(54,32,20)),body=b),share=())
_hb=lambda:F('iron',(120,108,58),M('line',(-128,-122),1,h=.6,dim=.3),M('line',(56,60),1,h=.6,dim=.3),rust=.08,ham=.7,rough=.36)
_ht=lambda:_cl(dict(_teal,tone=(76,98,100)),M('vine',(-120,-22),1,(140,164,160),pitch=30.,k=.5,h=.5,rad=30),M('vine',(20,66),1,(140,164,160),pitch=22.,k=.5,h=.5,rad=25),M('line',(-129,-122),1,(130,150,146),k=.5,h=.5))
_cage=lambda t:_C('cage',_w(t,iron=dict(fn='iron',tone='strip3',rust=.22,ham=1.6)),share=['leg','floor'])
_bam=lambda t,z,r0=15:_C('bamboo',_w(t,wood=F('wood',(80,68,45),M('line',(-112,-109),1,dim=.5,h=-.6),M('line',(64,67),1,dim=.5,h=-.6),M('line',(-70,-66),1,dim=.35,h=-.5),k=5.,polish=.5)),top=z,r0=r0)
_six=lambda t:_C('sixth',_w(t,trim=dict(fn='wood',tone='sixth',k=4.,polish=.3),panel=dict(fn='scrollwall',z=None,half=(52,34),pitch=42.)),share=['post'])
_scoop=lambda t:_C('scoop',_w(t,clay=dict(fn='clay',tone=(156,86,44),dark_=(92,46,22),rough=.55,glaze=.55,chip=.35,body_=(176,116,74),pit=5.),bead=dict(fn='clay',tone=(204,132,70),dark_=(120,62,28),rough=.5,glaze=.6,chip=.3,body_=(176,116,74),pit=5.)),share=['edge'])
_stk=lambda t,m:_C('stick1',_w(t,iron=m));_pw3=dict(fn='iron',tone='pewt3',rust=.06,ham=1.)
_sil=lambda t:_C('silver1',_w(t,iron=_ag(M('stripe',(178,192),30,w=.5,h=1.2,dim=.42),M('stripe',(194,215),30,w=.5,h=1.2,dim=.42),M('stripe',(47,61),24,w=.5,h=1.2,dim=.42),O('line',(56,58.5),1,h=-.8,dim=.5),O('line',(38,40.5),1,h=-.8,dim=.5),O('line',(89,92),1,h=-.8,dim=.5))))
_arms=lambda t,s:_C('arms3',_w(t,iron=_ag(M('vine',(-107,-73),1,pitch=17.,h=1.6,dim=.75,rad=38),O('line',(94,97),1,h=-.8,dim=.5)) if s else _I('pewt4',rust=.05,ham=.8),**{f'cup{j}':_ag(M('vine',(152+z,173+z),1,pitch=10.5,h=1.1,dim=.7,c=c,rad=30),M('stripe',(100+z,149+z),12,w=.3,h=.8,dim=.35,c=c)) if s else _I('pewt4',rust=.05,ham=.8) for j,(c,z) in enumerate((((101,-101),0),((-100,101),0),((0,0),67)))},arm=dict(fn='fitting',tone='silver2',rust=.02,stain=.7) if s else _I('pewt4',rust=.05,ham=.8)),share=['arm','vol'])
_pale=dict(fn='wood',tone='khaki',k=2.2,low=0);_brown=dict(fn='wood',tone='shelf',k=2.2)
_cross=lambda wd,size=1024,**p:_C('cross',_w('tan',iron=_I(),wood=wd,rope=dict(fn='rope',tone=(92,76,52),r=7.5,pitch=34.)),size,share=['sauc','beam','knot'],**p)
_hoop=lambda size=1024,**p:_C('hoop',_w('tan',iron=_I(),rope=dict(fn='rope',tone=(100,83,58),r=7.,pitch=32.)),size,share=['sauc','bar','knot','line'],**p)
PROPS={
 **{f'light_de_candle_{i}':_C('claws4',_w('tan',iron=_I('strip3',rust=.25),dish=d)) for i,d in(('09',_bug),('02',_swl))},
 'light_de_candle_08':dict(_C('flute4',_w('t8',iron=_I('strip3',rust=.35),dish=_cl(_ora)),share=['foot']),lum=1),'light_de_candle_04':dict(_C('flute4',_w('t4',iron=_I('strip3',rust=.35),dish=_cl(dict(_teal,tone=(100,130,124)))),share=['foot']),lum=1),
 'light_de_candle_01':_C('saucer',_w('tan',dish=_cl(_teal))),
 'light_de_candle_06':_hour('tan',_ht()),**{f'light_de_candle_{i}':_hour(t,_hb()) for i,t in(('16','tan'),('15','black'),('23','black'),('17','aqua'),('24','aqua'))},
 **{f'light_de_candle_{i}':_cage(t) for i,t in(('10','aqua'),('20','aqua'),('03','tan'),('14','black'),('22','black'),('12','green3'),('13','purple'),('11','red'),('21','red'))},
 'light_com_candle_01':_stk('tan',_I(rust=.55)),'light_com_candle_05':_stk('aqua',_pw3),'light_com_candle_12':_stk('aqua',_pw3),
 **{f'light_6th_candle_{i}':_six(t) for i,t in(('01','black'),('06','black'),('02','red'),('05','red'),('04','tan'),('03','tan'))},
 'light_de_candle_ivory_01':_bam('tan',275),'light_de_candle_red_01':_bam('red',320),'light_de_candle_red_02':_bam('red',320),'light_de_candle_green_01':_bam('green',346),'light_de_candle_blue_02':_bam('aqua',205),'light_de_candle_blue_01':_bam('aqua',205,24),
 **{f'light_de_candle_{i}':_scoop(t) for i,t in(('05','tan'),('18','aqua'),('25','aqua'),('19','black'),('26','black'))},
 **{f'light_com_candle_{i}':dict(fn='pool3',size=1024,p={},fin=_w('aqua')) for i in('04','11')},
 **{f'light_com_candle_{i}':_sil(t) for i,t in(('08','aqua'),('14','aqua'),('03','red'),('15','red'))},
 'light_com_candle_10':_arms('aqua',1),'light_com_candle_16':_arms('aqua',1),'light_com_candle_09':_arms('tan',0),
 'light_com_candle_02':_C('square',_w('tan',iron=_I('brasso',rust=.08,ham=.9),dark=_I('bronze',rust=.2,ham=.8))),
 'light_com_chandelier_01':_cross(_pale),'light_com_chandelier_03':_cross(_brown),'light_com_chandelier_01_l':_cross(_pale,up=914.4),'light_com_chandelier_03_l':_cross(_brown,up=914.4),
 'light_com_chandelier_04':_cross(_brown,2048,winch=1),'light_com_chandelier_02':_cross(_pale,2048,winch=1),
 'light_com_chandelier_05':_hoop(),'light_com_chandelier_05_l':_hoop(up=914.4),'furn_chandelier_burnedout':_hoop(up=914.4),'light_com_chandelier_06':_hoop(2048,winch=1),
}
#SHAPES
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
def fluted(name,pts,N,depth,n=72):
 "Turned dish whose outside carries N slanting flutes between marked rows: pts (r, z, how deep)."
 t=np.linspace(0,2*pi,n+1)
 with part(name):
  G=[];pts=[(.6,pts[0][1],0),*pts,(pts[-1][0]-4,pts[-1][1]+1,0),(pts[-1][0]-8,pts[-1][1]-5,0),(.6,pts[-1][1]-6,0)]
  for i,(r,z,h) in enumerate(pts):w=np.abs(np.sin((t+.10*i)*N/2))**.8;G.append(np.stack([(r-h*depth*(1-w)*.5)*np.cos(t),(r-h*depth*(1-w)*.5)*np.sin(t),z-h*depth*(1-w)*.8],1))
  full('f','dish',G,grain='u',even=True)
def saucer():
 fluted('dish',[(98,-247,0),(108,-245,0),(112,-239,0),(108,-233,0),(103,-225,0),(96,-219,.8),(82,-211,1),(66,-204,1),(54,-194,.8),(47,-186,0)],24,5);cand(0,2,-1,-204,-57,34,-41,20);fitround()
def flute4():
 fluted('dish',[(84,-253,0),(92,-247,0),(96,-238,0),(94,-230,.7),(84,-222,1),(66,-215,1),(54,-206,.8),(44,-197,0)],24,5);tur('ring','iron',[(0,-255),(80,-255),(90,-253),(93,-248),(86,-246),(0,-246)],28)
 for i in range(4):a=i*pi/2;limb(f'foot{i}','iron',[(r*cos(a),r*sin(a),z,b,t) for r,z,b,t in((70,-250,12,5),(94,-245,12,5),(112,-252,11.5,5),(126,-266,10,5),(138,-277,8,4),(145,-279,4,2.4))],n=2,sides=8,up=(0,0,1),wob=.04,seed=2,pw=3.4)
 cand(0,3,-1,-212,-56,33,-40,20);fitround()
def claws4():
 tur('dish','dish',[(0,-250),(90,-250),(97,-247),(98,-240),(94,-236),(70,-224),(49,-213),(46,-211),(42,-216),(0,-218)],40);tur('rim','iron',[(0,-260),(92,-260),(100,-257),(104,-248),(101,-240),(96,-237),(95,-242),(90,-250),(0,-250)],36)
 tur('cupring','iron',[(40,-219),(50,-217),(52,-212),(49,-207),(43,-206),(39,-211)],28,close=True)
 for i in range(4):a=i*pi/2;limb(f'claw{i}','iron',[(r*cos(a),r*sin(a),z,b,t) for r,z,b,t in((50,-262,15,3.4),(84,-265,15,3.6),(104,-264,14,3.6),(117,-255,12,3.4),(124,-241,8,3),(130,-222,1.4,1.2))],n=2,sides=8,up=(0,0,1),wob=.04,seed=2,pw=3.4)
 cand(0,3,-1,-222,-69,33,-53,20);fitround()
def hour():
 tur('body','body',[(0,-131),(40,-131),(46,-128),(46.5,-122),(42,-112),(33,-80),(23,-40),(18.5,-14),(17,0),(18.5,14),(25,40),(33,58),(34,64),(32,70),(27,73),(22,69),(0,64)],30,k=3)
 for i,z in enumerate((-11,-3.6,3.8,11.2)):tur(f'band{i}','band',[(17,z-3.9),(21.6,z-1.2),(21.6,z+1.2),(17,z+3.9)],22,k=1,tol=.05)
 cand(0,0,0,66,224,15.5,238,16,foot=2.);fitround()
def cage():
 c=(-52,0)
 for i in range(4):
  a=i*pi/2;p=lambda r,z,b,t:(c[0]+r*cos(a),c[1]+.925*r*sin(a),z,b,t)
  limb(f'leg{i}','iron',[p(27,40,8.5,3),p(33,31,8.5,3.4),p(48,6,7.5,3.4),p(64,-20,7.5,3.4),p(79,-42,9,3.6),p(85,-54,10,3.2)],n=1,sides=8,up=(0,0,1),wob=.05,seed=3,pw=3.2)
  limb(f'floor{i}','iron',[p(85,-50,10.5,3.8),p(72,-45,11.5,4),p(54,-48,11,4.2),p(34,-54,9.5,4),p(6,-55,8.5,3.6)],n=1,sides=8,up=(0,0,1),wob=.05,seed=5,pw=3.2)
 tur('ring','iron',[(27,24),(33,22),(37,25),(38,32),(35,39),(29,42),(26,38),(26,28)],28,Fr((*c,0)),close=True);cand(0,-51,-1,-48,154,25,172,20,foot=2.5);fitbox()
def stick1():
 f=Fr((-5,-1,0));tur('foot','iron',[(0,-104),(100,-104),(116,-109),(121,-107),(122,-101),(118,-95),(108,-91),(84,-92),(50,-90),(32,-84),(26,-74),(23,-66),(0,-66)],36)
 tur('stem','iron',[(0,-76),(25,-76),(27,-70),(25,-64),(21,-58),(19.5,-40),(21.5,-34),(23,-28),(21.5,-22),(19,-16),(18,20),(19,38),(23,44),(0,46)],22,f)
 tur('pan','iron',[(0,40),(24,40),(50,45),(80,56),(90,65),(91,72),(86,75),(79,70),(54,59),(0,56)],32);cand(0,-6,-2,58,266,34,286,20);fitbox()
def sixth():
 q=lambda A,B,z,l=0.,m=17:(lambda t:np.array([(x,y,z+l*w) for x,y,w in t]))([(*(np.array([cos(pi/4+k*pi/2),sin(pi/4+k*pi/2)])*A*(1-u)+np.array([cos(3*pi/4+k*pi/2),sin(3*pi/4+k*pi/2)])*A*u-np.array([cos(pi/2+k*pi/2),sin(pi/2+k*pi/2)])*(A*.7071-B)*sin(pi*u)**.8),abs(1-2*u)**5) for k in range(4) for u in np.linspace(0,1,8)[:-1]]+[(A*.7071,A*.7071,1.)])
 rings('base','trim',[q(112,58,-464),q(119,61,-461),q(120,62,-446),q(114,60,-436,14),q(112,58,-430,26),q(100,56,-428,20),q(80,53,-427,2),q(62,40,-426)],grain='u')
 loft('tower','panel',[(53,53,-430),(34.5,34.5,-298)],1.5,grain='v')
 for i in range(4):
  a=pi/4+i*pi/2;limb(f'post{i}','trim',[(r*cos(a),r*sin(a),z,b,b) for r,z,b in((76,-434,8,),(73,-424,6.6),(61.5,-363,6),(50,-302,5.6),(48,-292,6.5))],n=2,sides=8,up=(-sin(a),cos(a),0),wob=.08,seed=4,pw=2.6)
  for j in(-1,1):b=pi/2*i;rod(f'rail{i}{j}','trim',[(r*cos(b)-s*sin(b),r*sin(b)+s*cos(b),z) for r,z,s in(((53,-425,-52),(53,-425,52)) if j<0 else ((35,-303,-34),(35,-303,34)))],4.2,6)
 rings('top','trim',[q(46,30,-306),q(56,33,-300),q(60,37,-294,3),q(66,38,-284,10),q(67,38,-281,10),q(58,36,-281,6),q(40,28,-283),q(26,18,-284)],grain='u')
 cand(0,0,0,-286,-94,21.5,-80,18,taper=.12,foot=4.);fitbox()
def bamboo():
 a=P.r0;b=(a+26)/2 if a<20 else 25.;tur('body','wood',[(0,-128.5),(40,-128.5),(47,-126),(47.4,-118),(45,-113),(34,-106),(26,-97),(21,-84),(a+3,-69),(a+1,-64),(a,-40),(a,20),(a+1,40),(22 if a<20 else 25,56),(26,66),(30.5,72),(30.5,79),(27,84),(22,82),(0,76)],28,k=3)
 z=P.top;cand(0,0,0,79,z-3,17.6,z+(4 if z in(275,205,346) else 10),18,foot=1.);fitround()
def scoop():
 f=Fr((-174,0,0));tur('dish','clay',[(0,-156),(66,-156),(74,-153),(78,-147),(77,-142),(70,-128),(62,-113),(57,-110),(50,-114),(44,-122),(0,-124)],36,f)
 for i,(r,z) in enumerate(((77,-146),(60,-111))):tur(f'ridge{i}','bead',[(r-3.6,z-1),(r,z-3.6),(r+2.6,z),(r,z+3.6),(r-3,z+2.4)],36,f,k=1,close=True)
 L=[(-140,0,-126,56,8),(-116,0,-126,47,11),(-94,0,-108,37,12),(-82,0,-80,29,12),(-76,0,-45,25,11.5),(-66,0,-8,22.5,11),(-48,0,17,21,10.5),(-24,0,23,19.5,9.5),(-6,0,12,17,8.5),(0,0,-12,15,7.5),(-3,0,-40,12.5,6),(-14,0,-74,6.5,3)]
 limb('strap','clay',[(x,y,z,b,a) for x,y,z,a,b in L],n=2,sides=16,up=(0,1,0),wob=0.,pw=5.)
 for s in(-1,1):
  for u in(-1,1):
   C=curve([(x,y,z) for x,y,z,_,_ in L[1:]],2);A=curve([(a,b,0) for *_,a,b in L[1:]],2);D_=np.gradient(C,axis=0);D_/=np.linalg.norm(D_,axis=1)[:,None];N_=np.stack([-D_[:,2],0*D_[:,0],D_[:,0]],1);rod(f'edge{s}{u}','bead',C+np.array([[0,s,0]])*(A[:,:1]-2.2)+N_*u*(A[:,1:2]-1.6),np.linspace(2.9,1.8,len(C)),5,up=(0,1,0))
 cand(0,-176,0,-127,-16,33,-3,20,drips=2);fitbox()
def pool3():
 globals()['TOL']=(.35,)*4
 for i,(x,y,z,r,b,h) in enumerate(((64,104,-43,62,96,1),(-95,19,-147,64,82,2),(18,-83,-114,64,96,3))):
  g=np.random.default_rng(i+3);f=[(k,g.uniform(0,6.3),g.uniform(.4,1)/k) for k in(2,3,5)];s=lambda t,q:1+.045*sum(a*cos(k*t+v) for k,v,a in f)*(1 if q>12 else 0);zb=-300
  with part(f'c{i}'):turn('t','wax',runs([(b,zb),(r+9,zb+34),(r+3,zb+80),(r,z-26)],[(r,z-26),(r-3,z-6),(r-10,z)],[(r-10,z),(r-22,z-5),(r*.4,z-14),(0,z-15)],n=2),Fr((x,y,0)),20,shape=s,tol=.1)
  lathe(f'w{i}','wick',[(0,z-18),(2.4,z-18),(2.,z+2),(0,z+4)],6,Fr((x,y,0)))
  for j in range(3):a=g.uniform(0,2*pi);m=g.uniform(.3,.8);q=[(x+(rr)*cos(a+w),y+(rr)*sin(a+w),zz) for rr,zz,w in((r-6,z-4,0),(r+1,z-22,.02),(r+3,z-(z-zb)*m*.6,.04),(r+4,z-(z-zb)*m,.03))];rod(f'd{i}{j}','wax',curve(q,2),[5,7,7,6.5,6.5,8,9][:7],6,up=(cos(a),sin(a),0))
 t=np.linspace(0,2*pi,37);K=np.array([(20,121,96),(-103,24,86),(11,-116,97)],float)
 def edge(k):
  o=[]
  for a in t[:-1]:
   u=np.array([cos(a),sin(a)]);v=0
   for x,y,r in K:
    c=np.array([x,y]);b=u@c;D=b*b-c@c+(r+9)**2
    if D>0:v=max(v,b+np.sqrt(D))
   o.append(max(v,110))
  o=np.array(o);o=(np.roll(o,1)+2*o+np.roll(o,-1))/4;return np.append(o,o[0])*k
 rings('pool','wax',[np.stack([edge(k)*np.cos(t),edge(k)*np.sin(t),np.full(37,float(z))],1) for k,z in((.96,-313),(1.,-309),(.985,-300),(.93,-292),(.80,-284))]);fitbox()
def silver1():
 tur('body','iron',[(0,-122),(98,-122),(103,-119),(103,-112),(98,-109),(94,-101),(88,-97),(62,-92),(56,-88),(52,-76),(40,-73),(36,-67),(20,-61),(14,-54),(12,-30),(11,32),(16,38),(32,46),(34,54),(32,62),(16,70),(11.5,77),(13,120),(15,172),(22,177),(41,190),(43.5,194),(44.5,214),(41,217),(35,214),(26,203),(0,199)],36,k=2,corner=30);cand(0,0,0,196,391,12,405,14,foot=2.,drips=2);fitround()
def arms3():
 tur('body','iron',[(0,-137),(98,-137),(106,-134),(106,-130),(98,-126),(74,-116),(55,-109),(50,-104),(40,-86),(26,-75),(22,-68),(17,-20),(11,70),(9,138),(12,146),(0,150)],32,k=2,corner=30)
 cup=[(0,86),(12,87),(16,94),(15,100),(22,124),(30,149),(33,154),(33,163),(31,170),(32.5,176),(28,180),(22,176),(18,168),(0,166)]
 for i,(x,y,z,t,w) in enumerate(((101,-101,0,327,342),(-100,101,-0,311,326),(0,0,67,381,396))):tur(f'cup{i}',f'cup{i}',[(r,q+z) for r,q in cup],24,Fr((x,y,0)),k=2);cand(i,x,y,164+z,t-1,17.6,w,12,foot=1.5,drips=1,seed=1)
 for i,s in enumerate((1,-1)):
  d=np.array([s*.7071,-s*.7071]);p=lambda r,z,a,b:(d[0]*r,d[1]*r,z,a,b)
  limb(f'arm{i}','arm',[p(4,140,10,5),p(20,108,9,5.4),p(44,58,8.5,5.4),p(66,25,8.5,5.4),p(84,16,8.5,5.4),p(106,24,8.5,5.4),p(128,48,8.5,5.4),p(141,78,8.5,5.4),p(143,93,8.5,5.4)],n=2,sides=8,up=(0,0,1),wob=0.,pw=3.)
  e=np.array([s*.7071,s*.7071]);limb(f'vol{i}','arm',[(e[0]*r,e[1]*r,z,a,b) for r,z,a,b in((4,136,8,3),(14,148,8,3.4),(28,151,8,3.4),(38,142,7.5,3.4),(42,128,7,3.2),(37,117,6,3),(29,119,4,2.6))],n=2,sides=6,up=(0,0,1),wob=0.,pw=3.)
 fitbox()
def square():
 q=lambda h,z:(h,h,z)
 loft('foot','iron',[q(91,-240),q(95,-237),q(95,-229),q(88,-226),q(82,-224),q(80,-219),q(50,-207),q(28,-197),q(24,-190),q(20,-166),q(17,-146),q(20,-142),q(20,-135),q(15,-132)],3.)
 loft('post','dark',[q(12.5,-134),q(10,26)],1.6,grain='v')
 # brass sheath with four long points over the dark post
 loft('sheath','iron',[q(10.4,-20),q(12.4,-8),q(15,16),q(19,22),q(20,28),q(20,34),q(16,40),q(11.4,46),q(10.2,92),q(12,97),q(16,104),q(27,126),q(28.5,129),q(28.5,133),q(24,133),q(19,127)],2.)
 for i in range(4):a=i*pi/2;limb(f'point{i}','iron',[((12.2+.4*k)*cos(a),(12.2+.4*k)*sin(a),z,w,1.6) for k,(z,w) in enumerate(((-96,.8),(-60,5),(-25,9),(8,11)))],n=1,sides=6,up=(cos(a),sin(a),0),wob=0.,pw=3.)
 cand(0,0,0,126,363,16.6,377,16,foot=1.5);fitbox()
def knot(name,z,r=20.,x=0.,y=0.,h=20.):tur(name,'rope',[(5,z-h),(r*.62,z-h*.85),(r*.9,z-h*.55),(r*.84,z-h*.38),(r,z-h*.05),(r*.88,z+h*.28),(r*.8,z+h*.5),(r*.55,z+h*.85),(5,z+h)],12,Fr((x,y,0)),k=2,corner=60)
def ceiling(z,x=0.,y=0.):
 "Plate against the ceiling with a staple for the rope: z = the ceiling."
 loft('ceil','iron',[(40,40,z-29),(45,45,z-27),(55,55,z-5),(57,57,z)],3.);t=np.radians(np.linspace(-15,195,11));rod('staple','iron',np.stack([28*np.cos(t),0*t,z-46-26*np.sin(t)],1)[::1].tolist() and np.vstack([[(27,0,z-24)],np.stack([28*np.cos(t),0*t,z-46-26*np.sin(t)],1),[(-27,0,z-24)]]),7.5,8,up=(0,1,0))
def winch(d,zr):
 "Rope over the ceiling hook down to a cleat on the wall at y+, 1.9 m away; d = height added."
 y=1590+d[0];z=d[1];rod('long','rope',np.linspace((1,2,zr),(1,y,z-958),6),7.6,7);fr=Fr((0,y+108,0),(1,0,0),(0,0,1))
 loft('wall','iron',[(65,92,0),(65,92,5),(60,86,12),(53,60,54),(50,54,64),(44,48,70)] and [(65,92,0,0,z-1012),(65,92,8,0,z-1012),(60,84,18,0,z-1012),(54,60,58,0,z-1012),(50,54,70,0,z-1012)],3.,fr=Fr((0,y+108,0),(1,0,0),(0,0,1)))
 rod('cleat','iron',curve([(0,y+46,z-1083+6),(0,y+22,z-1062),(0,y-4,z-1040),(0,y-10,z-1011),(0,y-4,z-982),(0,y+22,z-960),(0,y+46,z-946)],2),[6,7.5,9,10,10.5,11,11,11,10.5,10,9,7.5,6],8);knot('knotw',z-972,24,0,y+2,22);rod('tail','rope',curve([(-14,y+2,z-958),(-20,y,z-1010),(-30,y+1,z-1090),(-34,y+2,z-1168)],3),7.6,7)
def saucer_(i,x,y,z,r=80.,h=38.):tur(f'sauc{i}','iron',[(0,z),(r*.40,z),(r*.52,z+h*.12),(r*.60,z+h*.38),(r*.82,z+h*.62),(r*.97,z+h*.92),(r,z+h),(r*.95,z+h),(r*.78,z+h*.74),(r*.55,z+h*.55),(0,z+h*.42)],20 if r>50 else 10,Fr((x,y,0)),k=1,fil=.8)
def cross():
 up=getattr(P,'up',0.);wi=getattr(P,'winch',0);d=-21.8 if wi else 0.;a0=pi/4 if wi else 0.;t=np.linspace(-pi/2,pi/2,7);E=[(400+26*np.cos(u),49.5*np.sin(u)*1.) for u in t];L=E+[(-x,-y) for x,y in E]
 for i in range(2):
  a=a0+i*pi/2;j=len(V);slab(f'beam{i}','wood',L,-21,21,4.);c,s=cos(a),sin(a)
  for k in range(j,len(V)):x,y,z=V[k];V[k]=(x*c-y*s,x*s+y*c,z+(-394.5 if i==0 else -407.5)+d)
 h=(34,34) if wi else (30,20);loft('post','wood',[(*h,-451+d),(*h,-300+d),(*h,-112+d),(h[0]*.72,h[1]*.72,-88+d)],4.,grain='v')
 for i in range(4):
  a=a0+i*pi/2;x,y=356.5*cos(a),356.5*sin(a);z=(-376. if i%2==0 else -394.)+d;saucer_(i,x,y,z);cand(i,x,y,z+15,z+206,33,z+230,14,foot=3.,drips=2)
 t=np.radians(np.linspace(-25,205,11));rod('eye','iron',np.vstack([[(0,33,-148+d)],np.stack([0*t,1+33*np.cos(t),-82+d+36*np.sin(t)],1),[(0,-31,-148+d)]]),7.5,8,up=(1,0,0));rod('pin','iron',[(-h[0]-6,1,-128+d),(h[0]+6,1,-128+d)],6,8) if 0 else None
 knot('knota',-53+d);knot('knotb',307+d+up);rod('rope','rope',np.linspace((1.5,1,-60+d),(1.5,1,306+d+up),5),7.6,7);ceiling(387+d+up)
 if wi:winch((0,0),296.)
 fitbox()
def hoop():
 up=getattr(P,'up',0.);wi=getattr(P,'winch',0);d=28. if wi else 0.;a0=pi/8 if wi else 0.
 tur('hoop','iron',[(355,-339+d),(362,-340+d),(368,-336+d),(371,-326+d),(371,-315+d),(368,-305+d),(362,-301+d),(355,-302+d),(353,-308+d),(353,-333+d),(355,-339+d)],40,k=1)
 for i in range(2):a=a0+i*pi/2;c,s=cos(a),sin(a);limb(f'bar{i}','iron',[(-357*c,-357*s,-317+d+i*3,11,6.5),(0,0,-317+d+i*3,11,6.5),(357*c,357*s,-317+d+i*3,11,6.5)],n=1,sides=8,up=(0,0,1),wob=0.,pw=4.)
 tur('boss','iron',[(0,-329+d),(15,-327+d),(21,-320+d),(20,-306+d),(12,-299+d),(0,-298+d)],14,k=1)
 for i in range(4):a=a0+i*pi/2;c,s=cos(a),sin(a);rod(f'line{i}','rope',np.linspace((335*c,335*s,-312+d),(2*c,2*s,196+d),4),6.6,6);rod(f'knotl{i}','rope',[(338*c-14*s,338*s+14*c,-316+d),(352*c,352*s,-300+d),(338*c+14*s,338*s-14*c,-316+d),(330*c,330*s,-330+d),(338*c-14*s,338*s+14*c,-316+d)],5.5,6) if 0 else None
 for i in range(8):a=a0+i*pi/4;x,y=356*cos(a),356*sin(a);b=(0,7,3,9,5,0,8,4)[i]*0;saucer_(i,x,y,-308+d,31.,22.);cand(i,x,y,-300+d,-140+d-(i%3)*0,13.2,-124+d,8,foot=1.,drips=0)
 knot('knota',190+d);knot('knotb',385+d+up);rod('rope','rope',np.linspace((1.5,0,186+d),(1.5,0,383+d+up),5),7.6,7);ceiling(442+d+up)
 if wi:winch((-44,122),418.)
 fitbox()
