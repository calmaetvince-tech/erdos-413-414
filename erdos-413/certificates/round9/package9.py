from pathlib import Path
import json,re
from zipfile import ZipFile, ZIP_DEFLATED
root=Path(__file__).resolve().parent
scripts='build6 cert6 head8 solve8 sensitivity8 classical8 charge9 solve9 joint9 separate9 audit9 pilot9 grid9 search8 head9 bands9 final9 front9 sensitivity9 types9 oldwall9 wall9 sharpwall9 classical9 package9'.split()
files=[root/(x+'.py') for x in scripts]+list(root.glob('*.md'))+list(root.glob('*.csv'))+list(root.glob('*.json'))+list((root/'logs').glob('*.txt'))
assert __debug__
for p in files:
 if p.suffix=='.py':compile(p.read_bytes(),str(p),'exec')
 if p.suffix=='.txt':assert 'Traceback' not in p.read_text()
for f in ['README.md','proof9.md','bands-and-wall9.md','logs/audit.txt','logs/separation.txt','logs/solver.txt','logs/sensitivity.txt']:
 assert root/f in files
def data(tag,n):return json.loads((root/(tag+'_'+n+'.json')).read_text())
for n in 'PQRSTUVWXYZ':
 old,a,new=[data(tag,n) for tag in ['r8','d9','f9']]
 assert old['G']==a['G'] and old['tail']==a['tail']==new['tail']
 assert a['exact']==new['exact']
 assert new['G']==max(new['heads'].values())==new['heads']['split160']
 for row,row0 in zip(a['exact'],old['exact']):
  assert all(x<=y for x,y in zip(row,row0))
for s in (root/'logs/solver.txt').read_text().splitlines():
 if s.startswith(('cap ','saturated ','reg ')):
  m=re.search(r'margin (\d+) charges (\d+)',s)
  assert int(m[1])+int(m[2])==data('f9',s.split()[3])['G']
assert list(map(int,re.findall(r' margin (\d+) cost ',(root/'logs/sensitivity.txt').read_text())))==[27413171684,22448640024,1697431296,8705501616,56896788704,55829464526,32007982711,151337562]
assert list(map(int,re.findall(' margin (\\d+) charges ',(root/'logs/regression.txt').read_text())))==[2386753476,15537952788,33075109314,10736504393,3317092091,62239569519,49284809175]
path=root.parent/'Erdos413-round9.zip'
with ZipFile(path,'w',ZIP_DEFLATED) as z:
 for p in sorted(files):z.write(p,p.relative_to(root).as_posix())
with ZipFile(path) as z:
 assert z.testzip() is None
 assert all(z.read(p.relative_to(root).as_posix())==p.read_bytes() for p in files)
print(path,len(files),path.stat().st_size)
