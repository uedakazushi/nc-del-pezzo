#!/usr/bin/env python3
"""Exact QQ polynomial audit of the intrinsic short-surface point MF.

The verification is symbolic over QQ[a,b,c]/(c^2-144-12A(a,b)+2B(a,b)).
It does not identify an Orlov window or compute an orbit multiplication.
"""
import sympy as s

x, u, y, z, a, b, c, t = s.symbols("x u y z a b c t")
I = s.eye(2)
T = s.Matrix([[0, -y/6], [1, 0]])
A = x**3*u-21*u**4
B = x**6/s.Integer(60)-7*x**3*u**3+42*u**6
F = z**2/2+y**3/3+A*y+B
c2 = 144+12*A.subs({x:a,u:b})-2*B.subs({x:a,u:b})
Cplus = z*I+c*y*T/6
Cminus = z*I-c*y*T/6
g = [x*I-a*T, u*I-b*T]
f = [s.zeros(2), s.zeros(2)]
for (ix, iu, iy, iz), coefficient in s.Poly(F, x,u,y,z).terms():
    if ix:
        f[0] += coefficient*u**iu*y**iy*z**iz * sum(
            (x**(ix-1-k)*(a*T)**k for k in range(ix)), s.zeros(2))
    if iu:
        f[1] += coefficient*(a*T)**ix*y**iy*z**iz * sum(
            (u**(iu-1-k)*(b*T)**k for k in range(iu)), s.zeros(2))
f = [m.applyfunc(s.expand) for m in f]

def reduce_c(value):
    return s.rem(s.expand(value), c*c-c2, c)

assert T*T == -y*I/6
assert (Cplus*Cminus/2 + sum((gi*fi for gi,fi in zip(g,f)), s.zeros(2))
        -F*I).applyfunc(reduce_c) == s.zeros(2)
for matrices in (g, f, [Cplus,Cminus], [T]):
    for M in matrices:
        assert (M*T-T*M).applyfunc(s.expand) == s.zeros(2)

# Index (base parity, exterior mask, V basis). Exterior generators have degree 2.
indices = [(parity, mask, v) for parity in range(2) for mask in range(4)
           for v in range(2)]
ids = {entry:i for i,entry in enumerate(indices)}
D = s.zeros(16)
for parity, mask, col_v in indices:
    column = ids[parity,mask,col_v]
    curve = Cplus if parity == 0 else Cminus/2
    for row_v in range(2):
        D[ids[1-parity,mask,row_v],column] += curve[row_v,col_v]
    for j in range(2):
        if mask & (1<<j):
            new_mask = mask ^ (1<<j)
            block = f[j]
        else:
            new_mask = mask | (1<<j)
            block = g[j]
        sign = (-1)**(parity + (mask & ((1<<j)-1)).bit_count())
        for row_v in range(2):
            D[ids[parity,new_mask,row_v],column] += sign*block[row_v,col_v]

degrees = [2*mask.bit_count()+v for parity,mask,v in indices]
parities = [(parity+mask.bit_count())%2 for parity,mask,v in indices]
assert sum(p == 0 for p in parities) == sum(p == 1 for p in parities) == 8
for row in range(16):
    for col in range(16):
        if D[row,col] == 0:
            continue
        assert parities[row] != parities[col]
        expected_degree = 3+degrees[col]-degrees[row]
        assert all(ix+iu+2*iy+3*iz == expected_degree
                   for (ix,iu,iy,iz), coefficient
                   in s.Poly(D[row,col],x,u,y,z).terms())
square = D*D-F*s.eye(16)
assert square.applyfunc(reduce_c) == s.zeros(16)
evaluation = {x:a*t,u:b*t,y:-6*t*t,z:c*t**3}
row = s.Matrix([[1,t]])
assert (row*Cplus).subs(evaluation).applyfunc(s.expand) == s.zeros(1,2)
assert all((row*gi).subs(evaluation).applyfunc(s.expand) == s.zeros(1,2) for gi in g)
assert reduce_c(F.subs(evaluation)) == 0

R = 4*A*s.diff(A,x,2)-3*s.diff(A,x)**2
C4 = s.expand(y*s.diff(R,x,2))
assert s.expand(R) == -3*x**4*u**2-504*x*u**5
assert C4 == -36*x*x*u*u*y
assert 21*(-36) == -756
print("PASS: D^2=F I_16 over the exact coefficient ring; both parity ranks are 8")
print("PASS: every matrix entry has the claimed internal degree; differential degree 3")
print("PASS: module augmentation to R[t] and the formal point equation")
print("PASS: invisible fourth covariant C4=-36*y*x^2*u^2, Lambda(C4)=-756")
print("Scope: matrix factorization and covariant identities; no Orlov window or orbit calculation")
