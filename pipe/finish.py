"""Shared finishes, on the tool's painter: each gets a piece p and options, returns colour, roughness, metal, height, relief."""
WOOD=dict(grey=((22,22,14),(98,95,70)),brown=((36,25,16),(126,92,60)),dark=((24,19,15),(84,66,50)),pale=((78,58,38),(176,142,100)),swirl=((30,22,12),(96,76,44)),old=((38,32,23),(110,96,72)),weath=((34,33,25),(114,110,86)),red=((42,29,20),(124,92,68)),olive=((26,22,11),(88,76,46)))
IRON=dict(black=((50,48,46),.55),bronze=((60,49,34),.50),bright=((138,120,84),.36),steel=((150,149,145),.34),pewter=((104,104,102),.42),brass=((116,98,56),.38))
def boards(p,spec):
 "Which board every texel is on, and how far (mm) from its joint."
 if not spec:return np.zeros(p.shape,'i4'),np.full(p.shape,99.,'f')
 k,q=spec[0],spec[1]
 if k=='ring':a=np.arctan2(p.y,p.x)/(2*np.pi)*q;i=np.floor(a);return i.astype('i4'),(.5-np.abs(a-i-.5))/q*2*np.pi*np.hypot(p.x,p.y)
 f=np.abs(p.N);a={'x':p.x,'y':p.y,'z':p.z,'face':np.where((f[...,1]>f[...,0])&(f[...,1]>f[...,2]),p.x,p.y),'wall':np.where(f[...,2]>.6,p.y,p.z)}[k]/q+(spec[2] if len(spec)>2 else .5);i=np.floor(a);return i.astype('i4'),(.5-np.abs(a-i-.5))*q
def wood(p,w,tone='brown',scan='rough_wood_x',k=2.1,deg=16,boards_=None,under=(),low=0,end=0,gap=2.6,seed=0,polish=0.):
 q=soil(p);dark_,light=(np.array(a,'f') for a in WOOD[tone]);b,d=boards(p,boards_);g=np.random.default_rng(seed+11);n_=97;T=g.uniform(size=(n_,4));T=T[(b%n_)];gu,gv,s0,s1=p.gu,p.gv,p.su,p.sv
 p.gu=gu+T[...,0]*700;p.gv=gv+T[...,1]*700
 L=p.S(scan,'Color',k,21,True);ref=sc.raw(scan,'Color');L=(L-float(ref.mean()))/float(ref.std());R_=n(p.S(scan,'Roughness',k,21,True));sl=p.slope(scan,k,deg,21,True);p.gu,p.gv=gu,gv
 t=sat(.42+.23*L+(T[...,2]-.5)*.24+.05*q.cloud);c=dark_+(light-dark_)*t[...,None];c=c*(1+.05*(T[...,3]-.5)[...,None]*np.array([2,0,-2],'f'));r=.80+.05*R_-.22*polish*sat(.4+.4*q.cloud);h=.5+.035*L;m=0*r
 silver=sat(.35+.45*q.cloud)*.3;c=mix(c,silver,light*.8+np.array([16,17,16],'f'))
 if end:c=c*.86;sl=sl*.6
 rub=sat(p.crest*(.55+.45*q.cloud));c=mix(c,.55*rub,light*1.12);r=r-.08*rub
 g_=step(d,gap,gap*.25);c=c*(1-.78*g_[...,None]);h=h-.30*g_;r=r+.1*g_;near=step(d,gap*5,gap)*(.35+.5*q.film);c=c*(1-.28*near[...,None])
 z=p.z-p.floor
 for u in under: # rust and wet drawn down from each iron hoop
  if u=='z':continue
  e=u-p.z;run_=n(cv.GaussianBlur(p.S('SurfaceImperfections008',k=1.1,i=33),(0,0),1));s_=np.exp(-np.maximum(e,0)/(34+22*np.clip(run_,-1,1.5)))*(e>-2)*sat(.35+.3*run_);c=mix(c,.55*s_,(70,44,26));r=r-.05*s_
 if low:l=step(z,150,8)*sat(.45+.3*q.cloud+.3*q.film);c=mix(c,.62*l,(33,32,22));r=r+.06*l;edge=np.exp(-((z-95-14*q.cloud)/9)**2)*.25;c=mix(c,edge,(142,136,118))
 return dirt(p,q,c,r,m,h,sl,grime=(40,34,26))
def iron(p,w,tone='black',rust=.5,deg=7,ham=.6,k=4.,stud=None):
 q=soil(p);base,ro=IRON[tone];hz=n(p.S('Metal055A','Color',2.2,12));fine=n(p.S('Metal041A','Roughness',4,13));c=np.array(base,'f')*np.clip(1+.12*hz+.05*fine,.6,1.4)[...,None];r=ro+.06*hz+.03*fine;m=np.full(p.shape,.92,'f');h=.5+.02*hz
 lump=cv.GaussianBlur(p.rng.standard_normal(p.shape,dtype='f'),(0,0),max(1.,5*p.s));lump=lump/(lump.std()+1e-6);h=h+ham*.05*lump;sl=p.slope('Metal053C',3.,deg,12)
 rub=sat(p.crest*(.55+.5*q.cloud));c=c*(1+.55*rub[...,None]);r=r-.12*rub
 spot=p.S('Metal053C','Rust',2.6,13);wh=sat(.28+.75*p.crease+.9*sat(.8-p.ao)+.32*q.cloud)*rust;ru=step(spot*(.35+wh),.22,.62)*sat(1.2*rust+.2);tint=np.array([70,43,26],'f')*(1+.22*n(p.S('Rust004','Color',2.4,14)))[...,None]
 c=c*(1-.9*ru[...,None])+tint*.9*ru[...,None];r=r+(.84-r)*.85*ru;m=m*(1-.92*ru);h=h+.03*ru
 if stud:
  P=p.P-lin(stud.get('c',(0,0,0)));H_=stud['h'];ax=np.abs(p.N).argmax(2);d=np.full(p.shape,99.,'f');pt=stud['pitch'];ins=stud['inset']
  for a in range(3):
   i,j=[t for t in range(3) if t!=a]
   for i,j in((i,j),(j,i)):
    e=np.abs(P[...,i])-(H_[i]-ins);t_=(P[...,j]/pt)%1-.5;d=np.where(ax==a,np.minimum(d,np.hypot(e,t_*pt)),d)
  R=stud['r'];g=np.sqrt(np.clip(1-(d/R)**2,0,1));on_=step(R-d,-.5,1.);c=mix(c,.75*on_*(.5+.5*g),(150,132,96));c=c*(1-.5*np.exp(-((d-R*1.15)/(.22*R))**2))[...,None];r=r-.12*on_;m=np.maximum(m,.85*on_);sl=sl*(1-on_[...,None])+rel(p,.55*R*g)
 return dirt(p,q,c,r,m,h,sl,grime=(38,33,27))
# -- turned, fired, woven and waxed things ------------------------------------------------------------
def lin(a):return np.array(a,'f')
def rel(p,H):
 "Slope of a relief given in mm."
 dy,dx=np.gradient(cv.GaussianBlur(H.astype('f'),(0,0),.7));return np.clip(np.dstack([-dx*p.s,dy*p.s]),-1.6,1.6)
def deep(p,H,mm=5.):
 "How far each point lies above (+) or below (-) its surroundings."
 return H-cv.GaussianBlur(H.astype('f'),(0,0),max(1.,mm*p.s))
def deco(p,L):
 "Drawn relief of a round body, mm: lines, flutes and scrolls placed by height and angle."
 H=np.zeros(p.shape,'f');T=np.zeros(p.shape,'f');a=np.arctan2(p.y,p.x)/(2*np.pi);r=np.hypot(p.x,p.y)
 for q in L or ():
  k=q[0]
  if k=='line':g=np.exp(-((p.z-q[1])/q[2])**2);H+=q[3]*g
  elif k=='band':z0,z1,h,t=q[1:5];g=step(p.z,z0-1.,z0+1.)*step(-p.z,-z1-1.,-z1+1.);H+=h*g;T=np.maximum(T,t*g)
  elif k=='flute':z0,z1,c,h=q[1:5];g=step(p.z,z0,z0+.12*(z1-z0))*step(-p.z,-z1,-z1+.12*(z1-z0));H+=h*g*(np.abs(np.sin(a*np.pi*c))**.6-.6)
  elif k=='scroll':
   z0,z1,c,h=q[1:5];hh=(z1-z0)/2;i=np.floor(a*c);u=(a*c-i-.5)*2*np.pi*np.maximum(r,1)/c;v=(p.z-(z0+z1)/2)*np.where(i%2>0,1,-1);w=np.pi*r.mean()/c;R=np.hypot(u,v);A=np.arctan2(v,u);m=min(hh,w)*.92;pit=m/2.6;f=(R/pit-A/(2*np.pi))%1;g=np.exp(-((f-.5)/.2)**2)*step(-R,-m,-m*.86);tail=np.exp(-((np.abs(v)-hh*.9*np.sqrt(np.clip(np.cos(np.clip(u/w,-1,1)*np.pi/2),0,1)))/(.10*hh))**2)*step(R,m*.86,m);H+=h*np.maximum(g,.8*tail)*step(hh-np.abs(v),0,2)
 return H,T
def clay(p,w,tone=(96,74,50),dark_=None,rough=.78,glaze=0.,de=(),bands=(),mottle=.10,chip=.35,crack=0.,body_=(140,96,62),pit=4.,wet=()):
 "Fired clay: glaze 0 is bare, 1 is a shining glaze that pools dark in the hollows and has worn off the edges."
 q=soil(p);c0=lin(tone);dk=lin(dark_ if dark_ is not None else np.array(tone)*.5);cl=n(p.S('Clay004','Color',1.6,21));f=n(p.S('Clay004','Roughness',4,22));H,T=deco(p,de);D=deep(p,H,4.);t=sat(.62+mottle*(1.6*q.cloud+.9*cl)+.05*f);c=dk+(c0-dk)*t[...,None]*1.25
 for z0,z1,col,k in bands:g=step(p.z,z0-2,z0+2)*step(-p.z,-z1-2,-z1+2)*k*sat(.8+.25*q.cloud+.1*f);c=mix(c,g,lin(col)*(.8+.35*t[...,None]))
 hi=sat(D/1.2);lo=sat(-D/1.0);c=c*(1+.35*hi-.55*lo)[...,None];r=rough+.04*f+0*t;h=.5+.02*f;m=0*r
 if glaze:r=r+(.17+.05*q.film+.05*sat(q.cloud)-r)*glaze
 e=n(p.S('SurfaceImperfections008',k=6,i=31));z=sat(p.crest*(.7+.5*e)+.55*step(p.S('PaintedMetal014','Rust',5,33)*(.3+p.crest),.45,.6))*chip;c=mix(c,.8*z,lin(body_));r=r+(.85-r)*z*.9;h=h-.12*z
 if crack:
  g=np.random.default_rng(p.seed);a=np.full(p.shape,255,'u1');k=max(3,int(p.shape[0]*p.shape[1]/(p.s*26)**2));a[g.integers(0,p.shape[0],k),g.integers(0,p.shape[1],k)]=0;_,l=cv.distanceTransformWithLabels(a,cv.DIST_L2,5,labelType=cv.DIST_LABEL_PIXEL);yy,xx=np.mgrid[0:p.shape[0],0:p.shape[1]].astype('f');wx=np.clip(q.cloud,-2,2)*4*p.s;l=cv.remap(l.astype('f'),xx+wx,yy-wx,cv.INTER_NEAREST);x=((l!=np.roll(l,1,0))|(l!=np.roll(l,1,1))).astype('f');x=cv.GaussianBlur(x,(0,0),.6)*step(q.cloud,-.3,.8)*crack;c=c*(1-.7*sat(x))[...,None];h=h-.2*x
 sl=p.slope('Clay004',pit,3.+5*(1-glaze),23)+rel(p,H)
 return dirt(p,q,c,r,m,h,sl,grime=(44,36,27))
GLASS=dict(blue=((9,17,20),(58,82,86)),green=((11,18,8),(66,88,50)),brown=((17,12,7),(92,70,42)))
def glass(p,w,tone='green',full=.55,clear_=0.):
 "Old bottle glass, painted solid: dark where the wine stands, lighter where the light comes through above it."
 q=soil(p);lo,hi=(lin(a) for a in GLASS[tone]);f=(p.z-p.floor)/max(1.,float(np.ptp(p.z[p.on])) if p.on.any() else 1);lvl=p.floor+full*P_H(p);g=step(p.z,lvl-1.5,lvl+1.5);t=sat(.16+.42*g+.30*step(p.z,lvl+.05*P_H(p),lvl+.5*P_H(p))+.07*q.cloud);c=lo+(hi-lo)*t[...,None]
 bub=step(p.S('SurfaceImperfections014',k=3,i=41),.55,.9)*.12;c=c*(1+bub)[...,None]+6*p.crest[...,None]*lin((1,1,1));r=.09+.10*q.film+.12*sat(q.cloud-.6)+.10*sat(q.scr-.3);H=.25*cv.GaussianBlur(p.rng.standard_normal(p.shape,dtype='f'),(0,0),9*p.s)*9*p.s;sl=rel(p,H);dust=sat(.10+.30*q.film*sat(.6+.5*q.cloud)+.5*step(-(p.z-p.floor),-26,-4)*q.film);c=mix(c,.30*dust,(118,108,88));r=r+.34*dust;m=0*r;h=.5+0*r
 return dirt(p,q,c,r,m,h,sl,grime=(40,35,26))
def P_H(p):return p.tall
def cork(p,w,tone=(150,112,70)):
 q=soil(p);a=n(p.S('Clay004','Color',9,51));b=step(p.S('PaintedMetal014','Rust',9,52),.35,.6);c=lin(tone)*(1+.14*a+.10*q.cloud)[...,None];c=mix(c,.6*b,(82,54,30));r=.86+.03*a;return dirt(p,q,c,r,0*r,.5-.10*b+.03*a,p.slope('Clay004',9,10,51))
def wicker(p,w,tone=(120,96,60),stakes=32,pitch=7.,seed=0,rnd=0.,sway=1.):
 "Weaving round a body: flat strands pass in front of and behind upright stakes, one row against the next."
 q=soil(p);a=np.arctan2(p.y,p.x)/(2*np.pi)*stakes
 if rnd:v=np.hypot(p.x,p.y)/pitch
 else:v=(p.z+sway*.35*pitch*np.sin(a*np.pi*2*5/stakes))/pitch
 i=np.floor(v);f=v-i-.5;g=np.random.default_rng(seed+5);T=g.uniform(size=(257,3));t=T[(i.astype(int)*7+np.floor(a/3).astype(int)*0)%257];s=np.cos(np.pi*(a+i+.0));over=.5+.5*s;prof=np.sqrt(np.clip(1-(f/.5)**2,0,1));H=pitch*(.42*prof*(.25+.75*over)+.0);stake=np.exp(-(((a+.0+.5*0)%1-.5)/.2)**2)*0
 up=np.sqrt(np.clip(1-((((a+.5*0+.0)%1)-.5)/.19)**2,0,1))*pitch*.0;H=np.maximum(H,up);fib=n(cv.GaussianBlur(p.rng.standard_normal(p.shape,dtype='f'),(0,0),.8));fine=n(p.S('Wood049','Color',6,61))
 c=lin(tone)*(1+.26*(t[...,0]-.5)+.07*fib+.07*fine+.09*q.cloud)[...,None]*(1+.10*(t[...,1:2]-.5)*lin((1,0,-1)));cav=H/(pitch*.42);c=c*(.22+.86*sat(cav)**.8)[...,None];rub=sat(over*prof-.6)*sat(.5+.5*q.cloud);c=mix(c,.25*rub,lin(tone)*1.35);r=.74-.10*rub+.03*fib;m=0*r;h=.5+.01*fib
 return dirt(p,q,c,r,m,h,rel(p,H),grime=(38,30,20))
def wax(p,w,tone=(150,48,44),glow=0.):
 q=soil(p);cl=n(p.S('Clay004','Color',2.,71));c=lin(tone)*(1+.06*q.cloud+.04*cl)[...,None];pale=sat(p.crest*.7+.25*sat(q.cloud));c=mix(c,.30*pale,lin(tone)*.45+130);r=.46+.06*q.film+.05*q.cloud;H=.5*cv.GaussianBlur(p.rng.standard_normal(p.shape,dtype='f'),(0,0),4*p.s)*4*p.s;c=c*(1-.25*sat(p.crease))[...,None];return dirt(p,q,c,r,0*r,.5+0*r,rel(p,H),grime=(66,50,38),dust=(150,138,120))
def wick(p,w):r=.95+0*p.x;return lin((26,20,16))*np.ones(p.shape+(1,),'f'),r,0*r,.5+0*r,np.zeros(p.shape+(2,),'f')
def cloth(p,w,tone=(120,106,78),k=3.,deg=22,warm=.12,seam=(),stripes=None):
 q=soil(p);a=p.S('hessian_230','Color',k,81);ref=sc.raw('hessian_230','Color');L=(a-float(ref.mean()))/(float(ref.std())+1e-6);c=lin(tone)*np.clip(1+.24*L+.10*q.cloud,.3,1.7)[...,None]
 fade=sat(p.crest*.8+.3*sat(q.cloud));c=mix(c,.25*fade,lin(tone)*1.35);low=step(-(p.z-p.floor),-90,-5)*sat(.5+.35*q.cloud);c=mix(c,.35*low,(58,48,34));stain=step(n(p.S('SurfaceImperfections008',k=1.2,i=82)),.9,1.7);c=c*(1-.22*stain)[...,None];r=.90+.03*L;return dirt(p,q,c,r,0*r,.5+.02*L,p.slope('hessian_230',k,deg,81),grime=(52,44,32))
def leather(p,w,tone=(92,52,32),rough=.55,k=5.,deg=10,wear=.6,de=None):
 q=soil(p);a=n(p.S('Leather037','Height',k,91));c=lin(tone)*(1+.12*q.cloud+.05*a)[...,None];r=rough+.05*a+.05*q.cloud;rub=sat(p.crest*(.6+.6*q.cloud)+.35*sat(q.scr-.35))*wear;c=mix(c,.55*rub,lin(tone)*1.5+18);r=r+.12*rub
 return dirt(p,q,c,r,0*r,.5+.02*a-.04*rub,p.slope('Leather037',k,deg,91),grime=(30,23,17))

def pages(p,w,tone=(168,146,104)):
 q=soil(p);l=n(cv.resize(p.rng.standard_normal((1,64),dtype='f'),(64,1)));t=p.z*1.3;i=np.floor(t).astype(int);L=np.random.default_rng(3).standard_normal(400)[(i+200)%400];fine=n(p.S('SurfaceImperfections008',k=9,i=3));c=lin(tone)*(1+.13*L+.05*fine+.07*q.cloud)[...,None];c=c*(.80+.20*sat((26-np.abs(p.z))/8))[...,None];return dirt(p,q,c,.9+0*t,0*t,.5+.05*L,np.zeros(p.shape+(2,),'f'),grime=(74,56,34))
def cover(p,w,tone=(120,28,30),gold=(150,118,62),box=None,frames=((.05,.012),),dots=0,emblem=None,plate=None,ribs=(),edge=None,rough=.55,wear=.7,gk=.75):
 "Book leather with tooled lines: frames (inset, width as parts of the board), a dotted border, an emblem, ribs on the back."
 c,r,m,h,sl=leather(p,w,tone,rough=rough,k=4.,deg=9,wear=wear);x0,x1,y0,y1=box;q=soil(p);S=min(x1-x0,y1-y0)/2;cx,cy=(x0+x1)/2,(y0+y1)/2;a=(p.x-cx);b=(p.y-cy);hx,hy=(x1-x0)/2,(y1-y0)/2;face=step(np.abs(p.N[...,2]),.8,.95)*step(p.x,x0-3,x0+1);e=np.minimum(hx-np.abs(a),hy-np.abs(b));g=np.zeros(p.shape,'f')
 for i,wd in frames:g=np.maximum(g,step(-np.abs(e-i*S),-wd*S-.5,-wd*S+.5))
 if dots:i,wd,pt=dots;t=np.where(hx-np.abs(a)<hy-np.abs(b),b,a);z=(t/pt)%1-.5;y=(e-i*S)/(wd*S);g=np.maximum(g,step(np.sin(z*2*np.pi)*.5+np.cos(z*4*np.pi+y*3)*.6-np.abs(y)*1.1,-.1,.25)*(np.abs(y)<1))
 u,v=a/S,b/S
 if plate:k=step(plate[0]-np.abs(u),0,.02)*step(plate[1]-np.abs(v),0,.02)*face;c=mix(c,.8*k*sat(.75+.25*q.cloud),lin(gold)*.85);g=g*(1-k);r=r-.08*k
 if emblem:
  if emblem=='crest':f=np.minimum.reduce([np.hypot(u-x,v-y)-s for x,y,s in((0,0,.12),(-.13,-.02,.09),(.13,-.02,.09),(0,.14,.07),(-.09,.13,.045),(.09,.13,.045),(0,-.13,.09))]);k=step(-f,0,.02)*(1-.5*step(np.sin(u*60)*np.sin(v*50),.3,.6))
  elif emblem=='shield':f=np.maximum(np.abs(u)-.15*np.sqrt(np.clip(1-((v-.12)/-.42).clip(0,1)**2,0,1)),np.abs(v+.05)-.22);k=step(-f,0,.02)*(1-.75*step(-np.abs(f+.045),-.018,-.006))
  else:
   R=np.hypot(np.abs(u)-.13,v-.22);A=np.arctan2(v-.22,np.abs(u)-.13);k=step(np.cos((R/.075-A/(2*np.pi))*2*np.pi),.2,.6)*(R<.17);k=np.maximum(k,step(-np.abs(np.abs(u)-.05*(1+np.cos(v*9))),-.03,-.015)*(np.abs(v)<.55));R2=np.hypot(np.abs(u)-.12,v+.25);k=np.maximum(k,step(np.cos((R2/.07+np.arctan2(v+.25,np.abs(u)-.12)/(2*np.pi))*2*np.pi),.2,.6)*(R2<.15))
  if plate:c=mix(c,.85*k*face,(22,20,14))
  else:g=np.maximum(g,k)
 g=g*face
 for y,wd in ribs:g=np.maximum(g,step(-np.abs(p.y-y),-wd-.6,-wd+.6)*(p.x<x0-2)*(np.abs(p.N[...,2])<.995))
 k=gk*g*sat(.75+.35*q.cloud-.8*p.crest*wear);c=mix(c,k,lin(gold)*(1+.12*q.cloud)[...,None]);r=r-.16*k;m=m+.6*k;h=h-.10*g
 if edge:k=step(-e,-.075*S,-.055*S)*sat(.6+.3*q.cloud);c=mix(c,.7*k*step(p.x,x0-3,x0+1),lin(edge))
 return c,r,m,h,sl
