"""Offline compiler and exported declaration replay for this project only.
From 4-lean: python -B verify.py --packages PATH --bin PATH --output PATH
The paths are a Lake packages directory, Lean 4.36 bin, and scratch output.
All exports are regenerated. No project is built by Comparator on this route.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,re,os,hashlib,subprocess as sp,sys,argparse,tomllib
assert __debug__
d=Path(__file__).resolve().parent
a=argparse.ArgumentParser()
a.add_argument('--bin',type=Path,required=True)
a.add_argument('--output',type=Path,required=True)
a.add_argument('--packages',type=Path,required=True)
args=a.parse_args()
out,binDir,pkgs=(x.resolve() for x in (args.output,args.bin,args.packages))
out.mkdir(exist_ok=True,parents=True)
os.chdir(d)
manifest=json.loads(Path('lake-manifest.json').read_text())
cfg=json.loads(Path('comparator.json').read_text())
proj=tomllib.loads(Path('lakefile.toml').read_text())
assert manifest['name']==proj['name']=='Sweep381'
assert len(cfg['theorem_names'])==len(set(cfg['theorem_names']))==14
assert set(cfg['permitted_axioms'])=={'propext','Quot.sound','Classical.choice'}
assert cfg['challenge_module']=='Challenge' and cfg['solution_module']=='Solution'
assert not set(cfg)-{'challenge_module','solution_module','theorem_names','definition_names','permitted_axioms'}
def run(*cmd,stdout=None):
    print('>',*cmd,flush=True)
    proc=sp.run(cmd,stdout=stdout,stderr=sp.STDOUT if stdout is None else None)
    print('exit',proc.returncode,flush=True)
    proc.check_returncode()
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
print('UTC',datetime.now(timezone.utc).isoformat(),flush=True)
path=[str(out)]
for pkg in manifest['packages']:
    root=pkgs/pkg['name']
    actual=sp.check_output(['git','-C',str(root),'rev-parse','HEAD']).decode().strip()
    assert actual==pkg['rev'],(pkg['name'],actual,pkg['rev'])
    if pkg['name']=='mathlib':
        assert proj['require'][0]['rev']==actual
        assert Path('lean-toolchain').read_text().strip()==(root/'lean-toolchain').read_text().strip()
    print(pkg['name'],actual)
    path.append(str(root/'.lake/build/lib/lean'))
os.environ['LEAN_PATH']=os.pathsep.join(path)
os.environ['PATH']=str(binDir)+os.pathsep+os.environ['PATH']
run('lean','--version')
for file in sorted(d.glob('*.lean')):
    s=file.read_text('utf8')
    assert s.startswith('module\n')
    assert len(s.splitlines())<=10000 and not file.is_symlink()
    if file.stem=='Challenge':
        assert len(s.splitlines())<=300 and file.stat().st_size<=32768
    assert not re.search(r'\b(sorry|sorryAx|admit|axiom|native_decide|ofReduceBool|unsafe)\b',s)
    if file.stem in ('Challenge','Solution'):
        assert all(p.startswith('Mathlib.') for p in re.findall(r'^(?:public )?import (\S+)',s,re.M))
        assert {'Sweep381.'+n for n in re.findall(r'^theorem (\w+)',s,re.M)}==set(cfg['theorem_names'])
    print('SHA256',file.name,sha(file))
# Targets from Lake/CLI/Check.lean at 4.36.0.
prim=('Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble '
      'Nat.land Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat '
      'List eagerReduce Nat String String.mk Char optParam autoParam semiOutParam outParam').split()
targets=['Quot','Quot.mk','Quot.lift','Quot.ind',*cfg['theorem_names'],*cfg['permitted_axioms'],*prim]
cmd=['lake','comparator','--paranoid']
for role in ('challenge','solution'):
    name=cfg[role+'_module']
    run('lean','-o',out/(name+'.olean'),name+'.lean')
    p=out/(name+'.ndjson')
    with p.open('wb') as f:run('leanexport',name,'--',*targets,stdout=f)
    print('export SHA256',p.name,p.stat().st_size,sha(p),flush=True)
    cmd.extend(['--'+role+'-from-export',str(p)])
run('lean','Audit.lean')
# Windows has no Linux bubblewrap. Both inputs are data exports from the two
# local, checked sources above. Never apply this mode to untrusted projects.
if sys.platform=='win32':
    import shutil
    # Lake 4.36 invokes the 'which' executable for Git and env even for local exports.
    tools=Path(shutil.which('git')).parent.parent/'usr/bin'
    if (tools/'which.exe').exists():os.environ['PATH']+=os.pathsep+str(tools)
    cmd.append('--inadvisably-no-sandbox')
run(*cmd)
print('UTC',datetime.now(timezone.utc).isoformat(),flush=True)
