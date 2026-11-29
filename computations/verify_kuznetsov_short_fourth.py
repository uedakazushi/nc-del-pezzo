#!/usr/bin/env python3
"""Independent stdlib audit of a saved finite-field fourth-shadow certificate.

Checks coefficient identities only; does not rebuild the orbit tower.
"""
from fractions import Fraction
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json
from math import isqrt


def audit(path, report_path=None):
    raw = path.read_bytes()
    data = json.loads(raw)
    p = data["prime"]
    assert p > 3 and all(p % k for k in range(2, isqrt(p) + 1))

    def q(value):
        r = Fraction(value)
        return r.numerator * pow(r.denominator, -1, p) % p

    def clean(f):
        return {e: c % p for e, c in f.items() if c % p}

    def add(*terms):
        result = {}
        for factor, f in terms:
            for e, c in f.items():
                result[e] = (result.get(e, 0) + factor * c) % p
        return clean(result)

    def mul(f, g):
        result = {}
        for e, c in f.items():
            for a, b in g.items():
                m = tuple(x+y for x, y in zip(e, a))
                result[m] = (result.get(m, 0) + c*b) % p
        return clean(result)

    def diff(f, i):
        result = {}
        for e, c in f.items():
            if e[i]:
                a = list(e)
                a[i] -= 1
                result[tuple(a)] = c*e[i] % p
        return clean(result)

    def monomials(weights, degree):
        return [e for e in product(*(range(degree//w+1) for w in weights))
                if sum(a*w for a, w in zip(e, weights)) == degree]

    def solve(columns, rhs):
        """Independent row elimination; no producer reducer is imported."""
        n, m = len(rhs), len(columns)
        rows = [[columns[j][i] % p for j in range(m)] + [rhs[i] % p]
                for i in range(n)]
        pivots = []
        for j in range(m):
            k = next((k for k in range(len(pivots), n) if rows[k][j]), None)
            if k is None:
                continue
            i = len(pivots)
            rows[i], rows[k] = rows[k], rows[i]
            inv = pow(rows[i][j], -1, p)
            rows[i] = [c*inv % p for c in rows[i]]
            for k in range(n):
                if k != i and rows[k][j]:
                    c = rows[k][j]
                    rows[k] = [(x-c*y) % p for x, y in zip(rows[k], rows[i])]
            pivots.append(j)
        if any(not any(row[:m]) and row[m] for row in rows):
            return None, len(pivots)
        answer = [0]*m
        for i, j in enumerate(pivots):
            answer[j] = rows[i][m]
        return answer, len(pivots)

    E = [tuple(e) for e in data["exponents"]]
    weights = tuple(data["weights"])
    assert weights == (1, 1, 2, 3)
    assert len(E) == 23 and set(E) == set(monomials(weights, 6))
    jets = [[q(c) for c in row] for row in data["raw_kernel_jets"]]
    M = [[[q(c) for c in row] for row in matrix] for matrix in data["matrices"]]
    assert len(jets) == 23 and all(len(row) == 5 for row in jets)
    assert len(M) == 5 and all(len(matrix) == 22 and
                              all(len(row) == 23 for row in matrix) for matrix in M)
    for n in range(5):
        for row in range(22):
            value = sum(M[i][row][j]*jets[j][n-i]
                        for i in range(n+1) for j in range(23)) % p
            assert value == 0, ("relation", n, row, value)
    z2 = E.index((0, 0, 0, 2))
    assert jets[z2] == [q("1/2"), 0, 0, 0, 0]
    free = [j for j in range(23) if j != z2]
    _, rank = solve([[row[j] for row in M[0]] for j in free], [0]*22)
    assert rank == 22
    F = [clean({e: jets[j][n] for j, e in enumerate(E)}) for n in range(5)]
    expected = {(0,0,0,2):q("1/2"), (0,0,3,0):q("1/3"),
                (1,3,1,0):1, (4,0,1,0):q(-21),
                (0,6,0,0):q("1/60"), (3,3,0,0):q(-7), (6,0,0,0):42}
    assert F[0] == expected

    fields, cols, field_images = [], [], []
    for i, w in enumerate(weights):
        for a in monomials(weights, w):
            fields.append((i, a))
            f = mul({a: 1}, diff(F[0], i))
            field_images.append(f)
            cols.append([f.get(e, 0) for e in E])

    def preimage(f):
        assert set(f) <= set(E)
        solution, rank = solve(cols, [f.get(e, 0) for e in E])
        assert rank == 15
        return solution

    def act(v, f):
        return add(*[(c, mul({a: 1}, diff(f, i)))
                     for c, (i, a) in zip(v, fields) if c])

    v1 = preimage(F[1])
    assert v1 is not None and act(v1, F[0]) == F[1]
    g2 = add((1, F[2]), (-q("1/2"), act(v1, F[1])))
    g3 = add((1, F[3]), (-1, act(v1, F[2])),
             (q("1/3"), act(v1, act(v1, F[1]))))
    v2 = preimage(g2)
    v3 = preimage(g3)
    assert v2 is not None and v3 is not None
    assert act(v2, F[0]) == g2 and act(v3, F[0]) == g3
    G4 = add((1, F[4]), (-1, act(v1, F[3])),
             (q("1/2"), act(v1, act(v1, F[2]))),
             (-q("1/8"), act(v1, act(v1, act(v1, F[1])))),
             (-q("1/2"), act(v2, g2)))

    # Verify the same gauge by expanding exp(-h^3 v3) exp(-h^2 v2) exp(-h v1).
    def exponential(series, v, power):
        result = [f.copy() for f in series]
        for i in range(5):
            term = series[i]
            factor = 1
            for k in range(1, (4-i)//power+1):
                term = act(v, term)
                factor = -factor*pow(k, -1, p) % p
                result[i+k*power] = add((1, result[i+k*power]), (factor, term))
        return result
    transformed = exponential(exponential(exponential(F, v1, 1), v2, 2), v3, 3)
    assert transformed[:4] == [F[0], {}, {}, {}]
    assert transformed[4] == G4

    A = {(1,3,0,0):1, (4,0,0,0):q(-21)}
    B = {(0,6,0,0):q("1/60"), (3,3,0,0):q(-7), (6,0,0,0):42}
    y = {(0,0,1,0):1}
    U = add((q("1/2"), mul(y, diff(diff(B, 0), 1))),
            (-q("1/2"), mul(A, diff(diff(A, 0), 1))),
            (-q("1/4"), mul(diff(A, 0), diff(A, 1))))

    def reduce_yz(f):
        result = {}
        for e, c in f.items():
            if e[3]:
                continue
            k, remainder = divmod(e[2], 2)
            term = {(e[0], e[1], remainder, 0): c}
            for _ in range(k):
                term = mul(term, add((-1, A)))
            result = add((1, result), (1, term))
        return result

    def Lambda(f):
        f = reduce_yz(f)
        return (2*f.get((4,2,0,0), 0)-210*f.get((1,5,0,0), 0)
                +21*f.get((2,2,1,0), 0)) % p

    assert all(Lambda(f) == 0 for f in field_images)
    assert Lambda(U) == 0
    value = Lambda(G4)
    assert value != 0
    # Mixed-branch corrections alter the fourth residual only by a multiple of U.
    assert Lambda(add((1, G4), (37, U), (19, field_images[0]))) == value

    if report_path:
        report = json.loads(report_path.read_text())
        assert report["prime"] == p
        saved_G4 = {tuple(e): q(c) for e, c in report["corrected_G4_polynomial"]}
        assert G4 == saved_G4
        assert value == report["Lambda_G4"]
        assert (-value) % p == report["obstruction_negative_Lambda_G4"]
        for field, vector in [("first_order_derivation", v1),
                              ("second_order_derivation", v2),
                              ("third_order_derivation", v3)]:
            saved = {(entry["variable"], tuple(entry["monomial"])): q(entry["coefficient"])
                     for entry in report[field]}
            assert saved == {field: c for field, c in zip(fields, vector) if c}

    result = {"prime": p, "five_jet_kernel": True, "classical_minor_rank": rank,
              "classical_short_polynomial": True, "Jacobian_rank": 15,
              "first_three_gauged_jets_zero": True, "exponential_gauge_checked": True,
              "Lambda_kills_Jacobian_and_mixed_image": True,
              "Lambda_G4": value, "negative_Lambda_G4": (-value) % p,
              "certificate_sha256": hashlib.sha256(raw).hexdigest(),
              "scope": "saved coefficient certificate; no orbit reconstruction or normalization re-run"}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, nargs="?",
                        default=Path(__file__).resolve().parent /
                        "certificates/ku_short_degree_one_fourth_p123001.json")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.certificate, args.report), indent=2))