# -- weapons: they lie along y, flat side to z -------------------------------------------------------
IRON.update(silver=((158,156,150),.27),dark=((52,53,50),.46),grey=((112,114,106),.40),pale=((172,170,167),.24),brown=((112,105,95),.36),tan=((122,113,101),.38),gold=((146,132,92),.33),brass2=((138,130,98),.34),green=((58,64,58),.42),jap=((104,106,96),.24))
def clean(p,q,c,r,m,ht,sl,grime=(40,34,27),dust=(128,120,106)):
 "dirt for things carried in the hand: none from the floor, no dust on the side that happens to lie up."
 q.grime=sat(p.crease*.6+.9*sat(.82-p.ao)*(.5+.7*q.film)+.08*q.film);q.dust=.22*p.crease*q.film+0*r;return dirt(p,q,c,r,m,ht,sl,grime,dust)
def table(seed,h=512,w=512,sx=1.,sy=1.):g=np.random.default_rng(seed);a=cv.GaussianBlur(np.tile(g.standard_normal((h,w),dtype='f'),(3,3)),(0,0),sigmaX=sx,sigmaY=sy)[h:2*h,w:2*w];return a/a.std()
def look_up(T,u,v):return cv.remap(T,(u%T.shape[1]).astype('f'),(v%T.shape[0]).astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
def turnpos(p,c=(0,0)):
 "Angle (0..1) and mean radius round the y axis."
 return np.arctan2(p.z-c[1],p.x-c[0])/(2*np.pi),np.hypot(p.x-c[0],p.z-c[1])
def filig(u,v,pitch,h,leaf=1.):
 "Vine scroll, mm: rows of a waving stem; from every bend a tendril rolls up into the hollow, with leaves between."
 P_=pitch*1.9;j=np.floor(v/pitch);U=u/P_+.37*j;b=np.floor(U*2);x=(U*2-b-.5)*P_/2;y=v-(j+.5)*pitch;sg=np.where(b%2>0,1.,-1.);y=y*sg;st=.40*pitch*np.cos(np.pi*x/(P_/2));w=.055*pitch;g=np.exp(-((y-st)/(1.25*w*(1+.9*np.abs(np.sin(np.pi*x/(P_/2))))))**2)
 r0=.36*pitch;Y=y+.10*pitch;Rr=np.hypot(x,Y);A=np.arctan2(Y,x*sg)/(2*np.pi);pit=.155*pitch;f=(Rr/pit-A+.25)%1;sp=np.exp(-((f-.5)/(.17+.06*Rr/r0))**2)*step(-Rr,-r0,-.86*r0);bud=np.exp(-(Rr/(.085*pitch))**2);X=np.abs(x)-.40*P_/2*1.0;lf=np.exp(-(((X+.35*Y)/(.055*pitch))**2+((Y+.30*pitch)/(.13*pitch))**2))*leaf;return h*np.maximum.reduce([g,.9*sp,bud,.8*lf])
def lyre(x,y,y0,y1,hw,h):
 "One engraved device below the hilt of a blade: a ring held by two horns, scrolls at its foot, a spear leaf to the tip."
 L=y1-y0;x=np.abs(x);t=(y-y0)/L;w=.035*L;ln=lambda d,k=1.:np.exp(-(d/(w*k))**2);g=ln(np.hypot(x,(t-.50)*L)-.17*L,.8);g=np.maximum(g,ln(x-(.10+.20*np.sin(np.clip((t-.12)/.62,0,1)*np.pi))*L)*step(t,.12,.16)*step(-t,-.78,-.70))
 for cx,cy,r in((.20,.16,.11),(.15,.80,.085)):
  X,Y=x-cx*L,(t-cy)*L;Rr=np.hypot(X,Y);A=np.arctan2(Y,X)/(2*np.pi);g=np.maximum(g,np.exp(-(((Rr/(r*L*.55)-A)%1-.5)/.2)**2)*step(-Rr,-r*L,-.85*r*L))
 g=np.maximum(g,step(.055*L*np.clip(np.sin(np.clip((t-.70)/.30,0,1)*np.pi),0,1)-x,-.3,.3)*(t>.70)*(t<1));return h*g*step(hw-1.5-x,0,1.5)
def orn_(p,o):
 "Scrollwork on a fitting: o = pitch, h, how (flat, round), y range."
 if not o:return np.zeros(p.shape,'f')
 if o.get('how')=='round':a,_=turnpos(p,o.get('c',(0,0)));m=max(2,2*round(o.get('girth',90)/o['pitch']/2));u=a*m*o['pitch']
 else:u=np.where(np.abs(p.N[...,2])>.5,p.x,p.z*1.)+.5*o['pitch']*o.get('off',0)
 H=filig(u,p.y+o.get('at',0),o['pitch'],o['h']);y=o.get('y')
 if y:H=H*step(p.y,y[0]-.5,y[0]+.5)*step(-p.y,-y[1]-.5,-y[1]+.5)
 return H
def fitting(p,w,tone='silver',rust=.05,orn=None,stain=.5,rough=None,gems=None):
 "Cast or forged fitting: scrollwork stands bright over blackened hollows."
 q=soil(p);base,ro=IRON[tone];ro=rough or ro;f=n(p.S('Metal041A','Roughness',4,13));hz=n(p.S('Metal055A','Color',2.2,12));H=orn_(p,orn);k=0. if not orn else 1.;D=deep(p,H,3.)/((orn or {}).get('h',1.));low=step(-(H/((orn or {}).get('h',1.))),-.35,-.05)*k
 c=lin(base)*np.clip(1+.10*hz+.05*f+.05*q.cloud,.5,1.4)[...,None];m=np.full(p.shape,.94,'f');r=ro+.05*f+.04*hz;h=.5+.01*f;hol=sat(.75*low+.55*p.crease+.8*sat(.75-p.ao)+.10*q.cloud)*stain*1.4;c=c*(1-.66*sat(hol))[...,None]+lin((10,9,7))*sat(hol)[...,None];r=r+.30*sat(hol);m=m*(1-.35*sat(hol));rub=sat(p.crest*(.6+.5*q.cloud)+.5*sat(D));c=c*(1+.40*rub)[...,None];r=r-.07*rub
 sp=p.S('Metal053C','Rust',2.6,13);ru=step(sp*(.35+sat(.3+.7*p.crease+.3*q.cloud)*rust),.22,.6)*sat(1.3*rust);c=mix(c,.85*ru,lin((70,43,26)));r=r+(.84-r)*.8*ru;m=m*(1-.85*ru)
 return clean(p,q,c,r,m,h,rel(p,H)+p.slope('Metal041A',3.,2.,12),grime=(34,30,25))
def edge_of(p,rows):
 "Distance (mm) to the cutting edge of a blade given by its rows (y, half width, half thickness, middle x)."
 R_=np.array([(list(a)+[0,0])[:4] for a in rows],'f');hw=np.interp(p.y,R_[:,0],R_[:,1]);cx=np.interp(p.y,R_[:,0],R_[:,3]);return (hw-np.abs(p.x-cx)).astype('f'),(p.x-cx).astype('f'),hw.astype('f')
def blade(p,w,rows=(),tone='grey',rust=.12,bevel=5.,one=0,wave=0.,orn=None,edge=None,hollow=.5,nick=1.):
 "Forged blade: polish runs along it, the ground edge is bright and lightly nicked, the fuller holds the dark. one=1: only the +x (or -1: -x) side is ground; wave: hardened line of a Japanese blade."
 q=soil(p);base,ro=IRON[tone];E,X,hw=edge_of(p,rows);T=table(5,256,1024,.7,14.);L=look_up(T,(p.x*7.+p.z*3.),p.y*.55);L2=look_up(table(6,256,512,2.2,30.),p.x*5.,p.y*.35);hz=n(p.S('Metal055A','Color',1.4,12));nk=look_up(table(8,64,2048,1.1,.1)*1.,p.y*2.6,0*p.y+7)
 c=lin(base)*np.clip(1+.026*L+.028*L2+.055*hz+.05*q.cloud,.6,1.4)[...,None];r=ro+.045*np.abs(L)+.05*hz+.03*q.cloud;m=np.full(p.shape,.96,'f');H=.02*L
 d=E if not one else np.where(X*one>0,E,99.);line=bevel*(1+.10*look_up(table(9,64,1024,9.,.1),p.y*1.2,0*p.y+3))
 if wave:line=line+wave*(look_up(table(12,64,1024,6.,.1),p.y*1.6,0*p.y+9)+.8*np.sin(p.y/5.5+look_up(table(13,64,512,8.,.1),p.y*.8,0*p.y+5)))
 g=step(line-d,-.35 if not wave else -1.1,.45 if not wave else .6);c=c*(1+(.30 if not wave else .42)*g)[...,None];r=r-.07*g+(.10*g if wave else 0);lin_=np.exp(-((d-line)/.5)**2);c=c*(1-.20*lin_*(0 if wave else 1))[...,None];H=H-.12*g*(0 if wave else 1)
 ni=step(nk,1.35,2.0)*step(1.7-d,-.4,.6)*nick;c=c*(1-.45*ni)[...,None];r=r+.25*ni;H=H-.6*ni
 O=lyre(X,p.y,*orn['y'],hw,orn['h']) if orn else 0*r;k=step(O/(orn['h'] if orn else 1.),.3,.6) if orn else 0*r;c=c*(1-.62*k)[...,None];r=r+.18*k;H=H-O*.6
 low=sat(.55*p.crease+.9*sat(.86-p.ao)+.12*q.cloud+.10*q.film)*hollow;c=c*(1-.62*low)[...,None];r=r+.18*low
 st=step(n(p.S('SurfaceImperfections008',k=2.2,i=82)),.6,1.6);c=c*(1-.16*st)[...,None]*(1+.03*st[...,None]*lin((1,0,-1)));r=r+.09*st;scr=sat(q.scr-.5);c=c*(1+.10*scr)[...,None];r=r+.06*scr
 sp=p.S('Metal053C','Rust',2.6,13);y0=float(p.y[p.on].min()) if p.on.any() else 0;near=np.exp(-(p.y-y0)/40)*.5;ru=step(sp*(.32+sat(.18+.6*p.crease+.32*q.cloud+near)*rust*1.6),.24,.6)*sat(2.*rust);c=mix(c,.80*ru,lin((74,46,28)));r=r+(.82-r)*.8*ru;m=m*(1-.85*ru)
 return clean(p,q,c,r,m,.5+0*r,rel(p,H),grime=(40,34,27),dust=(128,120,106))
def grip(p,w,tone=(74,46,30),pitch=13.,starts=1,wire=None,lace=None,c=(0,0),deep_=1.1,rough=.58):
 "Bound handle: a leather strap wound round it, a twisted wire in the joint, or a cord crossed over the flat side."
 q=soil(p);a,rr=turnpos(p,c);t=p.y/pitch+a*starts;f=t%1-.5;A=n(p.S('Leather037','Height',6,91));g=np.random.default_rng(3).uniform(-1,1,997)[(np.floor(t).astype(int)*13)%997];c_=lin(tone)*(1+.10*g+.10*q.cloud+.05*A)[...,None];H=deep_*np.sqrt(np.clip(1-(2*f)**2*.96,0,1))+.05*A;r=rough+.05*A+.04*q.cloud;m=0*r;gr=step(np.abs(f),.36,.49);c_=c_*(1-.55*gr)[...,None];rub=sat(sat(1-np.abs(f)*3.4)*(.45+.5*q.cloud)+.3*p.crest);c_=mix(c_,.28*rub,lin(tone)*1.35+8);r=r-.10*rub
 if wire:
  W_=step(np.abs(f),.5-.5*2.4/pitch-.05,.5-.5*2.4/pitch);tw=(p.y*0+a*60+p.y/1.7)%1-.5;c_=mix(c_,W_,lin(IRON[wire][0])*(.62+.55*np.cos(tw*np.pi*2)[...,None]));m=.92*W_;r=r*(1-W_)+.36*W_;H=H*(1-W_)+W_*(deep_*.75+.35*np.cos(tw*np.pi*2))
 if lace:
  P_,amp,wd,col=lace;girth=2*np.pi*max(4.,float(rr[p.on].mean()) if p.on.any() else 10.);a2=(a*2)%1-.5;u=a2*girth/2;tri=np.abs((p.y/P_)%1-.5)*4-1;C=np.zeros(p.shape,'f')
  for s,k in((1,0.),(-1,.35)):d=np.abs(u-s*amp*tri)*.75;b=np.sqrt(np.clip(1-(d/wd)**2,0,1));over=.5+.5*np.sign(np.sin(p.y/P_*2*np.pi+s*1.57));C=np.maximum(C,b*(.75+.25*over))
  z=step(C,.05,.4);c_=mix(c_,z,lin(col)*(1+.12*A)[...,None]*(.55+.6*C[...,None]));r=r*(1-z)+.72*z;H=np.maximum(H,H.mean()+1.3*C);m=m*(1-z)
 return clean(p,q,c_,r,m,.5+.01*A,p.slope('Leather037',5.,6.,91)+rel(p,H),grime=(30,23,17))
def chitin(p,w,tone=(150,138,108),dark_=(62,48,34),axis='y',pitch=16.,h=1.4,streak=1.,rough=.38,L=None,rim=9.,rimc=(188,180,140)):
 "Insect shell: smooth plates that overlap along the length, waxy, pale at the worn rims, brown and pitted towards the joints."
 q=soil(p);s={'y':p.y,'x':np.abs(p.x),'r':np.hypot(p.x,p.y)}[axis];o={'y':p.x*1.+p.z,'x':p.y+p.z,'r':np.arctan2(p.y,p.x)*40}[axis];wv=look_up(table(21,256,256,16.,16.),o*2,s*.8);t=s/pitch+min(.22,2.6/pitch)*wv;f=t%1;H=h*np.sqrt(f)*(1-.35*step(f,.9,1.));cl=look_up(table(22,256,256,18.,26.),o*2.4,s*1.1);sp_=look_up(table(24,512,512,1.7,1.7),o*4.,s*4.);pit=step(sp_,1.2,1.9)*sat(1.1-1.4*f);k=sat(.66+.13*cl*streak+.10*q.cloud+.34*(f-.45));c=lin(dark_)+(lin(tone)-lin(dark_))*k[...,None]*1.12;c=c*(1-.38*pit)[...,None];rub=sat(p.crest*(.7+.4*q.cloud)+.55*step(f,.80,.95)*sat(.5+.5*q.cloud));c=mix(c,.45*rub,lin(tone)*1.2+12);c=c if L is None else mix(c,step(rim+2.5*cl-inside_(p.x,p.y,L),-3.,3.)*.9,lin(rimc)*(1+.12*cl)[...,None]);j=np.exp(-(np.minimum(f,1-f)*pitch/.8)**2);c=c*(1-.45*j)[...,None];r=rough+.05*cl+.14*j+.12*pit-.04*rub;return clean(p,q,c,r,0*r,.5+0*r,rel(p,H-.35*pit),grime=(44,34,23))
def gem(p,w,rows=None,lo=(6,38,12),hi=(70,168,74),rim=(172,214,168),tip=0.):
 "Green volcanic glass: deep and cloudy inside, bright where the edge is thin, chipped in shells along it."
 q=soil(p);L=look_up(table(31,256,256,14.,30.),p.x*4,p.y*1.5+p.z*3);V=look_up(table(32,256,256,2.2,9.),p.x*5+p.y,p.y*1.1);t=sat(.36+.20*L+.13*V+.10*q.cloud);c=lin(lo)+(lin(hi)-lin(lo))*t[...,None];ve=np.exp(-(V/.16)**2)*sat(.3+.5*L);c=mix(c,.25*ve,lin(hi)*1.15);r=.10+.04*q.film+.08*sat(q.scr-.3);H=0*r
 if rows:
  E,X,hw=edge_of(p,rows);g=np.exp(-np.maximum(E,0)/3.2);sh=look_up(table(33,64,1024,2.6,.1),p.y*2.2+X*1.1,0*p.y+4)+.6*look_up(table(34,64,1024,9.,.1),p.y*2.2,0*p.y+4);ch=step(2.6+1.1*sh-E,-.8,1.);c=mix(c,sat(.46*g+.20*ch),rim);r=r+.10*ch;H=H-.35*ch*(1+.5*V)
  if tip:y1=max(a[0] for a in rows);c=mix(c,.55*step(p.y,y1-tip,y1-.15*tip),rim)
 else:c=mix(c,.45*sat(p.crest),rim)
 return clean(p,q,c,r,0*r,.5+0*r,rel(p,H),grime=(20,30,18))
def fletch(p,w,tone=(150,40,38),lean=1.2,bars=None,root=4.,c=(0,0)):
 "Feather vane: barbs that lean back from the shaft, small gaps where they have parted."
 q=soil(p);cc=c;d=np.hypot(p.x-cc[0],p.z-cc[1]);s=p.y+lean*d;B=look_up(table(41,16,2048,.8,.1),s*6.,0*s+4);G=look_up(table(42,16,1024,1.2,.1),s*1.5,0*s+4);gap=step(G,1.35,1.9)*step(d,root+2,root+9);c=lin(tone)*(1+.11*B+.12*q.cloud)[...,None]*(1-.10*step(d,root,root+16))[...,None];c=c*(1-.6*gap)[...,None];rim=step(-d,-root-1.6,-root-.4);c=mix(c,.7*rim,(168,150,118))
 if bars:c=c*(1-bars[1]*step(np.sin(s*2*np.pi/bars[0]),.1,.5))[...,None]
 r=.80+.04*B;return clean(p,q,c,r,0*r,.5+0*r,rel(p,.10*B-.25*gap+.3*rim),grime=(52,44,34))
WOOD.update(black=((14,13,12),(40,38,36)),rust=((62,24,14),(150,74,46)));IRON.update(tan2=((146,134,110),.36),warm=((150,141,126),.34),moss=((74,78,67),.46),ebony=((34,33,36),.24),navy=((40,44,58),.40),shaft=((128,126,124),.32))
def inside_(u,v,L):
 "Distance (mm) from the outline L, positive inside it."
 L=np.asarray(L,'f');d=np.full(u.shape,1e9,'f');odd=np.zeros(u.shape,bool)
 for a,b in zip(L,np.roll(L,-1,0)):
  e=b-a;k=float(e@e)
  if k<1e-9:continue
  t=np.clip(((u-a[0])*e[0]+(v-a[1])*e[1])/k,0,1);d=np.minimum(d,(u-a[0]-t*e[0])**2+(v-a[1]-t*e[1])**2)
  if a[1]!=b[1]:odd^=((a[1]>v)!=(b[1]>v))&(u<e[0]*(v-a[1])/(e[1])+a[0])
 d=np.sqrt(d);return np.where(odd,d,-d).astype('f')
def axe(p,w,L=(),tone='warm',rust=.10,rim=None,grow=None,orn=None,mode='x',c=(0,0),bevel=6.,sunk=1.,dark_=(26,23,19),nick=1.,bright=.32):
 "Head cut from plate: L its outline (mode r: distance from the shaft instead of x). rim = width of the bright border round a sunk panel of scrolls; grow=(x0,x1,more) widens it towards the cutting edge."
 q=soil(p);base,ro=IRON[tone];u=p.x-c[0] if mode=='x' else np.abs(p.x-c[0]) if mode=='abs' else np.hypot(p.x-c[0],p.z-c[1]);D=inside_(u,p.y,L);hz=n(p.S('Metal055A','Color',1.6,12));f=n(p.S('Metal041A','Roughness',4,13));br=look_up(table(15,256,1024,14.,.8),u*2.2+p.y*.7,p.y*3.4-u*.8)
 col=lin(base)*np.clip(1+.07*hz+.035*br+.03*f+.07*q.cloud,.5,1.5)[...,None];r=ro+.05*hz+.03*np.abs(br)+.03*q.cloud;m=np.full(p.shape,.95,'f');H=.02*br
 wv=look_up(table(9,64,1024,9.,.1),(u+p.y)*1.2,0*u+3);g=step(bevel*(1+.12*wv)-D,-.4,.5);col=col*(1+bright*g)[...,None];r=r-.06*g;ln=np.exp(-((D-bevel*(1+.12*wv))/.6)**2);col=col*(1-.16*ln)[...,None];H=H-.12*g
 nk=look_up(table(8,64,2048,1.1,.1),(u*.7+p.y)*2.2,0*u+7);ni=step(nk,1.3,2.)*step(1.9-D,-.4,.7)*nick;col=col*(1-.45*ni)[...,None];r=r+.25*ni;H=H-.7*ni
 if rim:
  W_=rim+(grow[2]*step(np.abs(u),grow[0],grow[1]) if grow else 0);K=step(D-W_,-.45,.45);lip=np.exp(-((D-W_+1.3)/1.)**2);H=H+.45*lip-sunk*K;col=col*(1+.18*lip)[...,None]
  if orn:k=orn['pitch'];wx,wy=(.13*k*look_up(table(i,256,256,20.,20.),u*46/k,p.y*46/k) for i in(51,52));F=filig(u+.5*k+wx,p.y+wy,k,orn['h'])/orn['h']*sat(.82+.25*look_up(table(53,256,256,9.,9.),u*46/k,p.y*46/k));near=np.exp(-np.maximum(D-W_,0)/2.)
  else:F=0*r;near=0*r
  t=sat(.10+.95*F-.5*near);pan=lin(dark_)+(lin(base)*.80-lin(dark_))*(t*sat(.9+.12*q.cloud))[...,None];col=mix(col,K,pan);r=r+K*(.24-.20*t);m=m*(1-.35*K*(1-t));H=H+(K*F*(orn or {'h':0})['h'])
 low=sat(.6*p.crease+.9*sat(.82-p.ao)+.12*q.cloud+.10*q.film)*.55;col=col*(1-.6*low)[...,None];r=r+.18*low;st=step(n(p.S('SurfaceImperfections008',k=2.2,i=82)),.6,1.6);col=col*(1-.15*st)[...,None];r=r+.08*st;scr=sat(q.scr-.5);col=col*(1+.10*scr)[...,None]
 sp=p.S('Metal053C','Rust',2.6,13);ru=step(sp*(.32+sat(.2+.6*p.crease+.35*q.cloud)*rust*1.6),.24,.6)*sat(2.*rust)*(1-.8*g);col=mix(col,.80*ru,lin((84,50,28)));r=r+(.82-r)*.8*ru;m=m*(1-.85*ru)
 return clean(p,q,col,r,m,.5+0*r,rel(p,H),grime=(38,33,27),dust=(128,120,106))
WOOD.update(table=((30,24,14),(106,90,56)),brace=((36,28,14),(96,78,42)),plank=((70,65,50),(176,170,146)),post=((20,15,6),(74,58,28)),spoon=((66,48,30),(140,116,84)))
def rope(p,w,tone=(104,88,62),r=17.,strands=3,pitch=58.):
 "Laid rope: strands twist round the length."
 q=soil(p);t=(p.gu/pitch*strands+p.gv/(2*np.pi*r)*strands);f=t%1-.5;H=.30*r*np.sqrt(np.clip(1-(2*f)**2*.97,0,1));fib=look_up(table(61,256,256,.9,14.),(t*40+p.gv*1.2),p.gu*1.5-p.gv*2);c=lin(tone)*(1+.16*fib+.12*q.cloud)[...,None]*(.45+.65*np.sqrt(np.clip(1-(2*f)**2*.9,0,1)))[...,None];return dirt(p,q,c,.86+.03*fib,0*f,.5+.02*fib,rel(p,H+.12*fib),grime=(44,34,22))
def carved(p,w,z=(0,1),pitch=46.,axis=0,sag=0.,**k):
 "Wood with a cut zigzag band between two heights; sag lets the band hang like the board it is cut in."
 c,r,m,h,sl=wood(p,w,**k);a=[p.x,p.y][axis] if axis<2 else np.where(np.abs(p.N[...,0])>np.abs(p.N[...,1]),p.y,p.x);v=(p.z+sag*(1-(a/400)**2)-z[0])/(z[1]-z[0]);tri=np.abs((a/pitch)%1-.5)*2;on_=step(v,.02,.05)*step(1-v,.02,.05);d=np.abs(v-.18-.64*tri);cut=np.exp(-(d/.10)**2)*on_+np.exp(-(v/.035)**2)+np.exp(-((v-1)/.035)**2);cut=np.minimum(cut,1);return c*(1-.62*cut)[...,None],r+.06*cut,m,h-.2*cut,sl+rel(p,-2.4*cut)
# -- lights ------------------------------------------------------------------------------------------
IRON.update(lamp=((78,75,64),.50),old_bronze=((43,38,24),.44),worn=((100,95,83),.42))
def paper(p,w,tone=(196,150,108),red=(140,44,34),c=(0,0),z=(0,1),half=(1,1),rim=.07):
 "Oiled lantern paper: laid fibres across, a brown run where it was wet, a red printed border with a small gold figure."
 q=soil(p);side=np.abs(p.N[...,0])>np.abs(p.N[...,1]);v=sat((p.z-z[0])/(z[1]-z[0]));hw=half[0]+(half[1]-half[0])*v;u=np.where(side,p.y-c[1],p.x-c[0]);k=np.where(side,np.sign(p.N[...,0]),2*np.sign(p.N[...,1]))
 L=look_up(table(71,512,256,24.,.8),u*1.+k*61,p.z*2.4);L2=look_up(table(72,256,256,30.,3.),u*1.3+k*37,p.z*1.7);c_=lin(tone)*(1+.085*L+.06*L2+.05*q.cloud)[...,None]
 st=look_up(table(73,64,256,5.,30.),u*.9+k*83,p.z*.6);run=np.exp(-((st-1.1)/.35)**2)*.55+.30*step(st,1.1,1.9);c_=mix(c_,.55*sat(run),lin((120,74,44)))
 e=np.minimum(hw-np.abs(u)-10,np.minimum(p.z-z[0]-8,z[1]-p.z-6));b=step(16-e,-.6,.6);ln=np.exp(-((e-20)/.9)**2);t=np.where(hw-np.abs(u)-10<np.minimum(p.z-z[0]-8,z[1]-p.z-6),p.z,u);a=np.abs((t/13)%1-.5)*13;f=np.abs(e-8);fig=step(3.4-(a+f),-.4,.4)*(1-step(1.5-(a+f),-.3,.3));worn=sat(.80+.16*q.cloud+.10*L)
 c_=mix(c_,.92*b*worn,lin(red)*(1+.10*L)[...,None]);c_=mix(c_,.75*fig*worn,lin((190,142,70)));c_=mix(c_,.7*ln*worn,lin(red));low=sat(.8*p.crease+.8*sat(.8-p.ao));c_=c_*(1-.30*low)[...,None];r=.72+.04*L-.06*b
 return dirt(p,q,c_,r,0*r,.5+.02*L,rel(p,.10*L+.35*L2),grime=(66,46,30))
def ash(p,w,tone=(50,51,50),pale=(108,104,97),k=.5):
 "Cold coals and ash."
 q=soil(p);u,v=p.x+.6*p.z,p.y-.5*p.z;A=look_up(table(81,256,256,3.,3.),u*3,v*3);B=look_up(table(82,256,256,9.,9.),u*3,v*3);C=look_up(table(83,256,256,1.,1.),u*3,v*3);c=lin(tone)*np.clip(1+.18*A+.15*B+.10*C,.25,1.9)[...,None];g=step(B-.5*A,.5,1.6)*k;c=mix(c,g*.8,lin(pale)*(1+.08*C)[...,None]);c=c*(1-.55*sat(1-p.ao))[...,None];r=.93+.02*A
 return c,r,0*r,.5+.02*A,rel(p,.6*A+1.*B+.2*C)
def wrap(p,w,tone=(166,138,108),c=(0,0),pitch=14.,z0=0.,tilt=5.,burnt=None):
 "Strips of canvas wound round a head: every turn laps over the one below, edges frayed; burnt = height where the soot begins."
 q=soil(p);a=np.arctan2(p.y-c[1],p.x-c[0]);h=p.z-z0-tilt*np.sin(a+.8);t=h/pitch+.03*look_up(table(91,64,256,6.,.1),a*40,0*a+3);i=np.floor(t);f=t-i;T=np.random.default_rng(4).uniform(-1,1,97)[i.astype(int)%97];k=11.;H_=p.S('hessian_230','Color',k,81);ref=sc.raw('hessian_230','Color');L=(H_-float(ref.mean()))/(float(ref.std())+1e-6)
 col=lin(tone)*np.clip(1+.15*L+.10*T+.10*q.cloud,.3,1.7)[...,None];lap=step(.13-f,-.04,.06);col=col*(1-.34*lap)[...,None];fr=step(f,.9,.98)*sat(.4+.5*look_up(table(92,64,512,1.,.1),a*60,0*a+3));col=mix(col,.35*fr,lin(tone)*1.25);st=step(n(p.S('SurfaceImperfections008',k=1.6,i=82)),.6,1.6);col=mix(col,.35*st,lin((92,66,42)))
 if burnt is not None:b=step(p.z+7*q.cloud+3*L,burnt-6,burnt+26);col=mix(col,.80*b,lin((34,28,23))*(1+.25*L)[...,None])
 r=.90+.03*L;return clean(p,q,col,r,0*r,.5+.02*L,p.slope('hessian_230',k,16,81)+rel(p,.7*f*(1-step(f,.93,1.))),grime=(56,44,32))
def bronze(p,w,tone='old_bronze',rust=.12,dots=(),c=(0,0),lines=(),**k):
 "iron() with rows of small bosses (z, how many, radius, height) and lines (z, width, height) round a turned piece."
 col,r,m,h,sl=iron(p,w,tone,rust,**k);a=np.arctan2(p.y-c[1],p.x-c[0])/(2*np.pi);R=np.hypot(p.x-c[0],p.y-c[1]);H=0*r;side=step(-np.abs(p.N[...,2]),-.8,-.6)
 for z,cnt,rr,hh in dots:d=np.hypot(((a*cnt)%1-.5)/cnt*2*np.pi*R,p.z-z);g=np.sqrt(np.clip(1-(d/rr)**2,0,1))*side;H=H+hh*g;col=mix(col,.62*g,lin((150,142,112)));col=col*(1-.5*side*np.exp(-((d-rr*1.2)/(.25*rr))**2))[...,None];r=r-.10*g;m=np.maximum(m,.9*(g>.1))
 for z,wd,hh in lines:g=np.exp(-((p.z-z)/wd)**2)*side;H=H+hh*g;D=np.exp(-((np.abs(p.z-z)-1.6*wd)/(.6*wd))**2)*side;col=col*(1+.45*g-.45*D)[...,None]
 return col,r,m,h,sl+rel(p,H)
_dirt=dirt
def dirt(p,q,*a,**k):
 "The tool's dirt with a third of its dust: seen in Blender, full dust turned every upward face grey."
 q.dust=q.dust*.3;return _dirt(p,q,*a,**k)
import functools
# -- weapons measured from the original: ornament by flat place and by distance from the outline ----------
IRON.update(daedric=((58,60,66),.30),red=((120,22,18),.34),ice=((150,176,196),.30),gild=((168,132,62),.30),white=((186,188,190),.26),dwarf=((132,98,48),.34),ada=((104,112,100),.32))
@functools.lru_cache(64)
def flat_(name):
 "Every painted point (x, y mm) of one part, all its pieces together."
 M=np.load('art/Body_on.npy');P_=np.load('art/Body_place.npy',mmap_mode='r');o=[]
 for t in I.values():
  if t['part']!=name:continue
  w,h=(t['h'],t['w']) if t['turned'] else (t['w'],t['h']);b=np.s_[max(0,int(t['y'])-1):int(t['y']+h*t['s'])+2,max(0,int(t['x'])-1):int(t['x']+w*t['s'])+2];o.append(np.asarray(P_[b])[M[b]][:,:2])
 return np.concatenate(o)
def depthmap(p,s=3.):
 "How far (mm) each point lies inside its part's outline seen from above."
 x,y=flat_(p.t['part']).T;lo=np.array([x.min(),y.min()])-2;M=np.zeros((int((y.max()-lo[1]+2)*s)+1,int((x.max()-lo[0]+2)*s)+1),'u1');M[((y-lo[1])*s).round().astype(int),((x-lo[0])*s).round().astype(int)]=1;M=cv.morphologyEx(M,cv.MORPH_CLOSE,np.ones((5,5),'u1'));D=cv.distanceTransform(M,cv.DIST_L2,5)/s;return cv.remap(cv.GaussianBlur(D,(0,0),.8),((p.x-lo[0])*s).astype('f'),((p.y-lo[1])*s).astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE).astype('f')
def edge_of(p,rows,_o=edge_of):
 "As before; without rows the edge is found from the painted piece itself."
 if not isinstance(rows,str) and len(rows):return _o(p,rows)
 x,y=flat_(p.t["part"]).T;y0=y.min();b=((y-y0)/4).astype(int);n_=b.max()+1;hi=np.full(n_,-1e9);lo=np.full(n_,1e9);np.maximum.at(hi,b,x);np.minimum.at(lo,b,x);ok=hi>lo;Y=y0+4*np.arange(n_)[ok]+2;h=np.interp(p.y,Y,hi[ok]);l=np.interp(p.y,Y,lo[ok]);return depthmap(p),(p.x-(h+l)/2).astype('f'),((h-l)/2).astype('f')
def knotw(u,v,pitch,h,strands=3):
 "Nordic plait: bands that pass over and under each other, one row every pitch."
 y=(v/pitch%1-.5)*pitch;L_=1.7*pitch;H=0*u
 for i in range(strands):
  f=2*np.pi*(u/L_+i/strands);yc=.33*pitch*np.sin(f);sl=.33*pitch*2*np.pi/L_*np.cos(f);d=np.abs(y-yc)/np.sqrt(1+sl*sl)/(.105*pitch);z=.5+.5*np.cos(2*f+.9);b=np.sqrt(np.clip(1-d*d,0,1));H=np.where(d<1.35,np.where(z*(d<1.35)>H*0+.55,np.maximum(b*(.7+.3*z),H*(d>1.35)),np.maximum(H,b*(.7+.3*z))),H)
 return h*H
def cells(u,v,pitch,seed=0):
 "Irregular cells: distance from the seam between them, 0..about .5 of the pitch, and a number per cell."
 x,y=u/pitch,v/pitch;i,j=np.floor(x),np.floor(y);g=np.random.default_rng(seed).uniform(0,1,(64,64,3));F1=np.full(u.shape,9.);F2=F1.copy();N_=F1.copy()
 for a in(-1,0,1):
  for b in(-1,0,1):q=g[((i+a)%64).astype(int),((j+b)%64).astype(int)];d=np.hypot(i+a+q[...,0]-x,j+b+q[...,1]-y);k=d<F1;F2=np.where(k,F1,np.minimum(F2,d));N_=np.where(k,q[...,2],N_);F1=np.where(k,d,F1)
 return (F2-F1).astype('f'),N_.astype('f')
def runes(u,v,size,seed=0,w=.09):
 "One column of cut signs along v, each size mm high, u from the middle line."
 i=np.floor(v/size);y=v/size-i;x=u/size;g=np.random.default_rng(seed);S_=[((0,.12),(0,.88)),((0,.5),(.28,.8)),((0,.5),(-.28,.8)),((0,.3),(.28,.12)),((0,.3),(-.28,.12)),((-.26,.86),(.26,.86)),((-.26,.14),(.26,.14)),((.26,.3),(.26,.7)),((-.26,.3),(-.26,.7))];K=g.random((97,len(S_)))<.42;K[:,0]|=~K[:,5:].any(1);k=K[(i%97).astype(int)];d=np.full(u.shape,9.)
 for j,(a,b) in enumerate(S_):e=np.array(b)-a;t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1);d=np.where(k[...,j],np.minimum(d,np.hypot(x-a[0]-t*e[0],y-a[1]-t*e[1])),d)
 return step(w-d,-.02,.03).astype('f')
