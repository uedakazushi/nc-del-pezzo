#!/usr/bin/env python3
"""Independently verify the degree-one rational shadow certificate.

Uses only Python's standard library and exact Fraction arithmetic.  This
checks the saved multiplication matrix, relation jets, and polynomial
identities; it does not reconstruct the orbit tower or recheck every chain
map.  Run from any directory, optionally passing a certificate JSON path.
"""

import argparse
import hashlib
import json
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path


def solve_columns(columns, rhs):
    """Separate row Gaussian elimination; return a solution or None and rank."""
    n, m = len(rhs), len(columns)
    rows = [[Q(columns[j][i]) for j in range(m)] + [Q(rhs[i])]
            for i in range(n)]
    rank, pivots = 0, []
    for j in range(m):
        k = next((k for k in range(rank, n) if rows[k][j]), None)
        if k is None:
            continue
        rows[rank], rows[k] = rows[k], rows[rank]
        pivot = rows[rank][j]
        rows[rank] = [x / pivot for x in rows[rank]]
        for k in range(n):
            if k != rank and rows[k][j]:
                c = rows[k][j]
                rows[k] = [x - c * y for x, y in zip(rows[k], rows[rank])]
        pivots.append(j)
        rank += 1
        if rank == n:
            break
    if any(not any(row[:-1]) and row[-1] for row in rows[rank:]):
        return None, rank
    solution = [Q(0)] * m
    for i, j in enumerate(pivots):
        solution[j] = rows[i][-1]
    return solution, rank


def row_rank(rows):
    return solve_columns(list(map(list, zip(*rows))), [0] * len(rows))[1]


