"""Retry only the six public repository metadata reads, via gh api, after quota errors."""
from pathlib import Path
import hashlib,json,datetime,re,subprocess
from urllib.parse import urlsplit
phase='delivery'
with Path('logs',phase+'-retry.jsonl').open('x',encoding='utf8') as out:
    for row in map(json.loads,Path('logs',phase+'.jsonl').read_text().splitlines()):
        if 'error' not in row:continue
        repo=row['key'].removesuffix('/tree')
        assert repo in ('openai/math','anthropics/formal-math','mathcommunity/oai-math-revised')
        path='repos/'+repo+('/git/trees/HEAD?recursive=1' if row['key'].endswith('/tree') else '/commits?per_page=1')
        assert row['url']=='https://api.github.com/'+path
        z=dict(channel='GitHub',key=row['key'],url=row['url'],utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),via='gh api --method GET')
        p=subprocess.run(['gh','api','--hostname','github.com','--method','GET',path],capture_output=True,timeout=90)
        if p.returncode:
            z.update(error='gh exit '+str(p.returncode))
        else:
            d=json.loads(p.stdout)
            z.update(status=200,sha256=hashlib.sha256(p.stdout).hexdigest())
            if isinstance(d,list):z.update(head=d[0]['sha'],at=d[0]['commit']['committer']['date'],subject=d[0]['commit']['message'].splitlines()[0][:200])
            else:z.update(head=d['sha'],truncated=d['truncated'],total=len(d['tree']),items=[t['path'] for t in d['tree'] if re.search(r'four.sphere|monopole|poincare|khovanov|skein|yamabe|lasagna|homotopysphere',t['path'],re.I) and t['path'].count('/')<4][:60])
        print(z['key'],z.get('head'),z.get('error'))
        print(json.dumps(z,ensure_ascii=False),file=out,flush=True)
