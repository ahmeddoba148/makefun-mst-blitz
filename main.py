import sys
def main():
 d=list(map(int,sys.stdin.buffer.read().split()))
 if not d:return
 n,m=d[0],d[1];e=[];i=2
 for _ in range(m):
  e.append((d[i+2],d[i],d[i+1]));i+=3
 e.sort();p=list(range(n));r=[0]*n;tot=0;used=0
 def f(x):
  while p[x]!=x:p[x]=p[p[x]];x=p[x]
  return x
 for w,a,b in e:
  a=f(a);b=f(b)
  if a!=b:
   if r[a]<r[b]:a,b=b,a
   p[b]=a
   if r[a]==r[b]:r[a]+=1
   tot+=w;used+=1
   if used==n-1:break
 print(tot if used==n-1 else -1)
main()
