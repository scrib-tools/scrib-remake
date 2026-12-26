"""Reads and writes Morrowind's model format (.nif, version 4.0.0.2): the blocks a model without animation needs, skinned armour included.
Layout and block order as in the `nif` library of github.com/Greatness7/tes3 (MIT, commit e61ad14): project/test_export.py holds a file its writer made, ours must equal it byte for byte.
A block is a dict with 'type' and the fields below; a link is the block itself, or None. Units: 64 = 0.9144 m."""
import struct,numpy as np
HEAD=b'NetImmerse File Format, Version 4.0.0.2\n';VER=0x04000002;M=.9144/64
_NET=[('name','s'),('extra','link'),('ctl','link')]
_AV=_NET+[('flags','H'),('t','3f'),('r','9f'),('s','f'),('vel','3f'),('props','links'),('bound','bv')]
_NODE=_AV+[('kids','links'),('effects','links')]
KIND=dict(NiNode=_NODE,RootCollisionNode=_NODE,NiLODNode=_NODE+[('active','I'),('centre','3f'),('ranges','ranges')],
 NiTriShape=_AV+[('data','link'),('skin','link')],NiTriShapeData=[('mesh','mesh')],
 NiTexturingProperty=_NET+[('flags','H'),('apply','I'),('maps','maps')],NiSourceTexture=_NET+[('file','file'),('layout','I'),('mip','I'),('alpha','I'),('static','B')],
 NiMaterialProperty=_NET+[('flags','H'),('ambient','3f'),('diffuse','3f'),('specular','3f'),('emissive','3f'),('shine','f'),('opacity','f')],
 NiAlphaProperty=_NET+[('flags','H'),('cut','B')],NiStringExtraData=[('next','link'),('size','I'),('text','s')],
 NiSkinInstance=[('data','link'),('root','link'),('bones','links')],NiSkinData=[('r','9f'),('t','3f'),('s','f'),('bones','bones')])
ZERO=dict(name='',extra=None,ctl=None,flags=0,t=(0,0,0),r=(1,0,0,0,1,0,0,0,1),s=1.,vel=(0,0,0),props=(),bound=None,kids=(),effects=(),active=0,centre=(0,0,0),skin=None,apply=2,layout=5,mip=2,alpha=3,static=1,ambient=(1,1,1),diffuse=(1,1,1),specular=(0,0,0),emissive=(0,0,0),shine=10.,opacity=1.,cut=0,next=None)
def new(type,**k):
    b={n:ZERO.get(n) for n,_ in KIND[type]};b.update(k);b['type']=type;return b
def _links(b):
    for n,t in KIND[b['type']]:
        v=b[n]
        if t=='link':yield v
        elif t=='links':yield from v
        elif t=='maps':yield from (m['tex'] for m in v if m)
def order(root):
    "Blocks in the order the library writes them."
    seen=set();stack=[root];o=[]
    while stack:
        b=stack.pop()
        if b is None or id(b) in seen:continue
        seen.add(id(b));o.append(b);stack+=list(_links(b))[::-1]
    return o
def dump(root):
    B=order(root);at={id(b):i for i,b in enumerate(B)};o=[HEAD,struct.pack('<II',VER,len(B))];w=o.append;p=lambda f,*a:w(struct.pack('<'+f,*a));f4=lambda a:w(np.asarray(a,'<f4').tobytes());ref=lambda b:-1 if b is None else at[id(b)]
    def s(t):t=t.encode('latin1');p('I',len(t));w(t)
    for b in B:
        s(b['type'])
        for n,t in KIND[b['type']]:
            v=b[n]
            if t=='s':s(v)
            elif t=='link':p('i',ref(v))
            elif t=='links':p('I',len(v));[p('i',ref(x)) for x in v]
            elif t in('H','I','B','f'):p(t,v)
            elif t in('3f','9f'):f4(np.asarray(v).reshape(-1))
            elif t=='bv':
                if v is None:p('I',0)
                else:w(v)
            elif t=='ranges':p('I',len(v));f4(v)
            elif t=='file':p('B',1);s(v)
            elif t=='maps':
                p('I',len(v))
                for m in v:
                    p('I',int(m is not None))
                    if m:p('iIIIhhBB',ref(m['tex']),m.get('clamp',3),m.get('filter',2),*m.get('rest',(0,0,-75,0,0)))
            elif t=='mesh':
                c,r=v.get('bound') or bound(v['v']);V=v['v'];N=v.get('n');C=v.get('c');U=v.get('uv');p('HI',len(V),1);f4(V);p('I',int(N is not None));N is not None and f4(N);f4(c);p('f',r);p('I',int(C is not None));C is not None and f4(C);p('HI',len(U) if U is not None else 0,int(U is not None));U is not None and f4(U)
                F=np.asarray(v['f'],'<u2');p('HI',len(F),3*len(F));w(F.tobytes());p('H',len(v.get('same',())));[(p('H',len(q)),w(np.asarray(q,'<u2').tobytes())) for q in v.get('same',())]
            elif t=='bones':
                p('Ii',len(v),-1)
                for q in v:
                    f4(np.asarray(q['r']).reshape(-1));f4(q['t']);p('f',q['s']);f4(q['centre']);p('f',q['radius']);p('H',len(q['i']));a=np.zeros(len(q['i']),[('i','<u2'),('w','<f4')]);a['i'],a['w']=q['i'],q['w'];w(a.tobytes())
    p('Ii',1,0);return b''.join(o)
