import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(I);a=open(I+'/'+f).read().split();s=''
for _ in range(int(a.pop(0))):
 R,C=map(int,a[:2]);a=a[2:];C+=1;g='#'*C+'#'.join(a[:R])+'#'*C;a=a[R:];q=v={g.find('S')};e=g.find('E');d=0
 while e not in q and q:q={i+x for i in q for x in(1,-1,C,-C)if g[i+x]>'#'}-v;v|=q;d+=1
 s+=str(d if e in q else-1)+'\n'
open(O+'/'+f[:-2]+'out','w').write(s)