# Daedric, dragon and ebony blades. Outlines and girths come from the originals (pipe/sil.py), shape and paint are new.
def W_(size=1024,**fin):return dict(fn='made',size=size,eye=(-.35,-.25,1),fin=fin)
_RED=dict(kind='inv',lo=(15,6,7),hi=(176,20,14),pitch=6.5,metal=.25,rough=.30);_GOLD=dict(lo=(20,18,16),hi=(178,142,70),metal=.7,rough=.34)
_ST=lambda like,*deco,**k:dict(dict(fn='steel',like=like,tone='grey',rust=.0,bevel=4.,deco=deco),**k)
_FT=lambda like,*orn,**k:dict(dict(fn='cast',tone='daedric',like=like,orn=orn),**k)
_J=dict(fn='jewel');_GR=dict(fn='bound',tone=(38,38,42),pitch=12.,lace=(26.,10.,2.6,(20,20,24)),rough=.5)
_VEIN=dict(fn='cast',tone='red',orn=(),rim=(1.2,.2),field=[dict(_RED,d=.8)])
_KD=lambda y0,y1,**k:_ST('jpblade',dict(kind='line',y=(y0,y1),x=-.42,hw=1.5,hi=(150,14,12)),one=1,wave=1.5,bevel=6.,nick=.4,**k)
_EB=lambda y0,y1,y2,**k:_ST('ebony_blade',dict(kind='scroll',y=(y0,y1),frac=.62,**dict(_GOLD,pitch=8.)),dict(kind='line',y=(y1-20,y2),hw=1.5,hi=(150,122,70)),**k)
_RUNE=lambda **k:dict(dict(kind='rune',lo=(38,37,40),hi=(190,150,72),metal=.8),**k)
_GI=dict(fn='cast',tone='gild',rim=(1.,.2));_MD=lambda d,**k:_FT('hilt02',('flow',5.5,.8),gain=1.3,field=[dict(_RED,d=d,**k)]);_FACE=_FT('pommel01',('flow',5.,1.2),gain=1.)
PROPS={
 'w_dagger_dragon':W_(blade=_ST('blade00',gain=.9),fit=_FT('hilt00',('flow',4.6,1.3),('scale',7.,.6,dict(d=(6,99))),rust=.0,rim=(1.6,.3),deepc=(52,16,14)),stone=_J,orb=dict(_J,lo=(2,20,10),hi=(20,96,46),rim=(120,220,150))),
 'w_dagger_daedric':W_(blade=dict(fn='cast',tone='daedric',like='daedric_00',gain=1.7,rim=(3.,.5),field=[dict(kind='cell',d=6.5,pitch=17.,long=1.1,lo=(30,30,33),hi=(104,104,108),seam=5.,metal=.85,rough=.3,h=.5)]),fit=_FT('daedric_01',('flow',6.5,1.1),gain=1.35),vein=_VEIN,stone=_J),
 'w_tanto_daedric':W_(blade=_KD(140,372),fit=_FT('evil|tanto_daedric_02',('flow',4.2,1.),gain=1.3),grip=dict(fn='bound',like='tanto_daedric_03',pitch=9.,lace=(26.,10.,2.8,(26,18,18)),gain=1.3),pom=_FT('jpmiddle',('rib',5.,.7),gain=1.3),vein=dict(_J,lo=(70,6,5),hi=(200,24,18)),stone=_J),
 'w_shortsword_daedric':W_(blade=_ST('blade',dict(_RED,y=(98,242),frac=.72),dict(kind='line',y=(225,610),hw=2.,hi=(150,16,14))),fit=_MD(5.),face=_FACE,stone=_J,grip=dict(_GR,like='katana_grip')),
 'w_longsword_daedric':W_(blade=_ST('lsword01',dict(_RED,y=(300,560),frac=.42),dict(kind='rune',y=(575,900),frac=.7,lo=(30,26,26),hi=(170,24,18),pitch=17.,metal=.5),gain=1.25),fit=_FT('lsword00',('flow',7.5,1.2),gain=1.3),web=_FT('tanto_daedric_02',('scale',9.,1.1),gain=1.3),stone=_J,grip=dict(_GR,like='katana_grip')),
 'w_claymore_daedric':W_(blade=_ST('blade',dict(_RED,y=(150,310),frac=.72),dict(kind='line',y=(290,1262),hw=2.2,hi=(150,16,14))),fit=_MD(6.5,x0=27.),face=_FACE,stone=_J,grip=dict(_GR,like='katana_grip')),
 'w_wakazashi_daedric':W_(blade=_KD(74,575),fit=_FT('evil|jpmiddle',('flow',4.4,1.),gain=1.3),face=_FT('dragon',('scale',5.5,.9),('flow',5.,.7),gain=1.3),grip=dict(fn='bound',like='grip00',pitch=9.,lace=(30.,11.,3.,(30,14,15)),gain=1.25),stone=_J),
 'w_katana_daedric':W_(blade=_KD(70,705,gain=.92),fit=_FT('evil|jpmiddle',('flow',4.4,1.),gain=1.3),grip=dict(fn='bound',like='grip00',pitch=9.,lace=(30.,11.,3.,(26,28,36)),gain=1.3),stone=_J),
 'w_dai-katana_daedric':W_(blade=_KD(100,1225),fit=_FT('evil|jpmiddle',('flow',4.4,1.),gain=1.3),vein=_VEIN,grip=dict(fn='bound',like='katana_daedric_grip00',pitch=11.,lace=(34.,12.,3.4,(24,26,34)),gain=1.3),stone=_J),
 'w_shortsword_ebony':W_(blade=_EB(72,214,560),fit=_FT('guard|edging|quillion',('flow',6.5,.7),tone='ebony',gain=1.3),inlay=_GI,grip=dict(_GR,like='grip00',lace=None,pitch=15.)),
 'w_longsword_ebony':W_(blade=_EB(172,296,860),fit=_FT('guard|edging|quillion',('flow',6.5,.7),tone='ebony',gain=1.3),sleeve=_FT('quillion',tone='ebony',gain=1.2,field=[_RUNE(d=5.,y=(84,140),x=15.,pitch=19.)]),inlay=_GI,grip=dict(_GR,like='grip00',lace=None,pitch=15.)),
 'w_broadsword_ebony':W_(blade=_ST('ebony_blade',dict(kind='line',y=(200,770),hw=2.2,hi=(160,128,70))),fit=_FT('ebony_00',('scroll',13.,1.1),tone='ebony',gain=1.3),sleeve=_FT('quillion',tone='ebony',gain=1.2,field=[_RUNE(d=6.,y=(108,186),x=24.,pitch=26.)]),pom=_FT('ebony_01',('scroll',12.,1.1,dict(at=4)),tone='gild',gain=1.35),inlay=_GI,grip=dict(fn='cast',tone='ebony',rim=None,field=[dict(_GOLD,kind='scroll',d=5.,pitch=11.)])),
 'w_ebony_scimitar':W_(blade=dict(fn='cast',tone='ebony',rim=(6.,1.6),rough=.24),gold=_FT('scimitar',('scroll',20.,1.1),tone='gild',gain=1.1),fit=_FT('scimitar',('scroll',12.,1.),tone='gild',gain=1.1),rope=dict(fn='cast',tone='gild',orn=[('weave',7.,1.)],rim=None),grip=dict(fn='cast',tone='ebony',rim=None,rough=.4)),
 'w_art_mehrunesrazor':W_(blade=_ST('razorblade'),fit=_FT('guard',('flow',10.,.8),tone='silver',stain=.45),pom=_FT('pommel',('flow',9.,.9),tone='silver',stain=.45,field=[_RUNE(d=7.,x=8.,y=(-146,-96),pitch=17.,lo=(120,128,124),hi=(210,172,96))]),grip=dict(fn='bound',like='razorgrip',pitch=15.,gain=1.25)),
}
#SHAPES
PIECE=300
def made():globals()[P.name.replace('-','_')]();fitbox()
def grip_(tex,pw=2.3,n=16,**k):turned('grip','grip',tex,None,n,9,1,pw,ends=1,**k)
def w_dagger_dragon():
 cut_('blade','blade',out_('blade00',sym=True,corner=35),9.5,13,1.8,.10)
 G=out_('hilt00',sym=True,eps=.6);puff('guard','fit',G,13,8)
 cab('eye',0,2,6.4,5.5,6.5,2.4);twin(lambda s:cab(f'e{s}',s*67,53,6.2,3.2,3.6,2.4))
 body('orb','orb',[(0,-14.5),(8,-12),(14.5,0),(8,12),(0,14.5)],n=16,k=3,fr=Fr((-1,-89,-1),(1,0,0),(0,0,-1)));ringed('neck',-75,9,14,9.6)
