"""The netch cuirass's hides laid flat: a = degrees round the body (0 front, + to the picture's right), v = height mm. Heights in mm, colours 0-255. Everything that lies on the body is made here, at q pixels per mm, whatever the number of triangles. -> canvas.npz"""
import numpy as np,cv2 as cv,json,time,os
import folders;W_=folders.S(folders.WORK);K=2.7;q=float(os.environ.get('PQ','3'));PAD=30;TOP=142;BOT=-382;W=int((360+2*PAD)*K*q);HH=int((TOP-BOT)*q);sat=lambda x:np.clip(x,0,1)
X=lambda a:(np.asarray(a,float)+180+PAD)*K*q;Y=lambda v:(TOP-np.asarray(v,float))*q
aa=((np.arange(W)/(K*q)-180-PAD)[None]).astype('f');vv=(TOP-np.arange(HH)/q)[:,None].astype('f');rng=np.random.default_rng(3)
blur=lambda x,mm:(lambda f:cv.resize(cv.GaussianBlur(cv.resize(x,None,fx=1/f,fy=1/f,interpolation=cv.INTER_AREA),(0,0),mm*q/f),(W,HH),interpolation=cv.INTER_LINEAR))(max(1,int(mm*q/3))) if mm*q>4 else cv.GaussianBlur(x,(0,0),mm*q)
def N(sx,sy=None,seed=0):
    "Slow noise, patches of sx by sy mm, spread 1; the back joins up."
    sy=sy or sx;g=np.random.default_rng(seed);n=max(3,int(round(360*K/sx)));m=int(HH/q/sy)+4;t=g.standard_normal((m,n)).astype('f');k=int(np.ceil(n*PAD/360))+1;t=np.concatenate([t[:,-k:],t,t[:,:k]],1);x=((aa+180)/360*n+k-.5)*np.ones((HH,1),'f');y=np.arange(HH,dtype='f')[:,None]/q/sy*np.ones((1,W),'f')+1;x=x+WARP[0]*min(.5,8/sx);y=y+WARP[1]*min(.5,8/sy);return cv.remap(t,x.astype('f'),y.astype('f'),cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)*1.45
WARP=[np.zeros((HH,W),'f')]*2;WARP=[N(34,34,501)+.45*N(13,13,503),N(34,34,502)+.45*N(13,13,504)] # nothing on a hide runs dead straight
def curve(Q,n=8,shut=False):
    Q=np.array(Q,float);P=np.concatenate([Q[-1:],Q,Q[:2]]) if shut else np.concatenate([Q[:1],Q,Q[-1:]]);o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for t in np.linspace(0,1,n+1)[:-1]:o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+([] if shut else [P[-2]]))
sh=lambda L:[np.stack([X(L[:,0]+o),Y(L[:,1])],1) for o in(-360,0,360)]
def fill(L):
    m=np.zeros((HH,W),'u1')
    for s in sh(L):cv.fillPoly(m,[np.int32(s*16)],255,cv.LINE_AA,4)
    return m.astype('f')/255
def line_d(L,far=60):
    "Distance (mm) from a drawn line."
    m=np.full((HH,W),255,'u1')
    for s in sh(np.array(L,float)):cv.polylines(m,[np.int32(s*16)],False,0,1,8,4)
    return np.minimum(cv.distanceTransform(m,cv.DIST_L2,5)/q,far)
g_=lambda d,w:np.exp(-(d/w)**2)
def bump(a,v,ra,rv,rot=0.):
    "Soft spot at (a, v): ra degrees, rv mm."
    o=np.zeros((HH,W),'f')
    for k in(-360,0,360):
        x,y=(aa-a-k)/ra,(vv-v)/rv
        if rot:x,y=x*np.cos(rot)+y*np.sin(rot),y*np.cos(rot)-x*np.sin(rot)
        o=o+np.exp(-x*x-y*y)
    return o
mix=lambda c,k,t:c*(1-k[...,None])+np.asarray(t,'f')*k[...,None]
H=np.zeros((HH,W),'f');C=np.zeros((HH,W,3),'f');R=np.full((HH,W),.7,'f');M=np.zeros((HH,W),'f');G=np.zeros((HH,W,2),'f') # grain: fine, fibrous
def hide(tone,dark,pale,seed,big=60.,mot=1.,rough=.62,stretch=1.):
    A=N(big,big*stretch,seed);B=N(big*.38,big*.38*stretch,seed+1);D=N(9,9*stretch,seed+2);E=N(3.2,3.2*stretch,seed+3);n=.52*A+.34*B+.20*D+.10*E;c=np.ones((HH,W,1),'f')*np.array(tone,'f');c=mix(c,sat(n*.62)*mot,dark);c=mix(c,sat(-n*.55-.12)*mot,pale);c*=(1+.07*D+.06*E)[...,None];return c,rough+.05*B+.04*D,.35*B+.22*D+.10*E
