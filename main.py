# 4KB checkers engine: alpha-beta + iterative deepening, fixed node budget.
import json,os,sys,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
SP=[[-1]*4 for _ in range(32)];JP=[[-1]*4 for _ in range(32)];MD=[[-1]*32 for _ in range(32)];SQ=['']*32
for q in range(32):
 r=q>>2;c=(q&3)*2+(r&1);SQ[q]=chr(97+c)+str(r+1)
 for k,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x=r+a;y=c+b
  if 0<=x<8 and 0<=y<8:SP[q][k]=x*4+(y>>1)
  x=r+2*a;y=c+2*b
  if 0<=x<8 and 0<=y<8:JP[q][k]=x*4+(y>>1);MD[q][JP[q][k]]=SP[q][k]
DV=[0,range(2),range(4),range(2,4),range(4)]
RK=[6,2,6,12,20,30,44,0];CT=[0,4,8,12,12,8,4,0];MV=[0]*32;MK=[0]*32
for q in range(32):
 r=q>>2;c=(q&3)*2+(r&1)
 MV[q]=100+RK[r]+(2 if 2<=c<6 else 0);MK[q]=175+CT[r]+CT[c]
NN=[0];TB={};KL=[[None,None] for _ in range(64)];HS={}
class AC(Exception):pass
def ps(t):
 p=tuple((ord(t[j+1])-49)*4+((ord(t[j])-97)>>1) for j in range(0,len(t),2))
 return p,tuple(MD[a][b] for a,b in zip(p,p[1:]) if abs((b>>2)-(a>>2))==2)
def cp(g,i,v,P,C,o,w):
 h=0
 for k in DV[v]:
  m=SP[i][k];n=JP[i][k]
  if m>=0 and n>=0 and g[n]==0:
   q=g[m]
   if q and (q>2 if w==0 else q<3):
    h=1;g[m]=0;g[i]=0;g[n]=v
    if v==1 and n>27 or v==3 and n<4:o.append((P+(n,),C+(m,)))
    else:cp(g,n,v,P+(n,),C+(m,),o,w)
    g[n]=0;g[i]=v;g[m]=q
 if h==0 and C:o.append((P,C))
def mv(g,w,z=0):
 c=[]
 for i,v in enumerate(g):
  if v and (v<3 if w==0 else v>2):cp(g,i,v,(i,),(),c,w)
 if c or z:return c
 o=[]
 for i,v in enumerate(g):
  if v and (v<3 if w==0 else v>2):
   for k in DV[v]:
    m=SP[i][k]
    if m>=0 and g[m]==0:o.append(((i,m),()))
 return o
def do(g,m):
 P,C=m;v=g[P[0]];t=[]
 for x in C:t.append(g[x]);g[x]=0
 g[P[0]]=0;w=(v==1 and P[-1]>27) or (v==3 and P[-1]<4)
 if w:v+=1
 g[P[-1]]=v
 return v,t,w
def un(g,m,u):
 P,C=m;v,t,w=u;g[P[-1]]=0;g[P[0]]=v-w
 for x,q in zip(C,t):g[x]=q
def vl(g):
 s=n=0
 for i,v in enumerate(g):
  if v:s+=(MV[i],MK[i],-MV[31-i],-MK[31-i])[v-1];n+=1
 return s+s*(24-n)//24
def so(v,t,w,p):
 a,b=KL[p] if p<64 else (None,None)
 def k(m):
  x=m[0]
  if t and x==t[0]:return(0,0)
  if x==a:return(1,0)
  if x==b:return(1,1)
  if m[1]:return(2,-len(m[1]))
  return(3,-HS.get((w,x[0],x[-1]),0))
 return sorted(v,key=k)
def se(g,w,d,a,y,q,p):
 NN[0]+=1
 if NN[0]>30000:raise AC
 if q>=40:return 0
 k=(bytes(g),w,q);z=TB.get(k);t=None
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>a:a=z[1]
  elif z[2]==2 and z[1]<y:y=z[1]
  if a>=y:return z[1]
  t=z[3]
 if d<=0:return qs(g,w,a,y,q,p)
 v=mv(g,w)
 if not v:return -100000+p
 v=so(v,t,w,p);B=-10**9;m=None;A=a
 for x in v:
  u=do(g,x);e=-se(g,1-w,d-1,-y,-A,0 if x[1] else q+1,p+1);un(g,x,u)
  if e>B:B=e;m=x
  if e>A:A=e
  if A>=y:
   if not x[1] and p<64:
    if KL[p][0]!=x[0]:KL[p][1]=KL[p][0];KL[p][0]=x[0]
    HS[(w,x[0][0],x[0][-1])]=HS.get((w,x[0][0],x[0][-1]),0)+d*d
   break
 if len(TB)>300000:TB.clear()
 if abs(B)<99000:TB[k]=(d,B,1 if B>=y else 2 if B<=a else 0,m)
 return B
def qs(g,w,a,y,q,p):
 NN[0]+=1
 if NN[0]>30000:raise AC
 if q>=40:return 0
 v=vl(g);e=v if w==0 else -v
 if e>=y:return y
 if e>a:a=e
 c=mv(g,w,1)
 if not c:return a
 for x in so(c,None,w,99):
  u=do(g,x);t=-qs(g,1-w,-y,-a,0,p+1);un(g,x,u)
  if t>a:a=t
  if a>=y:break
 return a
def pk(t,L):
 f,n,c=t.split();g=[0]*32
 for i,h in enumerate(f):g[i]='.bBwW'.index(h)
 w=0 if n=='b' else 1;q=int(c);m=[ps(x) for x in L]
 if len(m)==1:return L[0]
 NN[0]=0;best=None
 try:
  for d in range(1,12):
   cur=None;a=-10**9
   for x in so(m,TB.get((bytes(g),w,q),(0,0,0,None))[3],w,0):
    u=do(g,x);v=-se(g,1-w,d-1,-10**9,-a,0 if x[1] else q+1,1);un(g,x,u)
    if v>a:a=v;cur=x
   best=cur
 except AC:pass
 return ''.join(SQ[x] for x in (best or m[0])[0])
def rq(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(q) as z:return json.load(z)
 except Exception as v:sys.exit(v)
while True:
 g=rq('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=rq('/move',{'game':g['game'],'move':pk(g['position'],g['legal_moves'])})