def scaled(u,v,pitch,h):
 "Overlapping scales, points towards +v."
 H=0*u;u,v=u/pitch,v/pitch
 for k in(0,1):j=np.floor(v)-k;y=v-j;x=(u+.5*(j%2))%1-.5;H=np.where((np.abs(x)<.5)&(np.hypot(x/.56,np.maximum(y-.55,0)/.85)<1),.25+.75*(y/1.4)*(1-1.2*x*x),H)
 return h*H.astype('f')
def flow(p,D,pitch,h,wob=.4,seed=0):
 "Sinews: ridges that run along the outline, broken and joined like grown horn."
 a=look_up(table(61+seed,256,256,9.,9.),p.x*120/pitch/8,p.y*120/pitch/8);b=look_up(table(62+seed,256,256,5.,5.),p.x*90/pitch/8,p.y*90/pitch/8);f=D/pitch+wob*.45*a;return h*np.abs(np.sin(np.pi*f))**.8*(.78+.22*b)
def relief(p,D,o):
 "o = (kind, pitch, height[, dict(y=(y0,y1), d=(from, to) mm from the outline, turn=1 runs across, x=half width)])"
 k,pt,h=o[:3];e=o[3] if len(o)>3 else {};s=np.where(np.abs(p.N[...,2])>.45,p.x,p.x*.3+p.z*1.0);u,v=(p.y,s) if e.get('turn') else (s,p.y);v=v+e.get('at',0);u=u+(.5*pt if k in('scroll',) else 0)
 H={'scroll':lambda:filig(u,v,pt,h),'knot':lambda:knotw(u,v+.5*pt,pt,h),'flow':lambda:flow(p,D,pt,h,e.get('wob',.4),e.get('seed',0)),'scale':lambda:scaled(u,v,pt,h),'rib':lambda:h*np.sqrt(np.abs(np.sin(np.pi*v/pt))),'line':lambda:h*np.exp(-((D-pt)/.7)**2),'cell':lambda:h*sat(cells(u,v,pt,e.get('seed',0))[0]*3.5),'bead':lambda:h*np.sqrt(np.clip(1-(((u/pt)%1-.5)**2+((v/pt)%1-.5)**2)*5,0,1)),'rune':lambda:-h*runes(u,v,pt,e.get('seed',0)),'weave':lambda:h*np.abs(np.sin(np.pi*(u+v)/pt)*np.sin(np.pi*(u-v)/pt))**.5}[k]().astype('f');g=np.ones(p.shape,'f')
 if 'y' in e:g*=step(p.y,e['y'][0]-.4,e['y'][0]+.4)*step(-p.y,-e['y'][1]-.4,-e['y'][1]+.4)
 if 'd' in e:g*=step(D,e['d'][0]-.4,e['d'][0]+.4)*(step(-D,-e['d'][1]-.4,-e['d'][1]+.4) if len(e['d'])>1 else 1)
 if 'x' in e:g*=step(e['x']-np.abs(p.x),-.4,.4)
 return H*g,g
def like_(like,k,ro,sat_=.8):
 "A tone taken from the original: its mean colour under this texture ('tex' or ('tex', box)); k makes up for what wear and hollows darken."
 import sil;a=(like,) if isinstance(like,str) else tuple(like);t=sil.tone(Path.cwd().name,*a);t=(t.mean()+(t-t.mean())*sat_)*k;n_=f'_{like}{k}';IRON[n_]=(tuple(t),ro);return n_
def panel(p,c,r,m,H,g,o):
 "Coloured field inside the mask g: o = dict(kind, lo, hi, pitch, metal, h): cell = dark lumps with coloured seams (glow of veins painted, not lit), scroll/rune/knot = lines on a ground, plain."
 k=o.get('kind','cell');lo,hi=lin(o['lo']),lin(o['hi']);pt=o.get('pitch',8.);u=p.x if np.abs(p.N[...,2])[p.on].mean()>.3 else p.x+p.z
 if k=='cell':d,n_=cells(u,p.y*o.get('long',.6),pt,o.get('seed',0));t=sat(1-d*o.get('seam',3.2))**1.3*(.55+.6*n_);hh=-o.get('h',.6)*sat(1-d*4)
 elif k=='inv':d,n_=cells(u,p.y*o.get('long',.6),pt,o.get('seed',0));t=sat(d*2.6-.1)*(.12+1.0*n_**1.4);hh=o.get('h',.6)*sat(d*4)
 elif k=='scroll':a=filig(u+.5*pt,p.y,pt,1.);t=sat(a*1.3);hh=a*o.get('h',.7)
 elif k=='knot':a=knotw(p.y,u+.5*pt,pt,1.);t=sat(a*1.3);hh=a*o.get('h',.7)
 elif k=='rune':a0,a1=o.get('y',(0,pt));q_=(a1-a0)/max(1,round((a1-a0)/pt));a=runes(u-o.get('cx',0.),p.y-a0,q_,o.get('seed',0))*step(np.minimum(p.y-a0,a1-p.y),-.2,.3);t=a;hh=-a*o.get('h',.5)
 else:t=.5+.25*look_up(table(63,256,256,9.,20.),u*4,p.y*2);hh=0*t
 q=(lo+(hi-lo)*t[...,None])*(1+.06*n(p.S('Metal041A','Roughness',4,13)))[...,None];c=mix(c,g,q);mt=o.get('metal',.2);rr=o.get('rough',.36);return c,r+(rr-r)*g,m+(mt-m)*g,H+hh*g
def lance(p,X,y0,y1,hw,frac,point=.35):
 "Mask on a blade: a strip between y0 and y1 that ends in a point."
 L_=y1-y0;t=(p.y-y0)/L_;wd=hw*frac*np.sqrt(np.clip((1-t)/point,0,1));return step(wd-np.abs(X),-.35,.35)*step(p.y,y0-.4,y0+.4)*step(y1-p.y,-.2,.2)
def steel(p,w,like=None,deco=(),gain=1.05,**k):
 "blade() with the edge found by itself, the original's colour, and drawn work: deco = dicts (kind, y=(from, to), frac = part of the half width, lo, hi, pitch); kind line = an inlaid line of half width hw."
 if like:k['tone']=like_(like,gain,IRON[k.get('tone','grey')][1])
 c,r,m,h,sl=blade(p,w,**k)[:5];E,X,hw=edge_of(p,k.get('rows',()));H=0*r
 for o in deco:
  y0,y1=o['y'];x0=o.get('x',0.)
  if o['kind']=='line':d=np.abs(X-x0*hw);tp=o['hw']*np.sqrt(np.clip((y1-p.y)/o.get('run',60.),0,1));g=step(tp-d,-.3,.3)*step(p.y,y0-.4,y0+.4);H=H-o.get('h',.5)*g;c=mix(c,g,lin(o['hi'])*(1+.10*look_up(table(64,64,512,3.,.1),p.y*1.5,0*p.y))[...,None]);r=r+(.34-r)*g;m=m+(o.get('metal',.6)-m)*g;gg=np.exp(-((d-tp-.7)/.6)**2)*step(p.y,y0,y0+1)*step(y1-p.y,0,2);c=c*(1-.35*gg)[...,None]
  else:
   g=lance(p,X-x0*hw,y0,y1,hw,o.get('frac',.5),o.get('point',.35));b=cv.GaussianBlur(g.astype('f'),(0,0),max(1.,.9*p.s));lip=4*b*(1-b);c=c*(1-.40*lip)[...,None];H=H-.5*g;c,r,m,H=panel(p,c,r,m,H,g,o)
 return c,r,m,h,sl+rel(p,H)
