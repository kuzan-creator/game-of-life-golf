import os
p='/input/'
i=os.listdir(p)[0]
a=open(p+i).read().split()
R,C,T=map(int,a[:3])
z=[0]*(C+2)
g=[z,*[[0,*[c=='#'for c in r],0]for r in a[3:]],z]
for _ in[0]*T:g=[z,*[[0,*[(s:=sum(g[y][x:x+3]+g[y+1][x:x+3]+g[y+2][x:x+3]))==3 or s==4 and g[y+1][x+1]for x in range(C)],0]for y in range(R)],z]
open('/output/'+i[:-2]+'out','w').write('\n'.join(''.join('.#'[v]for v in r[1:-1])for r in g[1:-1]))
