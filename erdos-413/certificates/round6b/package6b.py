from pathlib import Path
import json
from zipfile import ZipFile,ZIP_DEFLATED
from solve6 import check,read
p=Path(__file__).resolve().parent
names=['old']+list('PQRSTUVWXYZ')
files='README.md round5-revised.md round5_revised.py round6-proof.md cert6.py build6.py effects6.py regression.py count_types.py solve6.py sensitivity6.py wall6.py wall6plus.py package6b.py'.split()
files+=['r6_'+n+'.json' for n in names]
files+=['logs/'+x+'.txt' for x in 'count_types effects6 regression generation frontier sensitivity6 wall6 wall6plus'.split()]
files+=['search/'+x+'.py' for x in 'scan focus hill graded_search'.split()]
def contents(f):return (p/f).read_text(encoding='utf8')
for n in names:
 z,R=read(n)
 assert len(R)==40 and min(check(R,z))>0
 data=json.loads(contents('r6_'+n+'.json'))
 assert 'G '+n+' '+str(data['G'])+' components' in contents('logs/generation.txt')
 assert 'schedule '+n+' available '+str(z)+' low' in contents('logs/frontier.txt')
 assert 'free18 '+n+' -' in contents('logs/sensitivity6.txt')
assert 'start 9 -8940287712861' in contents('logs/wall6plus.txt')
assert 'start 8 -4296360821774' in contents('logs/wall6.txt')
assert 'total 222 margin 461956901' in contents('logs/frontier.txt')
assert '124868' in contents('logs/count_types.txt')
assert all('Traceback' not in contents(f) for f in files if f.endswith('.txt'))
out=p.parent/'Erdos413-round6b.zip'
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for f in files:z.write(p/f,f)
with ZipFile(out) as z:
 assert z.testzip() is None
 assert all(z.read(f)==(p/f).read_bytes() for f in files)
 print('OK',len(files),'files',out.stat().st_size,'bytes')