def w_dagger_daedric():
 L=out_('daedric_00');puff('blade','blade',L,7,14,10,.10,prof=((.45,.7),(1.,1.)));both_at('vein','vein',ribbon('daedric_00',None,48,196,8.5,-.12),10,3.4,1.6);puff('hilt','fit',out_('daedric_01'),17,9,10)
 for i,(x,y,a,b) in enumerate(((31,-104,7,11),(25,-78,5,9),(22,-60,4,7),(23,-42,3,6))):cab_at(f'j{i}',x,y,10,8.2,a,b,3.)
def jp(tex='jpblade',y=None):straight('blade','blade',tex,None,16,.16,one=1,sm=1,cut=y)
def w_tanto_daedric():
 jp('jpblade|tanto_daedric_01');grip_('tanto_daedric_03',3.);puff('fang','fit',out_('evil',(-60,60,0,60),eps=.6),15,6)
 for s in(-1,1):puff(f'hook{s}','fit',out_('evil',(-60,0,-140,-100) if s<0 else (0,60,-140,-100),eps=.5),7,5,.5)
 puff('dragon','fit',out_('tanto_daedric_02',eps=.6),15,9);cab('eye',-8,88,6.6,3.2,3.6,2.2);cut_('blood','vein',[(-12,84),(-4,90),(4,90),(13,84),(14,118),(11,138),(9.5,153),(6,134),(3.4,120),(1,146),(-1.6,166),(-4,140),(-6,124),(-9,136),(-11.6,150),(-12.6,120)],10.8,2.5,0,.6);turned('pom','pom','jpmiddle',None,16,8,0,2.2)