def cast(p,w,tone='daedric',like=None,gain=1.25,rust=.04,orn=(),rim=(2.2,.35),field=(),stain=.8,rough=None,hz_=1.,deepc=(8,7,7)):
 "Cast or grown metal: any relief stands bright over blackened hollows; rim = width and gain of the worn edge; field = coloured panels, dicts as for panel() with d = distance from the outline and y range."
 tone=like_(like,gain,IRON[tone][1]) if like else tone;q=soil(p);base,ro=IRON[tone];ro=rough or ro;D=depthmap(p);f=n(p.S('Metal041A','Roughness',4,13));hz=n(p.S('Metal055A','Color',2.2,12));H=0*p.x;low=0*p.x;top=0*p.x
 for o in orn:h_,g=relief(p,D,o);H=H+h_;z=h_/max(1e-6,abs(o[2]));b=z-cv.GaussianBlur(z,(0,0),max(1.,o[1]*.22*p.s));low=np.maximum(low,sat(-b*1.7)*g);top=np.maximum(top,sat(b*1.6)*g)
 c=lin(base)*np.clip(1+hz_*(.10*hz+.05*f)+.06*q.cloud,.5,1.45)[...,None];m=np.full(p.shape,.94,'f');r=ro+.05*f+.04*hz;hol=sat((.95*low+.5*p.crease+.8*sat(.75-p.ao)+.08*q.cloud)*stain*1.2);c=c*(1-.78*hol)[...,None]+lin(deepc)*hol[...,None];r=r+.28*hol;m=m*(1-.35*hol);wr=np.exp(-(D/rim[0])**2)*(.6+.3*q.cloud) if rim else 0*r;ru_=sat(p.crest*(.5+.4*q.cloud)+.55*top);c=c*(1+.42*ru_+(rim or (0,0))[1]*2*wr)[...,None];r=r-.07*ru_
 sp=p.S('Metal053C','Rust',2.6,13);ru=step(sp*(.35+sat(.3+.7*p.crease+.3*q.cloud)*rust),.22,.6)*sat(1.3*rust);c=mix(c,.85*ru,lin((70,43,26)));r=r+(.84-r)*.8*ru;m=m*(1-.85*ru)
 for o in field:
  g=step(D,o.get('d',4.)-.4,o.get('d',4.)+.4)*(step(o['dmax']-D,-.4,.4) if 'dmax' in o else 1)
  if 'y' in o:g=g*step(p.y,o['y'][0]-.4,o['y'][0]+.4)*step(o['y'][1]-p.y,-.4,.4)
  if 'x' in o:g=g*step(o['x']-np.abs(p.x),-.4,.4)
  if 'x0' in o:g=g*step(np.abs(p.x)-o['x0'],-.4,.4)
  b=cv.GaussianBlur(g.astype('f'),(0,0),max(1.,.9*p.s));c=c*(1-.45*4*b*(1-b)*(1-g))[...,None];H=H*(1-g)-.6*g;c,r,m,H=panel(p,c,r,m,H,g,o)
 return clean(p,q,c,r,m,.5+.01*f,rel(p,H)+p.slope('Metal041A',3.,2.,12),grime=(30,27,24))
def jewel(p,w,lo=(40,4,4),hi=(190,26,20),rim=(255,150,130)):
 "Polished stone: deep in the middle, a lighter crescent low, hairline flaws."
 q=soil(p);V=look_up(table(32,256,256,2.2,9.),p.x*5+p.y,p.y*2.1);t=sat(.40+.35*(p.N[...,0]*.5-p.N[...,1]*.6)+.14*V+.1*q.cloud);c=lin(lo)+(lin(hi)-lin(lo))*t[...,None];c=mix(c,.4*sat(p.crest)+.25*sat(-p.N[...,1]-.45),lin(rim));return clean(p,q,c,.09+.05*q.film,0*t,.5+0*t,np.zeros(p.shape+(2,),'f'),grime=(20,14,12))
def bound(p,w,like=None,gain=1.2,**k):
 "grip() in the original's mean colour."
 if like:k['tone']=IRON[like_(like,gain,.5,1.)][0]
 return grip(p,w,**k)
# -- turned things: colour along the outline from the original, patterns drawn anew ---------------------
def tint_(p,i=0,wob=0.,sat_=1.,gain=1.,soft=1.,k=None):
 "The original's mean colour at the same place of the outline (outside and inside apart); wob mm lets its bands wander."
 import chain;from scipy.spatial import cKDTree;k=k or Path.cwd().name;a=chain.comps(k)[i];X,D,C=chain.tint(k,i);S_=max(np.ptp(X[:,1]),X[:,0].max());b=max(1.5,.012*S_)*soft;F=np.concatenate([X,D*.12*S_],1);q=np.round(F/(b,b,.05*S_,.05*S_)).astype(int);_,j,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();cnt=np.bincount(inv);M=np.stack([np.bincount(inv,C[:,t])/cnt for t in range(3)],1);G=np.stack([np.bincount(inv,F[:,t])/cnt for t in range(4)],1)
 x,y=p.x-a['c'][0],(p.y-a['c'][1])*a['sq'];r=np.hypot(x,y);A=np.arctan2(y,x);nr=(p.N[...,0]*x+p.N[...,1]*y)/np.maximum(r,1);z=p.z+wob*(np.sin(3*A+1+p.z/60)+.6*np.sin(5*A+2-p.z/45)+.35*np.sin(11*A+.4+p.z/25))
 d,w=cKDTree(G).query(np.stack([r,z,nr*.12*S_,p.N[...,2]*.12*S_],-1).reshape(-1,4),k=min(5,len(G)));w=w.reshape(len(d),-1);d=1/(d.reshape(w.shape)+.3*b)**2;T=((M[w]*d[...,None]).sum(1)/d.sum(1)[:,None]).reshape(p.shape+(3,)).astype('f');m=T.mean(2,keepdims=True);return (m+(T-m)*sat_)*gain
def ell(x,y,cx,cy,a,b,t=0.,s=.03):
 c,s_=np.cos(t),np.sin(t);X,Y=x-cx,y-cy;return step(1-np.hypot((X*c+Y*s_)/a,(-X*s_+Y*c)/b),-s/min(a,b)*.5,s/min(a,b)*.5)
def seg(x,y,a,b,w):
 a,b=np.array(a),np.array(b);e=b-a;t=np.clip(((x-a[0])*e[0]+(y-a[1])*e[1])/(e@e),0,1);return step(w-np.hypot(x-a[0]-t*e[0],y-a[1]-t*e[1]),-.015,.015)
def curl_(x,y,cx,cy,r,turn=1,w=.2):
 "Spiral of two turns with a round eye."
 X,Y=(x-cx)*turn,y-cy;R=np.hypot(X,Y);A=np.arctan2(Y,X)/(2*np.pi);return np.exp(-(((R/(r*.5)-A)%1-.5)/w)**2)*step(r-R,-.02,.04)
def motif(p,o,ctr=(0,0),sq=1.):
 "One pattern repeated round the axis: returns colour mask, relief (-1..1), zone. o: kind, z or r = (from, to), n = how often, side 'o' (outside), 'i' (inside), 't' (top) or ''."
 K=o['kind'];x,y=p.x-ctr[0],(p.y-ctr[1])*sq;R=np.hypot(x,y);A=(np.arctan2(y,x)/(2*np.pi)+o.get('turn',0))%1;nr=(p.N[...,0]*x+p.N[...,1]*y)/np.maximum(R,1);nz=p.N[...,2];s=o.get('side','o' if 'z' in o else 't');g={'o':(nr>-.05)|(nz<-.5),'i':(nr<-.05)|(nz>.6),'t':nz>.15,'b':nz<-.15,'':nz>-9}[s].astype('f');q,(a,b)=(p.z,o['z']) if 'z' in o else (R,o['r']);e=min(1.2,.04*(b-a));g=g*step(q,a-e,a+e)*step(-q,-b-e,-b+e);v=np.clip((q-a)/(b-a),0,1);n_=o.get('n',8);H=o.get('len',b-a);Rm=np.maximum(R,1.)
 if 'swirl' in o:A=A+o['swirl']*v/n_
 i=np.floor(A*n_);u=A*n_-i-.5;U=2*u;Y=2*v-1;X=u*2*np.pi*Rm/n_/(H/2);pt=o.get('pitch',12.);C=2*np.pi*max(1.,o.get('rad') or (float(np.median(R[g>.5])) if (g>.5).any() else 1.));per=lambda pp:max(1,round(C/pp))*pp/C;uu=A*C*per(pt);vv=(v)*H;h=None
 if K=='flute':h=np.abs(np.cos(np.pi*u))**.6-.5;m=step(.3-h-.5,.0,.45)
 elif K=='rib':h=.8*np.exp(-(U/.32)**2);m=h
 elif K=='stripe':m=step(o.get('w',.5)-np.abs(U),-.06,.06)
 elif K=='arch':t=1-v;f=.10+.72*t**1.6;m=np.exp(-((np.abs(U)-f)/(.10+.10*t))**2)*step(v,0,.06)*step(1-v,0,.12);h=-m
 elif K=='petal':f=.92*np.clip(np.sin(np.pi*np.clip(v,0,1)**o.get('pw',.75)),0,1)**.7;d=f-np.abs(U);m=step(d,-.02,.10);h=m*(1-.5*np.exp(-(U/.12)**2))*sat(d*2.5)**.5;m=m*(1-.75*np.exp(-((d-.10)/.05)**2))*(1-.5*np.exp(-(U/.05)**2)*(v<.8))
 elif K=='leaf':f=.75*np.clip(np.sin(np.pi*v**.8),0,1)**.8*(1+.12*np.sin(v*28));d=f-np.abs(U);m=step(d,0,.08);w_=np.abs(((v*7-np.abs(U)*1.6)%1)-.5);h=m*(.4+.6*sat(w_*4)-.6*np.exp(-(U/.07)**2));m=m*(1-.45*sat(1-w_*5))
 elif K=='line':m=np.ones(p.shape,'f');h=m
 elif K=='bug':
  x_=np.abs(X);y_=Y;m=np.maximum.reduce([ell(x_,y_,0,-.02,.20,.44),ell(x_,y_,0,.54,.17,.13),ell(x_,y_,.33,.02,.12,.38,.25)*(1-ell(x_,y_,.33,.02,.06,.28,.25)),seg(x_,y_,(.1,.25),(.42,.48),.055),seg(x_,y_,(.42,.48),(.36,.72),.045),seg(x_,y_,(.1,.02),(.55,.10),.055),seg(x_,y_,(.55,.10),(.64,-.18),.045),seg(x_,y_,(.1,-.2),(.46,-.36),.055),seg(x_,y_,(.46,-.36),(.40,-.68),.045),seg(x_,y_,(.05,.62),(.20,.90),.025),curl_(x_,y_,.27,.84,.12),curl_(x_,y_,.22,-.74,.16),seg(x_,y_,(0,-.4),(0,-.95),.04),ell(x_,y_,.56,.78,.07,.13,-.5),ell(x_,y_,.60,-.62,.08,.16,.5),ell(x_,y_,0,.80,.06,.10)]);m=m*(1-.8*step(.018-np.abs(X),-.01,.01)*(Y>-.4)*(Y<.38))*(1-.7*step(.02-np.abs(((Y+.02)*7)%1-.5)*.14,-.005,.01)*ell(x_,y_,0,-.02,.18,.40));h=m
  sd=2*np.pi*Rm/n_/H;xe=sd-np.abs(X);m=np.maximum(m,np.maximum(ell(xe,np.abs(Y),0,.0,.11,.24),np.maximum(curl_(xe,np.abs(Y),.12,.42,.14),ell(xe,np.abs(Y),.05,.70,.05,.13,.4))))
 elif K=='bloom':
  t=np.arctan2(Y,X);R_=np.hypot(X,Y);k5=o.get('k5',5);f=np.abs(np.cos(k5/2*(t-np.pi/2)));e_=.62*(.50+.50*f**.7);pe=step(e_-R_,-.03,.05);h=pe*(.35+.65*np.sin(np.clip(R_/np.maximum(e_,.05),0,1)*np.pi)**.7)*(1-.75*np.exp(-(np.abs(np.sin(k5/2*(t-np.pi/2)))-1)**2/.004)*(R_>.12))*(1-.35*np.exp(-(np.abs(np.sin(k5/2*(t-np.pi/2)))/.10)**2));h=np.where(R_<.13,.9*np.sqrt(np.clip(1-(R_/.14)**2,0,1)),h);x_=np.abs(X);L_=np.zeros(p.shape,'f')
  for cx,cy,aa,bb,t_ in((.70,.60,.12,.27,-.9),(.70,-.60,.12,.27,.9),(.16,.84,.08,.17,-.5),(.16,-.84,.08,.17,.5)):L_=np.maximum(L_,ell(x_,Y,cx,cy,aa,bb,t_))
  h=np.maximum(h,.7*L_);m=np.maximum(pe*(.45+.55*h),.7*L_)
 elif K=='vine':h=filig(uu,vv+.0*pt,pt,1.);m=step(h,.35,.7)
 elif K=='lozenge':d=1-np.abs((A*C*per(pt)/pt)%1-.5)*2-np.abs(Y);m=step(d,0,.12);h=sat(d*1.4)
 elif K=='bead':d=np.hypot((uu/pt)%1-.5,Y*H/2/pt);h=np.sqrt(np.clip(1-(d/.42)**2,0,1));m=step(h,.1,.4)
 elif K=='scale':h=scaled(uu,vv,pt,1.);m=1-sat(h*1.6-.2)
 elif K=='cell':
  d,nn=cells(np.cos(A*2*np.pi)*C/6.28*1.0+vv*.15,np.sin(A*2*np.pi)*C/6.28+vv*.9,pt,o.get('seed',0));m=step(.07-d,-.03,.05);h=-m
 elif K=='mottle':f=sum(np.sin(a_*p.x/pt+b_*p.y/pt+c_*p.z/pt+d_) for a_,b_,c_,d_ in np.random.default_rng(o.get('seed',0)).normal(0,1.6,(9,4)))/3;m=step(f,o.get('at',.1),o.get('at',.1)+.7)
 elif K=='quatre':t=np.arctan2(y,x);rr=v;f=lambda a_,b_,k_,w_,ph=0:np.exp(-((rr-(a_+b_*np.cos(k_*t+ph)))/w_)**2);m=np.maximum.reduce([f(.62,.16,4,.035),f(.40,.10,4,.03,np.pi),f(.80,.05,8,.03),step(.10-rr,-.02,.02),step(.055-np.hypot(rr-.62,((A*4)%1-.5)*rr*1.57),-.02,.02),step(.05-np.hypot(rr-.80,((A*8+.5)%1-.5)*rr*.785),-.02,.02)]);h=m
 elif K=='panel':d=np.minimum(.86-np.abs(U),.88-np.abs(Y));m=np.exp(-((d-.03)/.07)**2);h=m
 elif K=='curl':sg=np.where(i%2>0,1.,-1.);m=np.maximum(curl_(X,Y*sg,0,0,.86),0);h=m
 elif K=='script':f=n(p.S('SurfaceImperfections008',k=6,i=77));t=A*C/pt;j=np.floor(t);w_=np.random.default_rng(5).uniform(.35,1,97)[(j%97).astype(int)];ph=np.random.default_rng(6).uniform(0,6.3,97)[(j%97).astype(int)];m=np.exp(-((Y*1.7-.8*w_*np.sin((t-j)*2*np.pi+ph))/.32)**2)*step(w_,.45,.6)*(np.abs((t-j)-.5)<.43)
 elif K=='wave':m=np.exp(-((Y-.55*np.sin(2*np.pi*u))/.22)**2);h=m
 elif K=='dot':d=np.hypot(X,Y);m=step(.5-d,-.08,.08);h=m
 elif K=='key':q=lambda x0,x1,y0,y1:((U>x0)&(U<x1)&(Y>y0)&(Y<y1)).astype('f');m=np.maximum.reduce([q(-1,1,.72,1),q(-1,1,-1,-.72),q(-.8,-.55,-.72,.35),q(-.55,.3,.1,.35),q(.05,.3,-.4,.35),q(.6,.85,-.35,.72)]);m=cv.GaussianBlur(m,(0,0),.8);h=-m
 elif K=='fur':t=A*C;h=np.sin(2*np.pi*(vv+o.get('amp',.35)*H*np.abs(np.sin(np.pi*A*n_))**1.5)/pt);m=sat(.5+.7*h)
 if h is None:h=m*0
 return m.astype('f')*g,h.astype('f')*g,g
def pot(p,w,base='clay',i=0,wob=0.,motifs=(),gain=1.,sat_=1.,model=None,label=None,rough=None,soft=1.,mm=5.,tone=None,liner=None,**kw):
 "Turned vessel: base finish (clay, glass, iron, wood) in the original's colours along its outline, with patterns: dicts kind, z or r, n, col, k (strength of the colour), h (relief mm), bg (ground), see motif()."
 import chain;T=tint_(p,i,wob,sat_,gain,soft,model) if tone is None else np.ones(p.shape+(1,),'f')*lin(tone);a=chain.comps(model or Path.cwd().name)[i];H=np.zeros(p.shape,'f')
 for o in motifs:
  M,h,g=motif(p,o,a['c'],a['sq'])
  if 'bg' in o:T=mix(T,g*o.get('bgk',.8),o['bg'])
  if 'col' in o:T=mix(T,M*o.get('k',.8),o['col'])
  if 'dim' in o:T=T*(1-o['dim']*M)[...,None]
  H+=o.get('h',0.)*h
 if liner:x,y=p.x-a['c'][0],p.y-a['c'][1];r=np.hypot(x,y);g=(((p.N[...,0]*x+p.N[...,1]*y)<-.02*np.maximum(r,1))|((p.N[...,2]>.5)&(p.z<liner[1]))).astype('f')*step(liner[1]-p.z,-1,1);T=mix(T,g*(liner[2] if len(liner)>2 else 1.),liner[0])
 if base=='clay':v=clay(p,w,tone=T,dark_=T*kw.pop('deep',.5),rough=rough or .78,**kw)
 elif base=='glass':GLASS['_p']=(T*.42,T*1.75);v=glass(p,w,tone='_p',**kw)
 elif base=='wood':WOOD['_p']=(T*.45,T*1.5);v=wood(p,w,tone='_p',**kw)
 elif base=='silver':v=silver_(p,T,rough or .22)
 else:IRON['_p']=(T,rough or .36);v=iron(p,w,tone='_p',**kw)
 c,r,m,h,sl=v;D=deep(p,H,mm);c=c*(1+.32*sat(D/.9)-.5*sat(-D/.9))[...,None];sl=sl+rel(p,H);h=h+.06*np.clip(D,-1,1)
 if label:
  z0,z1=label[:2];A=np.arctan2(p.y,p.x);e=.9*np.sin(9*A+1)+.7*np.sin(23*A)+.5*np.sin(41*A+2);g=step(p.z,z0+e-.4,z0+e+.4)*step(-p.z,-z1-e-.4,-z1-e+.4);q=soil(p);L=lin(label[2] if len(label)>2 else (158,142,84))*(1+.10*q.cloud+.05*n(p.S('Clay004','Color',5.,61)))[...,None];hh=z1-z0
  for a_,b_,pt in((.52,.84,hh*.22),(.18,.42,hh*.13)):M,_,_=motif(p,dict(kind='script',z=(z0+a_*hh,z0+b_*hh),pitch=pt,side='o'));L=mix(L,.72*M,(52,40,22))
  for a_ in(.07,.93):L=mix(L,.6*np.exp(-((p.z-z0-a_*hh)/(.018*hh))**2),(110,72,30))
  L=L*(1-.30*sat(q.film*.5+.6*sat(q.cloud-.4)))[...,None];c=c*(1-g[...,None])+L*g[...,None];r=r*(1-g)+.86*g;m=m*(1-g);sl=sl*(1-.6*g[...,None])+rel(p,.35*g)
 return c,r,m,h,sl
IRON.update(moss2=((50,53,43),.48),brown2=((92,81,66),.34),silver2=((128,127,122),.27),spear=((104,104,98),.36),warm2=((172,158,142),.32));WOOD.update(weath2=((48,34,18),(150,108,62)))
# -- tableware: patterns seen from above, more kinds for motif(); 'c' in o moves the middle of the pattern ---
def motif(p,o,ctr=(0,0),sq=1.,_o=motif):
 "As before, with: blossom (n flowers strewn between two radii, size s; eye=1 only their hearts), ogee (one lobed line, k lobes, pw their shape), star (n straight lines round the middle), weave (plaited squares), niche (round-topped sunk field), chev (rows of folded lines), claws (T-shaped cuts in rows)."
 ctr=o.get('c',ctr);sq=1. if 'c' in o else sq;K=o['kind']
 if K not in('blossom','ogee','star','weave','niche','chev','claws'):return _o(p,o,ctr,sq)
 g=_o(p,dict(o,kind='line'),ctr,sq)[2];x,y=p.x-ctr[0],(p.y-ctr[1])*sq;R=np.hypot(x,y);A=(np.arctan2(y,x)/(2*np.pi)+o.get('turn',0))%1;q,(a,b)=(p.z,o['z']) if 'z' in o else (R,o['r']);v=np.clip((q-a)/(b-a),0,1);N_=o.get('n',8);w=o.get('w',2.);h=None
 if K=='blossom':
  g_=np.random.default_rng(o.get('seed',0));s=o.get('s',12.);m=np.zeros(p.shape,'f');h=m.copy()
  for i in range(N_):
   t=(i+.5*g_.uniform(-.5,.5))/N_*2*np.pi+o.get('turn',0);rr=a+s*.7+(b-a-1.4*s)*(i%2 if o.get('alt') else g_.uniform(0,1)) if b-a>1.4*s else (a+b)/2;ss=s*g_.uniform(.75,1.1);cx,cy=(rr*np.cos(t),rr*np.sin(t)) if N_>1 else (0,0);X,Y=(x-cx)/ss,(y-cy)/ss;d=np.hypot(X,Y);f=np.arctan2(Y,X)+g_.uniform(0,6);k=o.get('k5',5);e=.62+.36*np.abs(np.cos(k/2*f))**.7;f_=step(e-d,-.04,.08) if not o.get('eye') else step(.27-d,-.05,.05);m=np.maximum(m,f_*(1-(0 if o.get('eye') else .55)*np.exp(-(np.abs(np.sin(k/2*f))/.93)**24)*(d>.25)));h=np.maximum(h,f_*np.clip(1-d*d*.6,0,1))
 elif K=='ogee':k=o.get('k5',8);f=a+(b-a)*np.abs(np.cos(np.pi*A*k))**o.get('pw',.6);m=np.exp(-((R-f)/w)**2);g=1.;h=m
 elif K=='star':
  d=np.full(p.shape,99.,'f');r0=a
  for i in range(N_):t=2*np.pi*(i/N_+o.get('turn',0));d=np.minimum(d,np.abs(x*np.cos(t)+y*np.sin(t)-r0))
  g=step(b-R,-1,1);m=np.exp(-(d/w)**2)*g;h=m
 elif K=='weave':
  t=o.get('turn',.05)*2*np.pi;pt=o.get('pitch',18.);u=(x*np.cos(t)+y*np.sin(t))/pt;u2=(-x*np.sin(t)+y*np.cos(t))/pt;i=np.floor(u)+np.floor(u2);fu,fv=u%1-.5,u2%1-.5;al=np.where(i%2>0,fu,fv);ac=np.where(i%2>0,fv,fu);h=np.cos(np.pi*al)**.5*np.clip(1-(np.abs(ac)/.48)**6,0,1);m=step(.55-h,0,.4);h=h+.15*np.cos(ac*6*np.pi)*(h>.5)
 elif K=='niche':
  H=b-a;U=((A*N_)%1-.5)*2*np.pi*float(np.median(R[g>.5]) if (g>.5).any() else 1.)/N_;hw=o.get('hw',.36)*2*np.pi*float(np.median(R[g>.5]) if (g>.5).any() else 1.)/N_;Z=q-a;d=np.where(Z<H-hw,hw-np.abs(U),hw-np.hypot(U,Z-(H-hw)));d=np.minimum(d,Z);h=-step(d,-w*.4,w*.8);m=np.exp(-((d+.1*w)/(.36*w))**2)
 else:
  pt=o.get('pitch',12.);C=2*np.pi*max(1.,float(np.median(R[g>.5])) if (g>.5).any() else 1.);hh=(b-a)/max(1,round((b-a)/pt/.9));k=np.floor((q-a)/hh);n_=max(1,round(C/pt));u=(A*n_+.5*(k%2))%1-.5;y_=((q-a)/hh)%1-.5
  if K=='chev':m=np.exp(-((y_-(.5-2*np.abs(u))*.55)/.16)**2);h=m
  else:b_=lambda x0,x1,y0,y1:((u>x0)&(u<x1)&(y_>y0)&(y_<y1)).astype('f');m=cv.GaussianBlur(np.maximum.reduce([b_(-.34,.34,.18,.36),b_(-.09,.09,-.32,.3),b_(-.36,-.22,-.12,.3),b_(.22,.36,-.12,.3)]),(0,0),max(.8,.035*hh*p.s));h=-m
 return (m*g).astype('f'),(h*g).astype('f'),g*np.ones(p.shape,'f')
