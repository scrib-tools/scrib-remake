"""test_bot.py: the rules of bot.py on made-up claims, no network."""
import datetime as dt,bot
now=dt.datetime(2026,1,20,tzinfo=dt.timezone.utc)
def I(n,t,w,day=19,a='NONE'):return dict(number=n,title=t,user=dict(login=w),author_association=a,updated_at=f'2026-01-{day:02}T00:00:00Z',created_at='2026-01-01T00:00:00Z',labels=[])
B=[dict(id=x,groups=[['m_'+x]]) for x in('a1','b1','c1','d1')]
C,A=bot.settle([I(1,'Claim: a1','ann'),I(2,'Claim: a1','bob'),I(3,'Claim: b1','ann'),I(4,'Claim: zzz','bob'),I(5,'claim: c1','cid',3),I(6,'Claim: d1','dan')],B,{'d1':dict(by='x')},[],[],now)
assert [a[1] for a in A]==['claimed','taken','taken','unclear','stale','taken'] and set(C)=={'a1'},A
C,A=bot.settle([I(1,'Claim: a1','ann')],B,{'b1':dict(by='ann')},[dict(batch='c1',by='bob',number=9)],[],now);assert A[0][1]=='review first' and not C
C,A=bot.settle([I(1,'Claim: a1','ann')],B,{'b1':dict(by='ann')},[dict(batch='c1',by='bob',number=9)],[dict(by='ann')],now);assert 'a1' in C
C,A=bot.settle([I(1,'Claim: a1','ann',2)],B,{},[dict(batch='a1',by='ann',number=9)],[],now);assert 'a1' in C,'an open pull request keeps the claim'
p=dict(sha='abcdef1234',by='ann');K=lambda b,w,a='NONE':dict(body=b,user=dict(login=w),author_association=a);g=['big'];M={'b1':dict(by='bob')};v=lambda *c:bot.verdict(p,c,M,g)
assert v(K('REVIEW accept abcdef1 big','bob'))[0]=='accept';assert v(K('REVIEW accept abcdef1 big','ann','OWNER')) is None,'not your own';assert v(K('REVIEW accept abcdef1 big','new')) is None,'nobody unknown'
assert v(K('REVIEW accept abcdef1 small','bob')) is None;assert v(K('REVIEW accept 1234567 big','bob')) is None,'an older commit';assert v(K('REVIEW accept abcdef1 big','bob'),K('REVIEW reject abcdef1 big','own','OWNER'))[0]=='reject'
r=bot.ALLOWED('a1');assert r.fullmatch('pipe/fam/a1.py') and not r.fullmatch('.github/workflows/check.yml') and not r.fullmatch('pipe/fam/b1.py') and not r.fullmatch('pics/../x.webp')
print('bot ok')
