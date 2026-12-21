"""Public API bibliography. Run from package root with a fresh output file."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from urllib.parse import urlencode
import hashlib, sys, json, time, re, requests, xml.etree.ElementTree as ET
def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")
def query(url, **kw):
    return url+'?'+urlencode(kw)
def fetch(job):
    channel,k,url=job
    z=dict(channel=channel, key=k, url=url, utc=now())
    try:
        r=requests.get(url,headers={'User-Agent':'Topology381-metadata/1.0','Cache-Control':'no-cache'},timeout=38)
        z.update(status=r.status_code,date=r.headers.get('Date'),sha256=hashlib.sha256(r.content).hexdigest())
        r.raise_for_status()
        if channel in ('arXiv','Hexagon'):
            t=ET.fromstring(r.content)
            z.update(total=t.findtext('{*}totalResults'),items=[(' '.join(e.findtext('{*}title').split()),e.findtext('{*}id'),e.findtext('{*}updated')) for e in t.findall('{*}entry')])
        else:
            d=r.json()
            if channel=='DataCite':
                z.update(total=d['meta']['total'],items=[(v['titles'][0]['title'],v['doi'],v['updated']) for v in (a['attributes'] for a in d['data'])])
            if channel=='OpenAIRE':
                d=d.get('response',d)
                z.update(total=d.get('header',{}).get('numFound'),items=[(p.get('mainTitle'),p.get('id'),p.get('publicationDate')) for p in d.get('results',[])])
            if channel=='GitHub':
                if isinstance(d,list):
                    z.update(head=d[0]['sha'],at=d[0]['commit']['committer']['date'],subject=d[0]['commit']['message'].splitlines()[0][:200])
                elif 'tree' in d:
                    z.update(head=d['sha'],truncated=d['truncated'],total=len(d['tree']),items=[p['path'] for p in d['tree'] if re.search(r'four.sphere|monopole|poincare|khovanov|skein|yamabe|lasagna|homotopysphere',p['path'],re.I) and p['path'].count('/')<4][:60])
                else:
                    z.update(total=d['total_count'],items=[(i['full_name'],i['pushed_at']) if 'full_name' in i else (i['title'],i['html_url']) for i in d['items']])
            if channel=='Lemmata':
                a=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list) and len(v)>20)
                z.update(total=len(a),last=max(str(p.get('last_changed','')) for p in a),items=[(p.get('title'),p.get('id'),p.get('withdrawn')) for p in a if re.search(r'khovanov|lasagna|four[- ]sphere|4[- ]sphere|skein width|monopole degree|yamabe|homotopy sphere|smooth poincar|torus sweep|weight collision',str(p),re.I)])
    except Exception as e:
        z.update(error=str(e)[:200])
    return z
def searches():
    for k,q in [('engine','("skein width" OR "monopole degrees" OR "torus sweeps" OR "weight collisions" OR "skein lasagna")'),('sphere','titles.title:("four-spheres" OR "4-spheres" OR "four-sphere" OR "4-sphere" OR "smooth Poincaré" OR "Yamabe") AND updated:[2026-12-03 TO *]')]:
        yield 'DataCite',k,query('https://api.datacite.org/dois',prefix='10.5281',query=q,sort='-updated',**{'page[size]':80})
    for q in ['exotic four-sphere','monopole degrees','skein width','homotopy four-spheres','skein lasagna']:
        yield 'OpenAIRE',q,query('https://api.openaire.eu/graph/v3/research-products',page=1,pageSize=40,mainTitle=q)
    for repo in ['openai/math','anthropics/formal-math','mathcommunity/oai-math-revised','PalomarRegistry/PalomarTemplate','PalomarRegistry/PalomarPolicy']:
        base='https://api.github.com/repos/'+repo
        yield 'GitHub',repo,base+'/commits?per_page=1'
        if repo in ['anthropics/formal-math','mathcommunity/oai-math-revised']:
            yield 'GitHub',repo+'/tree',base+'/git/trees/HEAD?recursive=1'
    for q in ['org:PalomarArchive sphere','org:PalomarArchive Khovanov','org:PalomarArchive Poincare','"exotic four-spheres"','"skein width"','"monopole degrees"']:
        yield 'GitHub',q,query('https://api.github.com/search/repositories',q=q,sort='updated',per_page=40)
    for repo in ['openai/math','mathcommunity/oai-math-revised','anthropics/formal-math']:
        q='repo:'+repo+' "four-sphere" OR "skein width" OR "monopole degrees"'
        yield 'GitHub',q,query('https://api.github.com/search/issues',q=q,per_page=40)
    yield 'Lemmata','index','https://lemmata.iol.berlin/lemmata.json'
    for c,base in [('Hexagon','https://hexagonmath.org/api/query'),('arXiv','https://export.arxiv.org/api/query')]:
        for k,q in [('sphere','all:"four-sphere" OR all:"four-spheres" OR all:"smooth Poincare" OR all:"exotic 4-sphere"'),('methods','all:"skein width" OR all:"monopole degree" OR all:"monopole degrees" OR all:"skein lasagna" OR all:"torus sweeps"'),('collision','all:"homotopy four-spheres" OR all:"connected-sum monoid" OR all:"weight collision" OR all:"unlifted evaluation" OR all:"exotic smoothings"')]+([('target','id:2612.09805')] if c=='arXiv' else []):
            yield c,k,query(base,search_query=q,sortBy='lastUpdatedDate',sortOrder='descending',start=0,max_results=60)
def run(file):
    def save(t):
        print(json.dumps(t,ensure_ascii=False),file=file,flush=True)
        print(t['channel'],t['key'],t.get('status'),t.get('total',t.get('head','')[:12]),t.get('error',''),flush=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs=list(searches())
        tasks=[pool.submit(fetch,j) for j in jobs if j[0]!='arXiv']
        for j in jobs:
            if j[0]=='arXiv':
                save(fetch(j))
                time.sleep(3.5)
        for task in tasks: save(task.result())
if __name__=='__main__':
    with open(sys.argv[1],'x',encoding='utf8') as f: run(f)
