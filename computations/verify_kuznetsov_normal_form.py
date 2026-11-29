#!/usr/bin/env python3
"""Exact QQ tangent calculation for the short degree-one null example.

This proves the kernel of the commutator-normal-form linearization consists
precisely of the three displayed weighted triangular coordinate changes.
It does not calculate the actual fourth obstruction.
"""
import sympy as s
from itertools import product

u, x, y, z = s.symbols('u x y z')
X = (u, x, y, z)
weights = (1, 1, 2, 3)
A = x**3*u-21*u**4
B = x**6/s.Integer(60)-7*x**3*u**3+42*u**6
pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
brackets = {ij: s.Integer(0) for ij in pairs}
brackets[1, 2] = z
brackets[1, 3] = -y*y-A
brackets[2, 3] = s.diff(A, x)*y+s.diff(B, x)


def monomials(degree):
    return [e for e in product(*(range(degree//w+1) for w in weights))
            if sum(a*w for a, w in zip(e, weights)) == degree]


def monomial(e):
    return s.prod(q**a for q, a in zip(X, e))


def poisson(f, g):
    return s.expand(sum(v*(s.diff(f, X[i])*s.diff(g, X[j])
                           -s.diff(f, X[j])*s.diff(g, X[i]))
                        for (i, j), v in brackets.items()))


unknowns = [('generator', i, e) for i, w in enumerate(weights) for e in monomials(w)]
unknowns += [('A', None, e) for e in monomials(4) if e[2] == e[3] == 0]
unknowns += [('B', None, e) for e in monomials(6) if e[2] == e[3] == 0 and e[1]]
rows = [(ij, e) for ij in pairs for e in monomials(sum(weights[i] for i in ij))]
columns = []
for kind, i, e in unknowns:
    f = monomial(e)
    values = {ij: s.Integer(0) for ij in pairs}
    if kind == 'generator':
        for a, b in pairs:
            values[a, b] = s.expand((poisson(f, X[b]) if a == i else 0)
                                   +(poisson(X[a], f) if b == i else 0)
                                   -f*s.diff(brackets[a, b], X[i]))
    elif kind == 'A':
        values[1, 3] = f
        values[2, 3] = -s.diff(f, x)*y
    else:
        values[2, 3] = -s.diff(f, x)
    polys = {ij: s.Poly(v, *X) for ij, v in values.items()}
    columns.append([polys[ij].coeff_monomial(monomial(e)) for ij, e in rows])
matrix = s.Matrix.hstack(*map(s.Matrix, columns))
_, pivot_columns = matrix.rref()
_, pivot_rows = matrix[:, pivot_columns].T.rref()
minor = matrix.extract(pivot_rows, pivot_columns)
gauges = [
    ([u, 0, 0, 0], -u*s.diff(A, u), -u*s.diff(B, u)),
    ([0, x, 2*y, 3*z], 4*A-x*s.diff(A, x), 6*B-x*s.diff(B, x)),
    ([0, u, 0, 0], -u*s.diff(A, x), -u*s.diff(B, x)),
]
kernel = []
for corrections, delta_A, delta_B in gauges:
    vector = s.Matrix([s.Poly(corrections[i] if kind == 'generator'
                              else delta_A if kind == 'A' else delta_B, *X)
                       .coeff_monomial(monomial(e)) for kind, i, e in unknowns])
    assert matrix*vector == s.zeros(56, 1)
    kernel.append(vector)
assert matrix.shape == (56, 26)
assert len(pivot_columns) == 23
assert s.Matrix.hstack(*kernel).rank() == 3
print('PASS over QQ: normal-form matrix 56 x 26 has rank 23 and precisely the triangular kernel')
print('23 x 23 minor determinant:', s.factor(minor.det()))
print('minor row indices:', list(pivot_rows))
print('minor column indices:', list(pivot_columns))

# Fix the three genuine coordinate gauges.  In the proof's elimination
# order the remaining 23 equations form a triangular system whose diagonal
# determinant is 2^3*(1*2*3*4*5*6)=5760, independent of A and B.
triangular_rows = [rows.index(((0, 2), (0, 0, 0, 1)))]
triangular_rows += [rows.index(((1, 2), e)) for e in monomials(3)]
triangular_rows += [rows.index(((1, 3), e)) for e in monomials(4) if not e[3]]
triangular_rows += [rows.index(((2, 3), e)) for e in monomials(5) if not e[2] and not e[3]]
free_gauges = {('generator', 0, (1, 0, 0, 0)),
               ('generator', 1, (0, 1, 0, 0)),
               ('generator', 1, (1, 0, 0, 0))}
triangular_columns = [i for i, unknown in enumerate(unknowns) if unknown not in free_gauges]
assert matrix.extract(triangular_rows, triangular_columns).det() == 5760
print('PASS: gauge-fixed triangular minor determinant = 5760')

# The full weighted relation space has dimension 23.  A unit 15-minor
# makes the Jacobian image saturated over Z_(123001); no rank-lifting
# claim is inferred from a vanishing finite-field residue alone.
F = z*z/2+y**3/3+A*y+B
relation_exponents = monomials(6)
vector_fields = [(i, e) for i, w in enumerate(weights) for e in monomials(w)]
jacobian = s.Matrix([[s.Poly(monomial(e)*s.diff(F, X[i]), *X)
                     .coeff_monomial(monomial(a)) for i, e in vector_fields]
                    for a in relation_exponents])
_, jacobian_rows = jacobian.T.rref()
assert jacobian.shape == (23, 15) and len(jacobian_rows) == 15
jacobian_det = s.factor(jacobian.extract(jacobian_rows, range(15)).det())
assert int(s.numer(jacobian_det)) % 123001
assert int(s.denom(jacobian_det)) % 123001
print('PASS over QQ: Jacobian rank 15, selected minor unit modulo 123001')
print('Jacobian minor determinant:', jacobian_det)
print('Jacobian minor row indices:', list(jacobian_rows))
