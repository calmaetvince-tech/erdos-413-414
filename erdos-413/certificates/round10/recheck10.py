from dp10 import *
from collections import Counter
cnt=Counter()
for n in 'PQRSTUVWXYZ':
 Y,q,_,_,D,_,_,L,E=schedule(n)
 d=json.loads(Path('cost_'+n+'.json').read_text())
 p=np.load('actions_'+n+'.npz')['p']
 for j,z in enumerate(d['exact']):
  a,t=solve10(1/(Y*q**j),D,E)
  assert a==z and np.array_equal(t,p[j])
 print(n,'base OK',len(p))
 if n in 'PQVWY':
  u=np.load('fine_'+n+'.npz')['p']
  cnt.update(map(int,u[:,:,:,0].flatten()))
  for j,t in enumerate(u):
   a,v=solve10(1/(Y*q**j),D,E,4000,28)
   assert np.array_equal(v,t)
   row=d['exact'][j]
   row[:29]=map(min,row,a)
  assert d==json.load(open('fine_'+n+'.json'))
  print(n,'fine OK',len(u))
print('fine counts',cnt)