def shellbowl(p,w,under=(60,84,100),vein=(150,122,78),pitch=170.,k=.55,seed=3,gain=1.):
 "Half of a great insect's shell used as a dish: dark plates with pale seams inside, a sheen of colour and growth lines outside."
 T=tint_(p,0,0,.9,gain,2.5);q=soil(p);out=step(-p.N[...,2],-.12,.12);wx,wy=18*np.sin(p.y/70+1),18*np.sin(p.x/90);d,i=cells((p.x+wx)*.62,p.y+wy,pitch,seed);t=(i%1.0) if np.asarray(i).dtype.kind=='f' else ((np.asarray(i)*37)%11)/11.
 a=np.hypot(p.x/720,p.y/395);gr=np.sin(a*46+1.4*np.sin(p.x/110)+.8*q.cloud);rad=np.sin(np.arctan2(p.y*1.8,p.x)*26);c=T*(.80+.35*t+.10*gr+.05*rad)[...,None];s1=np.exp(-((d-.018)/.014)**2);s2=np.exp(-((d-.062)/.012)**2)*.5;c=mix(c,k*(s1+s2)*(1-out*.7),lin(vein));c=mix(c,.7*np.exp(-(d/.010)**2),(24,20,14));c=mix(c,out*.55*sat(.6+.3*gr+.2*q.cloud),lin(under));e=step(p.z,62,92);c=mix(c,.45*e*sat(.6+.4*q.cloud),lin(vein)*.9);H=2.2*step(d,0,.10)+.5*gr*out+.4*rad*out;r=.36+.07*q.film+.1*q.cloud*.5-.05*out
 return dirt(p,q,c,r,0*r,.5+.02*H,rel(p,H),grime=(40,34,24))
IRON.update(_tri=((72,74,70),.42))
IRON.update(brown3=((118,102,80),.34))
def silver_(p,T,ro=.22):
 "Polished silver: clean and bright, fine scratches, black only in the grooves."
 q=soil(p);fine=n(p.S('Metal041A','Roughness',4,13));low=sat(.7*p.crease+1.1*sat(.78-p.ao));film=sat(q.film-.55)*.5;c=T*(1+.025*fine+.03*q.cloud)[...,None]*(1+.10*sat(p.crest))[...,None];c=c*(1-.55*low-.10*film)[...,None];r=ro+.03*fine+.30*low+.10*film
 return c,r,np.full(p.shape,.97,'f')-.25*low,.5+.01*fine,rel(p,.04*fine)
# -- candles and lamps --------------------------------------------------------------------------------------
IRON.update(rusty3=((62,56,45),.52),strip3=((84,81,71),.50),pewt4=((70,73,70),.40),pewt3=((104,110,112),.34),brasso=((122,108,52),.36))
def scrollwall(p,w,lo=(26,18,16),hi=(118,38,34),pitch=30.,h=1.4,z=(0,1),half=(1,1),rim=.10,turn=.3):
 "Flat or sloping square walls with a carved scroll field in a second colour: half = half width at z[0] and z[1], rim = plain border as part of it."
 z=z or (float(p.z[p.on].min())+2,float(p.z[p.on].max())-2);q=soil(p);X=np.abs(p.N[...,0])>np.abs(p.N[...,1]);u=np.where(X,p.y*np.sign(p.N[...,0]),-p.x*np.sign(p.N[...,1]));t=np.clip((p.z-z[0])/(z[1]-z[0]),0,1);W_=half[0]+(half[1]-half[0])*t;e=np.minimum(W_*(1-rim)-np.abs(u),np.minimum(p.z-z[0],z[1]-p.z)-W_*rim);g=step(e,0,1.5);F=np.maximum(filig(np.abs(u)+turn*pitch,p.z-z[0],pitch,1.),filig(p.z-z[0]+.4*pitch,np.abs(u)*1.0,pitch*.62,.8));H=h*F*g+h*.8*np.exp(-((e+1)/1.6)**2);m=step(H/h,.22,.6);c=mix(lin(lo)*(1+.15*q.cloud)[...,None]*np.ones(p.shape+(1,),'f'),m*.95,lin(hi)*1.);r=.58+.05*q.film-.10*m
 return dirt(p,q,c*(1+.10*n(p.S('Clay004','Color',5.,51)))[...,None],r,0*r,.5+.05*m,rel(p,H),grime=(30,24,20))
WOOD.update(sixth=((22,19,16),(74,68,60)),khaki=((62,57,48),(160,150,132)),shelf=((26,21,12),(82,68,44)))
# -- lamps -------------------------------------------------------------------------------------------
def lampion(p,w,tone=(206,156,112),red=(140,40,30),c=(0,0),n=4,ph=0.,z=(0,1),rim=15.,signs=0,streak=1.,gold=(190,142,70)):
 "Oiled paper on the n flat sides of a lantern round c (ph = direction of the first side): strong laid fibres, printed border, signs = height in mm of brushed signs in three columns."
 q=soil(p);x,y=p.x-c[0],p.y-c[1];s=2*np.pi/n;k=np.round((np.arctan2(y,x)-ph)/s);m=ph+k*s;u=y*np.cos(m)-x*np.sin(m);hw=(x*np.cos(m)+y*np.sin(m))*np.tan(np.pi/n);k=k%n
 L=look_up(table(81,512,256,34.,1.2),u*.9+k*61,p.z*1.25);L2=look_up(table(82,256,256,40.,2.6),u*1.2+k*37,p.z*1.5);st=look_up(table(73,64,256,5.,30.),u*.9+k*83,p.z*.6)
 c_=lin(tone)*np.clip(1+streak*(.10*L+.11*L2)+.05*q.cloud,.5,1.5)[...,None];c_=mix(c_,.5*step(L2+.4*L,1.0,1.9),np.minimum(lin(tone)*1.25+22,250));c_=mix(c_,.45*np.exp(-((st-1.1)/.35)**2)+.22*step(st,1.1,1.9),lin(red)*.55+lin(tone)*.35)
 ez=np.minimum(p.z-z[0]-4,z[1]-p.z-4);eu=hw-np.abs(u)-6;e=np.minimum(eu,ez);b=step(rim-e,-.6,.6);ln=np.exp(-((e-rim-4)/.9)**2);t=np.where(eu<ez,p.z,u);a=np.abs((t/rim)%1-.5)*rim;f=np.abs(e-rim/2);fig=step(.24*rim-(a+f),-.4,.4)*(1-step(.1*rim-(a+f),-.3,.3));worn=sat(.82+.14*q.cloud+.10*L)
 if signs:
  g=0*u;H_=signs
  for i,(o,sz) in enumerate(((-.42,.8),(.02,1.15),(.45,.85))):v=p.z-(z[0]+z[1])/2;g=np.maximum(g,runes(u-o*hw,v+H_*3+k*H_*2+i*H_*.37,H_*sz,seed=5+i,w=.125)*step(1.55*H_*(1.2 if i==1 else .95)-np.abs(v),-1,1))
  c_=mix(c_,.93*g*sat(.85+.25*L),(24,19,16))
 c_=mix(c_,.92*b*worn,lin(red)*(1+.10*L)[...,None]);c_=mix(c_,.75*fig*worn,lin(gold));c_=mix(c_,.7*ln*worn,lin(red));low=sat(.8*p.crease+.8*sat(.8-p.ao));c_=c_*(1-.30*low)[...,None];r=.70+.04*L-.06*b
 return dirt(p,q,c_,r,0*r,.5+.02*L,rel(p,.12*L+.35*L2),grime=(66,46,30))
def veined(p,w,lo=(60,110,190),hi=(130,200,225),seam=(22,22,26),pitch=24.,c=(0,0),r=120.,seed=4,wid=.13,rough=.34):
 "Bladder or insect skin stretched round an axis: coloured cells between dark raised veins, small cells inside large ones."
 q=soil(p);u=np.arctan2(p.y-c[1],p.x-c[0])*r;v=p.z;wob=look_up(table(91,256,256,9.,9.),u*.8,v*.8)*pitch*.10;d,i=cells(u+wob,v-wob,pitch,seed);d2,i2=cells(u-wob,v+wob,pitch*.46,seed+3);g=np.maximum(1-step(d,wid*.55,wid*1.25),.72*(1-step(d2,wid*.5,wid*1.4)))
 t=sat(.5+.55*(i-.5)+.45*(i2-.5)+.35*look_up(table(92,256,256,40.,40.),u,v));c_=mix(np.broadcast_to(lin(lo),p.shape+(3,)),t,lin(hi));c_=c_*(1+.16*sat(d*1.6)-.06)[...,None];c_=mix(c_,.9*g,lin(seam));low=sat(.8*p.crease+.8*sat(.8-p.ao));c_=c_*(1-.35*low)[...,None]
 return dirt(p,q,c_,rough+.18*g+.04*q.cloud,0*u,.5+.06*g,rel(p,.55*g+.5*sat(d*1.6)),grime=(40,32,24))
def hull(p,w,tone=(158,148,88),seam=(44,36,20),o=(0,60),pitch=30.,long_=2.6,rough=.36,seed=6):
 "Shell of a great insect: pale waxy fields, drawn out along lines that fan from the point o (x, z), between dark growth lines."
 q=soil(p);X,Z=p.x-o[0],p.z-o[1];D=np.hypot(X,np.hypot(Z,.6*p.y));A=np.arctan2(-Z+.55*np.abs(p.y),-X)*190;wob=look_up(table(93,256,256,22.,22.),p.x+p.y,p.z*1.3)*4
 f=look_up(table(94,256,256,7.,30.),A*.9,D*.8);j=np.abs(((A+wob+3*f)/(pitch*.42))%1-.5)*2;a=np.abs(((D+2.2*wob)/(pitch*long_)+.12*np.sin(A/21))%1-.5)*2;d,i=cells((D+2*wob)/long_*1.2,(A+2*wob),pitch,seed);front=step(D,250,330)
 g=np.maximum(np.maximum(step(j,.50-.16*f,1.02)*(1-.75*front),step(a,.80,.99)),(1-step(d,.05,.26))*(.45+.55*front));c_=lin(tone)*(1+.22*(i-.5)+.10*f+.08*q.cloud)[...,None];c_=mix(c_,.86*g,lin(seam));c_=mix(c_,.35*p.crest,lin(tone)*1.2+16);low=sat(.9*p.crease+.9*sat(.85-p.ao));c_=c_*(1-.4*low)[...,None]
 return dirt(p,q,c_,rough+.2*g+.04*q.cloud,0*D,.5-.08*g,rel(p,-.6*g),grime=(36,30,18))
def panes(p,w,tone=(150,110,70),dark_=(60,34,20),z=(0,1),lead=(40,38,34),seed=2):
 "Thick blown glass before a flame, painted solid: cloudy, with brown runs, darker at the foot."
 q=soil(p);u=np.arctan2(p.y-p.y.mean(),p.x-p.x[w>0].mean() if np.any(w>0) else p.x)*80;v=sat((p.z-z[0])/(z[1]-z[0]));a=look_up(table(95+seed,256,256,12.,44.),u*1.0,p.z*.8);b=look_up(table(96+seed,256,256,2.2,2.8),u*1.4,p.z*1.4)
 c_=lin(tone)*np.clip(1.06+.16*a+.05*b,.5,1.5)[...,None];c_=mix(c_,.55*step(a,.3,2.4),lin(dark_)*1.5);c_=mix(c_,.70*np.exp(-(v/.13)**2)+.35*np.exp(-((1-v)/.10)**2),lin(dark_));return dirt(p,q,c_,.16+.05*sat(b)+.04*q.cloud,0*v,.5+0*v,rel(p,.5*a+.10*b),grime=(50,38,26))
def chitinz(p,w,**k):
 "chitin() whose plates follow one another in height."
 import copy
 q=copy.copy(p);q.y,q.z=p.z,p.y;return chitin(q,w,axis='y',**k)
# -- tables, bars, looms -----------------------------------------------------------------------------
WOOD.update(cherry=((34,17,11),(118,64,44)),tabl2=((30,25,13),(98,84,50)),loomw=((30,20,12),(92,62,38)),spinw=((26,27,18),(98,96,70)),beam=((26,20,8),(84,66,32)))
def endgrain(p,w,tone='old',c=(0,0),ax='z',pitch=9.,seed=3,dark=.75,crack=1.,r0=None):
 "Sawn end of a log: year rings and drying cracks round c, seen along ax; only faces that look along ax, the rest is plain wood."
 cc,r,m,h,sl=wood(p,w,tone=tone);u,v,k={'z':(p.x,p.y,2),'y':(p.x,p.z,1),'x':(p.y,p.z,0)}[ax];on_=step(np.abs(p.N[...,k]),.72,.85)
 u=u-c[0];v=v-c[1];a=np.arctan2(v,u)/(2*np.pi);T=table(seed,256,256,5.,9.);R_=np.hypot(u,v)*(1+.05*look_up(T,a*256,0*a+9)+.03*look_up(T,u*.5+31,v*.5));f=R_/pitch;ring=.5+.5*np.cos(2*np.pi*f+.8*look_up(T,a*256,f*3));lo,hi=(np.array(x,'f') for x in WOOD[tone]);t=sat(.35+.45*ring+.10*look_up(T,u*3,v*3)-.25*np.exp(-(R_/(2.2*pitch))**2))
 q=np.random.default_rng(seed);C=0*t
 for i in range(5):
  s_=q.uniform(-.5,.5);d=(a-s_+.5)%1-.5;C=np.maximum(C,np.exp(-(d*2*np.pi*R_/(1.6+.012*R_))**2)*step(R_,q.uniform(0,40),60)*step(-R_,-q.uniform(.5,1.2)*(r0 or 200),-20))
 e=(lo+(hi-lo)*t[...,None])*(1-.7*crack*C)[...,None];return mix(cc,on_,e),r,m,h-.15*on_*crack*C,sl*(1-on_)[...,None]+rel(p,on_*(.5*ring-1.6*crack*C))
def fieldwood(p,w,F=(),pitch=62.,h=2.6,arc=None,ground=.5,lift=1.12,rim=9.,**k):
 "Wood with carved scroll fields: F = rows (s0,s1,z0,z1) in mm; s runs along the wall (mirrored at its middle), or round arc=(cx,cy,r,angle of the middle)."
 c,r,m,ht,sl=wood(p,w,**k)
 if arc:a=np.arctan2(p.y-arc[1],p.x-arc[0])-np.radians(arc[3]);s=((a+np.pi)%(2*np.pi)-np.pi)*arc[2];on_=1-step(np.abs(p.N[...,2]),.6,.75)
 else:X=np.abs(p.N[...,0])>np.abs(p.N[...,1]);s=np.where(X,p.y,p.x);on_=1-step(np.abs(p.N[...,2]),.6,.75)
 H=0*s;G=0*s
 for s0,s1,z0,z1 in F:
  e=np.minimum(np.minimum(s-s0,s1-s),np.minimum(p.z-z0,z1-p.z));g=step(e,0,1.5)*on_;mid=(s0+s1)/2;n_=max(1,round((z1-z0-2*rim)/pitch));P=(z1-z0-2*rim)/n_
  O=np.maximum(filig(np.abs(s-mid)+.32*P,p.z-z0-rim,P,1.),.8*filig(np.abs(s-mid)*1.+.9*P,p.z-z0-rim+.5*P,P*.55,.8) if n_>1 else 0*s)*step(e,rim*.8,rim*1.3);b=np.exp(-((e-rim*.45)/(rim*.28))**2);H=np.where(g>.5,np.maximum(O,b)*g-1.*g,H);G=np.maximum(G,g*(1-np.maximum(O,b)))
 c=c*(1-(1-ground)*G)[...,None]*(1+(lift-1)*sat((H>-.55)*1.*(G>0)))[...,None];return c,r+.08*G,m,ht+.12*H,sl+rel(p,h*H)
def rug(p,w,half=(420,440),c=(0,0),ax=1,knot=7.,field=(104,34,24),gold=(176,128,66),dark_=(34,22,28),rust=(140,66,36)):
 "Knotted carpet: borders, lattice and medallion, stepped in knots; u is x, v is the coordinate ax."
 q=soil(p);U=p.x-c[0];V=(p.y if ax==1 else p.z)-c[1];Q=lambda a:(np.floor(a/knot)+.5)*knot;u,v=np.abs(Q(U)),np.abs(Q(V));e=np.minimum(half[0]-u,half[1]-v);C=np.ones(p.shape+(1,),'f')*lin(field);t=lambda m,k:np.where(m[...,None],lin(k),C)
 al=np.where(half[0]-u<half[1]-v,v,u);d1=np.abs(al%70-35)+np.abs(e-58)
 C=t((e<14),dark_);C=t((e>=14)&(e<24),gold);C=t((e>=24)&(e<92),rust);C=t((e>=24)&(e<92)&(d1<30),dark_);C=t((e>=24)&(e<92)&(d1<18),gold);C=t((e>=24)&(e<92)&(d1<8),field);C=t((e>=92)&(e<100),gold);C=t((e>=100)&(e<112),dark_)
 I=e>=112;l=np.abs(u%84-42)+np.abs(v%84-42);C=t(I&(np.abs(l-42)<5),dark_);C=t(I&(l<15),gold);C=t(I&(l<7),dark_);M=u*1.+v*1.;S=min(half)-112
 for r,k in((.80,gold),(.74,dark_),(.60,rust),(.46,gold),(.40,field),(.24,gold),(.14,dark_)):C=t(I&(M<S*r),k)
 T=table(71,256,256,1.,1.);kn=look_up(T,np.floor(U/knot)*7,np.floor(V/knot)*11);wf=np.cos(2*np.pi*U/knot)*np.cos(2*np.pi*V/knot);wear=sat(.35+.4*q.cloud);C=C*(1+.16*kn+.08*wf)[...,None];C=mix(C,.22*wear,(120,96,70));return dirt(p,q,C,.93+0*u,0*u,.5+.03*wf,rel(p,.5*wf+.3*kn),grime=(40,30,22))
WOOD.update(barp=((36,25,13),(108,82,50)))
def grainy(p,w,streak=.22,var=.16,fig=0.,**k):
 "Wood with long clear streaks along the grain, every board a little lighter or darker; fig (mm) bends the streaks into the figure of burr wood."
 c,r,m,h,sl=wood(p,w,**k);g=np.random.default_rng(p.sseed+5);a,b=g.uniform(0,500,2);v=p.gv+(fig*look_up(table(82,256,256,16.,9.),p.gu*.10+a,p.gv*.16+b) if fig else 0)
 A=look_up(table(83,512,512,40.,.8),p.gu*.22+a,v*.45+b);B=look_up(table(84,512,512,46.,2.6),p.gu*.15+b,v*.22+a);s=np.clip(.5*A+.75*B,-1.8,1.8);line=step(-A,1.2,1.9)
 return np.clip(c*((1+streak*s)*(1-.28*line)*(1+var*g.uniform(-1,1)))[...,None],0,255),r+.05*line,m,h-.05*line,sl+rel(p,-.5*line)
WOOD.update(lime=((104,98,86),(204,197,180)),spinb=((30,26,17),(118,102,74)),spind=((12,10,6),(70,58,38)))
def burr(p,w,tone='swirl',fig=70.,**k):
 "Polished burr wood: broad soft bands of dark and gold that swim along the grain, little fine grain."
 c,r,m,h,sl=wood(p,w,tone=tone,**k);g=np.random.default_rng(p.sseed+5);a,b=g.uniform(0,500,2);lo,hi=(np.array(x,'f') for x in WOOD[tone])
 v=p.gv+fig*look_up(table(82,256,256,16.,9.),p.gu*.08+a,p.gv*.12+b);A=look_up(table(84,512,512,46.,2.6),p.gu*.09+b,v*.13+a);B=look_up(table(83,512,512,40.,.8),p.gu*.14+a,v*.34+b)
 t=sat(.40+.27*A+.09*B);return mix(c,.76,lo+(hi-lo)*1.12*t[...,None]),r-.05,m,h,sl*.55
def limed(p,w,half=(1,1),k=1.6,edge=70.,**kk):
 "Old white paint on boards: calm, worn to brown along the outer edge (half = half sizes of the top in x, y) and round knots."
 c,r,m,h,sl=grainy(p,w,streak=.10,var=.06,k=k,**kk);q=soil(p);g=p.sseed%97;T=look_up(table(84,512,512,46.,2.6),p.gu*.06+g,p.gv*.05+3*g);c=c*(1+.10*T)[...,None]
 e=np.minimum(half[0]-np.abs(p.x),half[1]-np.abs(p.y));s=sat(np.exp(-np.maximum(e,0)/edge)*(.75+.35*q.cloud));s=np.maximum(s,.45*p.crest*sat(.5+.5*q.cloud))
 K=look_up(table(85,256,256,3.,3.),p.gu*.055+7*g,p.gv*.11+g);kn=step(K,2.1,2.7);c=mix(c,.62*s,np.array([92,66,40],'f'));c=mix(c,.6*kn,np.array([70,52,34],'f'));return c,r+.03*s,m,h-.05*s,sl
# -- bedding -------------------------------------------------------------------------------------------
def wrinkle(p,h=3.,L=170.,seed=5):
 "Soft creases of cloth that lies on something: colour factor and slope."
 a,b=np.random.default_rng(seed).uniform(0,400,2);u,v=p.x*.8+p.y*.45+p.z*.6,p.y*.9-p.x*.35+p.z*.5;A=look_up(table(91,256,256,3.,14.),u*6./L*8+a,v*6./L*8+b);B=look_up(table(92,256,256,5.,5.),u*3./L*8+b,v*3./L*8+a);H=(1-np.abs(np.clip(A,-1.6,1.6))/1.6)**2*1.2+.5*B
 return 1+.05*np.clip(H-.4,-1,1),rel(p,h*H)
