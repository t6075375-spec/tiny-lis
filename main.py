import os,bisect as b
f,=os.listdir('/input')
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w').write
for _ in[0]*next(a):
 d=[]
 for x in map(next,[a]*next(a)):i=b.bisect_left(d,x);d[i:i+1]=x,
 w('%d\n'%len(d))