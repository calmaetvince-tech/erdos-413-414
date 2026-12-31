from bands9 import *
for name in 'PQRSTUVWXYZ':
 Y,q,_,_,D,_,_,L,E=schedule(name)
 d=json.loads(Path('d9_'+name+'.json').read_text())
 assert D<3*Q(185,1000) and D<3*Q(200,1000)
 results={}
 for mode,c in [('pair',200),('split160',200),('three185',215)]:
  g=report(72,c,mode,D,L)
  results[mode]=int(g*U)
 mode=max(results,key=results.get)
 print(name,mode,results)
 d.update(G=results[mode],heads=results,choice=mode)
 Path('f9_'+name+'.json').write_text(json.dumps(d,separators=(',',':')))