def put(L,t,mat,grain=(1.,0.),puff=0.,extra=None,edge=.45,grime=.8,cut=(150,118,84),soft=1.5,wave=1.0,under=4.):
    "Lay a cut piece of hide of thickness t over what is there."
    global H,C,R,G
    L=np.array(L,float)
    if wave:s=np.arange(len(L));L=L+np.stack([wave*(np.sin(s*1.7)+.6*np.sin(s*.61+1))/K,wave*(np.cos(s*1.3)+.6*np.sin(s*.47))],1)*.8
    m=fill(L);z=np.uint8(m>.5);d=cv.distanceTransform(z,cv.DIST_L2,5)/q;o=cv.distanceTransform(1-z,cv.DIST_L2,5)/q;c,r,h=mat;film=sat(.65+.35*N(14,14,int(t*97)+5))
    C=C*(1-grime*(.75*np.exp(-o/3.)+.35*np.exp(-o/11.))*film*(1-m))[...,None];top=blur(H,under)+t*np.sqrt(sat(d/soft))+puff*(1-np.exp(-(d/18)**2))+h*sat(d/4)+(extra*sat(d/6) if extra is not None else 0)
    c=c*(1-grime*(.55*g_(d-5.5,4.)+.30*np.exp(-d/16))*film)[...,None];c=mix(c,edge*sat(1.6-d/1.5)*sat(.55+.5*N(7,7,int(t*31)+9)),cut);H=H*(1-m)+top*m;C=C*(1-m[...,None])+c*m[...,None];R=R*(1-m)+r*m
    for i in(0,1):G[...,i]=G[...,i]*(1-m)+grain[i]*m
    return L,d*(m>.5),m
ST=[] # stitches that also get a real thong
def stitch(p0,p1,r=1.7,tone=(168,140,98),pull=1.,keep=0,hole=1.):
    "One thong stitch: two punched holes, the pull between them, a twisted strand."
    c0,c1=np.array([X(p0[0]),Y(p0[1])]),np.array([X(p1[0]),Y(p1[1])]);l=np.linalg.norm(c1-c0)
    if l<2:return
    full_=r;tone=np.array(tone)*rng.uniform(.62,1.08);r=r*.8 if keep else r;t=(c1-c0)/l;pad=int(8*q)
    for o in(-1,0,1):
        s=np.array([o*360*K*q,0]);a,b=c0+s,c1+s;x0,x1=int(min(a[0],b[0]))-pad,int(max(a[0],b[0]))+pad;y0,y1=max(0,int(min(a[1],b[1]))-pad),min(HH,int(max(a[1],b[1]))+pad)
        if x1<0 or x0>W or y1<=y0:continue
        x0,x1=max(0,x0),min(W,x1);y,x=np.mgrid[y0:y1,x0:x1].astype('f');u=((x-a[0])*t[0]+(y-a[1])*t[1])/q;w=((x-a[0])*-t[1]+(y-a[1])*t[0])/q;L=l/q;e=np.s_[y0:y1,x0:x1];h=np.zeros_like(u)
        for z in(0,L):h=np.maximum(h,g_(np.hypot((u-z)*.8,w),r*1.25))
        H[e]-=pull*1.1*np.exp(-((u-L/2)/(L*.55))**2-(w/4.2)**2)+2.2*hole*h;C[e]*=(1-.88*hole*np.clip(h*1.25,0,1)-.30*np.exp(-(w/4)**2)*((u>-3)&(u<L+3))*(1-h))[...,None]
        f=0*u if keep else np.clip(1-(w/(r*(1-.25*abs(2*u/L-1)**3)))**2,0,1);k=np.clip((u+.3)*2,0,1)*np.clip((L+.3-u)*2,0,1);p=np.sqrt(f)*k;on=np.clip(p*3.,0,1);arc=np.sqrt(np.clip(1-(2*u/L-1)**2,0,1));H[e]=H[e]*(1-on)+(H[e]+r*(.35+1.1*arc)*np.maximum(p,.01)+.8*pull)*on;tw=.5+.5*np.sin(u*2.4+w*2.);C[e]=C[e]*(1-on[...,None])+tone*(.42+.62*p*(.8+.2*tw))[...,None]*on[...,None];R[e]=R[e]*(1-on)+.74*on;G[e]*=(1-on)[...,None]
    if keep:ST.append([*map(float,p0),*map(float,p1),float(full_),*[float(z) for z in tone]])
def inward(L):
    P=L*[K,1];t=np.roll(P,-1,0)-np.roll(P,1,0);t/=np.linalg.norm(t,axis=1,keepdims=True);n=np.stack([-t[:,1],t[:,0]],1);ar=(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1)).sum();return P,t,n if ar>0 else -n
