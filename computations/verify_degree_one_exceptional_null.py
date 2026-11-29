#!/usr/bin/env python3
"""Exact certificate for a smooth T_{-7/8} null direction.

2026-11-29. Standard library only; no imports of earlier certificates.
K=Q(r), 50000*r^2+500*r+1=0. Both complex embeddings are covered.
This verifies a polynomial candidate, not the actual categorical discrepancy.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations


@dataclass(frozen=True)
class K:
    """The exact element a+b*r of the quadratic field."""

    a: Q = Q(0)
    b: Q = Q(0)

    @staticmethod
    def lift(value):
        return value if isinstance(value, K) else K(Q(value))

    def __add__(self, other):
        other = self.lift(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.lift(other)

    def __rsub__(self, other):
        return self.lift(other) + -self

    def __mul__(self, other):
        other = self.lift(other)
        bb = self.b * other.b
        return K(self.a * other.a - bb / 50000,
                 self.a * other.b + self.b * other.a - bb / 100)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert exponent >= 0
        value = K(Q(1))
        for _ in range(exponent):
            value = value * self
        return value

    def __bool__(self):
        return bool(self.a or self.b)


ZERO = K()
R = K(Q(0), Q(1))
assert 50000 * R**2 + 500 * R + 1 == ZERO


def clean(polynomial):
    return {exponent: K.lift(value) for exponent, value in polynomial.items()
            if K.lift(value)}


def monomial(x_power, u_power, coefficient=1):
    return clean({(x_power, u_power): coefficient})


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, value in polynomial.items():
            result[exponent] = result.get(exponent, ZERO) + value
    return clean(result)


def scale(polynomial, coefficient):
    return clean({exponent: K.lift(coefficient) * value
                  for exponent, value in polynomial.items()})


def multiply(left, right):
    result = {}
    for (i, j), a in left.items():
        for (k, ell), b in right.items():
            exponent = (i + k, j + ell)
            result[exponent] = result.get(exponent, ZERO) + a * b
    return clean(result)


def derivative(polynomial, variable):
    result = {}
    for exponent, value in polynomial.items():
        degree = exponent[variable]
        if degree:
            new_exponent = list(exponent)
            new_exponent[variable] -= 1
            result[tuple(new_exponent)] = degree * value
    return clean(result)


def xx(polynomial):
    return derivative(derivative(polynomial, 0), 0)


X = monomial(1, 0)
U = monomial(0, 1)


def vector_field(polynomial):
    return add(multiply(U, derivative(polynomial, 0)),
               multiply(X, derivative(polynomial, 1)))


A = add(monomial(4, 0, R),
        monomial(2, 2, 6 * R + Q(2, 125)),
        monomial(0, 4, -Q(3, 5) * R))
B = add(monomial(5, 1, Q(2, 5) * R + Q(1, 1250)),
        monomial(3, 3, Q(4, 5) * R + Q(1, 375)),
        monomial(1, 5, -Q(198, 125) * R - Q(27, 6250)))
assert scale(xx(B), 2) == vector_field(A)
assert add(scale(multiply(A, xx(A)), -30),
           scale(multiply(derivative(A, 0), derivative(A, 0)), 20)) == \
    vector_field(B)
print("PASS: both exact syzygies in Q(r); T_{-7/8}(d_x)=0 in the Jacobian quotient")

delta = add(scale(multiply(multiply(A, A), A), 4),
            scale(multiply(B, B), 9))
assert delta[(12, 0)] == Q(1, 3125) * R + Q(1, 1250000)
assert delta[(12, 0)] == 4 * R**3
assert delta[(12, 0)]
print("PASS: the discriminant at u=0 is nonzero in both embeddings")


def rational_mod11(value):
    return value.numerator * pow(value.denominator, -1, 11) % 11


def affine_mod11(polynomial):
    """Reduce r to 1 and set u=1; return ascending x coefficients."""
    result = [0] * (1 + max(exponent[0] for exponent in polynomial))
    for (i, _), value in polynomial.items():
        result[i] = (result[i] + rational_mod11(value.a)
                     + rational_mod11(value.b)) % 11
    return result


def dense_multiply_mod11(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = (result[i + j] + a * b) % 11
    return result


assert (50000 + 500 + 1) % 11 == 0
assert affine_mod11(A) == [6, 0, 1, 0, 1]
assert affine_mod11(B) == [0, 3, 0, 4, 0, 4]
D = affine_mod11(delta)
assert D == [a % 11 for a in [-5, 0, -4, 0, 5, 0, 2, 0, -2, 0, 2, 0, 4]]
D_prime = [i * D[i] % 11 for i in range(1, len(D))]
bezout_u = [2, 0, 3, 0, 1, 0, -4, 0, 2, 0, 5]
bezout_w = [0, 4, 0, 5, 0, 5, 0, 4, 0, 4, 0, -5]
left = dense_multiply_mod11(bezout_u, D)
right = dense_multiply_mod11(bezout_w, D_prime)
assert [(a + b) % 11 for a, b in zip(left, right)] == [1] + [0] * 22
print("PASS: U*Delta+W*Delta'=1 mod 11; resultant nonzero over Q(r)")
print("      Hence the degree-one surface is smooth in both complex embeddings")

hidden = add(scale(multiply(A, xx(A)), 4),
             scale(multiply(derivative(A, 0), derivative(A, 0)), -3))
expected_hidden = add(
    monomial(4, 2, -(5500 * R + 15) * Q(1, 15625)),
    monomial(2, 4, (15000 * R + 38) * Q(1, 15625)),
    monomial(0, 6, (3300 * R + 9) * Q(1, 15625)))
assert hidden == expected_hidden
assert hidden[(4, 2)]
fields = [multiply(X, derivative(A, 0)), multiply(U, derivative(A, 0)),
          multiply(X, derivative(A, 1)), multiply(U, derivative(A, 1))]
rows = [(4, 0), (3, 1), (1, 3), (0, 4)]
matrix = [[field.get(row, ZERO) for field in fields] for row in rows]
minor = ZERO
for permutation in permutations(range(4)):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(4) for j in range(i + 1, 4))
    term = K(Q((-1)**inversions))
    for i in range(4):
        term = term * matrix[i][permutation[i]]
    minor = minor + term
assert minor == -Q(24, 244140625) * (4000 * R + 11)
assert minor
print("PASS: GL2 infinitesimal stabilizer vanishes; R_1(d_x) is nonzero in the quotient")
print("Scope: this closes the exceptional candidate value and completes the all-s null-direction theorem.")
print("       Polynomial extension and the actual categorical coefficient remain undetermined.")
