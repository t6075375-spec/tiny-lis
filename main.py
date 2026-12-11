import os,bisect as b
f,=os.listdir('/input')
w=open("/output/"+f[:-2]+"out","w")
for s in[*open('/input/'+f)][2::2]:
 d=[]
 for x in map(int,s.split()):i=b.bisect(d,x-1);d[i:i+1]=x,
 print(len(d),file=w)