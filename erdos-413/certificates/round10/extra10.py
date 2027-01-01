from dp10 import *
for n in 'PW':
 Y,q,_,_,D,_,_,L,E=schedule(n)
 d=json.loads(Path('fine_'+n+'.json').read_text())
 a,p=solve10(Q(1,Y),D,E,8000,21)
 row=d['exact'][0]
 print(n,'before',row[16:22],'after',a[16:22])
 row[:22]=map(min,row,a)
 np.savez_compressed('extra_'+n+'.npz',p=p)
 Path('extra_'+n+'.json').write_text(json.dumps(d))
