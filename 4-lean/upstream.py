"""Read-only lexical audit from a git checkout at the source pin. No Lean execution."""
from pathlib import Path
import re,hashlib,sys,subprocess,collections,json
rev="25d68c071b4859f800ddbe07a3d51f37830104d2"
root=Path(sys.argv[1])
def git(*args):
    return subprocess.check_output(['git','-C',str(root),*args])
assert git('rev-parse','HEAD').decode().strip()==rev
tracked={line[2:] for line in git('ls-files','-t','lean/OAI').decode().splitlines() if line.startswith('H ') and line.endswith('.lean')}
# Read the exact git blobs, ignoring any local changes and preserving LF.
names=sorted(tracked)
payload=''.join(f'{rev}:{path}\n' for path in names).encode()
from io import BytesIO
buf=BytesIO(subprocess.check_output(['git','-C',str(root),'cat-file','--batch'],input=payload))
source={}
for name in names:
    sha,kind,size=buf.readline().split()
    assert kind==b'blob'
    b=buf.read(int(size))
    assert buf.read(1)==b'\n'
    source[name[5:-5].replace('/','.')]=b
def plain(s):
    # Nested comments, end-of-line comments and ordinary strings. Not a Lean parser.
    st=0
    pieces=[]
    i=0
    while i<len(s):
        if st:
            m=re.search(r'/-|-/',s[i:])
            if not m:break
            st+=1 if m.group()=='/-' else -1
            i+=m.end()
            if not st:pieces.append(' ')
            continue
        m=syntax.search(s,i)
        if not m:
            pieces.append(s[i:]);break
        pieces.append(s[i:m.start()])
        if m.group()=='/-':st+=1
        else:pieces.append(' ')
        i=m.end()
    assert st==0
    return ''.join(pieces)
syntax=re.compile(r'/-|--[^\n]*|"(?:[^"\\]|\\.)*"')
imports=re.compile(r'^\s*(?:(?:public|meta|private)\s+)*import\s+([^\n]+)',re.M)
red=re.compile(r'\b(?:sorryAx|sorry|admit|axiom|native_decide|ofReduceBool|ofReduceNat|unsafe)\b')
keywords=re.compile(r'khovanov|lasagna|skeinwidth|weightcollision|polynomialmonopole|connectedSumMonoid',re.I)
pending=['OAI.Geometry.SmoothPoincare']
seen=set()
missing=set()
flags=[]
topics=[]
external=set()
lines=0
while pending:
    m=pending.pop()
    if m in seen:continue
    if m not in source:
        missing.add(m);continue
    seen.add(m)
    s=source[m].decode('utf8')
    lines+=len(s.splitlines())
    t=plain(s)
    for tok in sorted(set(red.findall(t))):flags.append((m,tok))
    if keywords.search(t):topics.append(m)
    for imp in imports.findall(t):
        for path in imp.strip().split():
            if path.startswith('OAI.'):pending.append(path)
            else:external.add(path.split('.')[0])
print('Pin',rev)
print('Module root: OAI.Geometry.SmoothPoincare')
print('Reachable OAI modules',len(seen),'physical lines',lines)
print('OAI branches',sorted(collections.Counter(n.split('.')[1] for n in seen).items()))
print('Direct non-OAI import roots',sorted(external))
print('Unresolved OAI imports',sorted(missing))
print('Flagged module / token pairs',sorted(flags))
print('Topic token hits',sorted(topics))
print('SHA256 of sorted module-name + space + source-SHA256 + LF records',
      hashlib.sha256(''.join(f'{m} {hashlib.sha256(source[m]).hexdigest()}\n' for m in sorted(seen)).encode()).hexdigest())
ch=git('show',rev+':lean/ComparatorChallenges/SmoothPoincare.lean').decode()
print('Upstream challenge placeholders (line numbers)',[i for i,l in enumerate(ch.splitlines(),1) if 'sorry' in l])
for name in ['OAI.Geometry.SmoothPoincare','OAI.Yamabe.ExoticSphere','OAI.Yamabe.TorusCap.FillingDegree',
             'OAI.GeometricTopology.SphereRecognition.SmoothSphere','OAI.Yamabe.CountTransfer.Calibration']:
    if name in seen:
        print(name,[(n,l.strip().split('theorem ')[-1].split(' ')[0]) for n,l in enumerate(source[name].decode().splitlines(),1)
                    if re.search(r'theorem (smooth_dimension_four_false|exotic_four_sphere_exists|filling_has_degree_two_and_is_exotic|fillingDegreeFormula_eq|homeomorphic_of_homotopy|calibrated_of_transfer|Calibrated.not_diffeomorphic_sphere)\b',l)])
print('Lexical traversal only. External libraries, macro expansions and kernel dependencies excluded.')
if missing:sys.exit(1)