def mask_(name,box,tex,t,up,cz=0.):
 "The horned mask: its own outline, eyes, brows and fangs standing out."
 L=out_(tex,box,sym=True,eps=.6);y0,y1=L[:,1].min(),L[:,1].max();puff(name,'face',L,t*.72,8,cz);h=y1-y0;A=shrink(L,6.);puff(name+'k','face',A,t*.98,5,cz);w=np.ptp(A[:,0])/2;m=y0+h*(.40 if up>0 else .60)
 for s in(-1,1):
  cab_at(f'{name}e{s}',s*w*.42,m,cz,t*.45,w*.17,h*.055,2.6)
  for z in(-1,1):horn(f'{name}f{s}{z}','face',[(s*w*.2,m-up*h*.10,cz+z*t*.44),(s*w*.24,m-up*h*.19,cz+z*t*.50),(s*w*.18,m-up*h*.27,cz+z*t*.42)],2.4,1.);horn(f'{name}b{s}{z}','face',[(0,m+up*h*.03,cz+z*t*.46),(s*w*.4,m+up*h*.12,cz+z*t*.50),(s*w*.85,m+up*h*.28,cz+z*t*.40)],[3,3.2,.8],1.)
def w_shortsword_daedric():
 straight('blade','blade','blade',None,16,.13,full=560);grip_('katana_grip',2.4)
 for s in(-1,1):L=out_('hilt02',(0,140,0,120) if s>0 else (-140,0,0,120),eps=.6);puff(f'wing{s}','fit',L,10.5,8,1.)
 mask_('m',(-50,50,30,130),'pommel01',24,1);mask_('p',(-50,50,-180,-110),'pommel01',23,-1)
