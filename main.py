import os
from bisect import*
g=os.getenv;I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(I)[0];v=map(int,open(I+'/'+f).read().split());t=next(v);o=[]
for _ in range(t):
 d=[];n=next(v)
 for _ in range(n):
  x=next(v);j=bisect_left(d,x);d[j:j+1]=[x]
 o+=str(len(d)),
open(O+'/'+f[:-2]+'out','w').write('\n'.join(o))
