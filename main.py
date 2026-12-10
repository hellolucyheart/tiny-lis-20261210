import os
from bisect import*
i=os.getenv('MAKEFUN_INPUT_DIR');o=os.getenv('MAKEFUN_OUTPUT_DIR');f=os.listdir(i)[0]
v=map(int,open(i+'/'+f).read().split());r=[]
for _ in range(next(v)):
 d=[]
 for _ in range(next(v)):j=bisect_left(d,x:=next(v));d[j:j+1]=x,
 r+=[len(d)]
open(o+'/'+f[:-2]+'out','w').write('\n'.join(map(str,r)))