def w_longsword_daedric():
 straight('blade','blade','lsword01',None,18,.11,full=880);grip_('katana_grip',2.4);B=(-95,95,95,290)
 puff('guard','fit',out_('lsword00',B,eps=1.1,n=2),24,13);both('crest','fit',shrink(out_('lsword00',B,clip=(-45,45,150,285)),8.,.9),12.,3.2,5.);cab('eye',2,240,14.5,8,8,4.)
 for i,b in enumerate(((-90,-15,210,243),(-90,-15,244,272))):puff(f'hook{i}','fit',out_('lsword00',b,eps=.5),9,4,-1)
 puff('web','web',out_('tanto_daedric_02',eps=.6),19,9,-1);cab('pe',0,-158,12.6,7,7,3.4)
 tube('pom','fit',[(-178,4,4),(-176,11,8),(-170,18,11),(-162,23,13.6),(-152,23.4,14),(-143,19,12.4),(-139,15,11.4),(-139,15,11.4),(-133,17,13)],20,k=2)
def w_claymore_daedric():
 straight('blade','blade','blade',(-40,40,170,1400),18,.09,full=1210);grip_('katana_grip',2.4)
 L=out_('hilt02',(-140,140,20,260),sym=True,eps=.6);puff('guard','fit',L,17,9,-1)
 for s in(-1,1):K=out_('hilt02',(0,95,160,250) if s>0 else (-95,0,160,250),eps=.6);puff(f'wing{s}','fit',K,10,7,-1.5)
 tube('root','fit',[(110,16,9,0,-1.5),(130,24,9,0,-2),(168,30,8,0,-3),(178,27,7,0,-3)],16,pw=3,k=2);mask_('p',(-50,50,-325,-245),'pommel01',25,-1,1.)
def w_wakazashi_daedric():
 jp();grip_('grip00',2.8);flange_('tsuba','fit',28,34,37,21.5,8)
 for i,b in enumerate(((-40,40,30,75),(-40,40,-106,-84))):puff(f'fang{i}','fit',out_('evil',b,eps=.5),16,5)
 puff('head','face',out_('dragon',eps=.5),13,7);cab('eye',6,-122,5.8,3.4,3.,2.4)
def w_katana_daedric():
 jp('jpblade|bladebase');grip_('grip00',2.8);flange_('tsuba','fit',35,42,38,25.5,8);puff('cap','fit',out_('evil',(-40,40,-152,-128),eps=.5),19,6,.5);twin(lambda s:puff(f'fang{s}','fit',out_('evil',(0,50,60,90) if s>0 else (-50,0,60,90),eps=.5),4.5,3.5,1))
 turned('stone','stone','jewell',None,14,7,0,2.);tube('habaki','fit',[(42,20,9.5,-1,1),(62,19,8.4,-1,1),(66,17.6,7,-1,1)],16,pw=3,k=1)
def w_dai_katana_daedric():
 jp();grip_('katana_daedric_grip00',2.8);flange_('tsuba','fit',38,45,40,15.5,10,0,1.5);puff('cap','fit',out_('evil',(-50,50,-350,-290),eps=.5),17,6,1.5);puff('wing','fit',out_('evil',(-50,50,-316,-298),eps=.5),6,4,1);cab('eye',-3,-328,8.6,4,4.5,2.2)
 twin(lambda s:[puff(f'f{s}{i}','fit',out_('evil',((0,50) if s>0 else (-50,0))+y,eps=.5),6,4,1) for i,y in enumerate(((40,71),(73,100)))])
 turned('root','fit','wakazashi_grip00',None,18,8,1,2.6);both_at('rv','vein',shrink(out_('wakazashi_grip00'),5.),2.,8.6,1.4)
def eguard(tex='guard',t=22):
 L=out_(tex,sym=True,eps=.7);puff('guard','fit',L,t,8);m=L[np.abs(L[:,0])<8][:,1];y=(m.min()+m.max())/2
 for s in(-1,1):
  body(f'boss{s}','fit',[(0,-2),(15,-2)],[(15,-2),(15.4,2),(13,3.4)],[(13,3.4),(11.4,1.6),(0,1.6)],n=22,k=2,fr=ZF(0,y,s*t/2) if s>0 else Fr((0,y,s*t/2),(1,0,0),(0,-1,0)))
  for i,a in enumerate((90,210,330)):cut_(f'tri{s}{i}','inlay',[(9.4*r*cos(radians(a+d_)),y+9.4*r*sin(radians(a+d_))) for d_,r in((-46,1),(0,1.06),(46,1),(0,.35))],3.,1.,s*(t/2+2.))