def whip(L,ok,gap=11.,inb=6.5,out=5.,r=1.7,lean=3.,keep=0,tone=(168,140,98),long=None):
    P,t,n=inward(L);s=np.r_[0,np.linalg.norm(np.diff(np.concatenate([P,P[:1]]),axis=0),axis=1).cumsum()];z=0.;last=None
    while z<s[-1]-gap*.5:
        i=min(len(P)-1,np.searchsorted(s,z,'right')-1);k=(z-s[i])/max(1e-6,s[i+1]-s[i]);c=P[i]*(1-k)+P[(i+1)%len(P)]*k;a,v=c[0]/K,c[1]
        if ok(a,v):
            j=rng.normal(0,.9,5);f=long(a,v) if long else 1.;p0=c+n[i]*(inb*f+j[0])+t[i]*(lean/2+j[1]);p1=c-n[i]*(out*f+j[2])-t[i]*(lean/2+j[3])
            if last is not None and min(np.linalg.norm(p0-last[0]),np.linalg.norm(p1-last[1]))<gap*.55:z+=gap*.25;continue # round a point: one thong for each pair of holes, never crossing
            last=(p0,p1);stitch((p0[0]/K,p0[1]),(p1[0]/K,p1[1]),r*rng.uniform(.85,1.12),tone,keep=keep)
        z+=gap*rng.uniform(.86,1.14)
def crack(L,w=.8,dep=1.6,dark=.9,n=6):
    "A thin cut or crease."
    global H,C
    d=line_d(curve(L,n) if len(L)>2 else L);k=g_(d,w);H-=dep*k;C*=(1-dark*k)[...,None];return d
_NZ={};HO=[0.]
def tear(L,w=1.,dep=2.4,seed=0,n=6):
    "A worn split in the hide: uneven, broken, thin at its ends, brown inside, lips a little up."
    global H,C
    if not _NZ:_NZ.update(a=N(5,5,801),b=N(15,15,802))
    g=np.random.default_rng(int(abs(L[0][0]*7+L[0][1]*13)));Q=curve(L,n) if len(L)>2 else np.linspace(L[0],L[1],9);Q=Q+g.normal(0,1.,Q.shape)*[.4/K,.4]*np.minimum(1,np.minimum(np.arange(len(Q)),np.arange(len(Q))[::-1]))[:,None];d=line_d(Q);l=np.linalg.norm(np.diff(Q*[K,1],axis=0),axis=1).sum()
    ends=[np.hypot((aa-e[0])*K,vv-e[1]) for e in(Q[0],Q[-1])];tp=sat(np.minimum(*ends)/(.38*l));W_=w*(.25+1.15*tp)*(.85+.45*_NZ['a']).clip(.25,1.9)*sat(1.15+.9*_NZ['b']);k=sat(1.35*np.exp(-(d/np.maximum(W_,.12))**2))*sat(W_/(.45*w));lip=np.exp(-((d-W_*1.9)/(1.1*w+.4))**2)*(k<.5)*sat(W_/(.6*w))
    H+=.42*dep*lip-dep*k;C[:]=mix(C,.22*lip*sat(.6+.6*_NZ['a']),(120,74,42));C[:]=mix(C,.9*k,(34,21,14));C*=(1-.22*np.exp(-d/5)*tp*(1-k))[...,None]
def seam(L,gap=4.,r=.9,tone=(140,114,82)):
    "Fine stitching along a line, in a pressed groove."
    global H,C
    Q=curve(L,10);d=line_d(Q);H-=1.0*g_(d,2.2);C*=(1-.55*g_(d,2.6))[...,None];P=Q*[K,1];s=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()]
    for z in np.arange(0,s[-1]-gap,gap):f=lambda z:(np.interp(z,s,Q[:,0]),np.interp(z,s,Q[:,1]));stitch(f(z+.5),f(z+gap*.72),r,tone,pull=.2,hole=.6)
