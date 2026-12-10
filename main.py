import bisect,glob;o=''
for s in list(open(p:=glob.glob('/input/*')[0]))[2::2]:
 t=[]
 for x in map(int,s.split()):i=bisect.bisect_left(t,x);t[i:i+1]=x,
 o+=f'{len(t)}\n'
open(p.replace('in','out'),'w').write(o)