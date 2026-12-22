"""Look up preprint subtrees directly, independently of top-level recursive tree limits."""
import hashlib, re, requests, json, datetime, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def trees(repo):
    out={'repo':repo,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'responses':[]}
    def fetch(rev,rec=False):
        url=f'https://api.github.com/repos/{repo}/git/trees/{rev}'+('?recursive=1' if rec else '')
        r=requests.get(url,timeout=48,headers={'Cache-Control':'no-cache','User-Agent':'Topology381-metadata/1.0'})
        out['responses'].append((url,r.status_code,hashlib.sha256(r.content).hexdigest()))
        r.raise_for_status()
        return r.json()
    try:
        top=fetch('HEAD')
        out['top']=top['sha']
        out['dirs']=[item['path'] for item in top['tree'] if item['type']=='tree']
        selected={}
        for item in top['tree']:
            if item['path'] in ['preprints','papers','manuscripts','problems']:
                d=fetch(item['sha'],True)
                selected[item['path']]={'truncated':d['truncated'],'count':len(d['tree']),
                    'matches':sorted({i['path'].split('/')[0] for i in d['tree'] if re.search(r'yamabe|monopole|homotopy.four|rational.homology|smooth.poincare|four.sphere|cancellation|4.sphere|connected.sum.monoid',i['path'],re.I)})}
        out['selected']=selected
    except Exception as err:
        out['error']=str(err)[:200]
    return out
with ThreadPoolExecutor(3) as pool:
    results=list(pool.map(trees,['openai/math','mathcommunity/oai-math-revised','anthropics/formal-math']))
with Path('logs','trees-'+sys.argv[1]+'.json').open('x',encoding='utf8') as out:
    print(json.dumps(results,indent=1,ensure_ascii=False),file=out)
for r in results:print(r['repo'],r.get('dirs'),r.get('selected'),r.get('error'))
