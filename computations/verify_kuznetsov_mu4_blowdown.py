#!/usr/bin/env python3
"""Exact F_269[w]/(w^2-2) certificate for a new mu4 quadratic-null surface.

2026-11-30 / v0.32. Python 3 standard library only.
The scalar class is independent of the orbit calculation's coefficient adapter.
Checks 36 exceptional graphs, Hensel Jacobians, blow-down cross ratios,
general position, the full anticanonical equation, and the Poisson scale.
This verifies the geometric input; it computes no NC quartic coefficient.
"""
import argparse
import itertools
import json
import math
from pathlib import Path
P = 269
class F:
 __slots__=('a','b')
 def __init__(self,a=0,b=0):
  if isinstance(a,F):self.a,self.b=a.a,a.b
  else:self.a,self.b=int(a)%P,int(b)%P
 def __add__(x,y):
  y=F(y);return F(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return F(-x.a,-x.b)
 def __sub__(x,y):return x+-F(y)
 def __rsub__(x,y):return F(y)+-x
 def __mul__(x,y):
  y=F(y);return F(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a)
 __rmul__=__mul__
 def inv(x):
  n=pow((x.a*x.a-2*x.b*x.b)%P,-1,P);return F(x.a*n,-x.b*n)
 def __truediv__(x,y):return x*F(y).inv()
 def __rtruediv__(x,y):return F(y)*x.inv()
 def __pow__(x,n):
  if n<0:return x.inv()**(-n)
  r=F(1)
  while n:
   if n&1:r=r*x
   x=x*x;n>>=1
  return r
 def __bool__(x):return bool(x.a or x.b)
 def __eq__(x,y):
  y=F(y);return (x.a,x.b)==(y.a,y.b)
 def __hash__(x):return hash((x.a,x.b))
 def __repr__(x):return f'[{x.a},{x.b}]'
 def pair(x):return [x.a,x.b]

ZERO, ONE = F(), F(1)


def trim(a):
 while a and not a[-1]:a.pop()
 return a

def rem(a,b):
 a=trim(a.copy());b=trim(b.copy());bi=1/b[-1]
 while len(a)>=len(b):
  c=a[-1]*bi;k=len(a)-len(b)
  for j,v in enumerate(b):a[k+j]=a[k+j]-c*v
  trim(a)
 return a

def gcd(a,b):
 a,b=trim(a.copy()),trim(b.copy())
 while b:a,b=b,rem(a,b)
 return [v/a[-1] for v in a] if a else []


def intersection(A,B,point=False):
 yy=[A[2]-B[2],A[1]-B[1],A[0]-B[0]]
 zz=[A[6]-B[6],A[5]-B[5],A[4]-B[4],A[3]-B[3]]
 gg=gcd(yy,zz)
 vy=next((i for i,c in enumerate(reversed(yy)) if c),3)
 vz=next((i for i,c in enumerate(reversed(zz)) if c),4)
 n=len(gg)-1+min(vy,vz)
 if not point:return n
 assert n==1
 return (-gg[0]/gg[1],ONE) if len(gg)==2 else (ONE,ZERO)

def lin(f,t):return f[0]*t[0]+f[1]*t[1]

def determinant(a):
 a=[list(row) for row in a];n=len(a);d=ONE
 for j in range(n):
  k=next((k for k in range(j,n) if a[k][j]),None)
  if k is None:return ZERO
  if k!=j:a[k],a[j]=a[j],a[k];d=-d
  d=d*a[j][j];v=1/a[j][j]
  for k in range(j+1,n):
   q=a[k][j]*v
   for m in range(j,n):a[k][m]=a[k][m]-q*a[j][m]
 return d

def mons(d,dim=3):
 return [(i,j,d-i-j) for i in range(d,-1,-1) for j in range(d-i,-1,-1)] if dim==3 else [(i,d-i) for i in range(d,-1,-1)]

def valmon(e,pt):
 z=ONE
 for a,n in zip(pt,e):z=z*a**n
 return z

def add(f,g):
 h=f.copy()
 for e,c in g.items():h[e]=h.get(e,ZERO)+c
 return {e:c for e,c in h.items() if c}

def scale(f,c):return {e:v*c for e,v in f.items() if v*c}

def mul(f,g):
 h={}
 for e,c in f.items():
  for a,b in g.items():
   k=tuple(v+w for v,w in zip(e,a));h[k]=h.get(k,ZERO)+c*b
 return {e:c for e,c in h.items() if c}

def power(f,n,dim=3):
 h={(0,)*dim:ONE}
 for _ in range(n):h=mul(h,f)
 return h

def derivative(f,i):
 h={}
 for e,c in f.items():
  if e[i]:a=list(e);a[i]-=1;h[tuple(a)]=c*e[i]
 return h

def rref(rows):
 a=[list(row) for row in rows];piv=[]
 if not a:return a,piv
 for j in range(len(a[0])):
  k=next((k for k in range(len(piv),len(a)) if a[k][j]),None)
  if k is None:continue
  i=len(piv);a[i],a[k]=a[k],a[i];q=1/a[i][j];a[i]=[x*q for x in a[i]]
  for k in range(len(a)):
   if k!=i:
    q=a[k][j]
    if q:a[k]=[x-q*y for x,y in zip(a[k],a[i])]
  piv.append(j)
  if len(piv)==len(a):break
 return a,piv


def restrict(f,axis,num,den):
 VV=[{(1,0):den[0],(0,1):den[1]}, {(1,0):num[0],(0,1):num[1]}]
 out={}
 for ex,c in f.items():
  if ex[3-axis]:continue # axis1 => planeZ=0; axis2 => planeY=0
  out=add(out,scale(mul(power(VV[0],ex[0],2),power(VV[1],ex[axis],2)),c))
 return out

def verify(path):
 D=json.loads(Path(path).read_text())
 assert D['prime']==269 and D['extension_polynomial']=='w^2-2'
 assert pow(2,(P-1)//2,P)==P-1
 decode=lambda pair:F(*pair)
 E=[tuple(map(decode,C)) for C in D['exceptional_curves']]
 LS={tuple(map(int,key.split(','))):tuple(map(decode,C)) for key,C in D['line_curves'].items()}
 points=[tuple(map(decode,pt)) for pt in D['points']]
 assert len(E)==len(points)==8 and len(LS)==28 and len(set(E+list(LS.values())))==36
 t=D['parameter_t'];assert t==220
 assert (3*t**3+944*t*t+143600*t+4400000)%P==0
 root_derivative=(9*t*t+1888*t+143600)%P;assert root_derivative
 al=F(-2*(t+400));ga=F(t*t+688*t+35200)
 be=F(96*t)+F(35200)/3;de=-F(344*t*t+77312*t+5964800)/5
 aa=[ga,ZERO,al,ZERO,ONE];bb=[ZERO,de,ZERO,be,ZERO,F(-40),ZERO]
 assert list(map(decode,D['A_coefficients']))==aa
 assert list(map(decode,D['B_coefficients']))==bb
 Abin={(i,4-i):c for i,c in enumerate(aa) if c}
 Bbin={(i,6-i):c for i,c in enumerate(bb) if c}
 Delta=add(scale(power(Abin,3,2),F(4)),scale(power(Bbin,2,2),F(9)))
 dpoly=[Delta.get((i,12-i),ZERO) for i in range(13)]
 assert dpoly[-1] and gcd(dpoly,[i*c for i,c in enumerate(dpoly)][1:])==[ONE]
 def graph(C):
  a,b,c,d,e,f,g=C
  return {(2,0):a,(1,1):b,(0,2):c},{(3,0):d,(2,1):e,(1,2):f,(0,3):g}
 determinants=[]
 for C in E+list(LS.values()):
  y,z=graph(C)
  value=add(add(scale(power(z,2,2),F(1)/2),scale(power(y,3,2),F(1)/3)),add(mul(Abin,y),Bbin))
  assert not value
  fy=add(mul(y,y),Abin)
  jac_columns=[mul(fy,{e:ONE}) for e in mons(2,2)]+[mul(z,{e:ONE}) for e in mons(3,2)]
  jac=[[c.get(e,ZERO) for c in jac_columns] for e in mons(6,2)]
  determinant_value=determinant(jac);assert determinant_value
  determinants.append(determinant_value)
 for i,j in itertools.combinations(range(8),2):assert intersection(E[i],E[j])==0
 for (i,j),C in LS.items():
  assert 1<=i<j<=8
  assert all(intersection(C,E[k])==(1 if k+1 in (i,j) else 0) for k in range(8))
 def L(i,j):return LS[min(i,j),max(i,j)]
 ratios={key:tuple(tuple(map(decode,v)) for v in D[key]) for key in ('line12_Y_over_X','line13_Z_over_X')}
 for line,ia,ib,third,key in [(L(1,2),0,1,L(3,4),'line12_Y_over_X'),(L(1,3),0,2,L(2,4),'line13_Z_over_X')]:
  num,den=ratios[key];A=intersection(line,E[ia],True);B=intersection(line,E[ib],True);C=intersection(line,third,True)
  assert not lin(num,A) and lin(den,A) and not lin(den,B) and lin(num,B)
  assert lin(num,C)==lin(den,C) and lin(num,C)
  for j,k in itertools.combinations(range(8),2):
   if j in (ia,ib) or k in (ia,ib):continue
   q=intersection(line,L(j+1,k+1),True);pt,qt=points[j],points[k]
   ell=[pt[1]*qt[2]-pt[2]*qt[1],pt[2]*qt[0]-pt[0]*qt[2],pt[0]*qt[1]-pt[1]*qt[0]]
   assert not (ell[ia]*lin(den,q)+ell[ib]*lin(num,q))
 def rank(rows):return len(rref(rows)[1])
 for triple in itertools.combinations(points,3):assert determinant(triple)
 for six in itertools.combinations(points,6):assert rank([[valmon(e,pt) for e in mons(2)] for pt in six])==6
 cubic_rows=[[valmon(e,pt) for e in mons(3)] for pt in points]
 assert rank(cubic_rows)==8
 for pt in points:
  chart=next(i for i,v in enumerate(pt) if v);extra=[]
  for i in range(3):
   if i==chart:continue
   row=[]
   for e in mons(3):
    ee=list(e)
    if not ee[i]:row.append(ZERO);continue
    c=ee[i];ee[i]-=1;row.append(c*valmon(ee,pt))
   extra.append(row)
  assert rank(cubic_rows+extra)==10
 order=[tuple(e) for e in D['cubic_monomial_order']];assert set(order)==set(mons(3))
 U={e:decode(c) for e,c in zip(order,D['Qu']) if decode(c)}
 X={e:decode(c) for e,c in zip(order,D['Qx']) if decode(c)}
 Q={e:decode(c) for e,c in zip(order,D['Q_normalized']) if decode(c)}
 Y={tuple(e):decode(c) for e,c in D['Y_degree6'] if decode(c)}
 Z={tuple(e):decode(c) for e,c in D['Z_degree9'] if decode(c)}
 gradient_products=[mul(derivative(U,i),{e:ONE}) for i in range(3) for e in mons(2)]
 assert rank([[f.get(e,ZERO) for e in mons(4)] for f in gradient_products])==15
 def jet_matrix(m):
  ms=mons(3*m);rows=[]
  for pt in points:
   chart=next(i for i,v in enumerate(pt) if v);vary=[i for i in range(3) if i!=chart]
   for a in range(m):
    for b in range(m-a):
     ds=[0]*3;ds[vary[0]]=a;ds[vary[1]]=b;row=[]
     for e in ms:
      if any(e[i]<ds[i] for i in range(3)):row.append(ZERO);continue
      ee=[e[i]-ds[i] for i in range(3)]
      row.append(math.prod(math.comb(e[i],ds[i]) for i in range(3))*valmon(ee,pt))
     rows.append(row)
  return ms,rows
 spaces=[[U,X],[power(U,2),mul(U,X),power(X,2),Y],
         [power(U,3),mul(power(U,2),X),mul(U,power(X,2)),power(X,3),mul(U,Y),mul(X,Y),Z]]
 for m,forms in enumerate(spaces,1):
  ms,rows=jet_matrix(m);vectors=[[f.get(e,ZERO) for e in ms] for f in forms]
  assert len(ms)-rank(rows)==len(forms)==rank(vectors)
  assert all(not sum((a*b for a,b in zip(row,v)),ZERO) for row in rows for v in vectors)
 A=add(add(power(X,4),scale(mul(power(X,2),power(U,2)),al)),scale(power(U,4),ga))
 B=add(add(scale(mul(power(X,5),U),F(-40)),scale(mul(power(X,3),power(U,3)),be)),scale(mul(X,power(U,5)),de))
 relation=add(add(scale(power(Z,2),F(1)/2),scale(power(Y,3),F(1)/3)),add(mul(A,Y),B))
 assert not relation
 forms=[]
 for z in range(3):
  for y in range(4):
   for x in range(7):
    u=6-3*z-2*y-x
    if u>=0:forms.append(mul(mul(power(U,u),power(X,x)),mul(power(Y,y),power(Z,z))))
 assert len(forms)==23 and rank([[f.get(e,ZERO) for e in mons(18)] for f in forms])==22
 # A full line restriction fixes the original x,u,y coordinates and z sign.
 num,den=ratios['line12_Y_over_X']
 H=mul({(1,0):den[0],(0,1):den[1]},{(1,0):num[0],(0,1):num[1]})
 y,z=graph(L(1,2))
 assert restrict(U,1,num,den)==mul(H,{(0,1):ONE})
 assert restrict(X,1,num,den)==mul(H,{(1,0):ONE})
 assert restrict(Y,1,num,den)==mul(power(H,2,2),y)
 assert restrict(Z,1,num,den)==mul(power(H,3,2),z)
 vx=[add(mul(U,derivative(X,i)),scale(mul(X,derivative(U,i)),F(-1))) for i in (1,2)]
 vy=[add(mul(U,derivative(Y,i)),scale(mul(Y,derivative(U,i)),F(-2))) for i in (1,2)]
 N=add(mul(vx[0],vy[1]),scale(mul(vx[1],vy[0]),F(-1)))
 target=mul({(1,0,0):ONE},mul(U,Z));kappa=decode(D['poisson_kappa'])
 assert kappa and N==scale(target,kappa) and Q==scale(U,1/kappa)
 report={'status':'PASS','field':'F_269[w]/(w^2-2)','parameter_t':t,
         'P3_derivative':root_derivative,'smooth_surface_discriminant_degree':12,
         'exceptional_graphs':36,'disjoint_exceptional_graphs':8,'line_cross_ratios':30,
         'hensel_jacobian_determinants':[d.pair() for d in determinants],
         'anticanonical_dimensions':[2,4,7], 'degree6_relation_rank':22,
         'poisson_kappa':kappa.pair(),
         'scope':'Geometric input and unit Jacobians for unramified Hensel lifting; no NC quartic value.'}
 print(json.dumps(report,indent=2))
 return report

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('certificate',nargs='?',type=Path,default=Path(__file__).parent/'certificates'/'ku_mu4_blowdown_p269_quadratic.json')
 verify(parser.parse_args().certificate)