def monomials(weights, degree):
    return [e for e in product(*(range(degree // w + 1) for w in weights))
            if sum(a * w for a, w in zip(e, weights)) == degree]


def evaluate(point, exponents):
    return [point[0] ** e[0] * point[1] ** e[1] * point[2] ** e[2]
            for e in exponents]


def check_general_position(points):
    assert len(points) == 8
    assert all(row_rank(triple) == 3 for triple in combinations(points, 3))
    quadrics = monomials((1, 1, 1), 2)
    assert all(row_rank([evaluate(p, quadrics) for p in six]) == 6
               for six in combinations(points, 6))
    cubics = monomials((1, 1, 1), 3)
    values = [evaluate(p, cubics) for p in points]
    for p in points:
        derivative_rows = []
        for i in range(3):
            row = []
            for e in cubics:
                if not e[i]:
                    row.append(0)
                else:
                    f = list(e)
                    f[i] -= 1
                    row.append(e[i] * evaluate(p, [f])[0])
            derivative_rows.append(row)
        assert row_rank(values + derivative_rows) == 10


def add(a, b, scale=Q(1)):
    out = a.copy()
    for e, value in b.items():
        out[e] = out.get(e, Q(0)) + scale * value
    return {e: value for e, value in out.items() if value}


def multiply(a, b):
    out = {}
    for e, x in a.items():
        for f, y in b.items():
            ef = tuple(i + j for i, j in zip(e, f))
            out[ef] = out.get(ef, Q(0)) + x * y
    return {e: value for e, value in out.items() if value}


def derivative(poly, i):
    out = {}
    for e, value in poly.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            out[tuple(f)] = value * e[i]
    return out


def apply_saved_derivation(terms, poly):
    out = {}
    for term in terms:
        coefficient = {tuple(term['monomial']): Q(term['coefficient'])}
        out = add(out, multiply(coefficient, derivative(poly, term['variable'])))
    return out


def verify(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    assert data['prime'] is None and data['r'] == 8
    weights = data['weights']
    assert weights == [1, 1, 2, 3] and data['relation_degree'] == 6
    points = [tuple(p) for p in data['points']]
    check_general_position(points)
    cubic_exponents = list(map(tuple, data['plane_cubic_exponents']))
    gluing_q = list(map(Q, data['gluing_q']))
    scale = Q(data['gluing_scale'])
    assert scale == Q(1, 6)
    assert gluing_q == [scale * Q(c) for c in data['plane_cubic_basis'][0]]
    for p in points:
        assert sum(c * value for c, value in
                   zip(gluing_q, evaluate(p, cubic_exponents))) == 0

    exponents = list(map(tuple, data['exponents']))
    coefficients = [[Q(x) for x in row] for row in data['kernel_jets']]
    matrices = [[[Q(x) for x in row] for row in jet]
                for jet in data['matrices']]
    assert len(exponents) == 23 and len(set(exponents)) == 23
    assert set(exponents) == set(monomials(weights, 6))
    assert len(coefficients) == 23 and all(len(c) == 3 for c in coefficients)
    assert len(matrices) == 3
    assert all(len(jet) == 22 and all(len(row) == 23 for row in jet)
               for jet in matrices)
    for k in range(3):
        for row in range(22):
            assert sum(matrices[a][row][j] * coefficients[j][k - a]
                       for a in range(k + 1) for j in range(23)) == 0
    z2 = exponents.index((0, 0, 0, 2))
    assert coefficients[z2] == [Q(1, 2), Q(0), Q(0)]
    free = [j for j in range(23) if j != z2]
    _, minor_rank = solve_columns(
        [[row[j] for row in matrices[0]] for j in free], [0] * 22)
    assert minor_rank == 22

    jets = [{e: coefficients[j][k] for j, e in enumerate(exponents)
             if coefficients[j][k]} for k in range(3)]
    F, f1, f2 = jets
    assert F[(0, 0, 3, 0)] == Q(1, 3)
    assert not any(e[2] == 2 or e[3] == 1 for e in F)
    fields, columns = [], []
    for i, weight in enumerate(weights):
        for e in monomials(weights, weight):
            fields.append((i, e))
            image = multiply({e: Q(1)}, derivative(F, i))
            columns.append([image.get(t, Q(0)) for t in exponents])

    def in_jacobian(poly):
        assert all(e in exponents for e in poly)
        return solve_columns(columns, [poly.get(t, Q(0)) for t in exponents])[0]

    preimage, jacobian_rank = solve_columns(
        columns, [f1.get(t, Q(0)) for t in exponents])
    assert preimage is not None and jacobian_rank == 15
    vf1 = {}
    for c, (i, e) in zip(preimage, fields):
        vf1 = add(vf1, multiply({e: Q(1)}, derivative(f1, i)), c)
    delta = add({e: -c for e, c in f2.items()}, vf1, Q(1, 2))

    report = data['second_class']
    saved_delta = {tuple(e): Q(c) for e, c in data['delta_polynomial']}
    saved_v = report['first_order_derivation']
    assert apply_saved_derivation(saved_v, F) == f1
    assert add({e: -c for e, c in f2.items()},
               apply_saved_derivation(saved_v, f1), Q(1, 2)) == saved_delta
    assert in_jacobian(add(delta, saved_delta, -1)) is not None

    # Coordinates are (u,x,y,z); H1=(f_xx*f_yy-f_xy^2)/8.
    f = {e: c for e, c in F.items() if e[3] == 0}
    fxx = derivative(derivative(f, 1), 1)
    fyy = derivative(derivative(f, 2), 2)
    fxy = derivative(derivative(f, 1), 2)
    hessian = add(multiply(fxx, fyy), multiply(fxy, fxy), -1)
    H1 = {e: c / 8 for e, c in hessian.items()}
    saved_certificate = apply_saved_derivation(
        report['delta_minus_hessian_jacobian_certificate'], F)
    assert saved_certificate == add(saved_delta, H1, -1)
    assert in_jacobian(add(delta, H1, -1)) is not None
    assert in_jacobian(delta) is None

    A = {tuple(a - (i == 2) for i, a in enumerate(e)): c
         for e, c in f.items() if e[2] == 1}
    Ax = derivative(A, 1)
    R1 = {e: 4 * c for e, c in
          multiply(A, derivative(Ax, 1)).items()}
    R1 = add(R1, multiply(Ax, Ax), -3)
    assert in_jacobian(R1) is None
    assert Q(report.get('s_rational', report.get('s_mod_p'))) == 0

    print('PASS: eight points in del Pezzo general position; geometric input 6*gluing_q')
    print('PASS: all three relation jets; 22x23 matrix; classical minor rank 22')
    print('PASS: classical normalization; f1=v(F); saved derivation and Jacobian identities')
    print('PASS: delta2=H1!=0 and R1!=0 in the rational Jacobian quotient')
    print(f'Jacobian rank: {jacobian_rank}; quotient dimension: {23-jacobian_rank}')
    print('Conditional conclusion: the polynomial pencil coefficient s is zero.')
    print('Scope: saved certificate only; no orbit reconstruction or full chain-map rerun.')
    print('SHA256:', hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path,
                        default=Path(__file__).resolve().parent /
                        'certificates/ku_degree_one_shadow_qq.json')
    verify(parser.parse_args().certificate)
