#!/usr/bin/env python3
"""Exact finite checks for the square-zero Pluecker ring.

Standard library only.  All ranks are over QQ, using Fraction.  A degree-k
relation is every squarefree degree-(k-2) multiple of a Pluecker quadric in
the square-zero polynomial ring.  Thus the complete degree component of
the defining ideal is enumerated.  The all-N theorem is proved separately
by graph identities and finite-group characters, not inferred from these
finite checks.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
import json


def triangle_identity():
    """Expand 2 T_123 T_456 = det(p_ij^2) on six independent 2-vectors."""
    zero = (0,) * 12

    def mul(a, b):
        out = defaultdict(int)
        for x, c in a.items():
            for y, d in b.items():
                out[tuple(i+j for i, j in zip(x, y))] += c*d
        return {x: c for x, c in out.items() if c}

    def product(*polys):
        out = {zero: 1}
        for p in polys:
            out = mul(out, p)
        return out

    def bracket(i, j):
        a, b = [0]*12, [0]*12
        a[2*i] += 1
        a[2*j+1] += 1
        b[2*i+1] += 1
        b[2*j] += 1
        return {tuple(a): 1, tuple(b): -1}

    lhs = {x: 2*c for x, c in product(
        bracket(0, 1), bracket(1, 2), bracket(2, 0),
        bracket(3, 4), bracket(4, 5), bracket(5, 3)).items()}
    rhs = defaultdict(int)
    for s in permutations(range(3)):
        inversions = sum(s[i] > s[j] for i in range(3) for j in range(i+1, 3))
        sign = (-1)**inversions
        factors = [mul(bracket(i, 3+s[i]), bracket(i, 3+s[i])) for i in range(3)]
        for x, c in product(*factors).items():
            rhs[x] += sign*c
    assert lhs == {x: c for x, c in rhs.items() if c}


def hilbert(n):
    edges = list(combinations(range(n), 2))
    index = {e: i for i, e in enumerate(edges)}
    m = len(edges)
    quadrics = []
    for i, j, k, l in combinations(range(n), 4):
        quadrics.append([
            (1, (1 << index[i, j]) | (1 << index[k, l])),
            (-1, (1 << index[i, k]) | (1 << index[j, l])),
            (1, (1 << index[i, l]) | (1 << index[j, k]))])

    def weight(mask):
        a = [0]*n
        for e, (i, j) in enumerate(edges):
            if mask >> e & 1:
                a[i] += 1
                a[j] += 1
        return tuple(a)

    def insert(row, pivots):
        while row:
            p = min(row)
            v = row[p]
            if p not in pivots:
                pivots[p] = {i: c/v for i, c in row.items()}
                return
            for i, c in pivots[p].items():
                z = row.get(i, Fraction(0))-v*c
                if z:
                    row[i] = z
                else:
                    row.pop(i, None)

    dims = []
    for degree in range(max(n, 4)+1):
        basis = defaultdict(list)
        for ss in combinations(range(m), degree):
            mask = sum(1 << i for i in ss)
            basis[weight(mask)].append(mask)
        pivots = {a: {} for a in basis}
        if degree >= 2:
            for ss in combinations(range(m), degree-2):
                mask = sum(1 << i for i in ss)
                for quadric in quadrics:
                    row = {mask | q: Fraction(c) for c, q in quadric if not mask & q}
                    if row:
                        a = weight(next(iter(row)))
                        assert all(weight(t) == a for t in row)
                        insert(row, pivots[a])
        survivors = {a: len(bb)-len(pivots[a]) for a, bb in basis.items()
                     if len(bb) > len(pivots[a])}
        for a in survivors:
            target = tuple((-x) % 4 for x in a)
            assert not (max(target, default=0) <= 2 and sum(target) == 4)
            if degree and all(x == 0 or x >= 2 for x in a):
                assert sorted(x for x in a if x) == [2, 2, 2]
        dim = sum(survivors.values())
        if not dim:
            break
        dims.append(dim)
    else:
        raise AssertionError('The expected zero degree was not reached')
    return dims


def main():
    triangle_identity()
    print('QQ six-vector determinant identity: PASS', flush=True)
    expected = {
        3: [1, 3, 3, 1],
        4: [1, 6, 14, 14],
        5: [1, 10, 40, 75, 35],
        6: [1, 15, 90, 265, 294, 51],
    }
    for n, wanted in expected.items():
        actual = hilbert(n)
        assert actual == wanted, (n, actual, wanted)
        print(json.dumps({'N': n, 'field': 'QQ', 'hilbert': actual,
                          'length': sum(actual), 'characters': 'PASS'}), flush=True)
    print('All finite exact checks: PASS', flush=True)


if __name__ == '__main__':
    main()
