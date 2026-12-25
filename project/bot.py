"""bot.py: claims, acceptance and the count. Runs on GitHub on the code of main only; it never runs anything out of a pull request.
 python project/bot.py --offline   recounts from the files here. The way of claiming follows genesisdone/sr2-remodelling (MIT)."""
import datetime as dt,json,os,re,subprocess as sp,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent;D=R/'data';DAYS=7;TEAM=('OWNER','MEMBER','COLLABORATOR');HOME=set(json.loads((D/'agents.json').read_text())['maintainers']) # GitHub hides private members of the organisation from the bot
ALLOWED=lambda i:re.compile(rf'(pipe/(fam|more)/{i}\.py|data/made/{i}\.json|pics/[A-Za-z0-9_\x27\-]+\.webp)')
def load(n,e):p=D/n;return json.loads(p.read_text(encoding='utf8')) if p.exists() else e
def save(n,x):(D/n).write_text(json.dumps(x,ensure_ascii=False,indent=1,sort_keys=True)+'\n',encoding='utf8',newline='\n')
def gh(*a,data=None,ok=False):
    r=sp.run(['gh','api',*a,*(['--input','-'] if data is not None else [])],input=None if data is None else json.dumps(data),capture_output=True,text=True,encoding='utf8')
    if r.returncode:
        if ok:return None
        raise SystemExit(f'{a}: {r.stderr[:300]}')
    return json.loads(r.stdout) if r.stdout.strip() else None
def pages(p):
    o=[];i=1
    while True:
        L=gh(f'{p}{"&" if "?" in p else "?"}per_page=100&page={i}');o+=L;i+=1
        if len(L)<100:return o
def made():return {f.stem:json.loads(f.read_text(encoding='utf8')) for f in sorted((D/'made').glob('*.json'))}
def answer(repo,i,label,text,close=False):
    "One label and one comment, only when something changed."
    has={l['name'] for l in i['labels']}
    if label in has:return
    for l in has&{'claimed','taken','unclear','stale','review first'}:gh(f'repos/{repo}/issues/{i["number"]}/labels/{l}'.replace(' ','%20'),'-X','DELETE',ok=True)
    gh(f'repos/{repo}/issues/{i["number"]}/labels',data=dict(labels=[label]));gh(f'repos/{repo}/issues/{i["number"]}/comments',data=dict(body=text))
    if close:gh(f'repos/{repo}/issues/{i["number"]}','-X','PATCH',data=dict(state='closed',state_reason='not_planned'))
def settle(issues,B,M,prs,V,now):
    "Oldest claim first: who holds which batch, and the answer to each issue. Pure, tested by test_bot.py."
    C={};A=[];ids={b['id'] for b in B};open_={p['batch']:p for p in prs}
    for i in sorted(issues,key=lambda i:i['number']):
        w=i['user']['login'];k=next((x for x in re.findall(r'[a-z0-9_]+',i['title'].split(':',1)[-1].lower()) if x in ids),None);team=i.get('author_association') in TEAM or w in HOME
        if not k:A.append((i,'unclear','I find no batch with this name. The title must be `Claim: <batch>`, for example `Claim: books`. The free ones are on the tracker.',False));continue
        if k in M:A.append((i,'taken',f'`{k}` is already made. Please choose another one.',True));continue
        if k in C:A.append((i,'taken',f'`{k}` is held by {C[k]["by"]} (#{C[k]["issue"]}). Please choose another one.',True));continue
        if not team and w in {c['by'] for c in C.values()}:A.append((i,'taken','One batch at a time: hand in the one you hold first, or close its issue.',True));continue
        n=sum(m.get('by')==w for m in M.values());r=sum(v['by']==w for v in V);wait=[p for p in prs if p['by']!=w and p['batch']!=k]
        if not team and n>r and wait:A.append((i,'review first',f'Before the next batch, please let your agent review one that waits: #{wait[0]["number"]} (AGENTS.md, "Review"). This issue is looked at again after that.',False));continue
        if k not in open_ and not team and (now-dt.datetime.fromisoformat(i['updated_at'].replace('Z','+00:00'))).days>=DAYS:A.append((i,'stale','No news for a week, so this batch is free again. Open a new claim if you go on.',True));continue
        C[k]=dict(by=w,issue=i['number'],since=i['created_at'][:10]);A.append((i,'claimed',f'`{k}` is yours. Write here at least once a week, or open the pull request, to keep it. Put `Closes #{i["number"]}` into the pull request.',False))
    return C,A
