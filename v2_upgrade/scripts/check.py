"""Offline v2 only. Run python -B -X utf8 scripts/check.py from v2_upgrade."""
from pathlib import Path
from hashlib import sha256,sha1
import sys,re,json
from collections import defaultdict
import algebra
root=Path(__file__).resolve().parents[1]
assert Path.cwd().resolve()==root and root.name=="v2_upgrade"
assert __debug__
v1=root.parent
def digest(path):return sha256(path.read_bytes()).hexdigest()
def baseline():
    checks={'MANIFEST.sha256':'c5421619bdd236e396408c14550fd310ef4f5b94daf4f4ab0f1432d2b2bf11af',
            'sources/tex.log':'209bf82081b8b896ad0c49a4ec4327a08c478c57e46552b4463278e91384a771',
            'paper/MANIFEST.sha256':'b6d80e838740e4f06ca27cf842b7d38f7c543ceb9690c38a078e99192b82f0f0',
            '2-degrees/MANIFEST.sha256':'8100b05fa1886889a993de767d3dcf2c93b21d25380d921fc65560b8cf1af65e'}
    for p,h in checks.items():assert digest(v1/p)==h,p
    for d,count in [('paper',12),('2-degrees',10)]:
        path=v1/d
        rows=(path/'MANIFEST.sha256').read_text('utf8').splitlines()
        assert len(rows)==count
        for line in rows:
            h,name=line.split('  ')
            assert Path(name).name==name
            assert digest(path/name)==h,name
    print('PASS   v1 root receipt unchanged, 12 paper and 10 degree files intact, no Lean or sweep traversal')
def sources():
    data=v1.parent/'data'/'post722_raw'
    sub={s:next(data.glob(t)) for s,t in [('D','Polynomial-monopole*'),('E','The-exact-Yamabe*'),('M','The-connected-sum*')]}
    lines=(v1/'sources'/'tex.log').read_text('utf8').splitlines()
    rev=lines[0].split()[2]
    assert rev=='25d68c071b4859f800ddbe07a3d51f37830104d2'
    source={}
    for row in lines[1:49]:
        name,n,h=row.split()
        b=(sub[name[0]]/(name+'.tex')).read_bytes().replace(b'\r\n',b'\n')
        assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h,name
        source[name]=b.decode('utf8').splitlines()
        assert len(source[name])==int(n),name
    assert len(source)==48
    expected={'D-trees':('proposition',127),'D-local':('lemma',20),'D-faces':('lemma',32),
       'D-remove':('lemma',19),'D-orient':('lemma',65),'D-corr':('lemma',88),'D-cohom':('lemma',11),
       'D-purity':('theorem',51),'D-thm':('theorem',30),'D-app':('lemma',39),'E-degeneration':('proposition',13),
       'E-introduction':('theorem',13),'E-topology':('theorem',21),'E-cone':('theorem',196),
       'M-intro':('theorem',109)}
    for name,(env,i) in expected.items():assert r'\begin{'+env+'}' in source[name][i-1],name
    for name,env,i in [('D-cohom','proposition',211),('D-cohom','remark',187),('D-corr','proposition',365),
                       ('D-thm','corollary',62),('D-app','proposition',154),('M-intro','theorem',139),
                       ('E-calibration','proposition',111),('E-calibration','corollary',287),('E-geometry','proposition',16),
                       ('E-fixed','proposition',72),('E-cutting','theorem',59),('E-cutting','lemma',173),('E-cutting','lemma',584)]:
        assert r'\begin{'+env+'}' in source[name][i-1],name
    coverage=defaultdict(set)
    out=['note\tline\tfile\tfirst\tlast\tpermalink']
    for p in sorted(root.glob('*.md')):
        notes=p.read_text('utf8').splitlines()
        for i,line in enumerate(notes,1):
            assert line.count('$')%2==0 and '\ufffd' not in line,(p,i)
            for link in re.findall(r'\]\(([^)]+)\)',line):
                if link=='logs/anchors.tsv' and '--index' in sys.argv:continue
                if not link.startswith(('https:','http:','#')):
                    f=(root/link.split('#')[0]).resolve()
                    assert f.is_relative_to(root) and f.is_file(),(p,i,link)
            anchors=re.findall(r'\[([DEM]-[\w-]+)\.tex:(\d+)-(\d+)\]',line)
            assert len(anchors)==len(re.findall(r'\[[DEM]-[\w-]+\.tex:',line)),(p,i)
            for stem,a,b in anchors:
                assert 1<=int(a)<=int(b)<=len(source[stem]),(p,i,stem,a,b)
                if p.name=='source_audit.md':coverage[stem].update(range(int(a),int(b)+1))
                name=stem+'.tex'
                url=f'https://github.com/openai/math/blob/{rev}/preprints/{sub[stem[0]].name}/build/{name}#L{a}-L{b}'
                out.append(f'{p.name}\t{i}\t{name}\t{a}\t{b}\t{url}')
    chosen=['D-'+s for s in ('trees','compact','local','orient','faces','remove','corr','cohom')]
    for stem in chosen:
        assert coverage[stem]==set(range(1,len(source[stem])+1)),stem
    normalized='\n'.join(out)+'\n'
    target=Path('logs/anchors.tsv')
    if '--index' in sys.argv:target.write_bytes(normalized.encode())
    else:assert target.read_bytes()==normalized.encode("utf8"),'Use --index after editorial changes'
    print('PASS   48 source blobs, 28 numbered environments,',len(out)-1,'citation ranges,',
          sum(len(source[s]) for s in chosen),'lines indexed in D sections 5-11')
