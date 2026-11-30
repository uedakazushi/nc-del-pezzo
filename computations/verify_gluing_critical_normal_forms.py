#!/usr/bin/env python3
"""Exact QQ audit of the finite local models in surface-gluing, v0.53.

This checks polynomial representatives of the proved normal forms, not the
uncomputed eta map of the actual Serre orbit.  In particular it does not decide
which node type or cusp module occurs on a del Pezzo surface.  The twelve cusp
row modules are checked independently of their Fitting ideals by exact QQ
linear algebra in R/m^5 and R/m^6.  Equality of these two quotient lengths
implies m^5 Q = m^6 Q and hence m^5 Q = 0 by Nakayama over the completed local
ring.  This recognizes the full local length, rather than just a truncation.

The same local checks are made after a higher-order perturbation of b.  Global
Groebner colengths are not used for that perturbation: its polynomial model can
have support away from the origin.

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


def truncated_row_span(rows, variables, order):
    """QQ vectors spanning the row module modulo (variables)^order.

    This calculation uses only polynomial coefficients and linear algebra,
    independently of the minors and their Groebner bases.  All monomial
    multiples of every input row of total degree below ``order`` are included;
    these span the image of the formal power series row module in the finite
    quotient.  There are two variables, and the number of components is free.
    """
    assert len(variables) == 2 and rows
    components = len(rows[0])
    assert all(len(row) == components for row in rows)
    monomials = [(i, degree - i) for degree in range(order)
                 for i in range(degree + 1)]
    positions = {exponent: index for index, exponent in enumerate(monomials)}
    block_size = len(monomials)
    dimension = components * block_size
    vectors = []
    for row in rows:
        terms = [sp.Poly(entry, *variables, domain=sp.QQ).terms()
                 for entry in row]
        for dx, dy in monomials:
            vector = [sp.S.Zero] * dimension
            for component, entries in enumerate(terms):
                for (ix, iy), coefficient in entries:
                    if ix + iy + dx + dy < order:
                        index = component * block_size + positions[ix + dx, iy + dy]
                        vector[index] += coefficient
            if any(vector):
                vectors.append(vector)
    return dimension, vectors


def exact_span_rank(vectors):
    """Rank over QQ, never floating point."""
    if not vectors:
        return 0
    return sp.Matrix(vectors).rank()


def check_local_row_length(rows, variables, length, name):
    lengths = []
    for order in (5, 6):
        dimension, vectors = truncated_row_span(rows, variables, order)
        lengths.append(dimension - exact_span_rank(vectors))
    assert lengths == [length, length], (name, lengths, length)
    return lengths


def check_local_ideal(actual, expected, variables, length, name):
    """Compare completed local ideals via stabilized finite quotients.

    Equal ranks alone would not compare the two subspaces.  The rank of their
    combined generators is checked as well.  Stabilization from m^5 to m^6
    makes this a check of the actual completed local ideals and colengths.
    """
    for order in (5, 6):
        dimension, actual_vectors = truncated_row_span(
            [(entry,) for entry in actual], variables, order)
        expected_dimension, expected_vectors = truncated_row_span(
            [(entry,) for entry in expected], variables, order)
        assert dimension == expected_dimension
        actual_rank = exact_span_rank(actual_vectors)
        expected_rank = exact_span_rank(expected_vectors)
        combined_rank = exact_span_rank(actual_vectors + expected_vectors)
        assert actual_rank == expected_rank == combined_rank, (name, order)
        assert dimension - actual_rank == length, (name, order, actual_rank)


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


def cusp_fitting_candidate(a, b, c, d):
    core = [b ** 2 - c * a ** 2, a ** 3, a ** 2 * b]
    additions = [[a ** 2, a * b], [a * b, b ** 2],
                 [b ** 2, c * a * b], [c * a * b], []]
    return core + additions[d]


def check_twelve_cusp_modules():
    c, a = sp.symbols("c a")
    pairs = [(r, s) for r in range(5) for s in range(3) if r <= s + 2]
    assert len(pairs) == 12
    fingerprints = {(min(2 * r, 2 * s + 1, 4), 4 + r + s) for r, s in pairs}
    assert len(fingerprints) == 12

    models = [("b=c^2", c ** 2, False),
              ("perturbed b", c ** 2 * (1 + c) + a ** 2 * (1 + c), True)]
    for name, b, perturbed in models:
        base = [(b, -a), (-a * c, b), (-a ** 2, 0)]
        check_local_row_length(base, (c, a), 10, (name, "base P3"))
        for r, s in pairs:
            rows = base + [(c ** r * a, 0), (c ** s * b, 0)]
            d = min(2 * r, 2 * s + 1, 4)
            defect = 4 + r + s
            expected = cusp_fitting_candidate(a, b, c, d)
            actual = minors(rows)
            if perturbed:
                check_local_ideal(actual, expected, (c, a), 6 + d,
                                  (name, r, s))
            else:
                check_ideal(actual, expected, (c, a), 6 + d)
            lengths = check_local_row_length(rows, (c, a), defect, (name, r, s))
            print(f"PASS abstract cusp {name}, (r,s)=({r},{s}), d={d}, "
                  f"Fitting colength={6 + d}, row quotient lengths "
                  f"mod m^5/m^6={lengths[0]}/{lengths[1]}")
    print("PASS twelve distinct (d, row quotient length) pairs; "
          "all 24 local module checks stabilize at m^5/m^6")


if __name__ == "__main__":
    check_nodes()
    check_cusps()
    check_twelve_cusp_modules()