def linen(p,w,tone=(186,174,150),h=3.,seed=5,k=5.):
 c,r,m,ht,sl=cloth(p,w,tone=tone,k=k,deg=9);f,s=wrinkle(p,h,150.,seed);q=soil(p);g_=c.mean(2,keepdims=True);c=lin(tone)*(.62+.38*np.clip(g_/np.mean(tone),.4,1.4));return mix(c*f[...,None],.22*sat(.4+.5*q.cloud),lin(tone)*np.array((.86,.80,.68),'f')),r,m,ht,sl+s
def blanket(p,w,kind='plain',box=(-1,1,-1,1),top=0.,field=(90,80,66),pat=None,ground=None,line=None,bw=190.,pitch=110.,hs=1,h=3.,seed=5,k=3.2):
 "Woven cover: box = its edges seen from above, top = its height; kind plain (hs side: a narrow patterned hem), border (scrollwork on another ground, flourishes in the corners), frame (thin pale lines), brocade (large flowers), damask (scrolls all over)."
 A_=flat_(next(t['part'] for t in I.values() if t['part'].startswith('cover'))) if box[1]-box[0]<10 else None;x0,x1,y0,y1=box if A_ is None else (*np.percentile(A_[:,0],(.05,99.95)),*np.percentile(A_[:,1],(.05,99.95)));U,V=p.x-(x0+x1)/2,p.y-(y0+y1)/2;hx,hy=(x1-x0)/2,(y1-y0)/2;dr=0;u,v=np.abs(U),np.abs(V);e=np.minimum(hx-u,hy-v)-dr;al=np.where(hx-u<hy-v,V,U);C=np.ones(p.shape+(1,),'f')*lin(field);R=np.zeros(p.shape,'f');pat=lin(pat or field);ground=lin(ground or field);line=lin(line if line is not None else pat);b=lambda a,z,s=2.5:step(e,a-s,a+s)*step(-e,-z-s,-z+s)
 def lay(g,col,rh=0.):
  nonlocal C,R
  C=mix(C,g,col);R=R+rh*g
 fil=lambda a,b_,pt:step(filig(a,b_,pt,1.),.18,.42)
 if kind=='plain':
  if hs:E_=hx-hs*U-28;g=step(-E_,-84,-80);lay(g*.75,ground);lay(g*fil(p.y,E_-42,78.)*.8,pat,.4);lay(step(-np.abs(E_-86),-6,-3),line)
 elif kind=='border':
  B=step(-e,-bw-2,-bw+2);lay(B,ground);lay(B*step(e,24,28)*fil(al,e-bw*.55,bw*.95)*.9,pat,.5);lay(b(8,17),pat,.4);lay(b(bw-14,bw-4),pat,.5);In=1-B;cu,cv_=np.clip(hx-u-bw,0,None),np.clip(hy-v-dr-bw,0,None);lay(In*step(-(cu+cv_),-300,-250)*fil(cu-cv_,cu+cv_,150.)*.85,pat,.5);md=np.hypot((U%(hx*.9)-hx*.45)*.8,cv_-62)*1.;lay(In*step(-md,-60,-55)*(1-step(-md,-24,-20))*.7,pat,.4)
 elif kind=='frame':
  B=step(-e,-bw-2,-bw+2);lay(B*.8,ground);lay(B*step(e,10,14)*fil(al,e-bw*.5,bw*.8)*.45,pat,.4)
  for a,z,s in((6,12,.6),(bw-26,bw-14,.9),(bw,bw+7,.9)):lay(b(a,z)*s,line,.5)
 elif kind=='brocade':
  P_=pitch*4.6;a=(U/P_)%1-.5;row=np.floor(U/P_);t=((V/P_+.5*(row%2))%1)-.5;s=np.abs(t);g=np.zeros(p.shape,'f')
  for cx,cy,ax,ay,an in((.0,.0,.20,.060,0.),(.05,.07,.15,.040,.75),(-.12,.09,.13,.035,-.7),(-.04,.17,.11,.030,1.35)):
   ca,sa=np.cos(an),np.sin(an);X,Y=(a-cx)*ca+(s-cy)*sa,-(a-cx)*sa+(s-cy)*ca;g=np.maximum(g,step(1-np.hypot(X/ax,Y/ay),-.05,.10))
  g=np.maximum(g,step(-np.abs(s-(.30+.13*np.cos(2*np.pi*a))),-.017,-.010));g=g*(1-.8*step(-np.abs(np.hypot(a*.7,s)-.045),-.012,-.006));lay(g*.8,pat,.8)
 elif kind=='damask':
  lay(fil(np.abs(V)+20,U,pitch*1.7)*.62,pat,.5);lay(fil(U+60,np.abs(V)+90,pitch)*.35,pat,.3)
  if bw:B=step(-e,-bw-2,-bw+2);lay(B*.35,ground);lay(b(bw-8,bw)*.5,pat,.4)
 c,r,m,ht,sl=cloth(p,w,tone=(100,100,100),k=k,deg=16);f,s=wrinkle(p,h,190.,seed);nap=look_up(table(93,512,512,1.2,3.),p.x*.33+p.z*.2,p.y*.33+p.z*.2);wear=sat(.2+.5*soil(p).cloud)*.14
 C=mix(C,wear,C.mean(2,keepdims=True)*.4+C*.6+16)*(1+.07*nap)[...,None];g_=np.clip(c.mean(2,keepdims=True)/100,.45,1.4)*.55+.45;return np.clip(C*g_*f[...,None],0,255),r,m,ht,sl+s+rel(p,.7*R+.22*nap)
WOOD.update(bunkb=((40,26,10),(98,66,28)))
def netcloth(p,w,tone=(88,72,48),cord=(132,108,70),pitch=92.,k=3.):
 "Coarse woven cloth inside a knotted net: cords cross in stretched diamonds along x."
 q=soil(p);T=table(95,256,256,14.,14.);x=p.x+14*look_up(T,p.x*.35,p.y*.35);y=p.y+12*look_up(T,p.x*.35+90,p.y*.35+40);a,b=x/(pitch*1.7)+y/pitch,x/(pitch*1.7)-y/pitch;d=lambda t:np.abs(t%1-.5);s=np.minimum(d(a),d(b))*pitch*.86;g=step(-s,-9,-6);kn=step(-np.hypot(d(a),d(b))*pitch,-17,-10);tw=np.sin((x+np.sign(d(a)-d(b))*y)/5.);g=np.maximum(g,kn)
 c,r,m,ht,sl=cloth(p,w,tone=tone,k=k,deg=24);f,sw=wrinkle(p,5.,200.,8);sh=step(-s,-22,-8)*(1-g);c=c*(f*(1-.38*sh))[...,None];c=mix(c,g*.92,lin(cord)*(1+.13*tw+.10*q.cloud)[...,None]);H=5.*np.sqrt(np.clip(1-(s/9.)**2,0,1))+2.5*kn+.8*g*tw;return c,r,m,ht,sl+sw+rel(p,H)
WOOD.update(oldb=((45,37,26),(126,108,80)),swirlb=((35,26,14),(110,87,51)),whitew=((92,84,72),(222,212,194)),tabl3=((36,30,17),(112,96,60)))
# -- seats ---------------------------------------------------------------------------------------------
def fur(p,w,dark_=(46,30,23),mid=(104,76,58),tip=(178,150,124),lock=46.,seed=6):
 "Bear or wolf hide: long hairs that lie along the part's u, gathered in locks with dark roots between them and pale tips."
 q=soil(p);a,b=np.random.default_rng(seed).uniform(0,300,2);u,v=p.gu,p.gv;W_=look_up(table(101,256,256,7.,7.),u*.045+a,v*.045+b);v=v+.45*u+30*W_
 A=look_up(table(102,512,512,7.,2.6),u*.20+a,v*8./lock+b);B=look_up(table(103,512,512,9.,1.2),u*.42+b,v*.60+a);C=look_up(table(104,512,512,16.,.9),u*.8+a,v*1.2+b);D=look_up(table(105,256,256,8.,8.),u*.03+b,v*.03+a)
 t=.44+.13*A+.19*B+.13*C+.08*D;c=mix(np.ones(p.shape+(1,),'f')*lin(dark_),step(t,.12,.62),lin(mid));c=mix(c,.85*step(t,.60,1.05),lin(tip));rub=sat(p.crest)*.2;c=mix(c,rub,lin(tip))
 return c,.86-.08*step(t,.5,1.)+0*u,0*u,.5+.12*np.clip(t-.45,-1,1),rel(p,1.4*A+1.1*B+.6*C)
def lace_(nx=3,ny=4,w=.052,asp=.8,n_=420,px=512):
 "Height map (0..1) of one endless band that crosses itself over and under: a knot of nx by ny loops."
 t=np.linspace(0,2*np.pi,4000,endpoint=False);X=np.cos(nx*t+.45);Y=np.cos(ny*t);k=.90;X=np.sign(X)*np.abs(X)**.86;Q=np.stack([(X*k*.5+.5)*px*asp,(Y*(1-(1-k)*asp)*.5+.5)*px],1);S=[]
 G=Q[::8];m=len(G);E=np.roll(G,-1,0)-G
 for i in range(m):
  d=G-G[i];cr=E[i,0]*E[:,1]-E[i,1]*E[:,0];cr=np.where(np.abs(cr)<1e-9,1e-9,cr);s=(d[:,0]*E[:,1]-d[:,1]*E[:,0])/cr;r=(d[:,0]*E[i,1]-d[:,1]*E[i,0])/cr;j=np.where((s>=0)&(s<1)&(r>=0)&(r<1))[0]
  for a in j:
   if min((a-i)%m,(i-a)%m)>2:S.append(i+s[a])
 S=np.array(sorted(S))*8;H=np.zeros((px,int(px*asp)),'f');W=w*px;arcs=[]
 for i,c in enumerate(S):
  a=(S[i-1]+c)/2 if i else (S[-1]-4000+c)/2;b=(c+S[(i+1)%len(S)]+(4000 if i==len(S)-1 else 0))/2;arcs.append((i%2,a,b))
 for o,a,b in sorted(arcs):
  L=Q[np.arange(int(a)-6*(1-o),int(b)+6*(1-o)+1)%4000];M=np.full(H.shape,255,'u1');cv.polylines(M,[np.round(L*8).astype(np.int32)],False,0,1,cv.LINE_8,3);d=cv.distanceTransform(M,cv.DIST_L2,5)/W;f=np.where(d<1,np.sqrt(np.clip(1-d*d,0,1))*.55+.45-.38*np.exp(-((d-.62)/.13)**2),0.);H=np.where(d<1.32,f,H)
 return H.astype('f')
def norse(p,w,box=(-1,1,0,1),tone='sixth',red=(96,24,18),h=9.,rim=26.,ground=.42,knot=(3,4),band=.052,**k):
 "Weathered wood with a sunk field of carved, red painted interlace; box = x0,x1,z0,z1 of the field, on faces that look along y."
 c,r,m,ht,sl=grainy(p,w,tone=tone,**k);q=soil(p);x0,x1,z0,z1=box;on_=step(np.abs(p.N[...,1]),.7,.8);e=np.minimum(np.minimum(p.x-x0,x1-p.x),np.minimum(p.z-z0,z1-p.z));g=step(e,0,3)*on_;px=900;asp=(x1-x0-2*rim)/(z1-z0-2*rim);T=lace_(*knot,w=band,asp=asp,px=px);s=px/(z1-z0-2*rim)
 H=cv.remap(T,((p.x-x0-rim)*s).astype('f'),((z1-rim-p.z)*s).astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT);b=np.exp(-((e-rim*.42)/(rim*.2))**2)*g;H=np.maximum(H*g,b)
 on2=step(H,.10,.3)*g*(1-step(b,.2,.5));wear=sat(.30+.35*q.cloud+.5*step(H,.8,1.));L=c.mean(2,keepdims=True)/max(1.,float(c.mean()));c=c*(1-(1-ground)*g*(1-step(H,.05,.4)))[...,None];sh=cv.GaussianBlur(on2.astype('f'),(0,0),max(1.,5*p.s))*(1-on2)*g;c=c*(1-.95*np.clip(sh*1.5,0,.9))[...,None];c=mix(c,on2*(1-.38*wear),lin(red)*(.55+.45*L)*(.55+.55*H)[...,None])
 return c,r-.16*on2*(1-wear),m,ht+.2*(H-1)*g,sl+rel(p,h*(H-1.)*g)
def damask_(p,w,tone=(74,84,108),pitch=120.,**k):
 "Upholstery cloth with a faint figure of blossoms, tone in tone, on its upper side; dark where it is tucked in."
 c,r,m,ht,sl=cloth(p,w,tone=tone,k=4.,**k);q=soil(p);u=p.x/pitch;v=p.y/pitch;row=np.floor(v);a=(u+.5*(row%2))%1-.5;b=v%1-.5;R_=np.hypot(a,b);f=np.arctan2(b,a);pet=step(.30+.10*np.cos(6*f)-R_,-.02,.03);core=step(.11-R_,-.02,.02);ring=np.exp(-((R_-.44)/.03)**2);M=np.clip(pet-.8*core+.6*ring,0,1);f1,s=wrinkle(p,2.,190.,7)
 return c*((1+.20*(M-.35))*f1)[...,None],r-.12*M,m,ht,sl+s+rel(p,.6*M)
def medallion(p,w,c=(0,0),half=(190,150),h=4.,ground=.55,fn='burr',**k):
 "Polished wood with an oval carved boss between scrolls, on faces that look up."
 cc,r,m,ht,sl=(burr if fn=='burr' else grainy)(p,w,**k);on_=step(p.N[...,2],.8,.9);x,y=(p.x-c[0])/half[0],(p.y-c[1])/half[1];R_=np.hypot(x/.36,y/.62);a=np.arctan2(y/.62,x/.36);H=np.exp(-((R_-1)/.10)**2)+step(.80-R_,-.05,.05)*(.35+.65*np.clip(np.cos(5*a)*.6+.7-R_,0,1));o=np.hypot(x,y)
 S=filig(np.abs(p.x-c[0])+18,p.y-c[1]+half[1],half[1]*.62,1.)*step(R_,1.15,1.3)*step(1.02-o,0,.10);H=np.maximum(H,S);g=on_*step(1.02-o,0,.10);return cc*(1-(1-ground)*g*(1-np.clip(H,0,1)))[...,None],r,m,ht+.1*g*(H-1),sl+rel(p,h*g*H)
WOOD.update(drift=((34,28,21),(108,92,74)),chalk=((104,96,80),(222,214,192)))
# -- storage --------------------------------------------------------------------------------------------
WOOD.update(col9=((40,36,26),(120,112,90)),col13=((40,36,22),(112,104,74)),col14=((58,60,47),(146,150,124)),khak2=((66,60,50),(178,168,148)),oldw2=((34,29,20),(100,88,64)),strip=((32,26,14),(100,84,54)),cherr=((25,15,8),(88,60,36)),shel2=((28,23,12),(88,76,48)),crat=((22,24,13),(80,80,54)),plain=((62,48,30),(150,126,90)))
IRON.update(chestm=((116,108,106),.46),chestd=((52,48,50),.5))
def bugs_(X,Y):
 "Horned beetle between scrolls, in a square of -1..1."
 x,y=np.abs(X),Y;return np.maximum.reduce([ell(x,y,0,.42,.26,.24),ell(x,y,.0,.02,.13,.30),ell(x,y,.22,-.20,.10,.34,.35)*(1-ell(x,y,.22,-.20,.045,.24,.35)),ell(x,y,0,-.62,.26,.13),curl_(x,y,.34,.70,.20,1,.2),seg(x,y,(.16,.50),(.42,.56),.06),seg(x,y,(.52,.70),(.50,.95),.045),curl_(x,y,.42,.10,.20,-1,.2),seg(x,y,(.12,.14),(.30,.24),.05),curl_(x,y,.38,-.62,.24,1,.2),seg(x,y,(.58,.02),(.62,-.40),.045),seg(x,y,(0,-.7),(0,-.97),.05),curl_(x,y,.72,.42,.14,-1,.2),curl_(x,y,.74,-.30,.13,1,.2)])*(1-.8*step(.02-np.abs(X),-.01,.01)*(Y<.3))*(1-.8*ell(x,y,.10,.44,.055,.05))
def carve(p,w,F=(),base='burr',h=2.4,ground=.5,lift=1.10,**k):
 "Any finish with cut ornament in fields on flat faces. F: dicts with kind (zig, scroll, boss, frame, star, arch, bug, groove), ax = the way the face looks (x, y, z; +y or -y for one side), box = (s0,s1,t0,t1): s,t = x,z / y,z / x,y; rim, pitch, deep as wanted."
 c,r,m,ht,sl={'burr':burr,'grainy':grainy,'iron':iron,'wood':wood}[base](p,w,**k);H=np.zeros(p.shape,'f');G=np.zeros(p.shape,'f');N=p.N
 for f in F:
  a=f['ax'];i='xyz'.index(a[-1]);u,v=[(p.y,p.z),(p.x,p.z),(p.x,p.y)][i];s0,s1,t0,t1=f['box'];g=np.abs(N[...,i])>.8
  if len(a)>1:g=g&(N[...,i]*(1 if a[0]=='+' else -1)>0)
  if 'at' in f:q=[p.x,p.y,p.z][i];g=g&(q>f['at'][0])&(q<f['at'][1])
  e=np.minimum(np.minimum(u-s0,s1-u),np.minimum(v-t0,t1-v));g=g&(e>-3)
  if not g.any():continue
  g=g.astype('f');W_,T_=s1-s0,t1-t0;U,V=(u-(s0+s1)/2),(v-(t0+t1)/2);K=f['kind'];rim=f.get('rim',.10*min(W_,T_));q=step(e,0,1.2);fr=0*u;z=0*u
  if K=='zig':
   if T_>W_:U,V,W_,T_=V,U,T_,W_
   n_=max(1,round(W_/f.get('pitch',1.5*T_)));tri=np.abs((U/W_*n_)%1-.5)*2;y=V/T_+.5;fr=np.maximum(np.exp(-((y-.05)/.045)**2),np.exp(-((y-.95)/.045)**2));z=np.clip(1-np.exp(-((y-.16-.66*tri)/.09)**2)*1.1,0,1);z=np.where(y>.18+.64*tri,z,.55*z);z=np.maximum(z*step(y,.10,.14)*step(1-y,.10,.14),fr);G=np.maximum(G,q*g);H=np.where(q*g>.3,z,H);continue
  if K=='groove':d=np.exp(-((e-rim)/f.get('w',3.))**2)*g*(e>0);G=np.maximum(G,d);H=np.where(d>.2,0*d,H);continue
  fr=np.exp(-((e-rim*.45)/(rim*.3))**2)
  if K=='scroll':P_=(T_-2*rim)/f.get('rows',1);z=filig(np.abs(U)+.30*P_,V+T_/2-rim,P_,1.)
  elif K=='boss':
   R0=.36*min(T_,W_);R_=np.hypot(U,V);A=np.arctan2(V,U);x,y=np.abs(U)/R0,V/R0;face=np.maximum.reduce([ell(x,y,.30,.22,.15,.10),ell(x,y,0,-.12,.13,.20),.8*seg(x,y,(.12,-.46),(.42,-.36),.06),.8*seg(x,y,(.16,.46),(.55,.40),.07),.7*curl_(x,y,.55,-.05,.20)])
   z=np.maximum(np.exp(-((R_-R0)/(.09*R0))**2),(R_<.92*R0)*(.35+.65*face));P_=(T_-2*rim)*.62;S=np.maximum(filig(np.abs(U)-R0*1.05,V+.31*(T_-2*rim),P_,1.),0)*step(np.abs(U)-1.12*R0,0,4)*step(1.02*(W_/2-rim)-np.abs(U),0,6);z=np.maximum(z,S)
  elif K=='star':
   P_=f.get('pitch',T_);n_=max(1,round(W_/P_));x=((U/W_+.5)*n_)%1-.5;x=x*W_/n_/(T_/2);y=V/(T_/2);A=np.arctan2(y,x);R_=np.hypot(x,y);k=np.abs(((A/(2*np.pi)*8)%1)-.5)*2;z=step(.86-.52*(1-k)-R_*(1+0*k),-.03,.05)*(.45+.55*k);z=np.maximum(z,step(.13-R_,-.03,.03));z=np.maximum(z,.7*np.exp(-((np.abs(x)-W_/n_/T_+.05)/.05)**2))
  elif K=='arch':
   n_=f.get('n',4);wd=W_/n_;x=np.abs(((U/W_+.5)*n_)%1-.5)*wd;y=v-t0;Rr=.40*wd;zc=T_-rim-Rr*1.08;d=np.where(y<zc,Rr-x,Rr-np.hypot(x,y-zc));z=np.maximum(np.exp(-((d+.06*wd)/(.05*wd))**2),np.exp(-((d-.03*wd)/(.018*wd))**2));z=np.maximum(z,step(x-.44*wd,0,3)*step(zc-y,0,4)*(.75+.25*np.cos(x*0+y*.9)));X,Y=(((U/W_+.5)*n_)%1-.5)*wd,y-.52*zc;R_=np.hypot(X,Y)/(.30*wd);A=np.arctan2(Y,X);k=np.abs(((A/(2*np.pi)*8)%1)-.5)*2;z=np.maximum(z,step(1-.55*(1-k)-R_,-.03,.05)*(.45+.55*k));z=np.where(d<0,np.maximum(z,.35),z)
  elif K=='bug':z=bugs_(U/(W_/2-rim),V/(T_/2-rim))
  if K=='frame':fr=np.exp(-((e-rim)/(rim*.22))**2);G=np.maximum(G,step(e,rim*.55,rim*.75)*step(rim*1.75-e,0,rim*.25)*g*.8);H=np.where((e>rim*.55)&(g>0),fr,H);continue
  z=np.maximum(np.clip(z,0,1)*step(e,rim*.8,rim*1.2),fr) if f.get('edge',1) else np.clip(z,0,1);H=np.where(q*g>.3,z,H);G=np.maximum(G,q*g)
 c=c*(1-(1-ground)*G*(1-H)**1.3)[...,None]*(1+(lift-1)*G*H)[...,None];return np.clip(c,0,255),r+.05*G*(1-H),m,ht-.10*G*(1-H),sl+rel(p,h*G*(H-1.))