def epom():
 L=out_('quillion',(-40,40,-145,-105));y0,y1=L[:,1].min(),L[:,1].max();h=y1-y0;tube('pom','fit',[(y0,6,5,-2,-1),(y0+h*.12,16,11,-2,-1),(y0+h*.35,23.5,16,-2,-1),(y0+h*.62,25,17,-2,-1),(y0+h*.62,25,17,-2,-1),(y0+h*.72,20,14.4,-1.6,-1),(y0+h*.86,20,14.4,-1.4,-1),(y0+h*.86,20,14.4,-1.4,-1),(y1+3,15,12,-1,0)],24,k=2);cab_at('pg',-2,y0+h*.5,-1,13.6,8,6,3.6,'inlay')
def sleeve(tex,box,t,d=8.):L=out_(tex,box,sym=True,eps=.6);puff('sleeve','sleeve',L,t,d)
def w_shortsword_ebony():straight('blade','blade','ebony_blade',None,16,.14,full=520);grip_('grip00');epom();eguard()
def w_longsword_ebony():straight('blade','blade','ebony_blade',None,16,.10,full=820);grip_('grip00');epom();eguard();sleeve('quillion',(-40,40,69,180),23)
def w_broadsword_ebony():
 straight('blade','blade','ebony_bladep|ebony_blade.',None,16,.12,full=700);turned('grip','grip','ebony_bladebase',None,16,8,1,2.6,ends=1);sleeve('quillion',None,21,9.)
 L=out_('ebony_00',(-80,80,45,115),sym=True,eps=.6);puff('guard','fit',L,28,11);puff('gk','fit',shrink(L,9.),37,6);turned('neck','fit','ebony_00',(-30,30,28,52),18,5,0,2.4)
 puff('pom','pom',out_('ebony_01',sym=True,eps=.6),17,10);cab('pi',0,-112,8.,8,9,3.4,'inlay')
def w_art_mehrunesrazor():
 straight('blade','blade','razorblade',None,14,.10);grip_('razorgrip');puff('guard','fit',out_('guard',sym=True,eps=.7),22,9,1);puff('pom','pom',out_('pommel',sym=True,eps=.7),26,15,-2,prof=((.22,.5),(.55,.86),(1.,1.)))
def w_ebony_scimitar():
 L=out_('scimitar',(-60,140,140,900),eps=1.6,n=2);puff('blade','blade',L,6.5,9,-.5,.10,prof=((1.,1.),));G=meet_(L,-27,2,2.2,keep=(-60,60,100,238));both_at('gold','gold',G,-.5,2.7,1.3,1.6)
 B=(-60,70,-205,70);turned('grip','grip','scimitar',B,16,12,1,ends=0);turned('butt','fit','scimitar',B,18,14,0,grow=1.4,clip=(-200,-150));turned('neck','fit','scimitar',B,18,14,1,grow=1.6,clip=(-4,70))
 flange_('fan','fit',40,46,34,27,10,-24,0,.16);tube('stem','fit',[(60,30,16,-14,0),(90,29,13,-8,0),(118,28,12,-6,0),(150,27,7,-6,0),(168,25,4.4,-4,0)],12,pw=3,k=1);tube('bar','fit',[(-54,5,10,120,0),(-50,9,17,120,0),(-30,7,20,120,0),(-6,11,24,120,0),(18,7,20,120,0),(36,9,17,120,0),(40,5,10,120,0)],10,"x",3.,k=1)
 puff('beak','fit',out_('scimitar',(30,90,-40,75),eps=1.8,n=2),30,12)
 for s in(-1,1):
  rod(f'rope{s}','rope',curve([(-8,-151,s*15),(8,-128,s*31),(38,-90,s*28),(56,-48,s*17),(64,-8,s*12),(52,30,s*25),(28,60,s*39),(0,82,s*39),(-28,100,s*27),(-46,113,s*9)],2),6.,6);horn(f'curl{s}','fit',[(68,14,s*10),(98,36,s*27),(118,66,s*45),(120,92,s*51),(108,112,s*51),(96,126,s*46)],7.,.9,6,2)