def make():
    global H,C,R,M,G
    # -- the jerkin: reddish brown over the shoulders, olive on the flanks, near black at the spine
    c,r,h=hide((62,37,22),(29,18,12),(96,60,35),1,60);ol,_,h2=hide((78,60,36),(38,28,18),(116,94,58),5,46,1.,stretch=.7);k=sat((-28-vv)/40+.35*N(30,30,8))*sat((-vv+400)/50);c=c*(1-.38*sat((np.abs(aa)-104)/26))[...,None];C[:]=mix(c,k,0)+ol*k[...,None];R[:]=r+.03;H[:]=3.+h*.8+k*h2*.5;G[...,0]=1.
    crease=np.zeros((HH,W),'f')
    for i,(a,v,b,w) in enumerate(((-128,-20,-92,-44),(-122,30,-96,-6),(92,-46,132,-24),(100,-2,128,22),(-138,-60,-100,-70),(98,-72,138,-86))):d=line_d(curve([(a,v),((a+b)/2,(v+w)/2-9),(b,w)]));crease+=2.4*g_(d-3.5,5)-2.*g_(d,2.6)
    H+=crease;C*=(1+.05*crease)[...,None].clip(.6,1.3)
    # -- shoulder pieces
    for s in(-1,1):L,d,m=put(curve([(s*62,146),(s*66,112),(s*76,92),(s*90,84),(s*112,80),(s*132,86),(s*142,104),(s*146,146),(s*100,160)],8,True),2.2,hide((62,39,24),(36,23,15),(92,60,36),11+s,55),puff=1.,edge=.3);whip(L,lambda a,v:v<112 and abs(a)>70,gap=10,r=1.3,inb=5,out=4)
    # -- pale pieces under the chest, on both flanks
    L,d,m=put(curve([(-66,-82),(-80,-80),(-95,-99),(-106,-122),(-119,-152),(-112,-172),(-80,-168),(-50,-160),(-42,-120)],8,True),2.,hide((112,88,56),(62,46,30),(158,130,88),21,40),puff=1.5,wave=.5,edge=.2,extra=1.5*np.sin(vv*.33+2.2*np.sin(aa*.09)+N(40,30,22))*sat((-128-vv)/14));w=sat((-130-vv)/16)*m*.8;C[:]=mix(C,w*.55,(74,54,42));seam([(-76,-82),(-95,-101),(-106,-124),(-118,-150)],gap=4.6)
    L,d,m=put(curve([(48,-90),(70,-74),(90,-98),(108,-122),(128,-156),(144,-184),(120,-178),(96,-154),(60,-150),(46,-142)],8,True),2.,hide((124,98,62),(70,52,33),(172,142,96),25,44),puff=2.,wave=.5,edge=.25)
    # -- the panel with the brand
    lower=np.array([(-60,-250),(-60,-120),(-30,-96),(0,-92),(40,-90),(54,-96),(57,-250)],float);bk=hide((94,68,52),(50,34,26),(140,108,86),31,50,1.);L,d,m=put(lower,2.4,bk,puff=1.,wave=0,edge=.1)
    pal=sat(bump(-22,-206,20,15)+bump(30,-196,12,22)+.7*bump(4,-206,9,8))*m;C[:]=mix(C,.55*pal*sat(.8+.3*N(12,12,33)),(152,120,96));d=crack([(-46,-214),(-26,-224),(-9,-222),(0,-209),(10,-221),(30,-222),(50,-206)],1.,1.6,.7);H+=2.*g_(d-4,4)*m;C*=(1-.35*g_(d,5)*(vv<-205))[...,None]
    seam([(-47,-138),(-47.5,-180),(-47,-232)],gap=5.);d=line_d([(49.5,-104),(49.5,-205)]);H+=3.4*np.sqrt(sat(1-(d/6)**2));C[:]=mix(C,.5*sat(1-(d/6)**2),(128,92,68));crack([(47.2,-104),(47.2,-208)],.6,1.);crack([(51.8,-104),(51.8,-208)],.6,1.);seam([(49.5,-108),(49.5,-204)],gap=5.5,r=.8)
    b0,b1=np.array([11.,-229.]),np.array([36.,-134.]);ax=(b1-b0)*[K,1];ln=np.linalg.norm(ax);ax/=ln;x_=(aa-b0[0])*K;y_=vv-b0[1];t=(x_*ax[0]+y_*ax[1])/ln;s=(x_*ax[1]-y_*ax[0]) # t 0..1 up the brand, s mm across
    def el(tc,sc,rt,rs,w):e=np.sqrt(((t-tc)*ln/rt)**2+((s-sc)/rs)**2);return g_((e-1)*min(rt,rs),w)
    def sg(p,z,w):
        a,b=np.array(p,float)*[ln,1],np.array(z,float)*[ln,1];P=np.stack([t*ln-a[0],s-a[1]],-1);D=b-a;u=sat((P@D)/(D@D));return g_(np.linalg.norm(P-u[...,None]*D,axis=-1),w)
    br=np.max([el(.76,0,15,12.5,2.2),el(.76,0,8.,5.5,2.1),sg((.70,0),(.82,0),1.4),sg((.92,-3),(1.02,-9),1.4),sg((.92,3),(1.03,5),1.4),sg((.88,9),(.97,15),1.3),sg((.60,0),(.66,-10),1.5),sg((.60,0),(.66,10),1.5),el(.46,0,14,10.5,2.3),el(.46,-4,5,3.2,1.3),el(.46,4,5,3.2,1.3),sg((.52,-12),(.58,-17),1.4),sg((.40,11),(.34,16),1.4),sg((.32,0),(.38,-9),1.6),sg((.32,0),(.38,9),1.6),sg((.32,0),(.24,-3),1.6),el(.21,0,9,7,2.),sg((.14,-4),(-.02,-9),1.5),sg((.14,4),(.02,10),1.5),sg((.05,-9),(.02,-15),1.3),sg((.10,7),(.11,14),1.3)],0);bn=sat(br*1.4)*sat(1.+.35*N(5,5,37));H-=1.5*bn;C[:]=mix(C,.93*bn,(13,8,7));C*=(1-.35*sat(blur(br,3.)*2.))[...,None];R[:]=R+.12*bn
    # -- belly: thick folds of scaly hide, arched, black between
    # chevrons one over the other, their tips up, every rim thick and the gap under it black
    mir=lambda n:(n+n[:,::-1])*.7;t_=-(vv+226+20*(np.abs(aa)/42)**1.3)+3.*mir(N(26,26,43))+1.1*N(8,8,45);x_=aa*K/74.+.5+.05*(N(40,40,44)-N(40,40,44)[:,::-1]);h_=17.;d1=np.full((HH,W),99.,'f');d2=d1.copy();row=np.zeros((HH,W),'f')
    for j_ in range(-1,11):e_=t_-(j_*h_+.72*h_*np.abs(2*((x_+.5*(j_%2))%1)-1));d1=np.where(e_>=0,np.minimum(d1,e_),d1);d2=np.where(e_<0,np.minimum(d2,-e_),d2);row+=e_>=0
    d1*=.84;d2*=.84;sc=4.6*np.sqrt(sat(d1/4.2))*(1-.55*sat(d1/15.))-1.5*np.exp(-(d2/1.7)**2);mt=hide((132,103,78),(96,72,53),(176,144,112),41,34,.7);b_=np.concatenate([curve([(-62,-247),(-40,-241),(-18,-235),(0,-231),(18,-234),(40,-239),(62,-245)],8),np.array([(62,-345.),(-62,-345.)])]);L,d,m=put(b_,1.6,mt,(.8,.0),puff=1.,wave=0,edge=0.,grime=.8,extra=sc+.35*np.sin(d1*1.9+N(12,12,46))*sat(d1/3)*sat(.4+.6*N(20,20,47)))
    C[:]=mix(C,m*.45*np.exp(-((d1-2.6)/1.8)**2)*sat(.7+.4*N(8,8,48)),(196,164,128));C*=(1-m*.94*np.exp(-(d2/1.9)**2))[...,None];C*=(1-m*.55*np.exp(-d2/5.5))[...,None];C*=(1-m*.8*np.exp(-(d1/.7)**2))[...,None]
    L=curve([(-62,-250),(-40,-244),(-18,-238),(0,-234),(18,-237),(40,-242),(62,-248),(62,-244),(0,-229),(-62,-246)],6,True)
    for a in np.arange(-54,57,4.1):y=np.interp(a,[-62,-40,-18,0,18,40,62],[-250,-244,-238,-234,-237,-242,-248])+rng.normal(0,1);l=rng.normal(0,1.2);stitch((a+l*.3,y+6.5),(a-l*.6,y-7),1.6,(172,146,106))
    # -- tan patch, warty
    T=curve([(-52,-186),(-68,-176),(-92,-168),(-118,-174),(-138,-184),(-152,-212),(-160,-262),(-158,-332),(-140,-362),(-80,-364),(-55,-356),(-57,-300),(-54,-236)],8,True);wt=np.zeros((HH,W),'f');wd=np.zeros((HH,W),'f')
    for a,v,k in((-104,-222,1.),(-121,-268,.8),(-94,-206,.6),(-148,-246,.7),(-72,-246,.6),(-84,-262,.5),(-132,-208,.6),(-140,-284,.7)):wt+=k*(6.5*bump(a,v,3.6,8)-5.*bump(a+.6,v-1,1.4,3.4));wd+=k*bump(a+.6,v-2,2.2,4.6)
    fade=lambda l:sat(1-((vv-(l[0][1]+l[2][1])/2)/(abs(l[0][1]-l[2][1])*.62))**2);fo=sum(k*fade(l)*(g_(line_d(curve(l)),8)-.8*g_(line_d(curve(l))-9,5)) for k,l in((3.6,[(-70,-184),(-66,-215),(-69,-262)]),(3.,[(-88,-196),(-84,-236),(-90,-290)]),(2.4,[(-112,-186),(-110,-230),(-118,-262)]),(2.6,[(-134,-200),(-129,-246),(-134,-280)])));L,d,m=put(T,3.4,hide((178,119,75),(116,70,45),(207,154,106),45,30,.95,stretch=1.15),(.7,.55),puff=2.5,extra=wt+fo,wave=1.4,cut=(190,150,104));C[:]=mix(C,.8*sat(wd)*m,(40,22,14));C*=(1+.05*fo*m)[...,None].clip(.5,1.25)
    whip(L,lambda a,v:v>-285 and not(a<-150),gap=9.5,inb=6.5,out=6,r=1.7);crack([(-50,-190),(-53,-236),(-55,-290)],1.6,1.2,.6)
    # -- the dark tooled panel
    P_=curve([(56,-146),(68,-139),(84,-141),(100,-146),(114,-160),(130,-174),(144,-186),(152,-214),(164,-226),(168,-290),(168,-362),(100,-364),(58,-360),(57,-290),(55,-210)],8,True);tl=np.zeros((HH,W),'f')
    for a,v0,v1 in((63,-152,-350),(66.5,-150,-350),(72,-152,-350),(77,-156,-350),(122,-214,-350),(125.5,-212,-350),(133,-216,-350)):tl=np.maximum(tl,g_(line_d([(a,v0),(a+.4,(v0+v1)/2),(a,v1)]),1.3))
    L,d,m=put(P_,3.2,hide((56,37,29),(26,17,14),(94,68,56),51,48),puff=1.5,extra=-1.8*tl,wave=1.);C*=(1-.7*tl*m)[...,None];pl=sat(bump(94,-172,11,17)+.8*bump(130,-196,8,13))*m;C[:]=mix(C,.6*pl*sat(.8+.3*N(10,10,53)),(140,108,90));whip(L,lambda a,v:v>-285 and a<150,gap=10.5,inb=6.5,out=6,r=1.8)
    # -- the spine: dark ground; the straps and rings on it are real parts, their shade and holes are laid down here
    g=[(180-34,104),(180,112),(180+34,104),(180+38,40),(180+37,-20),(180+34,-100),(180+31,-190),(180+27,-222),(180,-230),(180-27,-222),(180-31,-190),(180-34,-100),(180-37,-20),(180-38,40)];gm=fill(curve(g,8,True));dd=cv.distanceTransform(np.uint8(gm<.5),cv.DIST_L2,5)/q;di=cv.distanceTransform(np.uint8(gm>.5),cv.DIST_L2,5)/q
    H[:]=H+2.6*np.sqrt(sat(dd/1.6))*(1-gm)-1.6*gm;C*=(1-.72*np.exp(-dd/13)*(1-gm))[...,None];dk,_,dh=hide((46,32,26),(24,16,14),(68,49,40),61,30);C[:]=C*(1-gm[...,None])+dk*gm[...,None];H+=.6*dh*gm;C*=(1-.35*np.exp(-di/7)*gm)[...,None];crack([(180,108),(180,-60),(180,-228)],1.4,2.6,.9)
    RB=bands()
    for a,v in RB['mid']:C[:]=mix(C,.7*sat(1.6*bump(a,v,3.4,8.5)),(92,66,52))
    rb,rh=np.zeros((HH,W),'f'),np.zeros((HH,W),'f')
    for (a0,v0),(a1,v1) in RB['straps']:m0=(a0+a1)/2,(v0+v1)/2-3;d=line_d(curve([(a0,v0),m0,(a1,v1)]));k=np.sqrt(sat(1-(d/8.5)**2));rb=np.maximum(rb,k);C*=(1-.5*np.exp(-np.maximum(0,d-7)/4)*(d<30))[...,None]
    c,r,h=hide((92,74,66),(50,38,34),(138,118,110),65,18);C[:]=mix(C,0*rb,0)*(1-sat(rb*2.5)[...,None])+c*(.45+.55*rb[...,None])*sat(rb*2.5)[...,None]
    for a,v in RB['outer']:s=np.sign(((a+180)%360-180)) # a thong through two holes beside each outer ring
    for a,v in RB['outer']:s=1 if a<180 else -1;stitch((a+s*-.5,v+1),(a-s*7.6,v+4.5),1.7,(120,98,70));stitch((a+s*-.5,v-3),(a-s*7.4,v-5.),1.6,(120,98,70))
    # the way in goes on below the rings: two bound edges, a dark slit
    for s in(-1,1):L=np.array([(180+s*2.2,-226),(180+s*12.5,-226),(180+s*12.5,-368),(180+s*2.2,-368)],float);L,d,m=put(L,3.,hide((92,64,48),(48,32,24),(132,98,76),67+s,24),puff=1.5,wave=.3);seam([(180+s*10,-230),(180+s*10,-366)],gap=5,r=.8)
    C*=(1-.9*g_(np.abs((aa%360)-180)*K,4.5)*(vv<-222))[...,None];H-=3.*g_(np.abs((aa%360)-180)*K,4.)*(vv<-222)
    # -- the chest: one big rough skin, torn and mended
    Q=curve([(-82,98),(-73,64),(-68,24),(-69.5,-18),(-75,-50),(-70,-76),(-58,-106),(-45,-132),(-31,-151),(-18,-160),(-7,-149),(3,-128),(14,-110),(27,-96),(44,-94),(59,-82),(70,-62),(71,-34),(66,2),(65,34),(68,76),(72,108),(66,140),(0,152),(-66,146),(-80,122)],8,True)
    v1=lambda a:86-.36*(a-20);v2=lambda a:15-.05*(a-20);on=lambda a0,w:sat((aa-a0)/w)
    wv=2.2*N(46,46,66);fz=sat(.85+.3*N(30,12,67));f1=8.*g_(vv-(v1(aa)-17)+wv,10)*on(4,34)*fz-5.*g_(vv-v1(aa)+wv,5.5)*on(8,30)*fz;f2=8.5*g_(vv-(v2(aa)+13)+.6*wv,9)*on(-8,30)-6.5*g_(vv-v2(aa)+.6*wv,4.8)*on(4,20)*sat(.9+.3*N(24,9,68))
    ridge=5.*np.sqrt(sat(1-((aa+2.2+.5*np.sin(vv*.13))*K/6.2)**2))*sat((24-vv)/6)*sat((vv+60)/12);pt=sat(1.9*np.exp(-np.maximum(0,np.abs(aa+3)-19-3*N(16,16,71))**2/60-np.maximum(0,np.abs(vv+8)-38-9*N(14,14,72))**2/220)-.35)
    rag=.17*N(9,9,73)+.12*N(4,4,74);F_=np.maximum(np.maximum(bump(-17.5,6,10.5,7.5,.12),bump(-12.5,-38,6.5,13.5)),.85*bump(-15,26,10.5,3.6))*(1+rag);F_=F_*(vv<36)*(vv>-64);hole=sat((F_-.52)/.10);rust=sat((F_-.10)/.42)**.9*(1-hole);lipz=sat((F_-.38)/.10)*(1-hole);gy,gx=np.gradient(blur(F_,1.2));up_=gy/(np.hypot(gx,gy)+1e-7);lipz=lipz*sat(.30-.9*up_);pits=-4.4*hole+2.4*lipz*sat(.9+.5*N(6,6,77));slab=1.6*sat((aa-3)/2)*sat((19-aa)/2)*sat((-1-vv)/3)*sat((vv+52)/8);dim=3.*bump(-50,-20,24,60)
    c,r,h=hide((84,58,37),(43,29,20),(126,95,62),75,50,1.05,.68);c*=(1-.38*sat(N(7,5,751)*.8)*sat(.6+.5*N(30,30,752)))[...,None];fib=N(26,3.4,77);c*=(1+.07*fib+.05*N(5,14,78))[...,None]
    sd=sat((-14-aa)/16);c=mix(c,.10*sd*sat(.8+.4*N(24,18,82)),(150,112,68));c*=(1.+.10*sd-.12*sat((aa-4)/16)*sat((30-vv)/20))[...,None];c=mix(c,.70*pt*sat(.75+.3*N(8,8,79)),(92,53,32));c=mix(c,.5*sat(slab/1.6)*sat(.7+.4*N(9,9,80)),(116,70,40));c=mix(c,.6*sat(ridge/5),(150,102,58));L,d,m=put(Q,4.,(c,r+.05*pt,h+.12*fib),(.55,1.),puff=2.5,extra=f1+f2+ridge+pits+slab+dim-1.5*pt,wave=1.6,cut=(176,140,98),grime=.95,soft=2.)
    C[:]=mix(C,m*sat((f1+f2-1.)/6)*.8*sat(.8+.3*N(12,8,81)),(182,148,106));C*=(1-m*.86*sat(-(f1+f2+.4)/4.5))[...,None];C[:]=mix(C,m*.80*rust*sat(.75+.35*N(5,5,78)),(122,68,37));C[:]=mix(C,m*.26*lipz*sat(.4+.9*N(5,5,84)),(150,98,58));C[:]=mix(C,m*.96*hole*sat(1.),(58,36,24));C*=(1-m*hole*(.72*sat(up_)*np.exp(-np.maximum(0,F_-.6)/.25)+.30*sat(.5+.5*N(6,3,79))))[...,None];HO[0]=m*hole
    C*=(1-.62*m*sat((vv-70)/40)*sat(1-np.abs(aa+6)/64))[...,None];C*=(1-.35*m*g_(d-9,8)*sat(.6+.5*N(18,18,83)))[...,None]
    for l,w in(([(17.5,16),(18.2,-10),(17.6,-46)],.9),([(-23,-4),(-22.4,-50),(-23.5,-96)],1.1),([(-4,60),(-5.5,84)],2.4),([(14,140),(15,100),(14.5,60)],.8),([(-47,-60),(-47.6,-92),(-46.6,-124)],.9),([(-50,-86),(-38,-88),(-28,-86)],.9),([(-29,-88),(-29.5,-108)],.8),([(-46,-112),(-34,-109),(-24,-112)],.8),([(-22,-101),(-14,-100)],.7),([(-34,-122),(-26,-118),(-20,-121)],.8),([(-10,-70),(-10.5,-104)],.6),([(20,-36),(30,-34),(38,-38)],.7),([(-62,20),(-54,18)],.6)):tear(l,w*1.15,2.4)
    for a,v,b,w in((-88,82,-56,60),(-90,64,-60,50),(-88,46,-62,40),(-88,28,-66,26)):d_=line_d(curve([(a,v),((a+b)/2,(v+w)/2+2),(b,w)]));k=m*sat((b-aa)/14);H+=k*(2.4*g_(d_-4,4)-1.6*g_(d_,2.4));C*=(1-.4*k*g_(d_,3))[...,None]
    long=lambda a,v:1.55 if a<0 and v>-14 else 1.15;whip(L,lambda a,v:v<104 and not(-14<a<58 and v<-60),gap=13.,inb=7,out=6.5,r=2.,lean=4,keep=1,tone=(176,146,102),long=long)
    for a,v in RB['chest']:H-=2.6*bump(a,v+7,1.6,3.4);C*=(1-.85*sat(1.2*bump(a,v+7,1.7,3.6))-.4*bump(a+.6,v-2,4,11)).clip(.05,1)[...,None]
    # -- wear and filth over all: dirt in what lies low, bare high spots
    lo=(blur(H,9.)-blur(H,.7))*(1-.8*HO[0]);cav=1.
    for mm,k in((1.2,.8),(3.5,.55),(9.,.35)):cav=cav*(1-k*sat((blur(H,mm)-H)/(mm*.9+.5)))
    cav=cav*(1-HO[0])+np.maximum(cav,.6)*HO[0];C*=(1-.55*sat(lo/3.5)*sat(.7+.4*N(20,20,91)))[...,None];hi=sat(-lo/3.-.25)*sat(.55+.6*N(11,11,92));C*=(1+.22*hi)[...,None];R[:]=R-.10*hi+.10*sat(lo/3);C*=(1-.30*sat(N(60,45,93)-.3))[...,None];C*=(1-.35*sat((np.abs(vv+268)<30)*(1-np.abs(vv+268)/30)))[...,None]
    np.savez(W_+('canvas.npz' if q>=3 else 'draft.npz'),H=H.astype('f2'),C=np.uint8(np.clip(C,0,255)),R=np.uint8(255*np.clip(R,0,1)),G=np.uint8(255*np.clip(G,0,1)),A=np.uint8(255*np.clip(cav,0,1)));json.dump(ST,open(W_+'stitches.json','w'))
