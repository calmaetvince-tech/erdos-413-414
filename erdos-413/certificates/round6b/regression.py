from cert6 import *
for n in 'A B C D E F G H I B475 B485 old'.split():
 Y,q,_,_,D,a,b,L,E=schedule(n)
 print(n,'G',head(D,a,b,L,E)*U//1)
 if n not in ['old','B485']: assert head(D,a,b,L,E)<0
 if n=='B485': assert 0<head(D,a,b,L,E)<Q(18,1000)
 if n=='old': assert head(D,a,b,L,E)*U//1==59834755671
