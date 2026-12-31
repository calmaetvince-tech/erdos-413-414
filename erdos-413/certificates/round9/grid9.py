from search8 import run
for a in [68,72,76,80]:
 for b in [96,120,145,160,180]:
  for c in [190,200,215,230]:
   x,y=run(a,step=[b,c,333],N=1200)
   print(a,b,c,round(x,8),y)
