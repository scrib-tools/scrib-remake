"""test_gate.py: what a model script may not say. No game, no kit needed."""
import gate
for s in ("import os","x=().__class__","np.load('a')","q=np;q.load('x')","f=open('a','w')","os.system('x')","getattr(P,'__class__')","getattr(np,'load')","'{0.a}'.format(P)","np.lib.format.open_memmap('x')","exec('1')","np.linalg.linalg","rod.__globals__","g=getattr;g(P,'__x__')","vars(P)","f'{P.__class__}'","class A:pass","a.tofile('x')","def f(open):return 1\nopen('x')","for json in(1,):pass","def f(getattr):return getattr(P,'__class__')\nf(1)"):assert gate.text(s,{'P','rod','a'},{'json','os'}),'let through: '+s
for s in ("x=np.zeros(3);y=np.linalg.norm(x)","rod('a',1)","getattr(P,'cap',None)","np.random.default_rng(1).uniform(0,1)"):assert not gate.text(s,{'P','rod'}),(s,gate.text(s,{'P','rod'}))
print('gate ok')
