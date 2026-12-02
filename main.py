import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh";D=((7,-1),(9,1),(-7,1),(-9,-1));N=0;CAP=12000;TT={};KL={};HI={};S=Exception
def post(p,b):
 r=R.Request(U+p,data=json.dumps(b).encode())
 try:
  with R.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(e)
def ms(p):return "".join(F[s%8]+str(s//8+1) for s in p)
def parse(t):
 a=b=c=d=0
 for i,ch in enumerate(t):
  r=i//4;f=2*(i%4)+(r&1);s=r*8+f
  if ch=="b":a|=1<<s
  elif ch=="B":b|=1<<s
  elif ch=="w":c|=1<<s
  elif ch=="W":d|=1<<s
 return a,b,c,d
def dr(bl,k):
 return D if k else(D[:2] if bl else D[2:])
def stp(a,b,c,d,bl,x,y,k,cp):
 cr=0
 if bl:
  if k:b^=(1<<x)|(1<<y)
  else:
   a^=1<<x
   if y//8==7:b|=1<<y;cr=1
   else:a|=1<<y
  c&=~cp;d&=~cp
 else:
  if k:d^=(1<<x)|(1<<y)
  else:
   c^=1<<x
   if y//8==0:d|=1<<y;cr=1
   else:c|=1<<y
  a&=~cp;b&=~cp
 return a,b,c,d,cr
def jmp(a,b,c,d,bl,s,k,p,cp,out):
 o=a|b|c|d;em=(c|d) if bl else(a|b);r,f=s//8,s%8;fd=0
 for q,df in dr(bl,k):
  m=s+q;t=s+2*q
  if 0<=t<64 and t%8==f+2*df and 0<=m<64 and m%8==f+df and (em>>m)&1 and not (o>>t)&1:
   fd=1
   A,B,C,D,cr=stp(a,b,c,d,bl,s,t,k,1<<m)
   if cr:out.append((p+(t,),cp|(1<<m)))
   else:jmp(A,B,C,D,bl,t,k,p+(t,),cp|(1<<m),out)
 if len(p)>1 and not fd:out.append((p,cp))
def gen(a,b,c,d,bl):
 m,n,o,p=(a,b,c,d) if bl else(c,d,a,b);oc=a|b|c|d;out=[];x=m|n
 while x:
  y=x&-x;x^=y;s=y.bit_length()-1;jmp(a,b,c,d,bl,s,(n>>s)&1,(s,),0,out)
 if out:return out
 x=m|n
 while x:
  y=x&-x;x^=y;s=y.bit_length()-1;k=(n>>s)&1;r,f=s//8,s%8
  for q,df in dr(bl,k):
   t=s+q
   if 0<=t<64 and t%8==f+df and not (oc>>t)&1:out.append(((s,t),0))
 return out
def ap(a,b,c,d,bl,m):
 p,cp=m;g,h=p[0],p[-1]
 A,B,C,D,cr=stp(a,b,c,d,bl,g,h,(b>>g)&1 if bl else(d>>g)&1,cp)
 return A,B,C,D
def ev(a,b,c,d):
 s=0;n=0
 for x,v in((a,100),(b,200)):
  while x:
   y=x&-x;x^=y;t=y.bit_length()-1;r,f=t//8,t%8
   s+=v+(5*r+(4 if 2<=f<=5 else 0)+(6 if r==0 else 0) if v==100 else(3 if 2<=f<=5 else 0));n+=1
 for x,v in((c,100),(d,200)):
  while x:
   y=x&-x;x^=y;t=y.bit_length()-1;r,f=t//8,t%8
   s-=v+(5*(7-r)+(4 if 2<=f<=5 else 0)+(6 if r==7 else 0) if v==100 else(3 if 2<=f<=5 else 0));n+=1
 return s+s*(24-n)//24
def sr(a,b,c,d,bl,dp,al,be,pl):
 global N
 N+=1
 if N>CAP:raise S
 if dp<=0:return q(a,b,c,d,bl,al,be,pl)
 k=(a,b,c,d,bl);e=TT.get(k)
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 m=gen(a,b,c,d,bl)
 if not m:return -100000+pl
 m.sort(key=lambda z:((e and z!=e[3]),-bin(z[1]).count("1"),-HI.get((z[0][0],z[0][-1]),0),-KL.get((pl,z[0][0],z[0][-1]),0)))
 bs=-999999;bm=None;a0=al
 for z in m:
  A,B,C,D=ap(a,b,c,d,bl,z)
  v=-sr(A,B,C,D,not bl,dp-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=z
  if bs>al:al=bs
  if al>=be:
   if not z[1]:KL[(pl,z[0][0],z[0][-1])]=1
   break
  if not z[1]:HI[(z[0][0],z[0][-1])]=HI.get((z[0][0],z[0][-1]),0)+dp*dp
 TT[k]=(dp,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def q(a,b,c,d,bl,al,be,pl):
 global N
 m=gen(a,b,c,d,bl)
 if not m:return -100000+pl
 v=ev(a,b,c,d) if bl else -ev(a,b,c,d)
 if v>=be:return be
 if v>al:al=v
 m=[z for z in m if z[1]]
 m.sort(key=lambda z:-bin(z[1]).count("1"))
 for z in m:
  N+=1
  if N>CAP:raise S
  A,B,C,D=ap(a,b,c,d,bl,z)
  v=-q(A,B,C,D,not bl,-be,-al,pl+1)
  if v>al:al=v
  if al>=be:break
 return al
def best(a,b,c,d,bl,legal):
 global N
 m=gen(a,b,c,d,bl)
 if not m:return None
 if len(m)==1:return m[0]
 m=[z for z in m if ms(z[0]) in legal] or m
 bt=m[0];N=0
 for dp in range(1,10):
  try:
   cu=None;cs=-999999
   for z in m:
    A,B,C,D=ap(a,b,c,d,bl,z)
    v=-sr(A,B,C,D,not bl,dp-1,-999999,999999,1)
    if v>cs:cs=v;cu=z
   if cu is not None:bt=cu;m.sort(key=lambda z:z!=bt)
  except S:break
 return bt
g=post("/game",{})
while g["status"]!="done":
 while g["status"]=="your_move":
  n=g["game"];p=g["position"].split()
  a,b,c,d=parse(p[0]);bl=p[1]=="b"
  m=best(a,b,c,d,bl,g.get("legal_moves") or [])
  if not m:g=post("/resign",{"game":n});continue
  g=post("/move",{"game":n,"move":ms(m[0])})
 g=post("/game",{})
