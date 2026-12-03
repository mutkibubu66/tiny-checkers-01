import json,os,sys,urllib.request as W
V=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
L="abcdefgh";G=((7,-1),(9,1),(-7,1),(-9,-1));C=0;LIM=12000;T={};K={};H={};X=Exception
def ca(p,b):
 r=W.Request(V+p,data=json.dumps(b).encode())
 try:
  with W.urlopen(r) as y:return json.load(y)
 except Exception:sys.exit(1)
def sq(p):return "".join(L[s&7]+str(s//8+1) for s in p)
def ps(t):
 a=b=c=d=0
 for i,ch in enumerate(t):
  r=i//4;f=2*(i%4)+(r&1);s=r*8+f
  if ch=="b":a|=1<<s
  elif ch=="B":b|=1<<s
  elif ch=="w":c|=1<<s
  elif ch=="W":d|=1<<s
 return a,b,c,d
def di(bk,k):
 return G if k else(G[:2] if bk else G[2:])
def sp(a,b,c,d,bk,x,y,k,cp):
 pr=0
 if bk:
  if k:b^=(1<<x)|(1<<y)
  else:
   a^=1<<x
   if y>55:b|=1<<y;pr=1
   else:a|=1<<y
  c&=~cp;d&=~cp
 else:
  if k:d^=(1<<x)|(1<<y)
  else:
   c^=1<<x
   if y<8:d|=1<<y;pr=1
   else:c|=1<<y
  a&=~cp;b&=~cp
 return(a,b,c,d,pr)
def cj(a,b,c,d,bk,s,k,p,cp,out):
 oc=a|b|c|d;fo=(c|d) if bk else(a|b);fl=s&7;fd=0
 for u,df in di(bk,k):
  md=s+u;dt=s+2*u
  if 0<=dt<64 and dt&7==fl+2*df and 0<=md<64 and md&7==fl+df and (fo>>md)&1 and not (oc>>dt)&1:
   fd=1
   P,Q,R,S,pr=sp(a,b,c,d,bk,s,dt,k,1<<md)
   if pr:out.append((p+(dt,),cp|(1<<md)))
   else:cj(P,Q,R,S,bk,dt,k,p+(dt,),cp|(1<<md),out)
 if len(p)-1 and not fd:out.append((p,cp))
def mg(a,b,c,d,bk):
 mm,nn=(a,b) if bk else(c,d);oc=a|b|c|d;res=[];bb=mm|nn
 while bb:
  lb=bb&-bb;bb^=lb;s=lb.bit_length()-1;cj(a,b,c,d,bk,s,(nn>>s)&1,(s,),0,res)
 if res:return res
 bb=mm|nn
 while bb:
  lb=bb&-bb;bb^=lb;s=lb.bit_length()-1;kg=(nn>>s)&1;fl=s&7
  for u,df in di(bk,kg):
   dt=s+u
   if 0<=dt<64 and dt&7==fl+df and not (oc>>dt)&1:res.append(((s,dt),0))
 return res
def ay(a,b,c,d,bk,m):
 pt,cp=m;fr,to=pt[0],pt[-1]
 P,Q,R,S,_=sp(a,b,c,d,bk,fr,to,(b>>fr)&1 if bk else(d>>fr)&1,cp)
 return P,Q,R,S
def sc(a,b,c,d):
 tt=0;cn=0
 for x,w in((a,100),(b,200)):
  while x:
   y=x&-x;x^=y;t=y.bit_length()-1;r,f=t//8,t&7
   tt+=w+(5*r+4*(2<=f<=5)+6*(r==0) if w==100 else 3*(2<=f<=5));cn+=1
 for x,w in((c,100),(d,200)):
  while x:
   y=x&-x;x^=y;t=y.bit_length()-1;r,f=t//8,t&7
   tt-=w+(5*(7-r)+4*(2<=f<=5)+6*(r==7) if w==100 else 3*(2<=f<=5));cn+=1
 return tt+tt*(24-cn)//24
def se(a,b,c,d,bk,dp,al,be,pl):
 global C
 C+=1
 if C>LIM:raise X
 if dp<=0:return qu(a,b,c,d,bk,al,be,pl)
 ky=(a,b,c,d,bk);en=T.get(ky)
 if en and en[0]>=dp:
  if en[2]==0:return en[1]
  if en[2]==1 and en[1]>=be:return en[1]
  if en[2]==2 and en[1]<=al:return en[1]
 ml=mg(a,b,c,d,bk)
 if not ml:return -10**5+pl
 ml.sort(key=lambda z:((en and z!=en[3]),-z[1].bit_count(),-H.get((z[0][0],z[0][-1]),0),-K.get((pl,z[0][0],z[0][-1]),0)))
 bv=-10**6+1;bm=None;ao=al
 for z in ml:
  P,Q,R,S=ay(a,b,c,d,bk,z)
  v=-se(P,Q,R,S,not bk,dp-1,-be,-al,pl+1)
  if v>bv:bv=v;bm=z
  if bv>al:al=bv
  if al>=be:
   if not z[1]:K[(pl,z[0][0],z[0][-1])]=1
   break
  if not z[1]:H[(z[0][0],z[0][-1])]=H.get((z[0][0],z[0][-1]),0)+dp**2
 T[ky]=(dp,bv,2 if bv<=ao else 1 if bv>=be else 0,bm)
 return bv
def qu(a,b,c,d,bk,al,be,pl):
 global C
 ml=mg(a,b,c,d,bk)
 if not ml:return -10**5+pl
 v=sc(a,b,c,d) if bk else -sc(a,b,c,d)
 if v>=be:return be
 if v>al:al=v
 ml=[z for z in ml if z[1]]
 ml.sort(key=lambda z:-z[1].bit_count())
 for z in ml:
  C+=1
  if C>LIM:raise X
  P,Q,R,S=ay(a,b,c,d,bk,z)
  v=-qu(P,Q,R,S,not bk,-be,-al,pl+1)
  if v>al:al=v
  if al>=be:break
 return al
def ch(a,b,c,d,bk,legal):
 global C
 ml=mg(a,b,c,d,bk)
 if not ml:return None
 if len(ml)==1:return ml[0]
 ml=[z for z in ml if sq(z[0]) in legal] or ml
 bp=ml[0];C=0
 for dp in range(1,10):
  try:
   cm=None;cv=-10**6+1
   for z in ml:
    P,Q,R,S=ay(a,b,c,d,bk,z)
    v=-se(P,Q,R,S,not bk,dp-1,-10**6+1,10**6-1,1)
    if v>cv:cv=v;cm=z
   if cm is not None:bp=cm;ml.sort(key=lambda z:z!=bp)
  except X:break
 return bp
st=ca("/game",{})
while st["status"]!="done":
 while st["status"]=="your_move":
  gd=st["game"];pp=st["position"].split()
  a,b,c,d=ps(pp[0]);bk=pp[1]=="b"
  mv=ch(a,b,c,d,bk,st.get("legal_moves") or [])
  if not mv:st=ca("/resign",{"game":gd});continue
  st=ca("/move",{"game":gd,"move":sq(mv[0])})
 st=ca("/game",{})
