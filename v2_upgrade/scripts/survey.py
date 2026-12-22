"""Live bibliographic checks. Run from v2_upgrade with -B. Raw query URLs and response digests are retained."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import sys, runpy, time, json
v1=runpy.run_path('../sources/survey.py')
query, fetch = v1['query'], v1['fetch']
def searches():
    for k,q in [('sphere','titles.title:("four-spheres" OR "4-spheres" OR "four-sphere" OR "4-sphere" OR "smooth Poincaré" OR "Yamabe")'),('targets','("homotopy four-spheres" OR "exotic 4-sphere" OR "exotic four-sphere" OR "monopole degrees" OR "spin rational homology") AND (orientation OR rank OR stabilization OR cancellation OR Yamabe OR monopole OR additivity)')]:
        yield 'DataCite',k,query('https://api.datacite.org/dois',query='('+q+') AND updated:[2026-12-04 TO *]',sort='-updated',**{'page[size]':100})
    for q in ['homotopy four-spheres','exotic four-sphere','monopole degrees','Yamabe exotic','connected-sum monoid','rational homology four-spheres']:
        yield 'OpenAIRE',q,query('https://api.openaire.eu/graph/v3/research-products',page=1,pageSize=45,mainTitle=q)
    for repo in ['openai/math','anthropics/formal-math','mathcommunity/oai-math-revised']:
        base='https://api.github.com/repos/'+repo
        yield 'GitHub',repo,base+'/commits?per_page=1'
        yield 'GitHub',repo+'/tree',base+'/git/trees/HEAD?recursive=1'
        q='repo:'+repo+' updated:>=2026-12-04 "four-sphere" OR "monopole" OR "Poincare"'
        yield 'GitHub',repo+'/issues',query('https://api.github.com/search/issues',q=q,per_page=80)
    for q in ['org:PalomarArchive sphere','org:PalomarArchive Yamabe','org:PalomarArchive monopole','org:PalomarArchive Poincare','"homotopy four-spheres"','"monopole degrees"']:
        yield 'GitHub',q,query('https://api.github.com/search/repositories',q=q,sort='updated',per_page=80)
    yield 'Lemmata','index','https://lemmata.iol.berlin/lemmata.json'
    for ch,base in [('Hexagon','https://hexagonmath.org/api/query'),('arXiv','https://export.arxiv.org/api/query')]:
        for k,q in [('sphere','all:"four-spheres" OR all:"four-sphere" OR all:"homotopy 4-spheres" OR all:"exotic 4-sphere" OR all:"smooth Poincare"'),('rank','all:"connected-sum monoid" OR all:"monopole degree" OR all:"monopole degrees" OR all:"knot-bar" OR all:"Airy monopole"'),('curvature','(all:"rational homology" OR all:"exotic" OR all:"connected sum") AND (all:"cancellation" OR all:"Yamabe" OR all:"Seiberg-Witten")')]:
            if ch=='arXiv':q='(cat:math.GT OR cat:math.DG) AND ('+q+') AND submittedDate:[202612040000 TO 202612242359]'
            yield ch,k,query(base,search_query=q,sortBy='lastUpdatedDate',sortOrder='descending',start=0,max_results=80)
        if ch=='arXiv':
            yield ch,'versions',query(base,id_list='2612.08655,2612.09805,2612.20233')
        else:
            yield ch,'versions',query(base,search_query='id:2612.01801 OR id:2612.01696',start=0,max_results=8)
def run(phase):
    jobs=list(searches())
    if phase.endswith('-retry'):
        records=[json.loads(t) for t in Path('logs',phase[:-6]+'.jsonl').read_text('utf8').splitlines()]
        jobs=[j for j in jobs if any(j[2]==r['url'] and 'error' in r for r in records)]
    with Path('logs',phase+'.jsonl').open('x',encoding='utf8') as out,ThreadPoolExecutor(max_workers=4) as pool:
        def log(row):
            print(json.dumps(row,ensure_ascii=False),file=out,flush=True)
            print(row['channel'],row['key'],row.get('status'),row.get('total'),row.get('error','')[:50],flush=True)
        futures=[pool.submit(fetch,j) for j in jobs if j[0]!='arXiv']
        for job in jobs:
            if job[0]=='arXiv':
                log(fetch(job))
                time.sleep(3.3)
        for task in as_completed(futures):log(task.result())
if __name__=='__main__':run(sys.argv[1])
