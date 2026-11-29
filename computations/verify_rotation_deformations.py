#!/usr/bin/env python3
"""Exact finite checks for weighted del Pezzo rotation calculations.

The geometric input is the sector formula of BFK, not proved by this script.
For each root of unity it checks the fixed weights, parity, weight condition,
Jacobian Hilbert coefficients, and the dimensions in cohomological degrees
-2 through 8.  The nonzero higher-degree bounds are checked from the socle.
The action of the grading character and the deformation-theoretic arguments
are proved in the manuscript, not by this computation.
Only the Python 3 standard library is used.

The additional n=2,...,12 checks concern low Hochschild degrees and the
integer inequalities in the residue proof.  They do not replace the
all-dimensional proof in the manuscript.
"""

from fractions import Fraction
from math import comb


def jacobian_hilbert(weights, degree):
    """Coefficients of prod(1-t^(degree-w))/prod(1-t^w)."""
    socle = sum(degree - 2 * w for w in weights)
    bound = max(0, socle) + 2 * degree + 4
    coefficients = [1] + [0] * bound
    for weight in weights:
        for j in range(weight, bound + 1):
            coefficients[j] += coefficients[j - weight]
    for weight in weights:
        shift = degree - weight
        previous = coefficients[:]
        for j in range(shift, bound + 1):
            coefficients[j] -= previous[j - shift]
    assert all(c >= 0 for c in coefficients)
    assert all(c == 0 for c in coefficients[socle + 1 :])
    assert coefficients[: socle + 1] == coefficients[: socle + 1][::-1]
    return coefficients[: socle + 1]


def section_dimension(weights, degree, relation_degree):
    """Weighted hypersurface section count in degree below its relation."""
    assert degree < relation_degree
    coefficients = [1] + [0] * degree
    for weight in weights:
        for j in range(weight, degree + 1):
            coefficients[j] += coefficients[j - weight]
    return coefficients[degree]


def check_case(dp_degree, weights, relation_degree, expected, geometric_dim):
    contributions = {}
    for power in range(relation_degree):
        fixed = [w for w in weights if power * w % relation_degree == 0]
        moved = [w for w in weights if power * w % relation_degree != 0]
        codimension, moving_weight = len(moved), sum(moved)
        hilbert = jacobian_hilbert(fixed, relation_degree)
        # For every fixed sector, j is bounded by 0 <= b+d(j-c)/2 <= socle.
        lower = Fraction(codimension) - Fraction(2 * moving_weight, relation_degree)
        upper = lower + Fraction(2 * (len(hilbert) - 1), relation_degree)
        assert lower >= -2 and upper <= 8
        for j in range(-2, 9):
            if (j - codimension) % 2:
                continue
            weight = moving_weight + relation_degree * ((j - codimension) // 2)
            dimension = hilbert[weight] if 0 <= weight < len(hilbert) else 0
            if dimension:
                contributions[(power, j)] = dimension
    dimensions = {
        j: sum(d for (_, k), d in contributions.items() if k == j)
        for j in range(-2, 9)
    }
    assert {j: d for j, d in dimensions.items() if d} == expected
    assert contributions[(0, 2)] == geometric_dim
    assert contributions[(relation_degree // 2, 2)] == 1
    assert sum(d for (power, j), d in contributions.items() if j == 2 and power == 0) == geometric_dim
    assert all(j % 2 == 0 for (_, j) in contributions)
    nsections = section_dimension(weights, 1, relation_degree)
    degree_two = section_dimension(weights, 2, relation_degree)
    poisson_dim = comb(nsections, 2)
    # Multiplication V tensor V -> H^0(O(2)) has image Sym^2(V).
    image_dimension = comb(nsections + 1, 2)
    assert nsections * nsections - image_dimension == poisson_dim
    assert degree_two - image_dimension == 1
    assert poisson_dim == (3 if dp_degree == 1 else 6)
    print(f"d={dp_degree}: HH={expected}; rotation-fixed HH^2={geometric_dim}; "
          f"moving HH^2=1; bivectors={poisson_dim}; normal cokernel=1")
    print("  sectors (root power, cohomological degree):", contributions)


def check_pluecker_quadric():
    # q = p12*p34 - p13*p24 + p14*p23.  Its gradient is an invertible
    # linear map in six variables; the Hessian determinant is -1.
    hessian = [[Fraction(0) for _ in range(6)] for _ in range(6)]
    for i, j, coefficient in ((0, 5, 1), (1, 4, -1), (2, 3, 1)):
        hessian[i][j] = hessian[j][i] = Fraction(coefficient)
    determinant = Fraction(1)
    for column in range(6):
        pivot = next(row for row in range(column, 6) if hessian[row][column])
        if pivot != column:
            hessian[column], hessian[pivot] = hessian[pivot], hessian[column]
            determinant = -determinant
        entry = hessian[column][column]
        determinant *= entry
        for row in range(column + 1, 6):
            ratio = hessian[row][column] / entry
            for j in range(column, 6):
                hessian[row][j] -= ratio * hessian[column][j]
    assert determinant == -1
    print("d=2 fibre: nondegenerate quadric in 6 variables; dimension 5; tangent dimension 6")


def check_general_dimensions():
    for n in range(2, 13):
        for d in (1, 2):
            h = 6 if d == 1 else 4
            weights = [1] * n + [2, 3] if d == 1 else [1] * (n + 1) + [2]
            b = comb(n + 3, 4) + comb(n + 5, 6) - n * n if d == 1 else comb(n + 4, 4) - (n + 1) ** 2
            low = {}
            sectors = {}
            for power in range(h):
                fixed = [w for w in weights if power * w % h == 0]
                moved = [w for w in weights if power * w % h != 0]
                hilbert = jacobian_hilbert(fixed, h)
                for j in range(-4, 3):
                    if (j - len(moved)) % 2:
                        continue
                    weight = sum(moved) + h * ((j - len(moved)) // 2)
                    value = hilbert[weight] if 0 <= weight < len(hilbert) else 0
                    if value:
                        low[j] = low.get(j, 0) + value
                        sectors[(power, j)] = value
            assert low == {0: 1, 2: b + (n == 3)}
            assert sectors[(0, 2)] == b
            moving = {(power, j): value for (power, j), value in sectors.items() if power}
            assert moving == ({(h // 2, 2): 1} if n == 3 else {})
            if n >= 3:
                total_weight = sum(weights)
                p = (total_weight + h - 1) // h - 1
                a = (p + 1) * h - total_weight
                socle = sum(h - 2 * w for w in weights)
                assert p >= 1 and n - 2 * p > 0 and 0 <= a < h
                assert socle - h - a >= 0
                if d == 1:
                    assert socle == 4 * n + 2
                    assert socle - h - 2 >= a
                else:
                    assert socle == 2 * n + 2
    print("n=2,...,12, d=1,2: HH<0=HH^1=0 in checked range; HH^0=1; "
          "HH^2=b_(n,d)+[n=3]; moving sector only n=3; residue inequalities PASS")


if __name__ == "__main__":
    check_case(1, [1, 1, 1, 2, 3], 6, {0: 1, 2: 35, 4: 7}, 34)
    check_case(2, [1, 1, 1, 1, 2], 4, {0: 1, 2: 20, 4: 1}, 19)
    check_pluecker_quadric()
    check_general_dimensions()
    print("PASS: integer sector counts and rational Pluecker Hessian checks")
