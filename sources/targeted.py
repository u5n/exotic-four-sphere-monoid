"""Additional searches motivated by the orientation, energy and collision arguments."""
from survey import query,fetch
from pathlib import Path
import sys,json,time
jobs=[]
for k,q in [('orientation','("homotopy sphere" OR "homotopy four-spheres" OR "exotic four-sphere" OR "exotic 4-spheres") AND (orientation OR chiral OR Yamabe OR monopole OR cancellation)'),('method','("Airy monopole" OR "skein lasagna" OR "skein width" OR "torus sweeps" OR "weight collision" OR "monopole degrees") AND (Khovanov OR homotopy OR Yamabe OR smooth)')]:
    jobs.append(('DataCite',k,query('https://api.datacite.org/dois',prefix='10.5281',query=q,sort='-updated',**{'page[size]':80})))
for k in ('Airy monopoles','orientation homotopy four-spheres','four-spheres Yamabe','smooth four-dimensional Poincaré'):
    jobs.append(('OpenAIRE',k,query('https://api.openaire.eu/graph/v3/research-products',page=1,pageSize=40,mainTitle=k)))
for c,base in [('Hexagon','https://hexagonmath.org/api/query'),('arXiv','https://export.arxiv.org/api/query')]:
    for k,q in [('orientation','(all:"four-sphere" OR all:"four-spheres" OR all:"homotopy 4-spheres" OR all:"exotic 4-sphere") AND (all:"orientation" OR all:"chiral" OR all:"monopole" OR all:"cancellation" OR all:"Yamabe")'),('engine','all:"Airy monopole" OR all:"Airy monopoles" OR all:"knot-bar" OR all:"skein lasagna" OR all:"polynomial monopole" OR all:"paired traces" OR all:"weight collisions"')]:
        jobs.append((c,k,query(base,search_query=q,sortBy='lastUpdatedDate',sortOrder='descending',start=0,max_results=60)))
for k in ['org:PalomarArchive Yamabe','org:PalomarArchive monopole','org:PalomarArchive lasagna','"Airy monopole"','"homotopy four-spheres"']:
    jobs.append(('GitHub',k,query('https://api.github.com/search/repositories',q=k,sort='updated',per_page=40)))
jobs.append(('Lemmata','index','https://lemmata.iol.berlin/lemmata.json'))
with Path(sys.argv[1]).open('x',encoding='utf8') as file:
    for j in jobs:
        t=fetch(j)
        print(json.dumps(t,ensure_ascii=False),file=file,flush=True)
        print(j[:2],t.get('status'),t.get('total'),t.get('error',''),flush=True)
        if j[0]=='arXiv':time.sleep(3.5)
