import json,os,urllib.request as R
U=os.getenv("MAKEFUN_ENV_URL")
def P(p,b):
 q=R.Request(U+p,json.dumps(b).encode())
 try:
  with R.urlopen(q)as r:return json.load(r)
 except:return{"status":"err"}
S=[]
for a in range(32):
 r=a>>2;f=(a&3)*2+(r&1)
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+d;y=f+e;S+=[x*4+y//2 if 0<=x<8 and 0<=y<8 else -1]
J=[S[S[i]*4+i%4]if S[i]>=0 else-1 for i in range(128)]
I=((0,1),(2,3),(0,3),(0,3));A=(0,0,2,4,7,11,16,0);MP=[];KP=[]
for a in range(32):
 r=a>>2;f=(a&3)*2+(r&1);MP+=[A[r]+3*(1<r<6 and 1<f<6)-(f%7==0)+(0,8,4,8)[f//2]*(r==0)];KP+=[3*(min(f,7-f)+min(r,7-r))-6]
N=0;L=9000;T={};M=100000;Y=[[-1,-1]for _ in range(16)];E=[0]*1024
def G(B,W,K,s):
 u,t=(B,W) if s<1 else(W,B);o=B|W;w=15<<(28 if s<1 else 0);m=[];e=[]
 def j(a,q,k,f,l,n,oc,th):
  z=0
  for d in range(f,l+1):
   g=J[q*4+d]
   if g<0 or oc>>g&1:continue
   h=S[q*4+d]
   if not th>>h&1:continue
   z=1;v=n|1<<h
   if not k and w>>g&1:m.append(a|g<<5|v<<10)
   else:j(a,g,k,f,l,v,oc&~(1<<h),th&~(1<<h))
  if not z and n:m.append(a|q<<5|n<<10)
 x=u
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;k=K>>q&1;f,l=I[k*2+s];j(q,q,k,f,l,0,o&~(1<<q),t)
  for d in range(f,l+1):
   g=S[q*4+d]
   if g>=0 and not o>>g&1:e.append(q|g<<5)
 return m or e
def D(B,W,K,s,m):
 f=m&31;g=m>>5&31;c=m>>10;k=K>>f&1
 if s<1:B&=~(1<<f);W&=~c;B|=1<<g
 else:W&=~(1<<f);B&=~c;W|=1<<g
 K&=~(c|1<<f)
 if k or(g>27 if s<1 else g<4):K|=1<<g
 return B,W,K
def V(B,W,K,s):
 a=b=0
 for x,g in((B,1),(W,-1)):
  while x:
   y=x&-x;q=y.bit_length()-1;x^=y;t=q if g>0 else 31-q
   if K>>q&1:a+=g*175;b+=g*KP[t]
   else:a+=g*100;b+=g*MP[t]
 r=a+b+a*(24-(B|W).bit_count())//96+8*(s<1)
 return r if s<1 else -r
def O(B,W,K,s,m,t,p=0):
 if m==t:return 1<<28
 c=m>>10
 if not c:
  if m==Y[p][0]:return 350
  if m==Y[p][1]:return 250
  h=E[(m&31)*32+(m>>5&31)]
  if h:return min(h,200)
 v=c.bit_count()*100+(c&K).bit_count()*75;g=m>>5&31;f=m&31
 if not K>>f&1 and(g>=28 if s<1 else g<4):v+=90
 return v
X=Exception
def Q(B,W,K,s,a,b,p):
 global N;N+=1
 if N>=L:raise X
 if not(B,W)[s]:return -M+p
 v=V(B,W,K,s)
 if v>=b:return b
 if v>a:a=v
 if p>18:return a
 z=G(B,W,K,s)
 if not z:return -M+p
 if not z[0]>>10:return a
 z.sort(key=lambda m:-O(B,W,K,s,m,-1))
 for m in z:
  B2,W2,K2=D(B,W,K,s,m);v=-Q(B2,W2,K2,1-s,-b,-a,p+1)
  if v>=b:return b
  if v>a:a=v
 return a
def F(B,W,K,s,d,a,b,p):
 global N;N+=1
 if N>=L:raise X
 if d<=0:return Q(B,W,K,s,a,b,0)
 e=T.get(k:=(B,W,K,s));t=-1
 if e and e[0]>=d:
  t=e[3]
  if e[1]<2 or e[1]==2 and e[2]>=b or e[1]==3 and e[2]<=a:return e[2]
 z=G(B,W,K,s)
 if not z:return -M+p
 z.sort(key=lambda m:-O(B,W,K,s,m,t,p))
 y=-M;w=z[0];c=a
 for m in z:
  B2,W2,K2=D(B,W,K,s,m);v=-F(B2,W2,K2,1-s,d-1,-b,-a,p+1)
  if v>y:y=v;w=m
  if v>a:a=v
  if a>=b:
   if not m>>10:
    if Y[p][0]!=m:Y[p][1]=Y[p][0];Y[p][0]=m
    E[(m&31)*32+(m>>5&31)]+=d*d
   break
 T[k]=(d,1 if c<y<b else 2 if y>=b else 3,y,w)
 return y
def C(B,W,K,s):
 global N
 z=G(B,W,K,s)
 if len(z)==1:return z[0]
 b=z[0]
 for d in range(1,13):
  N=0
  try:
   a=-M;r=[]
   for m in z:
    B2,W2,K2=D(B,W,K,s,m);v=-F(B2,W2,K2,1-s,d-1,-M,-a,1)
    if v==a:v=-F(B2,W2,K2,1-s,d-1,-M,M,1)
    r.append((v,m))
    if v>a:a=v
   r.sort(reverse=True);b=r[0][1];z=[b]+[m for _,m in r]
   if r[0][0]-r[1][0]>200 and d>=6:break
  except X:break
 return b
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="err":exit(1)
 n=g["game"];T.clear();u=0
 while g.get("status")=="your_move":
  t=g["position"].split();B=W=K=0
  for i,ch in enumerate(t[0]):B|=(ch in'bB')<<i;K|=(ch in'BW')<<i;W|=(ch in'wW')<<i
  s=t[1]!='b';pc=(B|W).bit_count();L=16000
  if u>30:L//=2
  if pc<=8:L*=2
  mv=C(B,W,K,s);u+=1;f=mv&31;e=mv>>5&31;c=mv>>10;Z=g["legal_moves"];best=None
  for ms in Z:
   q=[(int(ms[i+1])-1)<<2|((ord(ms[i])-97)>>1)for i in range(0,len(ms),2)];v=sum(1<<((a+b+((a>>2)&1))//2)for a,b in zip(q,q[1:])if abs(a-b)>6)
   if q[0]==f and q[-1]==e and v==c:best=ms;break
  if not best:best=Z[0]
  for ms in [best]+Z:
   h=P("/move",{"game":n,"move":ms})
   if h.get("status")!="err":g=h;break
  else:exit(1)