def survey():
    channels={'DataCite','OpenAIRE','GitHub','Hexagon','arXiv','Lemmata'}
    queries=[]
    items=[]
    for phase in ('initial','final','delivery'):
        path=Path('logs/'+phase+'.jsonl')
        rows=[json.loads(t) for t in path.read_text('utf8').splitlines()]
        assert len(rows)==32 and {r['channel'] for r in rows}==channels
        records={r['url']:r for r in rows}
        retry=path.with_name(phase+'-retry.jsonl')
        if retry.exists():
            for t in retry.read_text('utf8').splitlines():
                r=json.loads(t)
                assert 'error' in records[r['url']]
                records[r['url']]=r
        assert len(records)==32
        assert all(r.get('status')==200 and 'error' not in r and len(r['sha256'])==64 for r in records.values())
        queries.append(records.keys())
        items.append({k:(v.get('head'),v.get('total'),sorted(v.get('items',[]),key=str)) for k,v in records.items()})
    assert queries[0]==queries[1]==queries[2] and items[0]==items[1]==items[2]
    extra=[json.loads(r) for r in Path('logs/fillings.jsonl').read_text('utf8').splitlines()]
    assert len(extra)==5 and all(r['status']==200 and 'error' not in r for r in extra)
    for name in ['review','final']:
        rows=json.loads(Path('logs','trees-'+name+'.json').read_text('utf8'))
        assert len(rows)==3 and all('error' not in r for r in rows)
        assert all(not r['selected']['preprints']['truncated'] for r in rows[:2])
    print('PASS   32 matching query results in three six-channel passes after retries, five supplements, four complete preprint subtrees')
def main():
    baseline()
    algebra.run()
    sources()
    if '--draft' not in sys.argv:
        survey()
        for f in ['SUMMARY.md','novelty_check.md','source_audit.md','track1_infinite_rank.md','track2_unconditional_even_h1.md','track3_yamabe_double_cover.md','crossed_fillings.md']:
            assert Path(f).stat().st_size>1000
        print('PASS   v2 structural, receipt and exact checks complete. Analytic proofs require mathematical review.')
if __name__=='__main__':main()
