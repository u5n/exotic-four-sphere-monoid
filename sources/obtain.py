"""Cache the specified sources OUTSIDE the release. Usage: python sources/obtain.py CACHE"""
from pathlib import Path
import sys,hashlib,json,re,requests,pymupdf as pdf
from concurrent.futures import ThreadPoolExecutor
rev="25d68c071b4859f800ddbe07a3d51f37830104d2"
base=f"https://raw.githubusercontent.com/openai/math/{rev}/"
def get(job):
    name,url=job
    r=requests.get(url,timeout=90)
    r.raise_for_status()
    b=r.content
    z=dict(file=name,url=url,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
    (cache/name).write_bytes(b)
    if name.endswith('.pdf'):
        with pdf.open(stream=b,filetype='pdf') as d:
            pages=[p.get_text() for p in d]
            z.update(pages=len(d),text_pages=sum(bool(p.strip()) for p in pages))
            (cache/name).with_suffix('.txt').write_text('\n'.join(f'@@{i}\n{t}' for i,t in enumerate(pages,1)),encoding='utf8')
    print(name,z.get('pages',''),flush=True)
    return z
if __name__=='__main__':
    cache=Path(sys.argv[1])
    cache.mkdir(exist_ok=True,parents=True)
    scope=get(('381.md',base+'lean/docs/381.md'))
    paths=re.findall(r'\.\./\.\./(preprints/[^)]+/paper.pdf)',(cache/'381.md').read_text('utf8'))
    assert len(paths)==6
    jobs=[(k+'.pdf',base+p) for k,p in zip('XFKDYM',paths)]
    jobs+= [('C.pdf','https://arxiv.org/pdf/2612.09805v1')]
    jobs+= [(k,base+'lean/'+v) for k,v in [('Challenge.lean','ComparatorChallenges/SmoothPoincare.lean'),('Solution.lean','OAI/Geometry/SmoothPoincare.lean'),('toolchain','lean-toolchain')]]
    with ThreadPoolExecutor(max_workers=5) as pool:
        records=[scope,*pool.map(get,jobs)]
    print(json.dumps(records,indent=1))
    (cache/'omitted-sources.json').write_text(json.dumps(records,indent=1)+'\n',encoding='utf8')
