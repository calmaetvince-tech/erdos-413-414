from tail8 import build,Path,json,sys
assert __debug__
for n in sys.argv[1:] or list('PQRSTUVWXYZ'):
 raw=Path('r8_'+n+'.json').read_bytes()
 computed=json.dumps(build(n),separators=(',',':')).encode()
 assert raw==computed
 print(n,len(raw),'bytes identical')
