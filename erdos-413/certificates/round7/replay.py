import json,sys
from pathlib import Path
from cert6 import build
assert __debug__
for name in 'XV':
    raw=Path('r6_'+name+'.json').read_bytes()
    actual=json.dumps(build(name),separators=(',',':')).encode()
    assert raw==actual
    print(name,len(raw),'bytes identical')