def verdict(p,comments,M,agents):
    "The newest review of exactly this commit by somebody who may judge: ('accept'|'reject', who, model) or None."
    good={m.get('by') for m in M.values()};v=None
    for c in comments:
        m=re.match(r'\s*REVIEW (accept|reject) ([0-9a-f]{7,40}) ([\w.\-]+)',c['body']);w=c['user']['login']
        if m and p['sha'].startswith(m[2]) and w!=p['by'] and m[3] in agents and (c['author_association'] in TEAM or w in HOME or w in good):
            v=(m[1],w,m[3])
    return v
def pulls(repo,B):
    o=[];ids={b['id'] for b in B}
    for p in pages(f'repos/{repo}/pulls?state=open'):
        if p['draft'] or p['base']['ref']!='main':continue
        F=[(f['filename'],f['status']) for f in pages(f'repos/{repo}/pulls/{p["number"]}/files')];i=next((m[1] for f,_ in F if (m:=re.fullmatch(r'data/made/([a-z0-9_]+)\.json',f))),None)
        if i in ids:o.append(dict(number=p['number'],by=p['user']['login'],sha=p['head']['sha'],batch=i,clean=all(ALLOWED(i).fullmatch(f) and s=='added' for f,s in F)))
    return o
def count(B,M,C,prs):
    skip={k for m in M.values() for k in m.get('skipped',{})};S={}
    for b in B:
        i=b['id'];n=sum(map(len,b['groups']));p=next((p for p in prs if p['batch']==i),None);m=M.get(i);s=sum(k in skip for g in b['groups'] for k in g) if m else 0
        S[i]=dict(models=n,done=n-s if m else 0,skipped=s,state='done' if m else 'review' if p else 'claimed' if i in C else 'free',**(dict(by=m['by'],model=m['model']) if m else dict(by=p['by'],pr=p['number']) if p else C.get(i,{})))
    t=dict(models=sum(s['models'] for s in S.values()),done=sum(s['done'] for s in S.values()),skipped=sum(s['skipped'] for s in S.values()));t['left']=t['models']-t['done']-t['skipped'];return dict(batches=S,total=t)
def main():
    B=load('batches.json',[]);V=load('reviews.json',[]);agents=load('agents.json',{})['allowed'];prs=[];C={}
    if '--offline' not in sys.argv:
        repo=os.environ['GITHUB_REPOSITORY'];now=dt.datetime.now(dt.timezone.utc);prs=pulls(repo,B);issues=[i for i in pages(f'repos/{repo}/issues?state=open') if 'pull_request' not in i and re.match(r'\s*claim\s*:',i['title'],re.I)];M=made();C,_=settle(issues,B,M,prs,V,now);merged=False
        for p in list(prs):
            if not p['clean'] or C.get(p['batch'],{}).get('by')!=p['by'] or p['batch'] in M:continue
            runs=(gh(f'repos/{repo}/commits/{p["sha"]}/check-runs') or {}).get('check_runs',[]);g=[r for r in runs if r['name']=='gate' and r['app']['slug']=='github-actions']
            if not g or g[0]['conclusion']!='success':continue
            v=verdict(p,pages(f'repos/{repo}/issues/{p["number"]}/comments'),M,agents)
            if v and v[0]=='accept' and gh(f'repos/{repo}/pulls/{p["number"]}/merge','-X','PUT',data=dict(merge_method='squash',sha=p['sha']),ok=True):
                V.append(dict(batch=p['batch'],pr=p['number'],by=v[1],model=v[2],on=str(now.date())));prs.remove(p);merged=True;print('merged',p['number'])
                if p['batch'] in C and gh(f'repos/{repo}/issues/{C[p["batch"]]["issue"]}','-X','PATCH',data=dict(state='closed',state_reason='completed'),ok=True):issues=[i for i in issues if i['number']!=C[p['batch']]['issue']]
        if merged:sp.run(['git','pull','-q','--rebase'],cwd=R,check=True)
        M=made();C,A=settle(issues,B,M,prs,V,now)
        for a in A:answer(repo,*a)
        save('reviews.json',V)
    S=count(B,made(),C,prs);save('state.json',S);t=S['total'];f=R/'README.md';s=f.read_text(encoding='utf8');f.write_text(re.sub(r'(<!--count-->).*?(<!--/count-->)',lambda m:f'{m[1]}**{t["left"]:,} models left**, {t["done"]:,} of {t["models"]:,} made{m[2]}',s,flags=re.S),encoding='utf8',newline='\n');print(t)
if __name__=='__main__':main()
