import sys, io, contextlib
sys.path.insert(0,'.')
from head8 import *
_,_,_,_,D0,a0,b0,L,E=schedule('W')
print("schedule W: D",float(D0),"loss",float(L))
for D in (Q(486,1000),Q(480,1000),Q(470,1000),Q(460,1000),Q(450,1000),Q(440,1000),Q(430,1000),Q(420,1000),Q(400,1000),Q(380,1000),Q(350,1000)):
    try:
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf): g=report(72,200,'pair',D,L)
        print("D",float(D),"head G",float(g))
    except Exception as e: print("D",float(D),"error",repr(e)[:120])