def bound(V):
    "Middle and radius as the library computes them: middle of the box, in single precision."
    V=np.asarray(V,'f4');c=np.float32(.5)*(V.min(0)+V.max(0));d=V-c;return c,float(np.sqrt((d*d).sum(1,dtype='f4').max()))
def load(raw):
    "The first root of a file as a tree of dicts. A block type that is not listed above raises ValueError with its name."
    i=len(HEAD);B=[]
    if raw[:i]!=HEAD:raise ValueError('not a Morrowind model')
    def g(f):
        nonlocal i
        r=struct.unpack_from('<'+f,raw,i);i+=struct.calcsize('<'+f);return r if len(r)>1 else r[0]
    def a(t,n):
        nonlocal i
        r=np.frombuffer(raw,t,n,i).copy();i+=r.nbytes;return r
    def s():
        nonlocal i
        n=g('I');r=raw[i:i+n].decode('latin1');i+=n;return r
    v_,n_=g('II')
    if v_!=VER:raise ValueError('not version 4.0.0.2')
    for _ in range(n_):
        t=s()
        if t not in KIND:raise ValueError(t)
        b=dict(type=t);B.append(b)
        for n,k in KIND[t]:
            if k=='s':b[n]=s()
            elif k=='link':b[n]=g('i')
            elif k=='links':b[n]=a('<i4',g('I')).tolist()
            elif k in('H','I','B','f'):b[n]=g(k)
            elif k in('3f','9f'):b[n]=a('<f4',int(k[0]))
            elif k=='bv':
                j=i;q=g('I')
                if q:
                    q=g('I')
                    if q>1:raise ValueError('bounding volume')
                    a('<f4',4 if q==0 else 15);b[n]=raw[j:i]
                else:b[n]=None
            elif k=='ranges':q=g('I');b[n]=a('<f4',2*q).reshape(-1,2)
            elif k=='file':
                if g('B'):b[n]=s()
                else:raise ValueError('picture inside the model')
            elif k=='maps':
                b[n]=[]
                for j in range(g('I')):
                    if not g('I'):b[n].append(None);continue
                    if j==5:raise ValueError('bump map')
                    q=g('iIIIhhBB');b[n].append(dict(tex=q[0],clamp=q[1],filter=q[2],rest=q[3:]))
            elif k=='mesh':
                nv=g('H');m=dict(v=a('<f4',3*nv).reshape(-1,3) if g('I') else None);m['n']=a('<f4',3*nv).reshape(-1,3) if g('I') else None;c=a('<f4',3);m['bound']=(c,g('f'));m['c']=a('<f4',4*nv).reshape(-1,4) if g('I') else None;q,h=g('HI');m['uv']=a('<f4',2*nv*q).reshape(q,nv,2) if h else None;nf,_=g('HI');m['f']=a('<u2',3*nf).reshape(-1,3);m['same']=[a('<u2',g('H')) for _ in range(g('H'))];b[n]=m
            elif k=='bones':
                q,_=g('Ii');b[n]=[]
                for _ in range(q):
                    d=dict(r=a('<f4',9),t=a('<f4',3),s=g('f'),centre=a('<f4',3),radius=g('f'));w=a([('i','<u2'),('w','<f4')],g('H'));d['i'],d['w']=w['i'],w['w'];b[n].append(d)
    r=[g('i') for _ in range(g('I'))];at=lambda j:None if j<0 else B[j]
    for b in B:
        for n,k in KIND[b['type']]:
            if k=='link':b[n]=at(b[n])
            elif k=='links':b[n]=[at(j) for j in b[n]]
            elif k=='maps':
                for m in b[n]:
                    if m:m['tex']=at(m['tex'])
    return at(r[0])
def walk(root):
    "Every shape with its way down to it: (shape, [blocks from the root])."
    stack=[(root,[root])]
    while stack:
        b,way=stack.pop()
        if b['type']=='NiTriShape':yield b,way
        for c in b.get('kids',()):
            if c:stack.append((c,way+[c]))
