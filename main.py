import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as x:sys.exit(f"{p} {x.code}")
R=[s//4 for s in range(32)];L=[(s%4)*2+R[s]%2 for s in range(32)]
D=[(-1,1),(1,1),(-1,-1),(1,-1)]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d,(a,b) in enumerate(D):
  f,r=L[s]+a,R[s]+b
  if 0<=f<8 and 0<=r<8:
   S[s][d]=r*4+f//2;f+=a;r+=b
   if 0<=f<8 and 0<=r<8:J[s][d]=r*4+f//2
A=[0,0,2,4,7,11,16,0];MP=[0]*32;KP=[0]*32
for s in range(32):
 r,f=R[s],L[s];MP[s]=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0);KP[s]=3*(min(f,7-f)+min(r,7-r))-6
N=[0];TT={};KL=[[0,0] for _ in range(128)];H=[0]*2048;BUD=10000
def E(B,W,K,d):
 m=B;a=p=0
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b
  if K&b:a+=130;p+=KP[s]
  else:a+=100;p+=MP[s]
 m=W
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b
  if K&b:a-=130;p-=KP[31-s]
  else:a-=100;p-=MP[31-s]
 c=B.bit_count()+W.bit_count();v=a+p+a*(24-c)//96
 return v if d==0 else -v
def jp(a,s,k,g,o,t,w,c,z):
 y=0
 for d in g:
  n=J[s][d]
  if n<0 or o>>n&1:continue
  h=S[s][d]
  if not t>>h&1:continue
  y=1;v=w|1<<h
  if not k and c>>n&1:z.append((a,n,v,1))
  else:jp(a,n,k,g,o&~(1<<h),t&~(1<<h),v,c,z)
 if not y and w:z.append((a,s,w,0))
def G(B,W,K,d):
 w=B if d==0 else W;t=W if d==0 else B;z=[];o=B|W;c=15<<28 if d==0 else 15;g=(0,1) if d==0 else (2,3);m=w
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=K&b!=0;jp(s,s,k,(0,1,2,3) if k else g,o&~b,t,0,c,z)
 if z:return z
 m=w
 while m:
  b=m&-m;s=b.bit_length()-1;m^=b;k=K&b!=0
  for x in ((0,1,2,3) if k else g):
   n=S[s][x]
   if n>=0 and not o>>n&1:z.append((s,n,0,1 if not k and c>>n&1 else 0))
 return z
def ap(B,W,K,d,v):
 f,n,c,r=v;w=K>>f&1
 if d==0:B^=1<<f|1<<n;W&=~c
 else:W^=1<<f|1<<n;B&=~c
 K&=~(1<<f)&~c
 if r or w:K|=1<<n
 return B,W,K
def sr(B,W,K,d,p,a,b,y):
 N[0]+=1
 if N[0]>BUD and y>0:raise StopIteration
 v=G(B,W,K,d)
 if not v:return -100000+y
 if p<=0 and not v[0][2]:return E(B,W,K,d)
 k=B|W<<32|K<<64|d<<96;t=TT.get(k);m0=None
 if t and t[0]>=p:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=b:return t[1]
  if t[2]==2 and t[1]<=a:return t[1]
  m0=t[3]
 if p<0:p=0
 o=a
 def ky(x):
  f,n,c,r=x;s=100000 if x==m0 else 0
  while c:
   q=c&-c;c^=q;s+=(200 if K&q else 100)*10
  if r:s+=500
  z=f*32+n
  if KL[y][0]==z:s+=400
  elif KL[y][1]==z:s+=300
  return -s-H[d*1024+z]//64
 v.sort(key=ky);bs=-10**9;bm=v[0]
 for x in v:
  s=-sr(*ap(B,W,K,d,x),1-d,p-1,-b,-a,y+1)
  if s>bs:bs=s;bm=x
  if s>a:a=s
  if a>=b:
   if not x[2]:
    z=x[0]*32+x[1]
    if KL[y][0]!=z:KL[y][1]=KL[y][0];KL[y][0]=z
    H[d*1024+z]+=p*p+1
   TT[k]=(p,bs,1,bm);return bs
 TT[k]=(p,bs,2 if bs<=o else 0,bm);return bs
def rt(B,W,K,d):
 v=G(B,W,K,d)
 if len(v)==1:return v[0]
 bs=v[0]
 for p in range(1,21):
  N[0]=0
  try:
   v.sort(key=lambda x:0 if x==bs else 1);s2=-10**9;bm=v[0];a=-10**9
   for x in v:
    s=-sr(*ap(B,W,K,d,x),1-d,p-1,-10**9,-a,1)
    if s>s2:s2=s;bm=x
    if s>a:a=s
   bs=bm
  except StopIteration:break
 return bs
def sq(n):
 f=ord(n[0])-97;r=int(n[1])-1;return r*4+(f-r%2)//2
def ch(pos,legal):
 if len(legal)==1:return legal[0]
 p=pos.split();B=W=K=0
 for i,h in enumerate(p[0]):
  if h=='b':B|=1<<i
  elif h=='B':B|=1<<i;K|=1<<i
  elif h=='w':W|=1<<i
  elif h=='W':W|=1<<i;K|=1<<i
 d=1 if p[1]=='w' else 0;bm=rt(B,W,K,d)
 for m in legal:
  q=[sq(m[i:i+2]) for i in range(0,len(m),2)];c=0
  for a,b in zip(q,q[1:]):
   if abs(R[b]-R[a])==2:c|=1<<((R[a]+R[b])//2*4+((L[a]+L[b])//2)//2)
  if (q[0],q[-1],c)==bm[:3]:return m
 return legal[0]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
print("done:",g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
# v5
