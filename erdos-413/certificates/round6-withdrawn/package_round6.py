from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
p=Path(__file__).resolve().parent
files="ROUND6.md round5-revised.md round5_revised.py round6-proof.md build6.py cert6.py solve6.py effects6.py sensitivity6.py wall6.py wall6plus.py frontier6.txt effects6.txt sensitivity6.txt wall6-results.txt package_round6.py".split()
tables="old A B C D E F G H I B475 B485".split()
files+=['r6_'+n+'.json' for n in tables]
from solve6 import check,read
for name in tables:
 z,R=read(name)
 assert len(R)==40 and len(R[0])==47
 check(R,z)
assert len([l for l in (p/'frontier6.txt').read_text().splitlines() if l.startswith('schedule ')])==12
assert 'Traceback' not in (p/'frontier6.txt').read_text()
assert 'Delta E F' in (p/'round5-revised.md').read_text(encoding='utf8')
out=p/'Erdos413-round6.zip'
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for f in files:z.write(p/f,f)
with ZipFile(out) as z:
 assert z.testzip() is None
 assert all(z.read(f)==(p/f).read_bytes() for f in files)
 print('verified',len(files),'files',out.stat().st_size,'bytes')
