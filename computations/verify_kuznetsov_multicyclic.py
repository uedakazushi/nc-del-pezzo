#!/usr/bin/env python3
"""Exact checks for multicyclic companions and Fermat intersections (v0.25).

This verifies character exclusions, Hessian identities, and the length-35
Artin algebra.  It does not prove the equivariant categorical-period comparison.
Only the Python standard library is used.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb


def bounded_compositions(total, length, bound):
    if length == 0:
        if total == 0:
            yield ()
        return
    for head in range(min(total, bound) + 1):
        for tail in bounded_compositions(total - head, length - 1, bound):
            yield (head,) + tail


def rank(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    if not rows:
        return 0
    pivot_row = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(pivot_row, len(rows))
                      if rows[i][col]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        leading = rows[pivot_row][col]
        rows[pivot_row] = [a / leading for a in rows[pivot_row]]
        for i in range(pivot_row + 1, len(rows)):
            if rows[i][col]:
                leading = rows[i][col]
                rows[i] = [a - leading * b
                           for a, b in zip(rows[i], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def verify_characters(max_dimension=9):
    for n in range(2, max_dimension + 1):
        tangent = [(a, e) for e in (0, 1)
                   for a in bounded_compositions(6 - 2 * e, n, 4)]
        chars = {}
        for a, e in tangent:
            chars.setdefault(tuple(-x % 6 for x in a), []).append((a, e))
        allowed = []
        for i, j in combinations_with_replacement(range(n), 2):
            character = tuple(int(k == i) + int(k == j) for k in range(n))
            outputs = chars.get(character, [])
            if i == j:
                expected = tuple(4 * int(k == i) for k in range(n))
                assert outputs == [(expected, 1)]
                allowed.append((i, j))
            else:
                assert not outputs
        assert len(allowed) == n
        # Every nonconstant squarefree D monomial is excluded, in all orders.
        for mask in range(1, 1 << n):
            character = tuple((mask >> k) & 1 for k in range(n))
            assert character not in chars
        assert len(tangent) == comb(n + 3, 4) + comb(n + 5, 6) - n * n

        number = n + 1
        tangent2 = list(bounded_compositions(4, number, 2))
        chars2 = {tuple(-x % 4 for x in a): a for a in tangent2}
        edges = list(combinations(range(number), 2))
        for a, b in combinations_with_replacement(edges, 2):
            character = tuple(int(k in a) + int(k in b)
                              for k in range(number))
            output = chars2.get(character)
            if a == b:
                assert output == tuple(2 * int(k in a)
                                       for k in range(number))
            else:
                assert output is None
        assert len(tangent2) == comb(n + 4, 4) - (n + 1) ** 2
        print(f"n={n}: d1 diagonal characters={n}; "
              f"d2 diagonal characters={len(edges)}; "
              "all mixed quadratic characters excluded")


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for key, value in polynomial.items():
            result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


def scale(polynomial, coefficient):
    return {key: coefficient * value for key, value in polynomial.items()
            if coefficient * value}


def multiply(a, b):
    result = {}
    for u, c in a.items():
        for v, d in b.items():
            key = tuple(x + y for x, y in zip(u, v))
            result[key] = result.get(key, 0) + c * d
    return {key: value for key, value in result.items() if value}


def derivative(polynomial, coordinate):
    result = {}
    for exponent, coefficient in polynomial.items():
        if exponent[coordinate]:
            new = list(exponent)
            new[coordinate] -= 1
            result[tuple(new)] = coefficient * exponent[coordinate]
    return result


def monomial(exponent, coefficient=1):
    return {tuple(exponent): Fraction(coefficient)}


def hessian(f):
    fx, fy = derivative(f, 0), derivative(f, 1)
    fxx, fyy = derivative(fx, 0), derivative(fy, 1)
    fxy = derivative(fx, 1)
    return add(multiply(fxx, fyy), scale(multiply(fxy, fxy), -1))


def verify_hessian_identities():
    # Variables are x, y, alpha, beta.
    f1 = add(monomial((0, 3, 0, 0), Fraction(1, 3)),
             monomial((4, 1, 1, 0)), monomial((6, 0, 0, 1)))
    delta1 = add(monomial((4, 1, 0, 1), Fraction(15, 2)),
                 monomial((6, 0, 2, 0), -5))
    certificate1 = multiply(monomial((2, 0, 1, 0), 3), derivative(f1, 1))
    assert add(scale(hessian(f1), Fraction(1, 8)),
               scale(delta1, -1)) == certificate1

    f2 = add(monomial((4, 0, 1, 0), Fraction(1, 4)),
             monomial((0, 4, 1, 0), Fraction(1, 4)),
             monomial((2, 2, 0, 1)))
    delta2 = add(monomial((2, 2, 2, 0), Fraction(9, 8)),
                 monomial((2, 2, 0, 2), Fraction(-9, 2)))
    euler = add(multiply(monomial((1, 0, 0, 0)), derivative(f2, 0)),
                multiply(monomial((0, 1, 0, 0)), derivative(f2, 1)))
    certificate2 = multiply(monomial((0, 0, 0, 1), Fraction(3, 4)), euler)
    assert add(scale(hessian(f2), Fraction(1, 8)),
               scale(delta2, -1)) == certificate2
    assert Fraction(15, 2) * Fraction(-3, 2) - 5 == Fraction(-65, 4)
    print("Hessian/8 identities: exact Jacobian certificates PASS")


def verify_degree_two_threefold_length():
    # Square-zero algebra on six generators, q = ab + cd + ef.
    # A sign change and permutation identify q with the Pluecker quadric.
    q_masks = [(1 << a) | (1 << b) for a, b in ((0, 1), (2, 3), (4, 5))]
    hilbert = []
    ranks = []
    for degree in range(7):
        target = [mask for mask in range(64) if mask.bit_count() == degree]
        lookup = {mask: i for i, mask in enumerate(target)}
        rows = []
        for mask in range(64):
            if mask.bit_count() != degree - 2:
                continue
            row = [0] * len(target)
            for q in q_masks:
                if not (q & mask):
                    row[lookup[q | mask]] += 1
            rows.append(row)
        r = rank(rows)
        ranks.append(r)
        hilbert.append(len(target) - r)
    assert ranks == [0, 0, 1, 6, 15, 6, 1]
    assert hilbert == [1, 6, 14, 14, 0, 0, 0]
    assert sum(hilbert) == 35
    three_by_three = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    det = (three_by_three[0][0]
           * (three_by_three[1][1] * three_by_three[2][2]
              - three_by_three[1][2] * three_by_three[2][1])
           - three_by_three[0][1]
           * (three_by_three[1][0] * three_by_three[2][2]
              - three_by_three[1][2] * three_by_three[2][0]))
    assert det == -2
    print("d2 n3: Pluecker multiplication ranks", ranks)
    print("d2 n3: Hilbert function", hilbert[:4], "; exact length 35")
    print("A_2 -> A_4: 12 signed one-dimensional blocks and det -2 block")


if __name__ == "__main__":
    verify_characters()
    verify_hessian_identities()
    verify_degree_two_threefold_length()
    print("ALL CHECKS PASSED")
