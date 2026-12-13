from bisect import*
import os
n=os.listdir('/input')[0];a=list(map(int,open('/input/'+n).read().split()));i=1;o=[]
for _ in range(a[0]):
 N=a[i];i+=1;t=[]
 for x in a[i:i+N]:j=bisect_left(t,x);t[j:j+1]=[x]
 i+=N;o+=[len(t)]
open('/output/'+n[:-3]+'.out','w').write('\n'.join(map(str,o)))
