from dp10 import *
for n in sys.argv[1:]:
 Y,q,_,_,D,_,_,L,E=schedule(n)
 d=json.loads(Path('cost_'+n+'.json').read_text())
 pol=[]
 for j in range(min(5,len(d['exact']))):
  a,p=solve10(1/(Y*q**j),D,E,4000,28)
  pol.append(p)
  row=d['exact'][j]
  print(n,j,row[20],a[20],flush=True)
  row[:29]=map(min,row,a)
 np.savez_compressed('fine_'+n+'.npz',p=np.array(pol))
 Path('fine_'+n+'.json').write_text(json.dumps(d))
