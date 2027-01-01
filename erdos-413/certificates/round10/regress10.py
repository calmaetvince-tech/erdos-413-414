from pathlib import Path
import subprocess,sys,re
names=list('PQRSTUVWXYZ')
def run(file,*args):
 return subprocess.check_output([sys.executable,file+'.py',*args],text=True)
if '--rebuild' in sys.argv:
 base=[Path('d9_'+n+'.json') for n in names]
 pre=[p.read_bytes() for p in base]
 run('charge9',*names)
 assert pre==[p.read_bytes() for p in base]
 print('identical d9 tables',len(names))
for file,ref in [('head8','regHead'),('classical8','regClassical'),('sensitivity8','regression'),('classical9','classical'),('final9','final'),('front9','solver'),('sensitivity9','sensitivity')]:
 s=run(file,*(names if file=='front9' else []))
 assert s==Path('baseline/'+ref+'.txt').read_text(),file
 if file=='sensitivity8':assert list(map(int,re.findall(r' margin (\d+) charges ',s)))==[2386753476,15537952788,33075109314,10736504393,3317092091,62239569519,49284809175]
 if file=='sensitivity9':assert list(map(int,re.findall(r' margin (\d+) cost ',s)))==[27413171684,22448640024,1697431296,8705501616,56896788704,55829464526,32007982711,151337562]
 if file=='classical9':assert '687542823999 689684739564' in s
 print(file,'exact match')
