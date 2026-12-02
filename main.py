import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
A=[0,0,2,4,7,11,16,0]
P=[0]*32
K=[0]*32
W=[0]*32
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[i][d]=x*4+(y-x%2)//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[i][d]=x*4+(y-x%2)//2
 m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else(4 if f==4 else 0)
 P[i]=m
 c=min(f,7-f)+min(r,7-r)
 K[i]=3*c-6
 W[i]=(7-r)*4+(f-(7-r)%2)//2
def C(b,q,p,a,c,o):
 s=0 if p<3 else 1
 k=p%2==0
 D=(0,1,2,3)if k else((0,1)if s==0 else(2,3))
 t=0
 for d in D:
  l=J[q][d]
  if l<0 or b[l]:continue
  m=S[q][d];v=b[m]
  if not v or(v<3)==(s==0):continue
  t=1;b[q]=0;b[m]=0;b[l]=p
  if not k and l//4==(7 if s==0 else 0):o.append((a+(l,),c+(m,)))
  else:C(b,l,p,a+(l,),c+(m,),o)
  b[l]=0;b[m]=v;b[q]=p
 if not t and c:o.append((a,c))
def G(b,s):
 o=[];w=[]
 for q in range(32):
  p=b[q]
  if p and(p<3)==(s==0):
   C(b,q,p,(q,),(),o)
   for d in((0,1,2,3)if p%2==0 else((0,1)if s==0 else(2,3))):
    t=S[q][d]
    if t>=0 and not b[t]:w.append(((q,t),()))
 return o or w
def Y(b,m):
 a,c=m;p=b[a[0]];b[a[0]]=0
 for x in c:b[x]=0
 if p==1 and a[-1]//4==7:b[a[-1]]=2
 elif p==3 and a[-1]//4==0:b[a[-1]]=4
 else:b[a[-1]]=p
 return p
def Z(b,m,p,t):
 a,c=m;b[a[-1]]=0
 for x,v in zip(c,t):b[x]=v
 b[a[0]]=p
def V(b):
 m=p=n=0
 for i,x in enumerate(b):
  if x:
   n+=1
   if x==1:m+=100;p+=P[i]
   elif x==2:m+=130;p+=K[i]
   elif x==3:m-=100;p-=P[W[i]]
   else:m-=130;p-=K[W[i]]
 return m+p+m*(24-n)//96
M=99999
T={}
O=[0]*256
N=0
B=0
X=0
U=0
def L(b,s,d,a,e,y):
 global N,X
 N+=1
 if N>B:X=1;return 0
 v=G(b,s)
 if not v:return -M+y
 if d<=0 and not v[0][1]:
  r=V(b);return r if s==0 else -r
 k=(bytes(b),s)
 t=T.get(k)
 if t and t[0]>=d:
  if t[3]==0:return t[1]
  if t[3]==1 and t[1]>=e:return t[1]
  if t[3]==-1 and t[1]<=a:return t[1]
 q=O[y*2];w=O[y*2+1]
 if t:v.sort(key=lambda z:(z!=t[2],z!=q,z!=w,-len(z[1])))
 else:v.sort(key=lambda z:(z!=q,z!=w,-len(z[1])))
 g=-M-1;h=v[0];a0=a
 for mv in v:
  a1,c=mv;pc=b[a1[0]];tk=[b[x] for x in c]
  Y(b,mv)
  r=-L(b,1-s,d-1,-e,-a,y+1)
  Z(b,mv,pc,tk)
  if X:return 0
  if r>g:g=r;h=mv
  if r>a:a=r
  if a>=e:
   if not mv[1]and O[y*2]!=mv:O[y*2+1]=O[y*2];O[y*2]=mv
   break
 T[k]=(d,g,h,0 if g>a0 and g<e else(1 if g>=e else -1))
 return g
def R(b,s,lm):
 global N,B,X
 if len(lm)==1:return lm[0]
 n=sum(1 for x in b if x)
 B=9000 if n>14 else 14000 if n>8 else 28000
 if U>1000:B//=2
 N=0
 o=lm[:];best=o[0];d=0
 while d<12:
  d+=1;X=0;sc=[];al=-M-1;ab=0
  for mv in o:
   a1,c=mv;pc=b[a1[0]];tk=[b[x] for x in c]
   Y(b,mv)
   r=-L(b,1-s,d-1,-M-1,-al,1)
   Z(b,mv,pc,tk)
   if X:ab=1;break
   sc.append((r,mv))
   if r>al:al=r
  if ab:break
  sc.sort(key=lambda z:-z[0])
  o=[m for _,m in sc];best=o[0]
  if sc[0][0]>=M-200:break
 return best
def Q(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
def I(n):
 return (ord(n[1])-49)*4+((ord(n[0])-97)-(ord(n[1])-49)%2)//2
def D(i):
 r,f=i//4,(i%4)*2+(i//4)%2
 return F[f]+str(r+1)
def H(ms):
 a=[I(ms[i:i+2])for i in range(0,len(ms),2)]
 c=[]
 for x,y in zip(a,a[1:]):
  rx,fx=x//4,(x%4)*2+(x//4)%2
  ry,fy=y//4,(y%4)*2+(y//4)%2
  if abs(ry-rx)==2:c.append(S[x][(0 if ry>rx else 2)+(0 if fy<fx else 1)])
 return (tuple(a),tuple(c))
while 1:
 g=Q("/game",{})
 if g.get("status")=="done":break
 T.clear()
 while g["status"]=="your_move":
  p=g["position"].split()
  b=[0]*32
  for i,ch in enumerate(p[0]):b[i]={'.':0,'b':1,'B':2,'w':3,'W':4}[ch]
  s=0 if p[1]=="b" else 1
  lm=[H(m)for m in g["legal_moves"]]
  try:mv=R(b,s,lm)
  except Exception:mv=max(lm,key=lambda z:len(z[1]))
  U+=1
  ms="".join(D(i)for i in mv[0])
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  try:g=Q("/move",{"game":g["game"],"move":ms})
  except Exception:g=Q("/move",{"game":g["game"],"move":g["legal_moves"][0]})
