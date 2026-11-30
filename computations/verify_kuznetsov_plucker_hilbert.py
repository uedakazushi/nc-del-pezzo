#!/usr/bin/env python3
"""Independent finite checks of the all-N square-zero Pluecker Hilbert formula.

The theorem is proved in papers/sections/kuznetsov_plucker_hilbert.tex.
This script does not extrapolate a theorem from the finite checks.

1. Compute its finite ballot-number formula using integer arithmetic.
2. Compare N=3,...,7 with the existing complete squarefree-monomial / all
   Pluecker-relations enumeration over QQ (imported, not duplicated).
3. Independently check selected SL2 block characters by simultaneous kernels
   of the second transvectants.  Under the factorial apolar pairing these
   kernels are dual to the quotient by the squares of all brackets.

Standard library only.  --max-graph-n changes the full-relation check range.
Values printed beyond that range are evaluations of the proved formula only.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations, product
from math import comb
import json

from verify_kuznetsov_fermat_plucker import hilbert as hilbert_by_relations


def binomial(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def ballot(m, j):
    """Multiplicity of Sym^j(C^2) in (C^2)^tensor(m)."""
    if j < 0 or j > m or (m - j) % 2:
        return 0
    a = (m - j) // 2
    return binomial(m, a) - binomial(m, a - 1)


def multigraded_dimension(degrees):
    high = [d for d in degrees if d >= 2]
    m = sum(d == 1 for d in degrees)
    r, total = len(high), sum(high)
    if not r:
        return ballot(m, 0)
    return (ballot(m, total) + (r - 1) * ballot(m, total - 2)
            + (ballot(m, 0) if high == [2, 2, 2] else 0))


def hilbert_formula(n):
    """The finite sum in Corollary ku-plucker-all-hilbert."""
    assert n >= 3
    result = [0] * (max(n, 4) + 1)
    # All nonzero multidegrees equal one.
    for m in range(0, n + 1, 2):
        result[m // 2] += binomial(n, m) * ballot(m, 0)
    # High-degree blocks; D is their total multidegree.
    for r in range(1, n + 1):
        for m in range(n - r + 1):
            supports = binomial(n, r) * binomial(n - r, m)
            for total in range(2 * r, m + 3):
                if (total + m) % 2:
                    continue
                compositions = binomial(total - r - 1, r - 1)
                dimension = ballot(m, total) + (r - 1) * ballot(m, total - 2)
                result[(total + m) // 2] += supports * compositions * dimension
    # The additional trivial SL2 summand of the isolated (2,2,2) triangle.
    for m in range(0, n - 2, 2):
        result[3 + m // 2] += binomial(n, 3) * binomial(n - 3, m) * ballot(m, 0)
    while result and not result[-1]:
        result.pop()
    return result


def sparse_rank(rows):
    """Exact QQ rank; only used for the independent differential check."""
    pivots = {}
    for source in rows:
        row = {j: Fraction(c) for j, c in source.items() if c}
        while row:
            pivot = min(row)
            value = row[pivot]
            if pivot not in pivots:
                pivots[pivot] = {j: c / value for j, c in row.items()}
                break
            for j, c in pivots[pivot].items():
                new = row.get(j, Fraction(0)) - value * c
                if new:
                    row[j] = new
                else:
                    row.pop(j, None)
    return len(pivots)


def harmonic_character(degrees):
    """SL2 character of intersection ker((d_si*d_tj-d_ti*d_sj)^2)."""
    total = sum(degrees)
    weights = []
    for t_degree in range(total // 2 + 1):
        basis = [a for a in product(*(range(d + 1) for d in degrees))
                 if sum(a) == t_degree]
        rows = {}
        for column, a in enumerate(basis):
            for i, j in combinations(range(len(degrees)), 2):
                for ell in range(3):
                    b = list(a)
                    b[i] -= ell
                    b[j] -= 2 - ell
                    if b[i] < 0 or b[j] < 0:
                        continue
                    coefficient = (-1) ** ell * (2 if ell == 1 else 1)
                    for v, s_order, t_order in ((i, 2 - ell, ell),
                                                (j, ell, 2 - ell)):
                        for offset in range(s_order):
                            coefficient *= degrees[v] - a[v] - offset
                        for offset in range(t_order):
                            coefficient *= a[v] - offset
                    if coefficient:
                        row = rows.setdefault((i, j, tuple(b)), {})
                        row[column] = row.get(column, 0) + coefficient
        weights.append(len(basis) - sparse_rank(rows.values()))
    return {total - 2 * k: dim - (weights[k - 1] if k else 0)
            for k, dim in enumerate(weights)
            if dim != (weights[k - 1] if k else 0)}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--max-graph-n', type=int, default=7)
    parser.add_argument('--show-through', type=int, default=10)
    args = parser.parse_args()
    assert args.max_graph_n >= 3
    for n in range(3, args.max_graph_n + 1):
        expected = hilbert_formula(n)
        actual = hilbert_by_relations(n)
        assert actual == expected, (n, actual, expected)
        print(json.dumps({'N': n, 'field': 'QQ', 'hilbert': actual,
                          'length': sum(actual),
                          'independent_all_relations_check': 'PASS'}), flush=True)

    for degrees in ((2, 2, 2), (3, 2, 2), (3, 3, 3),
                    (2, 2, 2, 2), (3, 3, 3, 3)):
        total, r = sum(degrees), len(degrees)
        expected = {total: 1, total - 2: r - 1}
        if degrees == (2, 2, 2):
            expected[0] = 1
        actual = harmonic_character(degrees)
        assert actual == expected, (degrees, actual, expected)
        print(json.dumps({'block_multidegree': degrees, 'field': 'QQ',
                          'SL2_highest_weight_multiplicities': actual,
                          'independent_transvectant_check': 'PASS'}), flush=True)

    for n in range(args.max_graph_n + 1, args.show_through + 1):
        values = hilbert_formula(n)
        print(json.dumps({'N': n, 'hilbert': values, 'length': sum(values),
                          'status': 'proved_formula_evaluation_only'}), flush=True)
    print('All requested finite exact checks: PASS', flush=True)


if __name__ == '__main__':
    main()
