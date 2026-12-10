import os
from bisect import*
s=os.listdir('/input')[0]
a=iter(map(int,open('/input/'+s).read().split()))
o=open('/output/'+s[:-3]+'.out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):
  v=next(a);j=bisect_left(d,v);d[j:j+1]=v,
 print(len(d),file=o)
