#!/usr/bin/env python3
"""Polynomial quartic covariants and the three-point calibration.

2026-11-30 / v0.32. Exact QQ calculations with SymPy.
This verifies the finite polynomial ansatz; it does not assert polynomial
extension of the actual NC quartic, or evaluate that quartic.
"""
import itertools
import json
import sympy as s
from verify_kuznetsov_null_global import slice_data


def covariants(A, B, y, derivative):
    da = [A]
    db = [B]
    for _ in range(4):
        da.append(derivative(da[-1]))
        db.append(derivative(db[-1]))
    eight = [y*da[0]*da[4], y*da[1]*da[3], y*da[2]**2]
    eight += [da[i]*db[4-i] for i in range(5)]
    C4 = 4*eight[0]+2*eight[1]-2*eight[2]
    CI = 2*eight[0]-2*eight[1]+eight[2]
    K1 = 4*eight[3]-3*eight[4]
    K2 = eight[3]-eight[5]
    K3 = 2*eight[3]-5*eight[6]
    return list(map(s.expand, eight)), list(map(s.expand, (C4, CI, K1, K2, K3)))


def main():
    x, u, y, dx, du, t = s.symbols('x u y dx du t')
    aa, bb = s.symbols('a0:5'), s.symbols('b0:7')
    A = sum(aa[i]*x**i*u**(4-i) for i in range(5))
    B = sum(bb[i]*x**i*u**(6-i) for i in range(7))
    derivative = lambda f: dx*s.diff(f, x)+du*s.diff(f, u)
    eight, five = covariants(A, B, y, derivative)
    Fx, Fu = y*s.diff(A, x)+s.diff(B, x), y*s.diff(A, u)+s.diff(B, u)
    D3A = derivative(derivative(derivative(A)))
    D4A = derivative(D3A)
    assert s.expand(eight[1]+eight[6]-D3A*(dx*Fx+du*Fu)) == 0
    assert s.expand(4*eight[0]+6*eight[7]-D4A*(x*Fx+u*Fu)) == 0

    mons = [x**i*u**(6-i) for i in range(7)] + [y*x**i*u**(4-i) for i in range(5)]

    def vector(f):
        h = s.Poly(s.expand(f), x, u, y)
        return s.Matrix([h.coeff_monomial(m) for m in mons])

    # One specialization proves that the two universal Jacobian relations
    # are all constant linear relations among the eight classes.
    generic = dict(zip(aa, (7, 5, -1, 3, 2)))
    generic.update(zip(bb, (19, 17, -5, 13, 3, -2, 11)))
    generic.update({dx: 1, du: 0})
    J = s.Matrix.hstack(*[vector(f.subs(generic)) for f in (x*Fx, u*Fx, x*Fu, u*Fu)])
    M = J.row_join(s.Matrix.hstack(*[vector(f.subs(generic)) for f in eight]))
    assert J.rank() == 4 and M.rank() == 10

    alpha, beta, gamma = s.symbols('alpha beta gamma')
    cycle = {aa[i]: alpha if i == 4 else 0 for i in range(5)}
    cycle.update({bb[i]: beta if i == 6 else gamma if i == 0 else 0 for i in range(7)})
    cycle.update({dx: 1, du: 0})
    assert all(s.expand(f.subs(cycle)) == 0 for f in five)
    strict_cycle_conditions = s.Matrix([
        [1, 4, 6, 0, 0, 0, 0, 0],
        [0, 0, 0, 15, 20, 15, 6, 1],
        [0, 0, 0, 0, 0, 0, 0, 1],
    ])
    assert strict_cycle_conditions.rank() == 3
    coefficient_basis = s.Matrix([
        [4, 2, 0, 0, 0], [2, -2, 0, 0, 0], [-2, 1, 0, 0, 0],
        [0, 0, 4, 1, 2], [0, 0, -3, 0, 0], [0, 0, 0, -1, 0],
        [0, 0, 0, 0, -5], [0, 0, 0, 0, 0],
    ])
    assert coefficient_basis.rank() == 5
    assert strict_cycle_conditions*coefficient_basis == s.zeros(3, 5)

    shortA, shortB = x**3*u-21*u**4, x**6/s.Integer(60)-7*x**3*u**3+42*u**6
    _, short = covariants(shortA, shortB, y, lambda f: s.diff(f, x))
    def Lambda(f):
        h = s.Poly(f, x, u, y)
        return 2*h.coeff_monomial(x*x*u**4)-210*h.coeff_monomial(x**5*u)+21*h.coeff_monomial(y*x*x*u*u)
    short_values = list(map(Lambda, short))
    assert short_values == [-756, 0, -1512, -378, -1134]

    # Simultaneously evaluate all three conjugate mu4 points over QQ[t]/P3.
    (p, q, v, c), ac, bc, _, _ = slice_data()
    P3 = 3*t**3+944*t**2+143600*t+4400000
    point = {p: 0, q: t, v: 1, c: 0}
    A4 = s.expand(sum(a.subs(point)*x**i*u**(4-i) for i, a in enumerate(ac)))
    B6 = s.expand(sum(b.subs(point)*x**i*u**(6-i) for i, b in enumerate(bc)))
    _, mu4 = covariants(A4, B6, y, lambda f: s.diff(f, x))
    chars = [-(-1)**i for i in range(7)]+[(-1)**i for i in range(5)]
    plus = [i for i, ch in enumerate(chars) if ch == 1]
    red = lambda f: s.rem(s.expand(f), P3, t)
    def vplus(f):
        vf = vector(f)
        assert all(red(vf[i]) == 0 for i, ch in enumerate(chars) if ch == -1)
        return s.Matrix([red(vf[i]) for i in plus])
    fx, fu = y*s.diff(A4, x)+s.diff(B6, x), y*s.diff(A4, u)+s.diff(B6, u)
    U = 4*y*s.diff(B6, x, u)-4*A4*s.diff(A4, x, u)-2*s.diff(A4, x)*s.diff(A4, u)
    base = s.Matrix.hstack(*map(vplus, (x*fx, u*fu, U)))
    values = list(map(vplus, mu4))
    basis = base.row_join(s.Matrix.hstack(*values[:3]))
    det = red(basis.det(method='domain-ge'))
    assert s.gcd(det, P3) == 1

    def coordinates(B, C):
        rows = [[red(z) for z in row] for row in B.row_join(C).tolist()]
        for i in range(B.rows):
            j = next(j for j in range(i, B.rows) if rows[j][i] != 0)
            rows[i], rows[j] = rows[j], rows[i]
            inv = s.invert(rows[i][i], P3, t)
            rows[i] = [red(z*inv) for z in rows[i]]
            for j in range(B.rows):
                if j == i or rows[j][i] == 0:
                    continue
                a = rows[j][i]
                rows[j] = [red(z-a*w) for z, w in zip(rows[j], rows[i])]
        return s.Matrix([row[B.cols:] for row in rows])

    coord = coordinates(basis, s.Matrix.hstack(*values))[3:6, :]
    flattened = s.Matrix([[s.Poly(coord[i, j], t).nth(k) for j in range(5)]
                         for i in range(3) for k in range(3)])
    rows = (0, 1, 2, 3, 6)
    assert all(s.denom(z) % 17 for z in flattened)
    mod17 = lambda z: int(s.numer(z) % 17)*pow(int(s.denom(z) % 17), -1, 17) % 17
    minor17 = flattened.extract(rows, range(5)).applyfunc(mod17)
    expected = s.Matrix([[1, 0, 0, 16, 12], [0, 0, 0, 5, 2],
                         [0, 0, 0, 7, 3], [0, 1, 0, 3, 10], [0, 0, 1, 9, 4]])
    assert minor17 == expected and minor17.det() % 17 == 1
    assert flattened.rank() == 5
    silent = s.Matrix.hstack(values[1], values[2]-2*values[0],
                            2*values[3]-values[0], 2*values[4]-3*values[0])
    silent_minor = red(base.row_join(silent[:, :3]).det(method='domain-ge'))
    assert s.gcd(silent_minor, P3) == 1
    print(json.dumps({
        'status': 'PASS', 'field': 'QQ', 'polynomial_representatives': 8,
        'universal_Jacobian_relations': 2, 'quartic_polynomial_classes': 6,
        'cyclic_invisible_classes': 5, 'short_Lambda_values': list(map(int, short_values)),
        'mu4_three_point_evaluation_rank': 5, 'calibration_minor_prime': 17,
        'calibration_minor_rows': rows, 'calibration_minor_matrix': minor17.tolist(),
        'calibration_minor_determinant': 1, 'short_invisible_rank_at_each_mu4_point': 3,
        'scope': 'polynomial ansatz and calibration only; actual NC quartic and its polynomial extension remain uncomputed',
    }, indent=2, default=int))


if __name__ == '__main__':
    main()
