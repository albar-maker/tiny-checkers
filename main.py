import os,json as j,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
J=[[(i+(i//4&1)+(d-1)//2,i+d)for d in(9,7,-7,-9)if 0<=i+d<32 and i%4!=3*(d%4==1)]for i in range(32)]
M=0xFFFFFFFF;E=0xF0F0F0F;O=M^E;H=0x7F7F7F7F
def st(P,e):
 Q=P&(H if e*e==16 else 2*H);return((Q&E)<<e|(Q&O)<<e+1)&M if e>0 else(Q&E)>>-e|(Q&O)>>-e-1
def bb(b):return[sum(1<<i for i in range(32)if b[i]==k)for k in(1,2,-1,-2)]
def cp(a,i,k,c,r,s,en,oc):
 f=0
 for m,t in J[i]:
  if k<2 and(k or(t-i)*s>0)and en>>m&1 and not oc>>t&1:
   f=1;d=c|1<<m;cp(a,t,2 if not k and(t>27 if s>0 else t<4)else k,d,r,s,en^1<<m,oc^1<<i^1<<m^1<<t)
 if not f and c:r.append(a|(i<<5)|(c<<10)|(c.bit_count()<<42))
def gi(bm,bk,wm,wk,s):
 om,ok,em,ek=(bm,bk,wm,wk)if s>0 else(wm,wk,bm,bk)
 en=em|ek;oc=om|ok|en;em2=M^oc;src=0;r=[]
 for P,ds in((om|ok,(4,3)if s>0 else(-4,-5)),(ok,(-4,-5)if s>0 else(4,3))):
  for e in ds:
   S=st(P,e);T=S&em2
   while T:
    t=T.bit_length()-1;T^=1<<t;r.append((t-e-(t//4&1^1))|(t<<5))
   if(Y:=S&en)and(L:=st(Y,e)&em2):src|=L>>2*e+1 if e>0 else L<<-2*e-1
 if src:r=[]
 p=src
 while p:
  i=p.bit_length()-1;p^=1<<i;cp(i,i,ok>>i&1,0,r,s,en,oc)
 return r
def ap(bm,bk,wm,wk,s,m):
 f=m&31;t=m>>5&31;c=m>>10
 om,ok,em,ek=(bm,bk,wm,wk)if s>0 else(wm,wk,bm,bk)
 em&=~c;ek&=~c
 if om>>f&1:
  om^=1<<f
  if(t>27 if s>0 else t<4):ok|=1<<t
  else:om|=1<<t
 else:ok^=1<<f;ok|=1<<t
 return(om,ok,em,ek)if s>0 else(em,ek,om,ok)
def ev(bm,bk,wm,wk,s):
 v=175*(bk.bit_count()-wk.bit_count());x=bm|wm
 while x:
  i=x.bit_length()-1;v+=100+7*(i//4)if bm>>i&1 else-100-7*(7-i//4);x^=1<<i
 return v*s
def rc(a,t,c,k,s,oc):
 if not c:return[[a]]if a==t else[]
 r=[]
 for m,l in J[a]:
  if k<2 and c>>m&1 and not oc>>l&1 and(k or(l-a)*s>0):
   r+=([a]+p for p in rc(l,t,c^1<<m,2 if not k and(l>27 if s>0 else l<4)else k,s,oc^1<<a^1<<m^1<<l))
 return r
def gn(b,s):
 bm,bk,wm,wk=bb(b);oc=bm|bk|wm|wk;r=[]
 for m in gi(bm,bk,wm,wk,s):
  f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
  r.extend([[f,t]]if not c else rc(f,t,c,(bk if s>0 else wk)>>f&1,s,oc))
 return r
def do(b,p):
 q=b[:];v=q[p[0]];q[p[0]]=0
 for a,c in zip(p,p[1:]):
  if abs(c-a)>5:q[a+(a//4&1)+(c-a-1)//2]=0
 e=p[-1]
 if abs(v)==1 and(e>27 if v>0 else e<4):v*=2
 q[e]=v;return q
T={};N=0;NB=15000;X=Exception
def q(bm,bk,wm,wk,s,a,e,pl,m):
 global N
 v=ev(bm,bk,wm,wk,s);a=max(a,v)
 if v>=e:return v
 if m[0]<1024:return a
 for n in m:
  N+=1
  if N>NB:raise X
  z=ap(bm,bk,wm,wk,s,n);g=gi(*z,-s)
  v=9998-pl if not g else-q(*z,-s,-e,-a,pl+1,g)
  if v>=e:return v
  a=max(a,v)
 return a
def sr(bm,bk,wm,wk,s,d,a,e,pl):
 global N
 N+=1
 if N>NB:raise X
 k=(bm,bk,wm,wk,s);z=T.get(k)
 if z and z[0]>=d and(z[2]==0 or(z[2]==1 and z[1]>=e)or(z[2]<0 and z[1]<=a)):return z[1]
 m=gi(bm,bk,wm,wk,s)
 if not m:return-9999+pl
 if d<1:return q(bm,bk,wm,wk,s,a,e,pl,m)
 a0=a;bs=-99999;m.sort(reverse=True)
 if z and(w:=z[3])in m:m.remove(w);m.insert(0,w)
 for n in m:
  v=-sr(*ap(bm,bk,wm,wk,s,n),-s,d-1,-e,-a,pl+1)
  if v>bs:bs=v;bp=n
  a=max(a,v)
  if a>=e:break
 T[k]=(d,bs,(a>=e)-(bs<=a0),bp);return bs
def th(b,s,ms):
 global N
 if len(ms)<2:return ms[0]
 bm,bk,wm,wk=bb(b);il=gi(bm,bk,wm,wk,s);oc=bm|bk|wm|wk
 for d in range(13):
  N=0
  try:
   a=-99999;sc={}
   for n in il:
    v=-sr(*ap(bm,bk,wm,wk,s,n),-s,d,-99999,-a,1);sc[n]=v
    a=max(a,v)
   il.sort(key=lambda n:-sc[n])
  except X:break
 m=il[0];f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if not c:return[f,t]
 return rc(f,t,c,(bk if s>0 else wk)>>f&1,s,oc)[0]
def ch(b,s,lm):
 ms=gn(b,s)
 if not ms:return lm[0] if lm else''
 t=''.join(map(lambda i:chr(97+2*(i%4)+(i//4&1))+str(i//4+1),th(b,s,ms)));return t if t in lm else lm[0]
def post(p,d):
 try:return j.load(u.urlopen(U+p,j.dumps(d).encode()))
 except Exception:return{}
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   p=g['position'].split();b=[[0,1,2,-1,-2]['bBwW'.find(c)+1]for c in p[0]]
   s=2*(p[1]=='b')-1;lm=g.get('legal_moves')or[]
   if not lm:post('/resign',{'game':g['game']});break
   g=post('/move',{'game':g['game'],'move':ch(b,s,lm)})
if'__main__'==__name__:main()
