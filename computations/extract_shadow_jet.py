#!/usr/bin/env python3
"""Recover a normalized symmetric relation from three exact matrix coefficients.

2026-11-29 / v0.25. Standard library only.

Input JSON: {"matrices": [M0, M1, M2], "z2_column": j}.
Each Mk is N by N+1; entries are integers or rational strings.
Output: three coefficient vectors for a kernel with z^2 coefficient 1/2.
For the exact shadow equation, the matrices must use the normalized generators.
For its second-order deformation class, arbitrary lifts suffice once their
classical reductions agree with the normalized classical generators (paper,
Proposition ku-shadow-classical-normalization-suffices). The program cannot
certify that classical normalization or manufacture an orbit product.

--self-check builds two actual PBW central quotient tables modulo h^3, with
weights (1,1,1,2) and (1,1,2,3), and independently recovers their known symbols.
It also checks the sharp third-order symmetrization anomaly in a weighted
Heisenberg algebra. These are benchmarks, not the general Ku-fixed family.
"""

import argparse
import json
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations


def solve(matrix, rhs):
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix) or len(rhs) != n:
        raise ValueError("Expected a nonempty square matrix and matching rhs")
    a = [[Q(x) for x in row] + [Q(y)]
         for row, y in zip(matrix, rhs)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            raise ValueError("The classical matrix without z^2 is singular")
        a[j], a[pivot] = a[pivot], a[j]
        scale = a[j][j]
        a[j] = [x / scale for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                scale = a[i][j]
                a[i] = [x - scale*y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def matvec(matrix, vector):
    return [sum((Q(x)*y for x, y in zip(row, vector)), Q(0))
            for row in matrix]


def extract_kernel(matrices, z2_column):
    if len(matrices) != 3:
        raise ValueError("Exactly M0, M1, M2 are required")
    n = len(matrices[0])
    if not 0 <= z2_column <= n:
        raise ValueError("z2_column is outside the matrix")
    if any(len(m) != n or any(len(row) != n+1 for row in m)
           for m in matrices):
        raise ValueError("All matrices must be N by N+1")
    columns = [j for j in range(n+1) if j != z2_column]
    blocks = [[[Q(row[j]) for j in columns] for row in m]
              for m in matrices]
    z_columns = [[Q(row[z2_column]) for row in m] for m in matrices]
    coefficients = []
    for order in range(3):
        rhs = [-x / 2 for x in z_columns[order]]
        for k in range(1, order+1):
            term = matvec(blocks[k], coefficients[order-k])
            rhs = [x-y for x, y in zip(rhs, term)]
        coefficients.append(solve(blocks[0], rhs))
    output = []
    for order, vector in enumerate(coefficients):
        full = [Q(0)] * (n+1)
        full[z2_column] = Q(1, 2) if order == 0 else Q(0)
        for j, value in zip(columns, vector):
            full[j] = value
        output.append(full)
    for order in range(3):
        result = [Q(0)] * n
        for k in range(order+1):
            result = [x+y for x, y in
                      zip(result, matvec(matrices[k], output[order-k]))]
        if any(result):
            raise ArithmeticError("Recovered relation does not lie in the kernel")
    return output


def exponents(weights, degree):
    if not weights:
        return [()] if degree == 0 else []
    return [(a,) + rest
            for a in range(degree // weights[0] + 1)
            for rest in exponents(weights[1:], degree-a*weights[0])]


def add_to(target, key, value):
    target[key] = target.get(key, Q(0)) + value
    if not target[key]:
        del target[key]


def pbw_benchmark(degree):
    # u is central; x,y,z have [x,y]=hz, [z,x]=hQ'(y), [y,z]=hP'(x).
    # The existing universal PBW/Casimir certificate proves associativity.
    if degree == 2:
        letters, weights, relation_degree = "xyuz", (1, 1, 1, 2), 4
        rules = {
            "yx": [("xy", 0, Q(1)), ("z", 1, Q(-1))],
            "zx": [("xz", 0, Q(1)), ("yyu", 1, Q(3))],
            "zy": [("yz", 0, Q(1)), ("xxx", 1, Q(-4))],
            "ux": [("xu", 0, Q(1))], "uy": [("yu", 0, Q(1))],
            "zu": [("uz", 0, Q(1))],
            "zz": [("xxxx", 0, Q(-2)), ("yyyu", 0, Q(-2)),
                   ("uuuu", 0, Q(-2)), ("xxyu", 2, Q(12))],
        }
        expected = [
            {(4, 0, 0, 0): Q(1), (0, 3, 1, 0): Q(1),
             (0, 0, 4, 0): Q(1), (0, 0, 0, 2): Q(1, 2)},
            {},
            {(2, 1, 1, 0): Q(-6)},
        ]
    else:
        letters, weights, relation_degree = "xuyz", (1, 1, 2, 3), 6
        rules = {
            "yx": [("xy", 0, Q(1)), ("z", 1, Q(-1))],
            "zx": [("xz", 0, Q(1)), ("yy", 1, Q(1))],
            "zy": [("yz", 0, Q(1)), ("xxxxu", 1, Q(-5))],
            "ux": [("xu", 0, Q(1))], "yu": [("uy", 0, Q(1))],
            "zu": [("uz", 0, Q(1))],
            "zz": [("xxxxxu", 0, Q(-2)), ("yyy", 0, Q(-2, 3)),
                   ("uuuuuu", 0, Q(-2)), ("xxxuy", 2, Q(20, 3))],
        }
        expected = [
            {(5, 1, 0, 0): Q(1), (0, 0, 3, 0): Q(1, 3),
             (0, 6, 0, 0): Q(1), (0, 0, 0, 2): Q(1, 2)},
            {},
            {(3, 1, 1, 0): Q(-10, 3)},
        ]

    @lru_cache(None)
    def normal(word, order=0):
        if order >= 3:
            return {}
        for j in range(len(word)-1):
            pair = word[j:j+2]
            if pair in rules:
                out = {}
                for replacement, extra, coefficient in rules[pair]:
                    sub = normal(word[:j]+replacement+word[j+2:], order+extra)
                    for key, value in sub.items():
                        add_to(out, key, coefficient*value)
                return out
        return {(word, order): Q(1)}

    source = exponents(weights, relation_degree)
    target = [a for a in source if a[-1] <= 1]
    target_words = ["".join(ch*k for ch, k in zip(letters, a)) for a in target]
    rows = {word: j for j, word in enumerate(target_words)}
    assert len(source) == (23 if degree == 1 else 22)
    assert len(target) == 1+degree*relation_degree*(relation_degree+1)//2
    matrices = [[[Q(0) for _ in source] for _ in target] for _ in range(3)]
    for column, exponent in enumerate(source):
        word = "".join(ch*k for ch, k in zip(letters, exponent))
        distinct = set(permutations(word))
        for perm in distinct:
            for (ordered, order), coefficient in normal("".join(perm)).items():
                matrices[order][rows[ordered]][column] += coefficient/len(distinct)
    z_column = source.index((0, 0, 0, 2))
    recovered = extract_kernel(matrices, z_column)
    for k in range(3):
        assert recovered[k] == [expected[k].get(a, Q(0)) for a in source]

    # A nonconstant change of the target basis must leave the kernel unchanged.
    # Use L(h)=I+hE_01+h^2E_10; its constant term is invertible.
    changed = [[row[:] for row in m] for m in matrices]
    for order in range(1, 3):
        changed[order][0] = [x+y for x, y in
                            zip(changed[order][0], matrices[order-1][1])]
    changed[2][1] = [x+y for x, y in zip(changed[2][1], matrices[0][0])]
    assert extract_kernel(changed, z_column) == recovered

    # Replace the last generator by z+h*x^k, k=weight(z), keeping the
    # classical generators fixed. Build every symmetric product anew in the
    # noncommutative quotient, then compare with the commutative inverse
    # substitution in the recovered equation. This tests noncentral brackets.
    shift_weight = weights[-1]
    lifted = [[[Q(0) for _ in source] for _ in target] for _ in range(3)]
    for column, exponent in enumerate(source):
        word = "".join(ch*k for ch, k in zip(letters, exponent))
        distinct = set(permutations(word))
        for perm in distinct:
            terms = [("", 0)]
            for ch in perm:
                choices = [(ch, 0)]
                if ch == "z":
                    choices.append(("x"*shift_weight, 1))
                terms = [(prefix+part, order+extra)
                         for prefix, order in terms for part, extra in choices
                         if order+extra < 3]
            for expanded, extra in terms:
                for (ordered, order), coefficient in normal(expanded, extra).items():
                    lifted[order][rows[ordered]][column] += coefficient/len(distinct)
    lifted_expected = [part.copy() for part in expected]
    xkz = (shift_weight, 0, 0, 1)
    x2k = (2*shift_weight, 0, 0, 0)
    add_to(lifted_expected[1], xkz, Q(-1))
    add_to(lifted_expected[2], x2k, Q(1, 2))
    assert extract_kernel(lifted, z_column) == [
        [part.get(a, Q(0)) for a in source] for part in lifted_expected]
    print(f"PASS: d={degree}, exact {len(target)} by {len(source)} PBW symbol "
          f"kernel modulo h^3, target-basis change and lift z+h*x^{shift_weight}")


def check_lift_symmetrization_anomaly():
    """Exact PBW check: one x^2 block differs from total sym by h^2 z^2/6.

    Relations: [x,y]=hz, [z,x]=[z,y]=0. No h-adic truncation is used.
    Multiplying this anomaly by h tests a change z -> z+h*x^2.
    """
    @lru_cache(None)
    def normal(word, order=0):
        for j in range(len(word)-1):
            pair = word[j:j+2]
            if pair == "yx":
                rules = [("xy", 0, Q(1)), ("z", 1, Q(-1))]
            elif pair in ("zx", "zy"):
                rules = [(pair[::-1], 0, Q(1))]
            else:
                continue
            result = {}
            for replacement, extra, coefficient in rules:
                for key, value in normal(
                        word[:j]+replacement+word[j+2:], order+extra).items():
                    add_to(result, key, coefficient*value)
            return result
        return {(word, order): Q(1)}

    def average(blocks):
        orders = set(permutations(blocks))
        result = {}
        for ordering in orders:
            for key, value in normal("".join(ordering)).items():
                add_to(result, key, value/len(orders))
        return result

    delta = average(("xx", "y", "y"))
    for key, value in average(("x", "x", "y", "y")).items():
        add_to(delta, key, -value)
    assert delta == {("zz", 2): Q(1, 6)}
    identity_lift_delta = {(word, order+1): value
                           for (word, order), value in delta.items()}
    assert identity_lift_delta == {("zz", 3): Q(1, 6)}
    assert not {key: value for key, value in identity_lift_delta.items()
                if key[1] < 3}
    print("PASS: classical substitution anomaly h^2*z^2/6; "
          "identity-lift anomaly h^3*z^2/6, exact and nonzero")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON matrix input")
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args()
    if args.self_check:
        pbw_benchmark(1)
        pbw_benchmark(2)
        check_lift_symmetrization_anomaly()
        print("Scope: two PBW quotient benchmarks and a sharp substitution "
              "anomaly; no claim of a computed general Ku-fixed shadow.")
    elif args.input:
        with open(args.input, encoding="utf-8") as stream:
            data = json.load(stream)
        result = extract_kernel(data["matrices"], data["z2_column"])
        print(json.dumps({"kernel_coefficients": [[str(x) for x in row]
                                                  for row in result]},
                         indent=2))
    else:
        parser.error("provide a JSON input or --self-check")


if __name__ == "__main__":
    main()
