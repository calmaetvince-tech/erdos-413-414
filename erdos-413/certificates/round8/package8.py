from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,re
base=Path(__file__).resolve().parent
def include(p):
 if not p.is_file() or '__pycache__' in p.parts:return False
 if p.name.startswith('r6_'):return p.name in ('r6_X.json','r6_V.json')
 return p.name not in ('test.py','solve6.py')
files={p.relative_to(base).as_posix():p.read_bytes() for p in base.rglob('*') if include(p)}
assert len([p for p in files if p.startswith('r8_')])==11
for p in ['logs/replay.txt','logs/solver.txt','proof8.md','transfer8.md','wall-and-bands.md','README.md','types-pair.csv']:assert p in files
assert files['logs/replay.txt'].count(b'bytes identical')==2
for p,v in files.items():
 if p.endswith('.py'):compile(v,p,'exec')
 if p.startswith('logs/'):assert b'Traceback' not in v
for line in files['logs/solver.txt'].decode().splitlines():
 if not line.startswith(('reg ','cap ')):continue
 m=re.search(r'margin (\d+) charges (\d+)',line)
 g=json.loads(files['r8_'+line.split()[3]+'.json'])['G']
 assert int(m[1])+int(m[2])==g
 assert m[1].encode() in files['README.md']
path=base.parent/'Erdos413-round8.zip'
with ZipFile(path,'w',ZIP_DEFLATED) as z:
 for k in sorted(files):z.writestr(k,files[k])
with ZipFile(path) as z:
 assert z.testzip() is None
 assert all(z.read(k)==v for k,v in files.items())
print('verified',path,len(files),path.stat().st_size)
print(sorted(files))
