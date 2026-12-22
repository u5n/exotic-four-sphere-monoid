"""Supplement for the marked meridian question."""
import survey
from pathlib import Path
import json,time
def jobs():
    q='("Yamabe" OR "monopole degree" OR "monopole degrees") AND ("torus fillings" OR "crossed filling" OR "torus surgeries" OR "Airy monopole" OR "monoid of smooth homotopy")'
    yield 'DataCite','fillings',survey.query('https://api.datacite.org/dois',query=q+' AND updated:[2026-12-04 TO *]',sort='-updated',**{'page[size]':100})
    yield 'OpenAIRE','crossed filling',survey.query('https://api.openaire.eu/graph/v3/research-products',page=1,pageSize=45,mainTitle='crossed filling')
    yield 'GitHub','crossed filling',survey.query('https://api.github.com/search/repositories',q='"crossed filling" "Yamabe"',per_page=40)
    for ch,url in [('Hexagon','https://hexagonmath.org/api/query'),('arXiv','https://export.arxiv.org/api/query')]:
        q='(all:"Yamabe" OR all:"monopole" OR all:"exotic four-sphere" OR all:"homotopy four-sphere") AND (all:"torus surgery" OR all:"torus surgeries" OR all:"torus filling" OR all:"crossed filling" OR all:"meridians")'
        if ch=='arXiv':q='(cat:math.GT OR cat:math.DG) AND ('+q+') AND submittedDate:[202612040000 TO 202612222359]'
        yield ch,'fillings',survey.query(url,search_query=q,sortBy='lastUpdatedDate',sortOrder='descending',start=0,max_results=80)
with Path('logs/fillings.jsonl').open('x',encoding='utf8') as out:
    for job in jobs():
        r=survey.fetch(job)
        print(json.dumps(r,ensure_ascii=False),file=out,flush=True)
        print(r['channel'],r.get('status'),r.get('total'),str(r.get('items',[]))[:400])
