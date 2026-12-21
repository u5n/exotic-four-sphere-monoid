"""Independently check repository heads via Git after collecting REST and connector results."""
from pathlib import Path
from datetime import datetime,timezone
import sys,json,subprocess
base=Path(__file__).resolve().parent
old=json.loads((base/'github.json').read_text('utf8'))['heads']
with Path(sys.argv[1]).open('x',encoding='utf8') as file:
    for row in old:
        repo=row['repo']
        url=f'https://github.com/{repo}.git'
        rev=subprocess.check_output(['git','ls-remote',url,'HEAD'],timeout=65).decode().split()[0]
        a=dict(repo=repo,url=url,utc=datetime.now(timezone.utc).isoformat(timespec='seconds'),sha=rev,same_as_connector=rev==row['sha'])
        print(json.dumps(a),file=file,flush=True)
        print(repo,rev,flush=True)
