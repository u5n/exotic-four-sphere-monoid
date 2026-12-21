"""Reconcile normalized local TeX line references with the pinned Git tree, offline."""
from pathlib import Path
import sys,json,re
c=Path(sys.argv[1])
import hashlib,subprocess
ref='25d68c071b4859f800ddbe07a3d51f37830104d2'
local=Path(sys.argv[2])
files={}
for o in json.loads(Path("sources/originals.json").read_text('utf8')):
 if o['file'] not in ('D.pdf','Y.pdf','M.pdf'):continue
 directory=o['url'].split('/')[-2]
 tree=subprocess.check_output(['git','-C',str(c/'source-tree'),'ls-tree','-r',ref,'--','preprints/'+directory+'/build']).decode('utf8')
 for row in tree.splitlines():
  _,_,digest,fn=row.split()
  if not fn.endswith('.tex') or fn.endswith('/main.tex'):continue
  p=local/directory/Path(fn).name
  b=p.read_bytes().replace(b'\r\n',b'\n')
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==digest,(p,digest)
  files[p.stem]=(fn,digest,b.decode('utf8').splitlines())

assert len(files)==48
assert files['D-eq'][1]=='a5fb0e425af81d617f3c281ac2dd4b0fa71a7083'
print('OpenAI math',ref,'TeX after CRLF normalization')
for k in sorted(files):
    fn,digest,lines=files[k]
    print(k,len(lines),digest)
print('Verified all 48 prefixed TeX sources from D, Y and M against the pinned Git tree.')

hits=0
for p in sorted(Path('.').rglob('*.md')):
    for fn,lo,hi in re.findall(ref+r'/(preprints/[^ )]+/build/[^)]+\.tex)#L(\d+)-L(\d+)',p.read_text('utf8')):
        name,_,src=files[Path(fn).stem]
        assert fn==name and 1<=int(lo)<=int(hi)<=len(src),(p,fn,lo,hi)
        hits+=1
assert hits>=30
print('Pinned TeX links checked for file and line range:',hits)
