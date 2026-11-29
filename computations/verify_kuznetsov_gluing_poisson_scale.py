#!/usr/bin/env python3
"""Exact first-order normalization of the AKO gluing tensor.

2026-11-29. Standard library only. All ten cubic monomials are checked;
the expressions checked are linear in the cubic coefficients. Laurent
monomials implement all three projective affine charts without evaluation.
This checks the mutation relation signs, star commutators, projective
factor six, and the initial kernel-to-cokernel section normalization.
It does not prove categorical reconstruction or compute the shadow map.
"""

from fractions import Fraction
from itertools import product


def add(*polys):
    result = {}
    for polynomial in polys:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, Fraction(0)) + coefficient
    return {exponent: c for exponent, c in result.items() if c}


def scale(polynomial, coefficient):
    return {exponent: c * coefficient for exponent, c in polynomial.items()
            if c * coefficient}


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            exponent = tuple(i + j for i, j in zip(a, b))
            result[exponent] = result.get(exponent, Fraction(0)) + ca * cb
    return {exponent: c for exponent, c in result.items() if c}


def derivative(polynomial, variable):
    result = {}
    for exponent, coefficient in polynomial.items():
        power = exponent[variable]
        if power:
            shifted = list(exponent)
            shifted[variable] -= 1
            result[tuple(shifted)] = coefficient * power
    return result


def monomial(exponent):
    return {tuple(exponent): Fraction(1)}


def epsilon(a, b, c):
    if len({a, b, c}) < 3:
        return 0
    return (-1) ** ((a > b) + (a > c) + (b > c))


cyclic = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
x = [monomial([int(i == j) for i in range(3)]) for j in range(3)]
cubics = [exponent for exponent in product(range(4), repeat=3)
          if sum(exponent) == 3]
assert len(cubics) == 10


def beta(cubic, left, right):
    terms = []
    for a, b, c in cyclic:
        terms.append(multiply(derivative(cubic, a),
                              add(multiply(derivative(left, b),
                                           derivative(right, c)),
                                  scale(multiply(derivative(left, c),
                                                 derivative(right, b)), -1))))
    return add(*terms)


for exponent in cubics:
    cubic = monomial(exponent)
    hessian = [[derivative(derivative(cubic, a), b)
                for b in range(3)] for a in range(3)]
    third = [[[derivative(hessian[a][b], c).get((0, 0, 0), Fraction(0))
               for c in range(3)] for b in range(3)] for a in range(3)]

    for b, i, j in cyclic:
        # Mutation relation iota(e_b): tensor position order is (c,a).
        classical_tensor = {(c, a): Fraction(epsilon(a, c, b))
                            for a in range(3) for c in range(3)
                            if epsilon(a, c, b)}
        assert classical_tensor == {(j, i): Fraction(1),
                                    (i, j): Fraction(-1)}
        correction = add(*(scale(multiply(x[c], x[a]), third[a][b][c])
                           for a in range(3) for c in range(3)))
        assert correction == scale(derivative(cubic, b), 2)
        star_of_classical = add(*(scale(beta(cubic, x[c], x[a]), coefficient)
                                  for (c, a), coefficient
                                  in classical_tensor.items()))
        assert add(star_of_classical, correction) == {}

    for a, b, c in cyclic:
        # Chart x_a != 0, cyclic orientation on (x_b/x_a,x_c/x_a).
        inverse = [0, 0, 0]
        inverse[a] = -1
        s = multiply(x[b], monomial(inverse))
        t = multiply(x[c], monomial(inverse))
        inverse_cube = [0, 0, 0]
        inverse_cube[a] = -3
        ordinary_section = multiply(cubic, monomial(inverse_cube))
        commutator = add(beta(cubic, s, t), scale(beta(cubic, t, s), -1))
        assert commutator == scale(ordinary_section, 6)
        normalized = scale(cubic, Fraction(1, 6))
        normalized_commutator = add(beta(normalized, s, t),
                                    scale(beta(normalized, t, s), -1))
        assert normalized_commutator == ordinary_section

    kernel_cokernel = add(*(multiply(multiply(x[a], hessian[a][b]), x[b])
                           for a in range(3) for b in range(3)))
    assert kernel_cokernel == scale(cubic, 6)

print("PASS: 30 mutation relation signs and first-order star relations")
print("PASS: 30 Laurent chart identities give the geometric Poisson section +6Q")
print("PASS: Q/6 in the gluing tensor gives exactly the geometric direction Q")
print("PASS: ten kernel-to-cokernel identities give the same section factor six")
print("Scope: exact first-order algebra; no second-order shadow identification.")
