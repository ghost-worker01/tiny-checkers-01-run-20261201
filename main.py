# L() captured-square fixed; killers restored
import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
S=[-1]*128;J=S[:]
for a in range(32):
 r=a>>2;f=(a&3)*2+(r&1)
 for d in range(4):
  g=1-2*(d>1);h=2*(d&1)-1
  x,y=r+g,f+h
  if 0<=x<8 and 0<=y<8:S[a*4+d]=x*4+(y>>1)
  x,y=x+g,y+h
  if 0<=x<8 and 0<=y<8:J[a*4+d]=x*4+(y>>1)
M="'0,0(((')--*,//+.22/36627888((('"
K='"(+%(.+%(.1+.41++14.+1.(%+.(%+("'
W=(0xF0000000,15)
def Y(a,q,g,f,n,o,t,T,s,v,c):
 j=False
 for h in range(f,n+1):
  m=S[q*4+h];l=J[q*4+h]
  if l<0 or (o>>l)&1 or not (t>>m)&1:continue
  j=True;u=T|(1<<m)
  if not g and (W[s]>>l)&1:v+=[a|(l<<5)|(1<<10)];c+=[u]
  else:Y(a,l,g,f,n,o&~(1<<m),t&~(1<<m),u,s,v,c)
 if not j and T:v+=[a|(q<<5)];c+=[T]
def Z(u,k,s):
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;g=(k>>q)&1;yield q,g,0 if g else 2*s,3 if g else 2*s+1
def G(b,w,k,s):
 u,t=(b,w) if s==0 else (w,b);o=b|w;v=[];c=[];d=[];e=[]
 for q,g,f,n in Z(u,k,s):
  j=False
  for h in range(f,n+1):
   m=S[q*4+h]
   if m>=0 and (t>>m)&1:
    l=J[q*4+h]
    if l>=0 and not (o>>l)&1:j=True;break
  if j:Y(q,q,g,f,n,o&~(1<<q),t,0,s,v,c)
  else:
   for h in range(f,n+1):
    z=S[q*4+h]
    if z<0 or (o>>z)&1:continue
    d+=[q|(z<<5)|(((W[s]>>z)&1)*(1-g)<<10)];e+=[0]
 return (v,c) if v else (d,e)
def P(b,w,k,s,m,t):
 f=m&31;o=(m>>5)&31
 if s==0:b=b^(1<<f)|(1<<o);w&=~t
 else:w=w^(1<<f)|(1<<o);b&=~t
 k&=~t
 if (k>>f)&1:k=k^(1<<f)|(1<<o)
 elif (m>>10)&1:k|=1<<o
 return b,w,k,s^1
def V(b,w,k,s):
 a=p=0
 for B,g in((b,1),(w,-1)):
  x=B
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;z=q^31*(g<0)
   if (k>>q)&1:a+=g*175;p+=g*(ord(K[z])-40)
   else:a+=g*100;p+=g*(ord(M[z])-40)
 n=(b|w).bit_count();r=a+p+int(a*(24-n)/96)
 return r if s==0 else -r
class R:
 def __init__(s,n=24000):
  s.N=n;s.T={};s.Y=[0]*1024;s.K=[0]*256
 def A(s,u,e,a,f,p,y):
  b,w,k,d=u;s.o+=1
  if s.L and s.o>=s.L:raise Exception
  if e<0:e=0
  if y>=40:return 0
  v,c=G(b,w,k,d)
  if not v:return -100000+p
  if p>=128 or (e<=0 and not c[0]):return V(b,w,k,d)
  z=(b,w,k,d);T=-1;C=0;N=s.T.get(z)
  if N is not None:
   if N[0]>=e:
    q=N[1];q=q-p if q>99872 else q+p if q<-99872 else q
    if N[2]==1 or (N[2]==2 and q>=f) or (N[2]==3 and q<=a):return q
   T,C=N[3],N[4]
  O=[];Y=s.Y
  for i,m in enumerate(v):
   q=c[i]
   if m==T and q==C:O+=[(-6000000,i)]
   elif q:O+=[(-5000000-q.bit_count()*10-((m>>10)&1),i)]
   elif (m>>10)&1:O+=[(-4000000,i)]
   elif m in(s.K[p*2],s.K[p*2+1]):O+=[(-3000000,i)]
   else:O+=[(-Y[m&1023],i)]
  O.sort();a0=a;B=-100001;Q=v[0];X=c[0]
  for _,i in O:
   m=v[i];q=c[i];x=-s.A(P(b,w,k,d,m,q),e-1,-f,-a,p+1,0 if q else y+1)
   if x>B:B=x;Q=m;X=q
   if x>a:a=x
   if a>=f:
    if q==0 and not (m>>10)&1:
     s.K[p*2+1],s.K[p*2]=s.K[p*2],m
     Y[m&1023]+=e*e+1
    break
  q=B+p*(B>99872)-p*(B<-99872)
  s.T[z]=(e,q,1+(B>=f and B>a0)+2*(B<=a0),Q,X)
  return B
 def root(s,b,w,k,d,y):
  v,c=G(b,w,k,d)
  if not v:return None,None
  O=list(zip(v,c))
  if len(O)==1:return O[0]
  B=O[0];s.o=0
  for e in range(64):
   s.L=s.N*(e>0);a=-100001;Q=[]
   try:
    for m,q in O:
     x=-s.A(P(b,w,k,d,m,q),e,-100001,-a,1,0 if q else y+1);Q+=[(-x,m,q)]
     if x>a:a=x
   except Exception:break
   Q.sort();O=[(m,q) for _,m,q in Q];B=O[0]
  return B
def O(t):
 u=t.split();s=u[0];b=w=k=0
 for i,ch in enumerate(s):
  if ch!='.':
   q=1<<i
   if ch in 'bB':b|=q
   else:w|=q
   if ch in 'BW':k|=q
 return b,w,k,u[1]!='b',int(u[2])
def C(n):return (int(n[1])-1)*4+((ord(n[0])-97)>>1)
def L(p):
 t=0;z=[C(p[i:i+2]) for i in range(0,len(p),2)]
 for a,b in zip(z,z[1:]):
  if abs((b>>2)-(a>>2))==2:t|=1<<((a+b)//2+((a>>2)&1))
 return t
def h(t,legal,g):
 assert legal
 b,w,k,s,y=O(t);m,c=R().root(b,w,k,s,y)
 if m is None:return legal[0]
 f=m&31;o=(m>>5)&31
 for x in legal:
  if C(x[:2])==f and C(x[-2:])==o and L(x)==c:return x
 return legal[0]
while True:
 g=json.load(U.urlopen(E+'/game',b'{}'))
 if g['status']=='done':break
 while g['status']=='your_move':g=json.load(U.urlopen(E+'/move',json.dumps({'game':g['game'],'move':h(g['position'],g['legal_moves'],g['plies'])}).encode()))