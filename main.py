import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
S=[[]for _ in range(32)];J=[[]for _ in range(32)];M=[[0]*32 for _ in range(32)]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1)
 for a,b in D:
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   t=x*4+(y-(x&1))//2;S[i].append(t);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:
    c=x*4+(y-(x&1))//2;J[i].append((t,c));M[i][c]=t
def nm(i):
 r=i//4;return chr(97+2*(i%4)+(r&1))+str(r+1)
def cp(b,s,i,p,r):
 f=0
 for m,t in J[i]:
  if b[m]*s<0 and not b[t] and (abs(b[i])==2 or (t//4-i//4)*s>0):
   f=1;q=b[m];v=b[i];b[i]=0;b[m]=0
   if abs(v)==1 and (t>27 if s>0 else t<4):r.append(p+[t])
   else:
    b[t]=v;cp(b,s,t,p+[t],r);b[t]=0
   b[m]=q;b[i]=v
 if not f and len(p)>1:r.append(p)
def cg(b,s):
 r=[]
 for i in range(32):
  if b[i]*s>0:cp(b,s,i,[i],r)
 return r
def gn(b,s):
 r=cg(b,s)
 if r:return r
 for i in range(32):
  v=b[i]
  if v*s>0:
   for t in S[i]:
    if not b[t] and (abs(v)==2 or (t//4-i//4)*s>0):r.append([i,t])
 return r
def do(b,p):
 q=b[:];v=q[p[0]];q[p[0]]=0
 for a,c in zip(p,p[1:]):
  if abs(c-a)>5:q[M[a][c]]=0
 e=p[-1]
 if abs(v)==1 and (e>27 if v>0 else e<4):v*=2
 q[e]=v;return q
def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+7*(i//4)+(6 if i<4 else 0)
  elif p==-1:v-=100+7*(7-i//4)+(6 if i>27 else 0)
  elif p==2:v+=175
  elif p==-2:v-=175
 return v*s
T={};N=0;NB=12000
class X(Exception):pass
def q(b,s,a,e,pl,m):
 global N
 v=ev(b,s)
 if v>=e:return v
 if v>a:a=v
 if len(m[0])<3:return a
 for p in m:
  N+=1
  if N>NB:raise X
  c=do(b,p);n=gn(c,-s)
  v=9998-pl if not n else -q(c,-s,-e,-a,pl+1,n)
  if v>=e:return v
  if v>a:a=v
 return a
def sr(b,s,d,a,e,pl):
 global N
 N+=1
 if N>NB:raise X
 k=(tuple(b),s);z=T.get(k)
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>=e:return z[1]
  if z[2]==2 and z[1]<=a:return z[1]
 m=gn(b,s)
 if not m:return -9999+pl
 if d<1:return q(b,s,a,e,pl,m)
 a0=a;bs=-99999;bp=m[0]
 m.sort(key=len,reverse=True)
 if z and z[3] in m:m.remove(z[3]);m.insert(0,z[3])
 for p in m:
  v=-sr(do(b,p),-s,d-1,-e,-a,pl+1)
  if v>bs:bs=v;bp=p
  if v>a:a=v
  if a>=e:break
 T[k]=(d,bs,1 if a>=e else 2 if bs<=a0 else 0,bp)
 return bs
def th(b,s,ms):
 global N
 if len(ms)<2:return ms[0]
 best=ms[0]
 for d in range(1,14):
  N=0
  try:
   a=-99999;sc=[]
   if d==1:ms.sort(key=len,reverse=True)
   for p in ms:
    v=-sr(do(b,p),-s,d-1,-99999,-a,1)
    sc.append((v,p))
    if v>a:a=v
   sc.sort(key=lambda x:-x[0]);best=sc[0][1];ms=[p for v,p in sc]
  except X:break
 return best
def ch(b,s,lm):
 ms=gn(b,s)
 if not ms:return lm[0] if lm else ''
 if len(ms)==1:return ''.join(map(nm,ms[0]))
 t=''.join(map(nm,th(b,s,ms)))
 return t if t in lm else lm[0]
def post(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 try:return json.load(u.urlopen(q))
 except Exception as e:
  try:return json.load(e)
  except Exception:return {}
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   p=g['position'].split();b=[0]*32
   for i,c in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
   s=1 if p[1]=='b' else -1
   lm=g.get('legal_moves') or []
   if not lm:
    post('/resign',{'game':g['game']});break
   g=post('/move',{'game':g['game'],'move':ch(b,s,lm)})
if __name__=='__main__':main()
