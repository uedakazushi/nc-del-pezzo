#!/usr/bin/env python3
"""Exact QQ audit of the finite local models in surface-gluing, v0.53.

This checks polynomial representatives of the proved normal forms, not the
uncomputed eta map of the actual Serre orbit.  In particular it does not decide
which node type or cusp integer occurs on a del Pezzo surface.

Run: python3 computations/verify_gluing_critical_normal_forms.py
Dependency: SymPy.  No generated output is required for reproduction.
"""

from itertools import combinations

import sympy as sp


def minors(rows):
    return [sp.expand(u[0] * v[1] - u[1] * v[0])
            for u, v in combinations(rows, 2)]


def groebner(generators, variables):
    return sp.groebner(generators, *variables, order="lex", domain=sp.QQ)


def check_ideal(actual, expected, variables, length):
    actual_basis = groebner(actual, variables)
    expected_basis = groebner(expected, variables)
    assert list(actual_basis) == list(expected_basis)
    assert actual_basis.is_zero_dimensional
    leading = [p.LM(order=actual_basis.order).exponents
               for p in actual_basis.polys]
    x_bound = min(i for i, j in leading if j == 0)
    y_bound = min(j for i, j in leading if i == 0)
    standard = [(i, j) for i in range(x_bound) for j in range(y_bound)
                if not any(i >= a and j >= b for a, b in leading)]
    assert len(standard) == length, (actual_basis, standard)
    return actual_basis


def check_nodes():
    s, t = sp.symbols("s t")
    base = [(s, 0), (0, t), ((t - s) ** 2, (t - s) ** 2)]
    models = [(3, 1, []), (3, 2, [(t ** 2, -s ** 2)]),
              (2, 1, [(t, s)]), (2, 2, [(t, 0), (0, s)])]
    for exponent, module_type, extra in models:
        rows = base + extra
        check_ideal(minors(rows), [s * t, s ** exponent, t ** exponent],
                    (s, t), 2 * exponent - 1)
        initial_pairs = [[sp.expand(u.subs(s, 0)).coeff(t, exponent - 1),
                          sp.expand(v.subs(t, 0)).coeff(s, exponent - 1)]
                         for u, v in map(lambda r: tuple(map(sp.sympify, r)), rows[2:])]
        assert sp.Matrix(initial_pairs).rank() == module_type
        print(f"PASS abstract node r={exponent}, module type={module_type}, "
              f"Fitting colength={2 * exponent - 1}")


def check_cusps():
    x, y, tau = sp.symbols("x y tau")
    a, b, c = y, x ** 2, x
    base = [(b, -a), (-a * c, b), (-a * y, 0)]
    core = [b ** 2 - c * a ** 2, a ** 2 * y, a * b * y]
    extra_rows = [[(a, 0)], [(b, 0)], [(0, b)], [(c * b, 0)], []]
    extra_ideals = [[a ** 2, a * b], [a * b, b ** 2],
                   [b ** 2, c * a * b], [c * a * b], []]
    for d, (rows, extra) in enumerate(zip(extra_rows, extra_ideals)):
        check_ideal(minors(base + rows), core + extra, (x, y), 6 + d)
        print(f"PASS abstract cusp d={d}, Fitting colength={6 + d}")
    residual = groebner([x ** 2 - y * tau, y, tau ** 2 - x], (x, y, tau))
    assert list(residual) == [x - tau ** 2, y, tau ** 4]
    epsilon, u, v, z = sp.symbols("epsilon u v z")
    critical = groebner([epsilon ** 2, z ** 2 - u - 3 * epsilon],
                       (u, epsilon, z))
    member = v ** 2 - u ** 2 * (u + 3 * epsilon)
    assert critical.reduce(sp.expand(member.subs(v, u * z)))[1] == 0
    diagonal = groebner([epsilon ** 2, u, z ** 2 - u - 3 * epsilon],
                        (u, epsilon, z))
    assert list(diagonal) == [u, epsilon - z ** 2 / 3, z ** 4]
    print("PASS critical conductor quotient and maximal cusp residual: length 4")


if __name__ == "__main__":
    check_nodes()
    check_cusps()
