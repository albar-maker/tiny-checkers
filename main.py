import json,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as s:return json.load(s)
 except Exception as e:sys.exit(str(e))
N=[]
for i in range(32):
 x=i//4;y=(i%4)*2+x%2;d=[]
 for a in(-1,1):
  for c in(-1,1):
   u=x+a;v=y+c
   if 0<=u<8 and 0<=v<8:
    j=u*4+(v-u%2)//2;w=x+2*a;z=y+2*c;k=w*4+(z-w%2)//2 if 0<=w<8 and 0<=z<8 else -1;d.append((j,k))
 N.append(d)
def sq(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def nm(m):return "".join(sq(i) for i in m[0])
def gen(b,s):
 me=(1,2) if s==0 else(3,4);fo=(3,4) if s==0 else(1,2);fw=1 if s==0 else-1;cp=[];qu=[]
 def jp(i,pth,cap,p):
  ex=0
  for j,k in N[i]:
   if k>=0 and b[j] in fo and b[k]==0 and(p in(2,4)or k//4-i//4==2*fw):
    ex=1;v=b[j];b[j]=0;b[i]=0;b[k]=p
    if(p==1 and k//4==7)or(p==3 and k//4==0):cp.append((pth+(k,),cap+((j,v),),1))
    else:jp(k,pth+(k,),cap+((j,v),),p)
    b[j]=v;b[i]=p;b[k]=0
  if not ex and cap:cp.append((pth,cap,0))
 for i,p in enumerate(b):
  if p in me:
   jp(i,(i,),(),p)
   for j,k in N[i]:
    if b[j]==0 and(p in(2,4)or j//4-i//4==fw):
     qu.append(((i,j),(),1 if(p==1 and j//4==7)or(p==3 and j//4==0)else 0))
 return cp if cp else qu
def ap(b,m):
 p=b[m[0][0]];b[m[0][0]]=0
 for c,v in m[1]:b[c]=0
 b[m[0][-1]]=p+1 if m[2] else p
 return p
def un(b,m,p):
 b[m[0][-1]]=0;b[m[0][0]]=p
 for c,v in m[1]:b[c]=v
def ev(b,s):
 t=0;C=(9,10,13,14,17,18,21,22)
 for i,p in enumerate(b):
  if p==1:t+=100+(i//4)**2//2+(6 if i<4 else 0)
  elif p==2:t+=300+(8 if i in C else 0)
  elif p==3:t-=100+(7-i//4)**2//2+(6 if i>=28 else 0)
  elif p==4:t-=300+(8 if i in C else 0)
 return t if s==0 else-t
T={};ND=[0];BG=30000;KL=[[]for _ in range(64)]
class D(Exception):pass
def qs(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise D
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 ms=gen(b,s)
 if not ms:return-9999+pl
 if not ms[0][1]:
  ms=[m for m in ms if m[2]]
  if not ms:return a
 for m in ms:
  p=ap(b,m);v=-qs(b,1-s,-be,-a,pl+1);un(b,m,p)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl,nc):
 ND[0]+=1
 if ND[0]>BG:raise D
 if nc>=40:return 0
 if d<=0:return qs(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return-9999+pl
 ky=(bytes(b),s,nc);e=T.get(ky);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  elif e[2]==2:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 if bm:ms.sort(key=lambda m:m[0]!=bm)
 else:ms.sort(key=lambda m:(0 if m[0] in KL[pl] else 1,-len(m[1])))
 a0=a;bv=-10**9
 for m in ms:
  p=ap(b,m);v=-sr(b,1-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1);un(b,m,p)
  if v>bv:bv=v;bm=m[0]
  if v>a:a=v
  if a>=be:
   if not m[1] and pl<64 and m[0] not in KL[pl]:
    KL[pl].insert(0,m[0]);del KL[pl][2:]
   break
 T[ky]=(d,bv,2 if bv<=a0 else 1 if bv>=be else 0,bm)
 return bv
def ch(b,s,legal,nc):
 if len(legal)==1:return legal[0]
 gm={nm(m):m for m in gen(b,s)}
 ND[0]=0;best=legal[0]
 try:
  for d in range(1,13):
   db=legal[0];dv=-10**9;legal.sort(key=lambda mv:mv!=best)
   for mv in legal:
    m=gm.get(mv)
    if not m:continue
    p=ap(b,m);v=-sr(b,1-s,d-1,-10**9,10**9,1,0 if m[1] else nc+1);un(b,m,p)
    if v>dv:dv=v;db=mv
   best=db
 except D:pass
 return best
def parse(pos):
 f=pos.split();b=[0]*32;mp={".":0,"b":1,"B":2,"w":3,"W":4}
 for i,c in enumerate(f[0]):b[i]=mp[c]
 return b,0 if f[1]=="b" else 1,int(f[2])
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,nc=parse(g["position"])
  g=P("/move",{"game":g["game"],"move":ch(b,s,g["legal_moves"],nc)})
