#!/usr/bin/env python3
"""Exact structural checks for the degree-one quadratic-null example.

2026-11-29 / v0.26. Standard library only.
Checks the Jacobian rank and mu_3 characters, the scalar functional annihilating
the mixed quadratic image, the ordered exponential gauge identity through h^4,
the Jordan associator identity, and sharp Heisenberg symmetrization examples.
This script DOES NOT compute the actual Ku/shadow fourth-order coefficient.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial


def add(*polys):
    out = defaultdict(Q)
    for p in polys:
        for exponent, c in p.items():
            out[exponent] += c
    return {e: c for e, c in out.items() if c}


def scale(p, c):
    return {e: c*v for e, v in p.items() if c*v}


def mul(*polys):
    out = {(0, 0, 0): Q(1)}
    for p in polys:
        ans = defaultdict(Q)
        for a, c in out.items():
            for b, d in p.items():
                ans[tuple(i+j for i, j in zip(a, b))] += c*d
        out = {e: c for e, c in ans.items() if c}
    return out


def mon(x=0, u=0, y=0, c=1):
    return {(x, u, y): Q(c)} if c else {}


def deriv(p, variable):
    out = {}
    for e, c in p.items():
        if e[variable]:
            f = list(e)
            f[variable] -= 1
            out[tuple(f)] = c*e[variable]
    return out


def power(p, n):
    out = mon()
    for _ in range(n):
        out = mul(out, p)
    return out


def rank(columns):
    pivots = {}
    for column in columns:
        v = list(map(Q, column))
        for i, row in sorted(pivots.items()):
            if v[i]:
                c = v[i]
                v = [x-c*y for x, y in zip(v, row)]
        nz = next((i for i, c in enumerate(v) if c), None)
        if nz is not None:
            c = v[nz]
            pivots[nz] = [x/c for x in v]
    return len(pivots)


x, u, y = mon(x=1), mon(u=1), mon(y=1)
A = add(mon(x=3, u=1), mon(u=4, c=-21))
B = add(mon(x=6, c=Q(1, 60)), mon(x=3, u=3, c=-7), mon(u=6, c=42))
F = add(mon(y=3, c=Q(1, 3)), mul(A, y), B)
Fx, Fu, Fy = [deriv(F, i) for i in range(3)]


def reduced(p):
    """Monic reduction by y^2 + A; z-dependent terms are already omitted."""
    return add(*(mul(mon(e[0], e[1], e[2] % 2, c),
                     power(scale(A, -1), e[2]//2)) for e, c in p.items()))


rows = [(i, 6-i, 0) for i in range(7)] + [(i, 4-i, 1) for i in range(5)]


def vector(p):
    p = reduced(p)
    assert set(p) <= set(rows)
    return [p.get(e, Q(0)) for e in rows]


J = [mul(x, Fx), mul(u, Fx), mul(x, Fu), mul(u, Fu)]
Ax, Au = deriv(A, 0), deriv(A, 1)
Axx, Axu, Auu = deriv(Ax, 0), deriv(Ax, 1), deriv(Au, 1)
Bxx = deriv(deriv(B, 0), 0)
Bxu = deriv(deriv(B, 0), 1)
Buu = deriv(deriv(B, 1), 1)
Haa = scale(add(scale(mul(y, Bxx), 2), scale(mul(A, Axx), -2),
                scale(mul(Ax, Ax), -1)), Q(1, 8))
U = scale(add(scale(mul(y, Bxu), 4), scale(mul(A, Axu), -4),
              scale(mul(Ax, Au), -2)), Q(1, 8))
V = scale(add(scale(mul(y, Buu), 2), scale(mul(A, Auu), -2),
              scale(mul(Au, Au), -1)), Q(1, 8))
assert Haa == scale(mul(x, Fu), Q(1, 8))
assert rank(list(map(vector, J))) == 4
assert rank(list(map(vector, J+[Haa, U, V]))) == 6

# Coefficients transform by G(x) -> G(zeta^{-1} x).
characters = []
for character in range(3):
    indices = [i for i, e in enumerate(rows) if (-e[0]) % 3 == character]
    image_rank = rank([[vector(p)[i] for i in indices] for p in J])
    characters.append(len(indices)-image_rank)
assert characters == [3, 2, 3]


def scalar(p):
    p = reduced(p)
    return 2*p.get((2, 4, 0), 0)-210*p.get((5, 1, 0), 0)+21*p.get((2, 2, 1), 0)


assert all(scalar(p) == 0 for p in J+[U])
assert scalar(mon(x=2, u=4)) == 2
char_rows = [(2, 4, 0), (5, 1, 0), (2, 2, 1)]
assert [U.get(e, 0) for e in char_rows] == [Q(189, 2), Q(-9, 4), Q(-63, 2)]
assert [J[1].get(e, 0) for e in char_rows] == [Q(-21), Q(1, 10), Q(3)]
assert rank([[p.get(e, 0) for e in char_rows] for p in [J[1], U]]) == 2
det_rows = [(6, 0, 0), (0, 4, 1), (3, 1, 1)]
mat = [[p.get(e, Q(0)) for p in [J[0], J[3], V]] for e in det_rows]
det = sum((-1 if sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2 else 1)
          *mat[0][p[0]]*mat[1][p[1]]*mat[2][p[2]] for p in permutations(range(3)))
assert det == Q(126, 5)
euler = add(mul(x, Fx), mul(u, Fu), scale(mul(y, Fy), 2))
assert euler == scale(F, 6)
print('PASS: Jacobian rank 4, quadratic tensor rank 2, kernel C*(partial_x)^2')
print('PASS: target mu_3 character dimensions (1,zeta,zeta^2) = (3,2,3)')
print('PASS: lambda kills the Jacobian image and mixed quadratic image; quotient dimension 1')
print('PASS: nonzero diagonal coefficient witness determinant = 126/5; Euler(F)=6F')

# Free ordered derivation module: (word, j) denotes word(v_1,v_2,v_3) f_j,
# with f_0=F.  No commuting of the derivations is assumed.
f = [{((), j): Q(1)} for j in range(5)]


def apply_derivation(v, expr):
    out = {}
    for (word, j), c in expr.items():
        if word or j:
            term = {((v,)+word, j): c}
        elif v == 1:
            term = scale(f[1], c)
        elif v == 2:
            term = scale(add(f[2], {((1,), 1): Q(-1, 2)}), c)
        elif v == 3:
            term = scale(add(f[3], {((1,), 2): Q(-1)}, {((1, 1), 1): Q(1, 3)}), c)
        else:
            raise AssertionError(v)
        out = add(out, term)
    return out


def exponential(jet, v, weight):
    out = [{} for _ in range(5)]
    for degree, expr in enumerate(jet):
        term = expr
        for k in range((4-degree)//weight+1):
            out[degree+k*weight] = add(out[degree+k*weight],
                                      scale(term, Q((-1)**k, factorial(k))))
            term = apply_derivation(v, term)
    return out


jet = exponential(exponential(exponential(f, 1, 1), 2, 2), 3, 3)
assert jet[0] == f[0] and all(not jet[i] for i in (1, 2, 3))
expected = add(f[4], {((1,), 3): Q(-1)}, {((1, 1), 2): Q(1, 2)},
               {((1, 1, 1), 1): Q(-1, 8)}, {((2,), 2): Q(-1, 2)},
               {((2, 1), 1): Q(1, 4)})
assert jet[4] == expected
print('PASS: ordered exponential gauge identity through h^4, without assuming [v_i,v_j]=0')


def free_mul(p, q):
    return add(*({w+v: a*b} for w, a in p.items() for v, b in q.items()))


def jordan(p, q):
    return scale(add(free_mul(p, q), free_mul(q, p)), Q(1, 2))


def free_comm(p, q):
    return add(free_mul(p, q), scale(free_mul(q, p), -1))


fa, fb, fc = ({letter: Q(1)} for letter in 'abc')
associator = add(jordan(jordan(fa, fb), fc), scale(jordan(fa, jordan(fb, fc)), -1))
assert associator == scale(free_comm(fb, free_comm(fa, fc)), Q(1, 4))

# Exact Heisenberg normal forms: [x,y]=h*z, z central; indices (h,x,y,z).
def heisenberg_mul(p, q):
    out = defaultdict(Q)
    for (h, a, b, c), value in p.items():
        for (i, d, e, fz), coeff in q.items():
            for k in range(min(b, d)+1):
                falling = factorial(d)//factorial(d-k)
                out[h+i+k, a+d-k, b+e-k, c+fz+k] += value*coeff*((-1)**k)*comb(b, k)*falling
    return {index: c for index, c in out.items() if c}


HX, HY, HZ = ({index: Q(1)} for index in [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)])
ONE = {(0, 0, 0, 0): Q(1)}


def symmetric(factors):
    out = {}
    for order in permutations(range(len(factors))):
        term = ONE
        for i in order:
            term = heisenberg_mul(term, factors[i])
        out = add(out, scale(term, Q(1, factorial(len(factors)))))
    return out


for r in range(1, 5):
    correction = {(r, 2, 0, 0): Q(1)}
    lhs = symmetric([add(HZ, correction), HY, HY])
    sym_xxyy = symmetric([HX, HX, HY, HY])
    shifted = {(h+r, a, b, c): coeff for (h, a, b, c), coeff in sym_xxyy.items()}
    rhs = add(symmetric([HZ, HY, HY]), shifted)
    assert add(lhs, scale(rhs, -1)) == {(r+2, 0, 0, 2): Q(1, 6)}
print('PASS: Jordan associator and Heisenberg sharpness h^(r+2)*z^2/6 for r=1,2,3,4')
print('The general precision lemma is proved in the manuscript, not by these finite examples.')
print('NOT EVALUATED: the actual fourth-order Ku/shadow scalar lambda.')
