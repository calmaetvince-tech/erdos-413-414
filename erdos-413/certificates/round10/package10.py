from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,re,numpy as np
assert __debug__
scripts='build6 cert6 head8 sensitivity8 solve8 classical8 charge9 bands9 final9 front9 solve9 sensitivity9 classical9 dp10 fine10 extra10 front10 solver10 deficit10 test10 toy10 compare10 recheck10 regress10 wall10 package10'.split()
files=[Path(n+'.py') for n in scripts]+list(Path('.').glob('*.md'))+list(Path('logs').glob('*.txt'))+list(Path('baseline').glob('*.txt'))
for tag in 'r8 d9 f9 cost fine extra actions'.split():
 files.extend(Path('.').glob(tag+'_?.json'))
 files.extend(Path('.').glob(tag+'_?.npz'))
for p in files:
 if p.suffix=='.py':compile(p.read_bytes(),str(p),'exec')
 if p.suffix=='.txt':assert 'Traceback' not in p.read_text()
 if p.suffix=='.npz':assert np.min(np.load(p)['p'][...,0])>=0
for n in 'PQRSTUVWXYZ':
 d=json.load(open('cost_'+n+'.json'))
 f=json.load(open('f9_'+n+'.json'))
 assert all(d[k]==f[k] for k in ('G','slots','tail'))
 for tag in ['fine','extra']:
  path=Path(tag+'_'+n+'.json')
  if path.exists():
   e=json.loads(path.read_text())
   assert all(x>=y for a,b in zip(d['exact'],e['exact']) for x,y in zip(a,b))
   d=e
assert list(map(int,re.findall(r'margin (\d+) cost ',Path('logs/sol10.txt').read_text())))==[1073770951,227790358,335571078,28188075740,7122765157,7122765157,13580507945,28188075740,32513853300,6412185067]
assert sum(1 for line in Path('logs/compare10.txt').read_text().splitlines() if line.startswith(('W ','Q ','X ')))==138
path=Path('../Erdos413-round10.zip')
with ZipFile(path,'w',ZIP_DEFLATED) as z:
 for p in sorted(files):z.write(p,p.as_posix())
with ZipFile(path) as z:
 assert z.testzip() is None
 assert all(z.read(p.as_posix())==p.read_bytes() for p in files)
 print(path,len(files),path.stat().st_size)
