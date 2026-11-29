#!/usr/bin/env python3
"""Verify an exact prime-field blow-down/Poisson certificate, using stdlib only.

Usage: python3 verify_kuznetsov_short_blowdown.py certificate.json
Curve coefficients (a,b,c,d,e,f,g) denote
 y=a*x^2+b*x*u+c*u^2, z=d*x^3+e*x^2*u+f*x*u^2+g*u^3.
This checker does not calculate a fourth-order shadow obstruction.
"""
import argparse,json,itertools,math
from pathlib import Path

def verify(path):
 D=json.loads(Path(path).read_text());p=D['prime'];inv=lambda a:pow(int(a)%p,-1,p)
 assert p>7 and all(p%r for r in range(2,math.isqrt(p)+1)) and math.gcd(p,210)==1
 assert 36%p and -252%p
 E=[tuple(v) for v in D['exceptional_curves']];LS={k:tuple(v) for k,v in D['line_curves'].items()}
 assert len(E)==8 and len(LS)==28 and len(set(E+list(LS.values())))==36
 i2,i3,i60=inv(2),inv(3),inv(60)
 def equations(v):
  a,b,c,d,e,f,g=v
  return [(i2*d*d+i3*a**3+i60)%p,(d*e+a*a*b+a)%p,(d*f+i2*e*e+a*a*c+a*b*b+b)%p,(d*g+e*f+2*a*b*c+i3*b**3+c-7)%p,(e*g+i2*f*f+a*c*c+b*b*c-21*a)%p,(f*g+b*c*c-21*b)%p,(i2*g*g+i3*c**3-21*c+42)%p]
 def jac(v):
  a,b,c,d,e,f,g=v
  return [[a*a,0,0,d,0,0,0],[2*a*b+1,a*a,0,e,d,0,0],[2*a*c+b*b,2*a*b+1,a*a,f,e,d,0],[2*b*c,2*a*c+b*b,2*a*b+1,g,f,e,d],[c*c-21,2*b*c,2*a*c+b*b,0,g,f,e],[0,c*c-21,2*b*c,0,0,g,f],[0,0,c*c-21,0,0,0,g]]
 def rank(rows):
  a=[[v%p for v in row] for row in rows];i=0
  if not a:return 0
  for j in range(len(a[0])):
   k=next((k for k in range(i,len(a)) if a[k][j]),None)
   if k is None:continue
   a[i],a[k]=a[k],a[i];q=inv(a[i][j]);a[i]=[q*v%p for v in a[i]]
   for k in range(i+1,len(a)):
    q=a[k][j]
    if q:a[k]=[(v-q*w)%p for v,w in zip(a[k],a[i])]
   i+=1
   if i==len(a):break
  return i
 def determinant(rows):
  a=[[v%p for v in row] for row in rows];z=1
  for j in range(len(a)):
   k=next((k for k in range(j,len(a)) if a[k][j]),None)
   if k is None:return 0
   if k!=j:a[j],a[k]=a[k],a[j];z=-z
   z=z*a[j][j]%p;q=inv(a[j][j])
   for k in range(j+1,len(a)):
    c=a[k][j]*q%p
    for l in range(j,len(a)):a[k][l]=(a[k][l]-c*a[j][l])%p
  return z%p
 def trim(a):
  a=[v%p for v in a]
  while a and not a[-1]:a.pop()
  return a
 def rem(a,b):
  a=trim(a);b=trim(b);q=inv(b[-1])
  while len(a)>=len(b):
   c=a[-1]*q%p;k=len(a)-len(b)
   for j,v in enumerate(b):a[k+j]=(a[k+j]-c*v)%p
   a=trim(a)
  return a
 def gcd(a,b):
  a,b=trim(a),trim(b)
  while b:a,b=b,rem(a,b)
  return [(v*inv(a[-1]))%p for v in a] if a else []
 def inter(A,B,point=False):
  y=[(A[2]-B[2])%p,(A[1]-B[1])%p,(A[0]-B[0])%p]
  z=[(A[6]-B[6])%p,(A[5]-B[5])%p,(A[4]-B[4])%p,(A[3]-B[3])%p]
  assert any(y+z)
  g=gcd(y,z)
  vy=next((i for i,c in enumerate(reversed(y)) if c),3)
  vz=next((i for i,c in enumerate(reversed(z)) if c),4)
  value=len(g)-1+min(vy,vz)
  if not point:return value
  assert value==1
  return (-g[0]*inv(g[1])%p,1) if len(g)==2 else (1,0)
 for C in E+list(LS.values()):assert not any(equations(C))
 dets=[determinant(jac(C)) for C in E];assert all(dets)
 assert all(determinant(jac(C)) for C in LS.values())
 for i,j in itertools.combinations(range(8),2):assert inter(E[i],E[j])==0
 for key,C in LS.items():
  ij={int(v)-1 for v in key.split(',')}
  assert all(inter(C,E[k])==(1 if k in ij else 0) for k in range(8))
 print('PASS: 36 graph equations, 8 disjoint exceptional curves, 28 line patterns')
 print('Hensel 7x7 Jacobian determinants:',dets)
 pts=[tuple(v) for v in D['points']]
 def L(i,j):return LS[f'{min(i,j)},{max(i,j)}']
 def cross(A,B):return (A[0]*B[1]-A[1]*B[0])%p
 def lin(f,t):return (f[0]*t[0]+f[1]*t[1])%p
 for line,ia,ib,third,field in [(L(1,2),0,1,L(3,4),'line12_Y_over_X'),(L(1,3),0,2,L(2,4),'line13_Z_over_X')]:
  num,den=D[field];A=inter(line,E[ia],True);B=inter(line,E[ib],True);C=inter(line,third,True)
  assert lin(num,A)==0 and lin(den,A)!=0 and lin(den,B)==0 and lin(num,B)!=0
  assert lin(num,C)==lin(den,C)!=0
  for j,k in itertools.combinations(range(8),2):
   if j in (ia,ib) or k in (ia,ib):continue
   q=inter(line,L(j+1,k+1),True);P,R=pts[j],pts[k]
   ell=[(P[1]*R[2]-P[2]*R[1])%p,(P[2]*R[0]-P[0]*R[2])%p,(P[0]*R[1]-P[1]*R[0])%p]
   assert (ell[ia]*lin(den,q)+ell[ib]*lin(num,q))%p==0
 def mons(d):return [(a,b,d-a-b) for a in range(d,-1,-1) for b in range(d-a,-1,-1)]
 def valmon(e,P):return math.prod(pow(v,n,p) for v,n in zip(P,e))%p
 for triple in itertools.combinations(pts,3):assert determinant(triple)
 for six in itertools.combinations(pts,6):assert rank([[valmon(e,P) for e in mons(2)] for P in six])==6
 cubic_rows=[[valmon(e,P) for e in mons(3)] for P in pts]
 assert rank(cubic_rows)==8
 for P in pts:
  chart=next(i for i,v in enumerate(P) if v)
  extra=[]
  for i in range(3):
   if i==chart:continue
   row=[]
   for e in mons(3):
    ee=list(e)
    if not ee[i]:row.append(0);continue
    c=ee[i];ee[i]-=1;row.append(c*valmon(ee,P)%p)
   extra.append(row)
  assert rank(cubic_rows+extra)==10
 print('PASS: 30 line cross ratios and all general-position conditions')
 def add(f,g):
  h=f.copy()
  for e,c in g.items():h[e]=(h.get(e,0)+c)%p
  return {e:c for e,c in h.items() if c}
 def scale(f,c):return {e:v*c%p for e,v in f.items() if v*c%p}
 def mul(f,g):
  h={}
  for e,c in f.items():
   for a,b in g.items():
    k=tuple(v+w for v,w in zip(e,a));h[k]=(h.get(k,0)+c*b)%p
  return {e:c for e,c in h.items() if c}
 def power(f,n,dim=3):
  h={(0,)*dim:1}
  for _ in range(n):h=mul(h,f)
  return h
 def derivative(f,i):
  h={}
  for e,c in f.items():
   if e[i]:a=list(e);a[i]-=1;h[tuple(a)]=c*e[i]%p
  return h
 def evalpoly(f,P):return sum(c*valmon(e,P) for e,c in f.items())%p
 order=[tuple(e) for e in D['cubic_monomial_order']];assert set(order)==set(mons(3))
 U={e:c for e,c in zip(order,D['Qu']) if c};X={e:c for e,c in zip(order,D['Qx']) if c};Q={e:c for e,c in zip(order,D['Q_normalized']) if c}
 Y={tuple(e):c for e,c in D['Y_degree6']};Z={tuple(e):c for e,c in D['Z_degree9']}
 gradient_products=[mul(derivative(U,i),{e:1}) for i in range(3) for e in mons(2)]
 assert rank([[f.get(e,0) for e in mons(4)] for f in gradient_products])==15
 def jet_matrix(m):
  ms=mons(3*m);rows=[]
  for P in pts:
   chart=next(i for i,v in enumerate(P) if v);vary=[i for i in range(3) if i!=chart]
   for a in range(m):
    for b in range(m-a):
     ds=[0]*3;ds[vary[0]]=a;ds[vary[1]]=b;row=[]
     for e in ms:
      if any(e[i]<ds[i] for i in range(3)):row.append(0);continue
      ee=[e[i]-ds[i] for i in range(3)];row.append(math.prod(math.comb(e[i],ds[i]) for i in range(3))*valmon(ee,P)%p)
     rows.append(row)
  return ms,rows
 spaces=[[U,X],[power(U,2),mul(U,X),power(X,2),Y],[power(U,3),mul(power(U,2),X),mul(U,power(X,2)),power(X,3),mul(U,Y),mul(X,Y),Z]]
 for m,forms in enumerate(spaces,1):
  ms,rows=jet_matrix(m);vectors=[[f.get(e,0) for e in ms] for f in forms]
  assert len(ms)-rank(rows)==len(forms)==rank(vectors)
  assert all(sum(a*b for a,b in zip(row,v))%p==0 for row in rows for v in vectors)
 F=add(add(scale(power(Z,2),i2),scale(power(Y,3),i3)),add(mul(add(mul(power(X,3),U),scale(power(U,4),-21)),Y),add(scale(power(X,6),i60),add(scale(mul(power(X,3),power(U,3)),-7),scale(power(U,6),42)))))
 assert not F
 forms=[]
 for z in range(3):
  for y in range(4):
   for x in range(7):
    u=6-3*z-2*y-x
    if u>=0:forms.append(mul(mul(power(U,u),power(X,x)),mul(power(Y,y),power(Z,z))))
 assert len(forms)==23 and rank([[f.get(e,0) for e in mons(18)] for f in forms])==22
 print('PASS: smooth anticanonical cubic, bases in degrees 1,2,3, degree18 short equation')
 # Full comparison on L12 fixes the chosen original z sign.
 num,den=D['line12_Y_over_X'];V0={(1,0):den[0],(0,1):den[1]};V1={(1,0):num[0],(0,1):num[1]};H=mul(V0,V1)
 def restrict(f):
  out={}
  for (a,b,c),q in f.items():
   if c==0:out=add(out,scale(mul(power(V0,a,2),power(V1,b,2)),q))
  return out
 C=L(1,2);qx={(2,0):C[0],(1,1):C[1],(0,2):C[2]};qz={(3,0):C[3],(2,1):C[4],(1,2):C[5],(0,3):C[6]}
 assert restrict(U)==mul(H,{(0,1):1}) and restrict(X)==mul(H,{(1,0):1})
 assert restrict(Y)==mul(power(H,2,2),qx) and restrict(Z)==mul(power(H,3,2),qz)
 vx=[add(mul(U,derivative(X,i)),scale(mul(X,derivative(U,i)),-1)) for i in (1,2)]
 vy=[add(mul(U,derivative(Y,i)),scale(mul(Y,derivative(U,i)),-2)) for i in (1,2)]
 N=add(mul(vx[0],vy[1]),scale(mul(vx[1],vy[0]),-1));target=mul({(1,0,0):1},mul(U,Z));k=D['poisson_kappa']
 assert k%p and N==scale(target,k) and Q==scale(U,inv(k))
 print('PASS: original L12 graph, z sign, and full Poisson identity; kappa =',k)
 print('PASS: Q is normalized so {x/u,y/u^2}_Q=z/u^3')
 print('Scope: exact F_p input certificate; no fourth-order scalar is evaluated.')
 return True

if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('certificate');args=ap.parse_args();verify(args.certificate)
