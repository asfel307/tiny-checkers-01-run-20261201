import json,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
F=[2*(i%4)+(i//4&1)for i in range(32)]
K=[i//4 for i in range(32)]
A="abcdefgh"
def q(f,r):return r*4+(f-(r&1))//2 if 0<=f<8 and 0<=r<8 and(f-r)%2==0 else-1
J=[];S=[]
for s in range(32):
 f,w=F[s],K[s];j=[];t=[]
 for d,e in((-1,1),(1,1),(-1,-1),(1,-1)):
  a=q(f+d,w+e);l=q(f+2*d,w+2*e)
  if a>=0:t.append(a)
  if a>=0 and l>=0:j.append((a,l))
 J.append(j);S.append(t)
B=[[d for d in S[s]if K[d]>K[s]]for s in range(32)]
W=[[d for d in S[s]if K[d]<K[s]]for s in range(32)]
def G(L,e):
 i=e*2;j=(1-e)*2;y=[];o=L[0]|L[1]|L[2]|L[3]
 def D(M,s,k,P,H):
  v=0
  for x,l in J[s]:
   if k==0 and(e==0 and K[x]<K[s]or e==1 and K[x]>K[s]):continue
   if(M[j]|M[j+1])>>x&1 and not(M[0]|M[1]|M[2]|M[3])>>l&1:
    v=1;N=M[:];N[j]&=~(1<<x);N[j+1]&=~(1<<x);N[i]&=~(1<<s);N[i+1]&=~(1<<s)
    t=(e==0 and l>=28)or(e==1 and l<4)
    if t or k:N[i+1]|=1<<l
    else:N[i]|=1<<l
    if t:y.append((P+(l,),H+(x,)))
    else:D(N,l,k,P+(l,),H+(x,))
  if v==0 and H:y.append((P,H))
 z=L[i]|L[i+1]
 while z:
  x=z&-z;z^=x;s=x.bit_length()-1;D(L,s,(L[i+1]>>s)&1,(s,),())
 if y:return y
 z=L[i]|L[i+1]
 while z:
  x=z&-z;z^=x;s=x.bit_length()-1;k=(L[i+1]>>s)&1
  for d in(S[s]if k else(B[s]if e==0 else W[s])):
   if not o>>d&1:y.append(((s,d),()))
 return y
def P(L,e,m):
 p,h=m;s,d=p[0],p[-1];i=e*2;j=(1-e)*2;M=L[:]
 for x in h:M[j]&=~(1<<x);M[j+1]&=~(1<<x)
 k=(M[i+1]>>s)&1;M[i]&=~(1<<s);M[i+1]&=~(1<<s)
 if k or(e==0 and d>=28)or(e==1 and d<4):M[i+1]|=1<<d
 else:M[i]|=1<<d
 return M
def V(L,e):
 s=0
 for i,v,k,g in((0,1,0,0),(1,1,1,0),(2,-1,0,1),(3,-1,1,1)):
  t=L[i]
  while t:
   x=t&-t;t^=x;z=x.bit_length()-1;f,r=F[z],K[z]
   s+=v*((250 if k else 100)+(12-abs(2*f-7)-abs(2*r-7)if k else 6*(7-r if g else r)+(4 if 2<=f<=5 else 0)+(5 if r==(7 if g else 0)else 0)))
 return s if e==0 else-s
T={};N=[0];C=12000;H=[0]*1024
class X(Exception):pass
def Q(L,e,a,b):
 N[0]+=1
 if N[0]>C:raise X
 s=V(L,e)
 if s>=b:return b
 if s>a:a=s
 for m in G(L,e):
  if m[1]:
   v=-Q(P(L,e,m),1-e,-b,-a)
   if v>=b:return b
   if v>a:a=v
 return a
def E(L,e,d,a,b):
 N[0]+=1
 if N[0]>C:raise X
 if d<=0:return Q(L,e,a,b)
 y=L[0]|L[1]<<32|L[2]<<64|L[3]<<96|e<<128
 t=T.get(y)
 if t and t[0]>=d:
  _,f,v,_=t
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 m=G(L,e)
 if not m:return-10000-d
 if t and t[3]in m:m.remove(t[3]);m.insert(0,t[3])
 m.sort(key=lambda z:100+10*len(z[1])if z[1]else H[z[0][0]*32+z[0][-1]],reverse=True)
 w=-100000;u=None;c=a
 for x,z in enumerate(m):
  if x>1 and d>2 and not z[1]:
   v=-E(P(L,e,z),1-e,d-2,-a-1,-a)
   if v>a:v=-E(P(L,e,z),1-e,d-1,-b,-a)
  else:v=-E(P(L,e,z),1-e,d-1,-b,-a)
  if v>w:w=v;u=z
  if v>a:a=v
  if a>=b:
   if not z[1]:H[z[0][0]*32+z[0][-1]]+=d*d
   break
 f=0
 if w<=c:f=2
 elif w>=b:f=1
 T[y]=(d,f,w,u)
 return w
def R(L,e):
 m=G(L,e)
 if len(m)==1:return m[0]
 T.clear();H[:]=[0]*1024;w=m[0]
 for d in range(1,15):
  N[0]=0
  try:
   a=-100000;b=100000;s=-100000;u=None
   for z in m:
    v=-E(P(L,e,z),1-e,d-1,-b,-a)
    if v>s:s=v;u=z
    if v>a:a=v
   w=u;m.remove(u);m.insert(0,u)
  except X:break
 return w
def Y(p):
 t,s,_=p.split();L=[0,0,0,0]
 for i,c in enumerate(t):
  if c!='.':L['bBwW'.index(c)]|=1<<i
 return L,0 if s=='b' else 1
def Z(m):return"".join(A[F[s]]+str(K[s]+1)for s in m[0])
def O(p,y):
 q=r.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q)as z:return json.load(z)
 except Exception as x:sys.exit(1)
while 1:
 g=O("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  L,e=Y(g["position"]);v=g["legal_moves"];m=Z(R(L,e))
  if m not in v:m=v[0]
  try:g=O("/move",{"game":g["game"],"move":m})
  except:g=O("/move",{"game":g["game"],"move":v[0]})