def stamped(p,w,box=(-1,1,-1,1),red=(118,46,22),k_=.75,base='grainy',**k):
 "Crate boards with a red painted sign, a rune in a frame, on all sides; moss and light patches."
 c,r,m,h,sl={'burr':burr,'grainy':grainy,'wood':wood}[base](p,w,**k);q=soil(p);a=np.abs(p.N).argmax(2);u=np.where(a==0,p.y,p.x);v=np.where(a==2,p.y,p.z);T=look_up(table(84,512,512,30.,9.),v*.10+p.sseed%91,u*.10);c=c*(1+.16*T)[...,None];c=mix(c,.35*sat(T*.8),(120,118,78));s0,s1,t0,t1=box;x=(u-(s0+s1)/2)/((s1-s0)/2);y=(v-(t0+t1)/2)/((t1-t0)/2)
 M=np.maximum.reduce([seg(x,y,(-.62,-.82),(-.62,.82),.09),seg(x,y,(.62,-.82),(.62,.82),.09),seg(x,y,(0,-.95),(0,.95),.13),seg(x,y,(-.62,.55),(.62,.20),.09),seg(x,y,(-.62,-.50),(.62,-.15),.09),curl_(x,y,-.30,.02,.24),seg(x,y,(.1,.75),(.62,.82),.07)]);wear=sat(.75+.35*T+.3*q.cloud);return mix(c,k_*M*wear,red),r,m,h,sl
def adobe(p,w,tone=(104,96,70),**k):
 "Rubbed clay plaster: pale worn patches, darker pits, a few grooves are in the shape."
 q=soil(p);g=p.sseed%83;A=look_up(table(86,512,512,7.,7.),p.x*.05+g,p.y*.05);B=look_up(table(87,512,512,2.4,2.4),p.x*.11,p.y*.11+g+p.z*.1);C=look_up(table(88,512,512,1.,1.),p.x*.24+p.z*.2,p.y*.24);c=lin(tone)*(1+.06*A+.05*B+.10*C)[...,None];pit=step(-.4*B-C,1.9,2.6);c=c*(1-.22*pit)[...,None];rub=sat(p.crest*(.6+.4*q.cloud));c=mix(c,.4*rub,lin(tone)*1.35);return dirt(p,q,c,.88+0*A,0*A,.5+.03*C-.06*pit,rel(p,.3*B+.3*C-.8*pit),grime=(44,38,26))
WOOD.update(doorb=((26,21,17),(92,77,63)),gildw=((24,25,9),(92,88,34)),crat10=((66,51,37),(136,112,88)),plain2=((98,74,48),(170,136,96)),crat2=((36,38,23),(116,114,80)));IRON.update(rdark=((40,30,19),.62),crband=((35,35,22),.54),chestp=((150,148,152),.40))
def cut2(p,w,G=(),F=(),gold=(150,140,36),h=2.6,**k):
 "carve() with more fields, G: egg (egg and dart moulding, gold eggs), corner (a curled leaf in both lower corners). Boxes as in carve; faces may slope a little."
 c,r,m,ht,sl=carve(p,w,F,h=h,**k);N=p.N;H=np.zeros(p.shape,'f');A_=H.copy()
 for f in G:
  a=f['ax'];i='xyz'.index(a[-1]);u,v=[(p.y,p.z),(p.x,p.z),(p.x,p.y)][i];s0,s1,t0,t1=f['box'];g=(np.abs(N[...,i])>.72)&(u>s0)&(u<s1)&(v>t0)&(v<t1)
  if len(a)>1:g=g&(N[...,i]*(1 if a[0]=='+' else -1)>0)
  if not g.any():continue
  U,V_=u-(s0+s1)/2,v-(t0+t1)/2;W_,T_=s1-s0,t1-t0
  if f['kind']=='egg':
   if T_>W_:U,V_,W_,T_=V_,U,T_,W_
   n_=max(1,round(W_/(1.15*T_)));P_=W_/n_;x=((U/P_+.5*(n_%2)+.5)%1-.5)*P_/T_;y=V_/T_;q=np.hypot(x/.17,y/.27);egg=np.sqrt(np.clip(1-q*q,0,1));ring_=np.exp(-((q-1.45)/.16)**2)*step(.36-np.abs(y),0,.03);dart=np.exp(-((np.abs(x)-.5*P_/T_)/.05)**2)*step(.34-np.abs(y),0,.04);ln=np.exp(-((np.abs(y)-.42)/.025)**2);z=np.maximum.reduce([egg,.75*ring_,.7*dart,.8*ln]);gd=np.maximum(.85*step(egg,.05,.35),.35*np.maximum(ring_,ln))
   c=np.where(g[...,None],mix(c*(.45+.55*z)[...,None],gd,lin(gold)*(.75+.35*egg)[...,None]),c);H=np.where(g,z,H);A_=np.maximum(A_,g)
  elif f['kind']=='bug':z=bugs_(U/(W_/2),V_/(T_/2));c=c*(1-.72*g*z)[...,None];H=np.where(g,-.8*z,H);A_=np.maximum(A_,g*1.)
  elif f['kind']=='corner':
   x=(W_/2-np.abs(U))/T_;y=V_/T_+.5;z=np.maximum.reduce([curl_(x,y,.24,.66,.17),seg(x,y,(.10,.12),(.14,.62),.07),.9*ell(x,y,.30,.26,.20,.075),.8*ell(x,y,.17,.36,.075,.22),.8*curl_(x,y,.52,.24,.11),.7*seg(x,y,(.06,.09),(.62,.09),.035)]);z=np.clip(z,0,1);on=g*step(z,.05,.3);c=c*(1-.38*g*np.exp(-((z-.12)/.10)**2)+.16*on*z)[...,None];H=np.where(g,.8*z,H);A_=np.maximum(A_,g*step(z,.01,.1))
 return np.clip(c,0,255),r,m,ht+.06*H*A_,sl+rel(p,h*H*A_)
WOOD.update(twig=((42,31,23),(112,88,68)),weth=((22,22,17),(92,90,74)))
def weave2(p,w,tone=(112,96,66),rmax=395,stakes=72,pitch=13.,pt=44.):
 "Shallow basket: the bottom inside rmax is plaited in a square twill, the wall is woven round upright stakes."
 r0=np.hypot(p.x,p.y);A=wicker(p,w,tone=tone,stakes=stakes,pitch=pitch,rnd=1);a=np.pi/4;u,v=(p.x*np.cos(a)+p.y*np.sin(a))/pt,(-p.x*np.sin(a)+p.y*np.cos(a))/pt;q=soil(p)
 i,j=np.floor(u),np.floor(v);over=((i+j)%4)<2;s=np.where(over,v-j,u-i)-.5;l=np.where(over,(u+(j%4))%2,(v+(i%4))%2)/2-.5;T=np.random.default_rng(9).uniform(-1,1,211)[(np.where(over,j,i+57)*31).astype(int)%211];fib=look_up(table(85,256,256,30.,1.),np.where(over,u,v)*20+T*90,np.where(over,v,u)*22);pr=np.sqrt(np.clip(1-(2*s)**2,0,1));H=3.2*pr*(.55+.45*np.cos(l*np.pi*1.6))
 c=lin(tone)*(1+.16*T+.13*fib+.08*q.cloud)[...,None]*(.30+.78*np.clip(H/3.2,0,1)**.7)[...,None];B=dirt(p,q,c,.76+.03*fib,0*u,.5+.01*fib,rel(p,H),grime=(38,30,20));k=step(rmax-r0,-3,3);return tuple(x*(1-(k[...,None] if x.ndim==3 else k))+y*(k[...,None] if x.ndim==3 else k) for x,y in zip(A,B))
def straw(p,w,tone=(72,56,43),wide=9.,dark=.22,seed=0):
 "Rough mat of straw and twigs laid every way round a body, one over another, dark holes between."
 q=soil(p);a=np.arctan2(p.y,p.x);R_=float(np.median(np.hypot(p.x,p.y)));top=np.abs(p.N[...,2])>.75;u=np.where(top,p.x,a*R_);v=np.where(top,p.y,p.z);H=np.zeros(p.shape,'f');T=H.copy();g=np.random.default_rng(seed+3);side=np.where(p.N[...,0]*p.x+p.N[...,1]*p.y>0,0,71.)
 for i,an in enumerate((.1,-.75,.55,1.35,-.25,.95,-1.2,.0,.6)):
  c_,s_=np.cos(an),np.sin(an);x,y=u*c_+v*s_+side,-u*s_+v*c_;y=y+6*np.sin(x/90+i*2);j=np.floor(y/wide);f=y/wide-j-.5;r=np.random.default_rng(i*9+seed).uniform(0,1,(211,3))[j.astype(int)%211];L=170.;k=np.floor(x/L+r[...,0]*7);e=x/L+r[...,0]*7-k;on_=np.sin(k*12.9898+j*78.233+i*37.7)*43758.5;on_=on_-np.floor(on_);pr=np.sqrt(np.clip(1-(f/.42)**2,0,1))*step(e,.02,.10)*step(1-e,.02,.10)*(on_<.36);z=pr*(.55+.05*i);m_=z>H;H=np.where(m_,z,H);T=np.where(m_,np.modf(on_*17)[0]-.5,T)
 fib=n(cv.GaussianBlur(p.rng.standard_normal(p.shape,dtype='f'),(0,0),.8));c=lin(tone)*(1+.55*T+.07*fib+.10*q.cloud)[...,None]*(1+.10*T[...,None]*lin((1,0,-1)))*(dark+1.05*sat(H))[...,None];return dirt(p,q,c,.82+.03*fib,0*H,.5+.02*H,rel(p,5.*H),grime=(34,26,18))
# -- the last cupboards (storage)
WOOD.update(cherd=((13,8,8),(50,31,26)),door3=((30,20,11),(92,66,40)),door4=((44,26,15),(116,80,50)))
WOOD.update(door3=((28,21,11),(84,64,38)),door4=((44,30,15),(112,84,50)))
def calm(p,w,flat=.5,edge=0.,**k):
 "grainy with its light and dark drawn together (flat 0..1), for quiet old boards; edge darkens the sawn edges, so that joints between boards read as clear black lines."
 c,r,m,h,sl=grainy(p,w,**k);lo,hi=(np.array(x,'f') for x in WOOD[k.get('tone','brown')]);mid=lo+(hi-lo)*.42;l=c.mean(-1);c=mix(c,flat*step(l,.45*float(lo.mean()),.95*float(lo.mean())),mid)
 if edge:e=sat(p.crest*1.5+.7*p.crease)*edge;c=c*(1-e)[...,None]
 return c,r,m,h,sl*(1-.5*flat)
def wash(p,w,wear=(92,68,45),amt=.85,box=None,cr=(),**k):
 "Old whitewash: calm wood, worn to brown at the edges and in patches, with long dark cracks. box = half sizes in x, y of the board: brown reaches in from its edges; cr = cracks as (y, how far they swim)."
 c,r,m,h,sl=calm(p,w,**k);q=soil(p);g=np.random.default_rng(p.sseed+9);a,b=g.uniform(0,500,2);n1=look_up(table(82,256,256,16.,9.),p.gu*.12+a,p.gv*.3+b);n2=look_up(table(84,512,512,46.,2.6),p.gu*.3+b,p.gv*.5+a)
 rub=np.maximum(step(p.crest*(1+.35*n1),.10,.45),.5*step(n1+.5*q.cloud,.9,1.9));line=0*r;wh=0*r
 if box:e=np.minimum(box[0]-np.abs(p.x),box[1]-np.abs(p.y));rub=np.maximum(rub,step(58+44*n1+26*n2-e,-30,45));wh=step(n2+.4*n1,.4,1.5)*(1-rub)
 c=mix(c,amt*rub,np.array(wear,'f')*(1+.16*n1+.10*n2)[...,None]);c=mix(c,.45*wh,(206,202,190))
 for i,(y0,am) in enumerate(cr):
  y=y0+am*look_up(table(84,512,512,46.,2.6),p.x*.10+77*i+a,0*p.x+9.3)+4*look_up(table(83,512,512,40.,.8),p.x*.6+31*i,0*p.x+3.);w_=4.5*sat(.5+.9*look_up(table(84,512,512,46.,2.6),p.x*.16+190*i+b,0*p.x+50.));line=np.maximum(line,step(w_+1.5-np.abs(p.y-y),-1.,2.)*step(w_,.4,1.2)*(np.abs(p.N[...,2])>.5))
 for i in range(5):kx,ky=g.uniform(-.9,.9)*(box or (400,200))[0],g.uniform(-.8,.8)*(box or (400,200))[1];d=np.hypot((p.x-kx)*.55,p.y-ky)/(10+7*g.uniform());line=np.maximum(line,.75*step(1.2-d,0,.6)*(np.abs(p.N[...,2])>.5)*bool(box))
 return c*(1-.85*line)[...,None],r,m,h-.08*line,sl+rel(p,-2.2*line)
WOOD.update(shel3=((30,25,15),(84,72,48)))
WOOD.update(jet=((7,7,6),(24,22,19)),oldw3=((60,52,36),(142,126,92)),shel4=((48,40,24),(120,104,72)))
WOOD.update(cherr2=((32,19,10),(108,73,44)))
IRON.update(strip0=((58,60,62),.52))
WOOD.update(cherd2=((24,15,13),(88,55,44)))
# -- books, scrolls, notes: flat art drawn on a canvas of its own and laid on by place ------------------
def spiral_(cx,cy,r,a0=0.,turn=1,n=1.6,m=22):
 "Points of a curl that runs out from its middle; mm."
 t=np.linspace(0,1,m);a=a0+turn*t*n*2*np.pi;q=r*(.12+.88*t);return np.stack([cx+q*np.cos(a),cy+q*np.sin(a)],1)
def word_(g,x,y,h,style,m):
 "One word of made-up letters: strokes [(points, width)] and where it ends. No alphabet: minims, bowls, hooks and tails in random order."
 o=[];wd={'text':.17,'hand':.12,'rune':.19}[style]*h
 if style=='hand':
  P=[(x,y+.1*h)]
  for i in range(m):
   k=g.integers(0,7);w=h*g.uniform(.45,.75)
   if k<3:P+=[(x+.3*w,y+h*g.uniform(.8,1.)),(x+.55*w,y+.05*h)]
   elif k==3:P+=[(x+.5*w,y+1.75*h),(x+.25*w,y+1.7*h),(x+.4*w,y)]
   elif k==4:P+=[(x+.5*w,y+.8*h),(x+.3*w,y-.7*h),(x+.1*w,y-.4*h),(x+.8*w,y+.1*h)]
   elif k==5:P+=[(x+.8*w,y+.8*h),(x+.35*w,y+.9*h),(x+.2*w,y+.25*h),(x+.8*w,y+.02*h)]
   else:P+=[(x+w,y+.12*h),(x+1.5*w,y+.05*h)];x+=.5*w
   x+=w
   if g.random()<.16:o.append(([(x-.6*w,y+1.4*h),(x-.45*w,y+1.45*h)],wd*1.2))
  P.append((x+.2*h,y+.3*h));o.append((P,wd,1));return o,x+.2*h
 if style=='rune':
  x0=x
  for i in range(m):
   k=g.integers(0,6);w=h*g.uniform(.5,.85);d=y-(.45*h if g.random()<.25 else 0)
   if k!=2:o.append(([(x,y+h),(x+.06*h,y+.4*h),(x,d)],wd))
   if k in(0,3,5):o.append(([(x+w*.75,y+h),(x+w*.68,y+.5*h),(x+w*.8,y)],wd))
   if k==1:o.append(([(x,y+.5*h),(x+.5*w,y+.62*h),(x+.75*w,y+.1*h)],wd*.8))
   if k==2:o.append(([(x,y+h),(x+.7*w,y+.7*h),(x+.5*w,y+.2*h),(x+.05*w,y+.02*h)],wd))
   if k==4:o.append(([(x,y+.05*h),(x+.7*w,y+.05*h),(x+.75*w,y+.35*h)],wd*.8))
   if k==5:o.append(([(x+.1*w,y+.45*h),(x+.7*w,y+.45*h)],wd*.6))
   x+=w+.16*h
  o.append(([(x0-.1*h,y+h),(x-.1*h,y+h*.97)],wd*.9));return o,x
 for i in range(m):
  k=g.integers(0,9);w=h*.42
  def minim(a,lo=0.,hi=1.):o.append(([(a-.10*h,y+(hi-.14)*h),(a,y+hi*h),(a,y+(lo+.12)*h),(a+.13*h,y+lo*h)],wd))
  if k<2:minim(x);minim(x+w);o.append(([(x,y+.85*h),(x+w,y+h)],wd*.45));x+=2*w
  elif k==2:[minim(x+j*w) for j in range(3)];o.append(([(x,y+.8*h),(x+w,y+h)],wd*.45));x+=3*w
  elif k==3:minim(x,0,1.75);x+=w*1.05
  elif k==4:minim(x,-.65,1.);o.append(([(x,y+.9*h),(x+w,y+.95*h),(x+w,y+.2*h),(x,y+.06*h)],wd*.75));x+=2*w
  elif k==5:o.append(([(x+w,y+.95*h),(x,y+.8*h),(x,y+.18*h),(x+w,y+.04*h)],wd*.9));o.append(([(x,y+.5*h),(x+.9*w,y+.6*h)],wd*.5));x+=1.8*w
  elif k==6:o.append(([(x+w,y+.9*h),(x,y+.75*h),(x,y+.15*h),(x+.9*w,y+.05*h)],wd*.8));minim(x+w,0,1.55);x+=2*w
  elif k==7:o.append(([(x+.8*w,y+.95*h),(x+.05*w,y+.7*h),(x+.9*w,y+.35*h),(x,y+.04*h)],wd*.95));x+=1.6*w
  else:minim(x);x+=w
 return o,x