def bands():
    "Where the rings sit: read off the original."
    mid=[(180,v) for v in(80,42,7,-32,-70,-104,-134,-168,-192)];o1=[(145,80),(142,52),(142,26),(144.5,1),(151,-26),(147.5,-50),(147.5,-76),(148.5,-111),(149,-137),(152,-157),(151,-178),(152,-202)];o2=[(217,76),(221,49),(219,22),(217,1),(214,-41),(216,-69),(215,-109),(213,-136),(205,-160),(208,-180),(207,-205)]
    st=[]
    for a,v in o1+o2:
        m=min(mid,key=lambda p:abs(p[1]-(v-9)));s=-1 if a<180 else 1;st.append(((180+s*2.1,m[1]+(3.4 if v-9>m[1] else -3.4)),(a-s*.1,v-1)))
    for s in(-1,1): # every middle ring is pulled from both sides
        for m in mid:
            I=[i for i,((x,_),_) in enumerate(st) if (x-180)*s>0];on_=lambda q:[i for i in I if abs(st[i][0][1]-q[1])<4]
            if not on_(m):
                i=min((i for q in mid if len(on_(q))>1 for i in on_(q)),key=lambda i:abs(st[i][1][1]-7-m[1]));q=min(mid,key=lambda q:abs(q[1]-st[i][0][1]));st[i]=((st[i][0][0],m[1]),st[i][1])
                for j in on_(q):st[j]=((st[j][0][0],q[1]),st[j][1])
    return dict(mid=mid,outer=o1+o2,straps=st,chest=[(-9.5,-151),(-1.5,-134),(9,-117),(20,-101),(32,-93)],chain=[(45,-68),(45.6,-52),(46,-36),(46.4,-20),(51,-8),(56,1),(61,8),(66.5,13)],pearl=(44,-91))
if __name__=='__main__':
    t=time.time();make();Z=np.load(W_+('canvas.npz' if q>=3 else 'draft.npz'));print('%.1fs'%(time.time()-t),len(ST),'thongs');h=Z['H'].astype('f');dy,dx=np.gradient(h);L=np.clip(.62+.16*(-dx-dy)*q,.15,1.5);A=Z['A'].astype('f')/255;im=np.clip(Z['C'].astype('f')*1.35*L[...,None]*A[...,None],0,255)
    i,j=int(X(-105)),int(X(105));cv.imwrite(W_+'_pf.jpg',im[:,i:j,::-1]);im2=np.concatenate([im[:,int(X(95)):int(X(180))],im[:,int(X(-180)):int(X(-95))]],1);cv.imwrite(W_+'_pb.jpg',im2[:,:,::-1])
