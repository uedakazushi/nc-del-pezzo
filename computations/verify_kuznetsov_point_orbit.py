#!/usr/bin/env python3
"""Exact input checks for the intrinsic ambient Serre-orbit recursion.

2026-11-30 / v0.32. Python 3 and SymPy, polynomial arithmetic over QQ.

The residue-field Koszul/Shamash homotopy is checked for all coefficients
of a weighted sextic z^2/2+y^3/3+A_4*y+B_6.  The resulting stable Hom
dimensions audit the six-object input and disprove replacement of the
ambient anticanonical orbit by the internal-shift orbit of the point MF.
The Serre-cone recursion is proved in the manuscript.  Its higher products
and a new noncommutative fourth-order value are not computed here.
"""
from collections import Counter
from itertools import combinations
import json

import sympy as s


WEIGHTS = (1, 1, 2, 3)
DEGREE = 6
SUBSETS = [tuple(c) for size in range(5)
           for c in combinations(range(4), size)]


def stable_hom(internal_shift, cohomological_shift=0):
    """H^n RHom(qk,qk(m)[h]), as an exact graded dimension dictionary.

    A Tate generator indexed by (J,r) has resolution degree |J|+2r
    and internal generator degree sum(w_j)+6r.  In stable Hom, r is
    any integer.  The manuscript derives the formula from minimality.
    """
    result = Counter()
    for subset in SUBSETS:
        weight = sum(WEIGHTS[j] for j in subset)
        if (internal_shift + weight) % DEGREE:
            continue
        periodic = -(internal_shift + weight)//DEGREE
        n = len(subset) + 2*periodic - cohomological_shift
        result[n] += 1
    return dict(sorted(result.items()))


def koszul_homotopy():
    x, u, y, z = variables = s.symbols("x u y z")
    aa, bb = s.symbols("a0:5"), s.symbols("b0:7")
    A = sum(aa[i]*x**i*u**(4-i) for i in range(5))
    B = sum(bb[i]*x**i*u**(6-i) for i in range(7))
    F = z*z/2 + y**3/s.Integer(3) + A*y + B
    ff = [s.expand(w*s.diff(F, v)/DEGREE)
          for w, v in zip(WEIGHTS, variables)]
    assert s.expand(sum(v*f for v, f in zip(variables, ff))-F) == 0
    partial, homotopy = s.zeros(16), s.zeros(16)
    for mask in range(16):
        for j, variable in enumerate(variables):
            sign = (-1)**((mask & ((1 << j)-1)).bit_count())
            if mask & (1 << j):
                partial[mask ^ (1 << j), mask] = sign*variable
            else:
                homotopy[mask | (1 << j), mask] = sign*ff[j]
    assert (partial*partial).applyfunc(s.expand) == s.zeros(16)
    assert (homotopy*homotopy).applyfunc(s.expand) == s.zeros(16)
    assert (partial*homotopy+homotopy*partial-F*s.eye(16)).applyfunc(s.expand) == s.zeros(16)
    for j, f in enumerate(ff):
        poly = s.Poly(f, *variables)
        assert poly.coeff_monomial((0, 0, 0, 0)) == 0
        assert all(sum(w*a for w, a in zip(WEIGHTS, powers)) == DEGREE-WEIGHTS[j]
                   for powers, _ in poly.terms())
    return len(aa)+len(bb)


def main():
    parameters = koszul_homotopy()
    # Independent large positive-degree resolution enumeration checks the
    # conversion from ordinary Ext to stable Hom using [2]=(6).
    for m in range(-12, 13):
        for n in range(-12, 13):
            stabilization = 20
            high_n, high_m = n+2*stabilization, m-6*stabilization
            direct = 0
            for subset in SUBSETS:
                difference = high_n-len(subset)
                if difference < 0 or difference % 2:
                    continue
                r = difference//2
                weight = sum(WEIGHTS[j] for j in subset)+6*r
                direct += (-high_m == weight)
            assert direct == stable_hom(m).get(n, 0)
            assert stable_hom(m, n+2) == stable_hom(m+6, n)
    assert stable_hom(0) == {0: 1, 1: 2}
    naive = [stable_hom(m).get(0, 0) for m in range(7)]
    ambient = [1+m*(m+1)//2 for m in range(7)]
    assert naive == [1, 1, 2, 2, 1, 1, 0]
    assert ambient == [1, 2, 4, 7, 11, 16, 22]
    assert naive[1] != ambient[1]
    # X_r=S_K^r N=N(-r)[2r].  These are total cohomology dimensions,
    # not dimensions of an already constructed strict finite dg algebra.
    corner = [[sum(stable_hom(r-t, 2*(t-r)).values())
               for t in range(6)] for r in range(6)]
    gluing = [sum(stable_hom(r, -2*r).values()) for r in range(6)]
    assert all(sum(row) == 16 for row in corner)
    assert sum(map(sum, corner)) == 96
    assert sum(gluing) == 16
    assert sum(map(sum, corner))+sum(gluing)+1 == 113
    print(json.dumps({
        "status": "PASS",
        "coefficient_field": "QQ",
        "universal_surface_parameters": parameters,
        "koszul_and_homotopy_square_zero": True,
        "homotopy_anticommutator": "F*I_16",
        "all_differential_entries_in_homogeneous_maximal_ideal": True,
        "point_self_ext_dimensions": stable_hom(0),
        "naive_internal_shift_degree_dimensions_0_to_6": naive,
        "ambient_anticanonical_degree_dimensions_0_to_6": ambient,
        "six_object_total_cohomology_dimensions": corner,
        "six_object_total_cohomology_dimension": 96,
        "gluing_total_cohomology_dimensions": gluing,
        "with_exceptional_object_total_cohomology_dimension": 113,
        "scope": "weighted resolution and input-size audit; no orbit products or NC fourth-order value"
    }, indent=2))


if __name__ == "__main__":
    main()