def drawn_(L,W,H,s,seed=1):
 """Canvas W x H mm at s pixels a mm from a list of (kind, numbers..., {col, k, g metal, h relief mm, mir '' x y 4, soft mm, worn}). Places run 0..1 across and up, widths are mm.
 rect x0 y0 x1 y1 | box ... wd | poly P | line P wd [1 smooth] | ell cx cy rx ry [wd] | lobe cx cy rx ry n amp [wd] | text x0 y0 x1 y1 lines style [fill] | word x y size style letters | vine x0 y0 x1 y1 pitch | vbox x0 y0 x1 y1 strip pitch
 beads x0 y0 x1 y1 pitch r | net x0 y0 x1 y1 pitch wd | specks x0 y0 x1 y1 n size | shape cx cy size [('p',P) ('l',P,wd) ('o',x,y,r)] in parts of size."""
 k=2 if max(W,H)*s*2<5200 else 1;Z=s*k;hh,ww=max(4,int(np.ceil(H*Z/k))*k),max(4,int(np.ceil(W*Z/k))*k);C=np.zeros((hh//k,ww//k,3),'f');A=np.zeros((hh//k,ww//k),'f');G=A.copy();R_=A.copy()
 px=lambda P:np.rint(np.stack([np.asarray(P,'f')[:,0]*ww,(1-np.asarray(P,'f')[:,1])*hh],1)*16).astype(np.int32)
 def soft(P,m=5):
  P=np.asarray(P,'f');o=[]
  for i in range(len(P)-1):
   a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)];t=np.linspace(0,1,m+1)[:-1,None];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
  return np.concatenate(o+[P[-1:]])
 noise=None
 for i,op in enumerate(L):
  o=op[-1] if isinstance(op[-1],dict) else {};a=op[1:-1] if o else op[1:];q=op[0];M=np.zeros((hh,ww),'u1');g=np.random.default_rng(seed*1000+i);T=lambda wd:max(1,int(round(wd*Z)))
  fill=lambda P,v=255:cv.fillPoly(M,[px(P)],v,cv.LINE_AA,4)
  line=lambda P,wd,v=255:cv.polylines(M,[px(P)],False,v,T(wd),cv.LINE_AA,4)
  mm=lambda P:np.asarray(P,'f')/[W,H]
  dot=lambda x,y,rx,ry=None:cv.ellipse(M,(int(x*ww*16),int((1-y)*hh*16)),(max(8,int(rx*Z*16)),max(8,int((ry or rx)*Z*16))),0,0,360,255,-1,cv.LINE_AA,4)
  def strip(x0,y0,x1,y1,pitch):
   up=(y1-y0)*H>(x1-x0)*W;n_=((y1-y0)*H,(x1-x0)*W)[::1] if up else ((x1-x0)*W,(y1-y0)*H);l,b=n_;m=max(1,round(l/pitch));pt=l/m;at=lambda P:mm(np.stack([x0*W+b/2+P[:,1],y0*H+P[:,0]],1) if up else np.stack([x0*W+P[:,0],y0*H+b/2+P[:,1]],1));t=np.linspace(0,l,m*14+1);wd=b*.10;line(at(np.stack([t,.20*b*np.sin(t/pt*2*np.pi)],1)),wd)
   for j in range(2*m):
    u=(j+.5)*pt/2;e=1 if j%2 else -1;S_=spiral_(u+pt*.06,e*b*.13,min(b*.27,pt*.24),a0=-e*np.pi/2,turn=e,n=1.15);line(at(S_),wd*.85)
    for z_ in(.10,.36):v=np.array([(u+pt*z_,-e*b*.12),(u+pt*(z_+.04),-e*b*.34),(u+pt*(z_+.13),-e*b*.40),(u+pt*(z_+.10),-e*b*.2)]);fill(at(v))
  if q=='rect':x0,y0,x1,y1=a;fill([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
  elif q=='box':
   x0,y0,x1,y1,wd=a;u,v=wd/W,wd/H
   for b in((x0,y0,x1,y0+v),(x0,y1-v,x1,y1),(x0,y0,x0+u,y1),(x1-u,y0,x1,y1)):fill([(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])])
  elif q=='poly':fill(soft(list(a[0])+[a[0][0]]) if len(a)>1 else a[0])
  elif q=='line':line(soft(a[0]) if len(a)>2 else a[0],a[1])
  elif q in('ell','lobe'):
   cx,cy,rx,ry=a[:4];t=np.linspace(0,2*np.pi,97);f=1.;r=a[4:]
   if q=='lobe':f=1+r[1]*(np.abs(np.cos(r[0]*t/2))-.5);r=r[2:]
   P=np.stack([cx+rx*f*np.cos(t),cy+ry*f*np.sin(t)],1);line(P,r[0]) if r else fill(P)
  elif q=='vine':strip(*a)
  elif q=='vbox':
   x0,y0,x1,y1,b,pt=a;u,v=b/W,b/H;strip(x0+u,y1-v,x1-u,y1,pt);strip(x0+u,y0,x1-u,y0+v,pt);strip(x0,y0+v,x0+u,y1-v,pt);strip(x1-u,y0+v,x1,y1-v,pt)
   for x,y in((x0,y0),(x1-u,y0),(x0,y1-v),(x1-u,y1-v)):
    cx,cy=(x+u/2),(y+v/2);dot(cx,cy,b*.13)
    for t in range(4):dot(cx+.27*u*np.cos(t*np.pi/2+.785),cy+.27*v*np.sin(t*np.pi/2+.785),b*.12)
  elif q=='beads':
   x0,y0,x1,y1,pt,r=a;l=np.hypot((x1-x0)*W,(y1-y0)*H);m=max(1,round(l/pt))
   for j in range(m):t=(j+.5)/m;dot(x0+(x1-x0)*t,y0+(y1-y0)*t,r)
  elif q=='net':
   x0,y0,x1,y1,pt,wd=a;w_,h_=(x1-x0)*W,(y1-y0)*H;K=np.zeros_like(M);M,K=K,M
   for j in range(-int(h_/pt)-1,int(w_/pt)+2):line(mm([(x0*W+j*pt,y0*H),(x0*W+j*pt+h_,y1*H)]),wd);line(mm([(x0*W+j*pt,y1*H),(x0*W+j*pt+h_,y0*H)]),wd)
   K=M;M=np.zeros_like(K);fill([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]);M=np.minimum(M,K)
  elif q=='specks':
   x0,y0,x1,y1,m,r=a
   for j in range(int(m)):x,y=g.uniform(x0,x1),g.uniform(y0,y1);f=g.uniform(.4,1.3)*r;cv.ellipse(M,(int(x*ww*16),int((1-y)*hh*16)),(max(8,int(f*Z*16)),max(8,int(f*g.uniform(.3,1)*Z*16))),g.uniform(0,180),0,360,int(g.uniform(120,255)),-1,cv.LINE_AA,4)
  elif q in('text','word'):
   if q=='word':x,y,h_,st,m=a;J=[(x*W,9e9,y*H,h_,st,m)]
   else:
    x0,y0,x1,y1,m,st=a[:6];f=a[6] if len(a)>6 else .94;pt=(y1-y0)*H/m;h_=pt*dict(text=.46,hand=.34,rune=.62)[st];J=[(x0*W,(x0+(x1-x0)*(1 if g.random()<f else g.uniform(.45,.9)))*W,y1*H-(j+.80)*pt,h_,st,0) for j in range(int(m))]
   for x,e,y,h_,st,m in J:
    while 1:
     S_,x2=word_(g,x,y,h_,st,m or int(g.integers(2,8)))
     if x2>e+.5*h_:
      if m or x>e-1.6*h_:break
      S_,x2=word_(g,x,y,h_,st,2)
      if x2>e+h_:break
     v=int(g.uniform(190,255))
     for P in S_:
      if o.get('rot'):b=np.asarray(P[0],'f')-[J[0][0],J[0][2]];P=(np.stack([J[0][0]-b[:,1],J[0][2]+b[:,0]],1),*P[1:])
      line(soft(mm(P[0]),4) if len(P)>2 else mm(P[0]),P[1],v)
     if m:break
     x=x2+h_*(.55 if st!='hand' else .4)
  elif q=='shape':
   cx,cy,z_,J=a[:4];t=np.radians(a[4]) if len(a)>4 else 0.;ro=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]]);at=lambda P:mm(np.asarray(P,'f')@ro*z_)+[cx,cy]
   for e in J:
    if e[0]=='p':fill(at(soft(list(e[1])+[e[1][0]])) if len(e)>2 else at(e[1]))
    elif e[0]=='l':line(at(soft(e[1])),e[2]*z_)
    elif e[0]=='x':fill(at(soft(list(e[1])+[e[1][0]])),0)
    else:c_=at([(e[1],e[2])])[0];dot(c_[0],c_[1],e[3]*z_)
  v=o.get('mir','')
  if v in('x','4'):M=np.maximum(M,M[:,::-1])
  if v in('y','4'):M=np.maximum(M,M[::-1])
  K=cv.resize(M,(ww//k,hh//k),interpolation=cv.INTER_AREA).astype('f')/255
  if 'soft' in o:K=cv.GaussianBlur(K,(0,0),max(.3,o['soft']*s))
  if o.get('worn'):
   if noise is None:noise=[(lambda b:(b-b.mean())/b.std())(cv.GaussianBlur(np.random.default_rng(seed+77).standard_normal(A.shape).astype('f'),(0,0),max(.6,z_*s))) for z_ in(2.2,14.)]
   K=K*np.clip(1.15-o['worn']*(.55+.42*noise[0]+.42*noise[1]),0,1)
  K=K*o.get('k',1.)
  if 'col' in o:C=C*(1-K)[...,None]+K[...,None]*lin(o['col']);A=A+(1-A)*K;G=G*(1-K)+K*o.get('g',0.)
  if 'h' in o:R_=R_+o['h']*cv.GaussianBlur(K,(0,0),max(.4,.8*s))
 return np.dstack([C,A,G,R_])
_CANVAS={}
def laid_(p,L,a,b,W,H,seed=1):
 "The canvas of L read at places a, b (0..1): colour already times its cover, cover, metal, relief in mm."
 if not len(L):z=np.zeros(p.shape+(6,),'f');return z[...,:3],z[...,3],z[...,4],z[...,5]
 s=round(float(np.clip(p.s*1.25,.35,5200/max(W,H))),2);k=(id(L),s,round(W),round(H))
 if k not in _CANVAS:_CANVAS[k]=drawn_(L,W,H,s,seed)
 T=_CANVAS[k];h,w=T.shape[:2];u,v=(np.clip(a,0,1)*w-.5).astype('f'),((1-np.clip(b,0,1))*h-.5).astype('f');o=[cv.remap(T[...,i],u,v,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE) for i in range(6)];return np.dstack(o[:3]),o[3],o[4],o[5]
def turned_(p,turn,c):
 "Across and up on a thing lying flat; turn=1: its right side looks along +y."
 return (p.y-c[1],-(p.x-c[0])) if turn else (p.x-c[0],p.y-c[1])
def bind(p,w,tone=(110,60,36),art=(),spine=(),turn=0,c=(0,0),half=(200,300),j=40.,z=None,x0=0.,wear=.7,rough=.52,edge=None,mott=None,seed=1,sk=1.):
 """Book cover in leather with its art. Closed book: z = half its thickness, x0 = its back, boards from j to half[0]. z=None: the book lies open, boards from j to half[0] on both sides of the back.
 art covers one board (0 = at the back, 1 = fore edge), spine the back (0..1 round it). mott = (colour, amount, size mm): blotched leather. edge = colour of rubbed edges."""
 co,r,m,h,sl=leather(p,w,tone,rough=rough,k=4.,deg=8,wear=wear);q=soil(p);U,V=turned_(p,turn,c);v=(V+half[1])/(2*half[1]);W=half[0]-j;flat=step(np.abs(p.N[...,2]),.75,.93);f=1.
 if mott:
  for i,(col,am,mm) in enumerate(mott if isinstance(mott[0][0],(tuple,list)) else (mott,)):n1=look_up(table(301+i,256,256,9.,9.),U*9/mm+17*i,V*9/mm+31*np.sign(p.N[...,2]));n2=look_up(table(311+i,256,256,2.2,2.2),U*9/mm,V*9/mm);co=mix(co,am*step(.75*n1+.5*n2,-.1,1.1),lin(col))
 if z is None:a=(np.abs(U)-j)/W;s=U/(2*j)+.5;Ws=2*j;on=step(a*W,-1.,1.)*flat;sp=1-step(np.abs(U),j-2,j)
 else:a=(U-j)/W;l=j-x0+4;t=p.z+np.sign(p.z)*np.clip(U-x0,0,l)*sat(np.abs(p.z)/z*1.6-.6);Ws=2*(z+l);s=t/Ws+.5;on=step(a*W,-1.,1.)*flat;sp=(1-step(U,j-2,j))
 rub=sat(p.crest*(.75+.5*q.cloud))*wear
 for L,k,x,ww in((art,on,a,W),(spine,sp,s,Ws)):
  if not len(L):continue
  K,A,G,R_=laid_(p,L,x,v,ww,2*half[1],seed);e=k*sat(.96+.10*q.cloud-.35*sat(q.scr-.45)-.85*rub);co=co*(1-A*e)[...,None]+K*e[...,None]*(1+.07*q.cloud)[...,None];g=G*e;m=m*(1-A*e)+.75*g;r=r*(1-g)+(.36+.08*q.cloud)*g;sl=sl+rel(p,R_*k*sk);h=h+.05*np.clip(R_*k,-1.5,1.5)
 if z is not None:g=np.exp(-((U-j+3)/3.2)**2)*flat;co=co*(1-.45*g)[...,None]
 if edge:co=mix(co,.8*sat(1.3*rub+.0*q.cloud),lin(edge))
 return co,r,m,h,sl
def leaf(p,w,tone=(206,184,138),art=(),turn=0,c=(0,0),half=(200,300),seed=1,rim=(112,76,40),rimw=26.,rimk=.5,fox=.5,gut=.55,foxc=(138,98,54),ink=1.,fib=1.,bright=1.):
 "Written vellum. art = (one,) for a single sheet or (left, right) for an open book; rim, fox: browned edge and stains; gut: shadow at the back."
 q=soil(p);U,V=turned_(p,turn,c);H=2*half[1];v=(V+half[1])/H;k=np.sign(p.N[...,2])
 A1=look_up(table(321,256,256,14.,.8),U*1.1+k*41,V*1.7);A2=look_up(table(322,256,256,.8,14.),U*1.6,V*1.1+k*23);B=look_up(table(323,256,256,11.,11.),U*.42+7*seed,V*.42+k*9);B2=look_up(table(324,256,256,3.,3.),U*.8,V*.8+5*seed)
 co=lin(tone)*bright*(1+fib*(.030*A1+.030*A2)+.045*B+.02*B2)[...,None];co=mix(co,fox*sat(.35*step(B+.35*B2,.6,1.7)+.30*step(-B+.4*B2,1.1,2.)),lin(foxc))
 e=np.minimum(half[0]-np.abs(U),half[1]-np.abs(V));co=mix(co,rimk*sat(np.exp(-np.maximum(e,0)/rimw)*(1+.28*B+.15*B2)),lin(rim));r=.80+.03*A1;m=0*r;h=.5+.02*A1;R_=.05*A1+.05*A2+.20*B2
 if len(art)==2:
  g=np.exp(-np.abs(U)/(.05*half[0]))*gut+.35*gut*np.exp(-np.abs(U)/(.18*half[0]));co=co*(1-np.minimum(g,.85))[...,None]
 for i,L in enumerate(art):
  if not len(L):continue
  if len(art)==2:on=step((1 if i else -1)*U,0,1.);a=U/half[0] if i else 1+U/half[0];W=half[0]
  else:on=1.;a=U/(2*half[0])+.5;W=2*half[0]
  K,A,G,Z=laid_(p,L,a,v,W,H,seed+i);f=on*(p.N[...,2]>.05)*ink*sat(.95+.10*B2-.10*A1);co=co*(1-A*f)[...,None]+K*f[...,None];m=m+.7*G*f;r=r*(1-G*f)+.36*G*f;R_=R_+Z*f
 co=co*(1-.30*sat(.85-p.ao))[...,None];return dirt(p,q,co,r,m,h,rel(p,R_),grime=(74,54,30))
def sheets(p,w,tone=(168,146,104),turn=0,c=(0,0),prof=None,n_=15,half=None,dark=.5,cut=(1,1)):
 "Cut edges of many leaves. prof = rows (u, z under, z over) of an open book: the lines then follow its bend; without it they lie level."
 q=soil(p);U,V=turned_(p,turn,c)
 if prof is None:t=p.z*.40
 else:P=np.array(prof,'f');lo=np.interp(U,P[:,0],P[:,1]);hi=np.interp(U,P[:,0],P[:,2]);t=sat((p.z-lo)/np.maximum(hi-lo,1))*n_
 al=np.where(np.abs(p.N[...,0])>np.abs(p.N[...,1]),p.y,p.x);t=t+.35*look_up(table(331,64,256,14.,1.),al*.35,t*.3);i=np.floor(t).astype(int);f=t-i;g=np.random.default_rng(3).standard_normal(400);L=g[(i+200)%400];L2=look_up(table(332,256,256,12.,.7),al*.8,t*9.)
 ln=np.exp(-(np.minimum(f,1-f)/.16)**2)*(.55+.45*(g[(i*7+90)%400]>.1));co=lin(tone)*(1+.10*L+.07*L2+.05*q.cloud)[...,None]*(1-dark*ln)[...,None];co=co*(1-.8*step(np.abs(p.N[...,2]),.9,.99)*(prof is None))[...,None];r=.88+.02*L;return dirt(p,q,co,r,0*r,.5-.06*ln,rel(p,-.5*ln),grime=(80,58,32))
# -- weapons held before the eye (blades_daedric, 2026-12-25): shapes carry the ornament, paint gives light to edges and night to hollows
_CAV={}
_TAB={}
def tab_(*a):
 "table(), remembered: many small parts ask for the same one."
 if a not in _TAB:_TAB[a]=table(*a)
 return _TAB[a]
def cav_(p,near=0):
 "How open every texel lies to the sky (0 shut in, 1 free), worked out from the painted shape itself: no Blender."
 import os
 f='art/mesh.npz';key=(os.getcwd(),os.path.getmtime(f))
 if _CAV.get('key')!=key:
  on=np.load('art/Body_on.npy');C=np.load('art/Body_place.npy')[on];C=C[::max(1,len(C)//700000)].astype('f');M=[];n_=44
  for i in range(n_):
   z=1-2*(i+.5)/n_;a=i*2.39996;h=np.sqrt(1-z*z);d=np.array([h*np.cos(a),z,h*np.sin(a)],'f');u=np.cross(d,[0,0,1.] if abs(d[2])<.9 else [1.,0,0]);u=(u/np.linalg.norm(u)).astype('f');v=np.cross(d,u).astype('f');X,Y,Z=C@u,C@v,C@d;x0,y0=X.min()-2,Y.min()-2;s=min(2.4,2200/max(np.ptp(X)+4,np.ptp(Y)+4));W=int((np.ptp(X)+4)*s)+2;H=int((np.ptp(Y)+4)*s)+2;j=np.argsort(Z);b=np.full((H,W),-1e9,'f');b[((Y-y0)*s).astype(int)[j],((X-x0)*s).astype(int)[j]]=Z[j];M.append((d,u,v,x0,y0,s,cv.dilate(b,np.ones((3,3)))))
  _CAV.update(key=key,M=M)
 P=np.stack([p.x,p.y,p.z],-1)[::2,::2].astype('f');N=np.asarray(p.N,'f')[::2,::2];ok=(np.linalg.norm(N,axis=2)>.5)&np.isfinite(P).all(2);Q=P[ok];n_=N[ok];n_=n_/np.linalg.norm(n_,axis=1,keepdims=True);A=np.zeros(len(Q),'f');T=np.zeros(len(Q),'f');Q=Q+.45*n_
 for d,u,v,x0,y0,s,b in _CAV['M']:
  c=n_@d;k=np.nonzero(c>.08)[0]
  if not len(k):continue
  q=Q[k];i=((q@v-y0)*s).astype(int).clip(0,b.shape[0]-1);j=((q@u-x0)*s).astype(int).clip(0,b.shape[1]-1);g=b[i,j]-q@d;A[k]+=c[k]*np.where(g<.5,1.,sat(g/60.-.15));T[k]+=c[k]
 a=np.zeros(ok.shape,'f');a[ok]=A/np.maximum(T,1e-4);w=ok.astype('f');a=cv.GaussianBlur(a,(0,0),.9)/np.maximum(cv.GaussianBlur(w,(0,0),.9),1e-3);return np.clip(cv.resize(a,(p.x.shape[1],p.x.shape[0]),interpolation=cv.INTER_LINEAR),0,1)
def dread(p,w,base=(46,49,57),edge=(176,180,190),rough=.33,wear=1.,pit=(6,6,8),blood=0.,fleck=.0,metal=.95,hol=1.,streak=0.,bright=0.):
 "Daedric metal on real relief: dark body, bright worn ridges, black hollows. blood = red that has settled in the hollows; streak = polish lines along y; bright = how much of the open faces is rubbed bare."
 q=soil(p);A=cav_(p);f=n(p.S('Metal041A','Roughness',4,13));hz=n(p.S('Metal055A','Color',2.2,12));low=sat((.66-A)/.46)*hol;up=sat(1.25*p.crest*(.7+.45*q.cloud))*sat(1.15-low);up=np.maximum(up,bright*sat(.35+.9*(A-.62)/.38+.35*q.cloud)*(1-low));c=lin(base)*np.clip(1+.13*hz+.07*f+.12*q.cloud,.45,1.6)[...,None];c=mix(c,sat(up*wear),lin(edge)*np.clip(1+.06*hz+.05*f,.7,1.3)[...,None])
 if streak:t=look_up(tab_(77,512,64,1.,60.),p.x*6,p.y*.35);c=c*np.clip(1+streak*t,.6,1.5)[...,None]
 c=c*(1-.80*low)[...,None]+lin(pit)*low[...,None];r=rough+.05*f+.05*hz+.05*q.cloud-.09*up+.34*low;m=metal-.45*low
 if blood:g=sat(blood*(low*1.5-.25+.25*q.cloud));c=mix(c,g,lin((112,10,8)));r=mix(r[...,None],g,lin((.36,)))[...,0];m=m*(1-.7*g)
 return clean(p,q,c,np.clip(r,.1,.95),m,.5+.01*f+.006*hz,p.slope('Metal041A',3.,2.2,12),grime=(22,20,20))
def keen(p,w,ex=None,two=None,ham=7.,wave=2.2,tone=(212,214,218),body=(120,124,134),nick=.6,grain=1.,rough=.2):
 "Polished blade: bright ground edge, a misty waving temper line, darker folded steel behind it. ex = cutting edge as (ys, xs); two = (ys, half widths, middles) for two edges; mm."
 q=soil(p);d=np.abs(p.x-np.interp(p.y,*ex)) if ex else np.interp(p.y,two[0],two[1])-np.abs(p.x-np.interp(p.y,two[0],two[2]));y=p.y;W=wave*(.55*np.sin(y/5.1+1.3*np.sin(y/23.))+.45*look_up(tab_(5,64,1024,26.,1.),y*3.2,0*y));e=d-ham-W;in_=step(-e,-.5,.9);mist=np.exp(-(e/1.5)**2)+.45*np.exp(-((e-2.4)/2.6)**2)*(e>0)
 g=look_up(tab_(91,512,512,34.,1.1),p.y*3.+10*look_up(tab_(92,256,256,9,9),p.y*.6,p.x*2.),p.x*9.+4*look_up(tab_(93,256,256,12,8),p.y*.8,p.x*3.));l=look_up(tab_(77,512,64,1.,60.),p.x*14,p.y*.5);c=lin(body)*(1+.13*grain*g+.05*l)[...,None];c=mix(c,in_,lin(tone)*(1+.045*l+.02*g)[...,None]);c=mix(c,.75*sat(mist),(232,234,238));r=rough+.05*in_+.10*sat(mist)+.03*l+.03*g+.05*q.film
 k=sat(look_up(tab_(17,64,2048,1.,1.6),y*5,0*y)-1.9)*np.exp(-(d/.55)**2)*nick;c=c*(1-.5*k)[...,None];hair=step(np.abs(d-.7),.45,.15);c=mix(c,.7*hair,(240,241,243));return clean(p,q,c,np.clip(r,.08,.9),.97+0*r,.5+0*r,p.slope('Metal041A',5.,.5,12),grime=(40,37,34))
def gore(p,w,lo=(58,4,6),hi=(206,20,16),hot=(255,92,60),rough=.16,metal=.12):
 "Red that runs in a blade or a vein: glassy, deep at its sides, molten in the middle."
 q=soil(p);A=cav_(p);v=look_up(tab_(41,256,256,2.2,12.),p.y*2.2,p.x*4.)*.5+look_up(tab_(42,256,256,2.,5.),p.y*5,p.x*6+p.z*4)*.35;t=sat(.40+.42*A+.24*v);c=lin(lo)+(lin(hi)-lin(lo))*t[...,None];c=mix(c,.55*sat(v-.55)*step(A,.4,.8)+.22*sat(p.crest),lin(hot));return clean(p,q,c,rough+.05*q.film+.1*(1-A),metal+0*t,.5+0*t,np.zeros(p.shape+(2,),'f'),grime=(24,6,6))
def ruby(p,w,lo=(26,0,2),hi=(214,16,14),glint=(255,170,150),rough=.07):
 "Set stone, polished: near black round its foot, burning where light gathers opposite the lamp, flaws inside."
 q=soil(p);A=cav_(p);N=np.asarray(p.N,'f');f=look_up(tab_(32,256,256,2.2,7.),p.x*7+p.y*2,p.y*5+p.z*3);t=sat(.10+.62*A-.34*N[...,1]-.22*N[...,0]+.13*f);c=lin(lo)+(lin(hi)-lin(lo))*(t**1.25)[...,None];c=mix(c,.5*sat(-N[...,1]*1.2-.25)*sat(A*1.4-.3),(255,64,40));c=mix(c,sat((.45*N[...,1]-.35*N[...,0]+.82*np.abs(N[...,2])-.955)*26),lin(glint));return clean(p,q,c,rough+.03*q.film,0*t,.5+0*t,np.zeros(p.shape+(2,),'f'),grime=(14,4,4))
def hide(p,w,tone=(38,43,56),light=(104,116,142),rough=.42,metal=.25,line=1.):
 "Scales, cord or hard leather in one tone: rubbed ridges, black between, fine ribs along each piece."
 q=soil(p);A=cav_(p);a=n(p.S('Leather037','Height',6,91));g=look_up(tab_(61,256,256,1.2,20.),p.x*7+p.z*7,p.y*2.);low=sat((.70-A)/.5);up=sat(p.crest*(.75+.5*q.cloud)+.30*step(A,.8,1.));c=lin(tone)*np.clip(1+.12*a+.16*line*g+.18*q.cloud,.5,1.6)[...,None];c=mix(c,.8*up,lin(light)*(1+.10*g)[...,None]);c=c*(1-.82*low)[...,None]+4*low[...,None];return clean(p,q,c,np.clip(rough+.06*a+.05*q.cloud-.08*up+.3*low,.1,.95),metal*(1-low),.5+.05*a,p.slope('Leather037',6.,.7,91),grime=(16,14,14))
