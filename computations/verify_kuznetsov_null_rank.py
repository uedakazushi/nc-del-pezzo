#!/usr/bin/env python3
"""Exact absence of quadratic rank drop on the degree-one null incidence.

2026-11-30 / v0.30.  Python 3, SymPy 1.14, Singular 4.4.1.
The p != 0 chart is verified over QQ by an ideal saturation, with exponent 7.
The polynomial input is regenerated from the actual Jacobi quotient tensor.
The remaining rational trace-zero orbit is checked directly over QQ.  The
other p=0 or r=0 orbits use verify_kuznetsov_null_boundary.py and the short
example already proved in the paper.  No NC fourth-order value is computed.

Usage: python computations/verify_kuznetsov_null_rank.py --singular Singular
SINGULAR may instead specify the executable.  A standard Singular install
provides elim.lib; extracted installations also need their usual runtime paths.
The optional --emit-singular PATH saves the small, self-contained exact input.
Large expanded Bezout coefficients are deliberately regenerated, not stored.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess

import sympy as S
from verify_kuznetsov_null_global import slice_data


def primitive(f, variables):
    """Primitive integer multiple, with the input sign left unchanged."""
    return S.Poly(f, *variables).clear_denoms()[1].primitive()[1].as_expr()


def matrix_data():
    variables, aa, bb, E, G = slice_data()
    p, q, v, c = variables
    x, u, y = S.symbols('x u y')
    A = S.expand(sum(a*x**i*u**(4-i) for i, a in enumerate(aa)))
    B = S.expand(sum(b*x**i*u**(6-i) for i, b in enumerate(bb)))
    Fx = S.diff(A, x)*y+S.diff(B, x)
    Fu = S.diff(A, u)*y+S.diff(B, u)
    J = [x*Fx, u*Fx, x*Fu, u*Fu]
    Hxx = 2*y*S.diff(B, x, 2)-2*A*S.diff(A, x, 2)-S.diff(A, x)**2
    Hxu = 4*y*S.diff(B, x, u)-4*A*S.diff(A, x, u)-2*S.diff(A, x)*S.diff(A, u)
    Huu = 2*y*S.diff(B, u, 2)-2*A*S.diff(A, u, 2)-S.diff(A, u)**2
    assert S.expand(Hxx-(p*J[0]+q*J[1]+J[2])+G*u**6+E*x**3*u**3) == 0
    monomials = [x**i*u**(6-i) for i in range(7)]
    monomials += [y*x**i*u**(4-i) for i in range(5)]

    def vector(f):
        ff = S.Poly(f, x, u, y)
        return S.Matrix([ff.coeff_monomial(m) for m in monomials])

    M = S.Matrix.hstack(*[vector(f) for f in J+[Hxu, Huu]])
    C = (c+4*p*v)**2+1600*v**3
    return variables, E, G, C, M


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--singular', default=os.environ.get('SINGULAR', 'Singular'))
    parser.add_argument('--emit-singular', type=Path)
    args = parser.parse_args()
    executable = shutil.which(args.singular)
    if executable is None:
        parser.error('Singular is required; use --singular or SINGULAR to specify it')

    variables, E, G, C, M = matrix_data()
    p, q, v, c = variables
    rows = [(4, 5, 6, 9, 10, 11), (3, 4, 5, 6, 10, 11)]
    divisors = []
    for indices, weight in zip(rows, (14, 16)):
        determinant = M.extract(indices, range(6)).det(method='domain-ge')
        divided = S.cancel(determinant/C**2)
        assert not S.denom(divided).free_symbols
        D = primitive(divided, variables)
        assert {i+2*j+2*k+3*l for (i,j,k,l), _ in S.Poly(D, *variables).terms()} == {weight}
        assert S.cancel(divided/D).is_Rational
        divisors.append(D)

    # A second rational trace-zero orbit, absent from the earlier short example.
    t = S.Rational(23, 29760)
    point = {p: 0, q: 188*t, v: -t, c: t}
    assert E.subs(point) == G.subs(point) == 0 and C.subs(point) != 0
    at_point = M.subs(point)
    assert at_point[:, :4].rank() == 4
    assert at_point[:, :5].rank() == 5
    assert at_point.rank() == 6

    generators = [primitive(f.subs(p, 1), (q, v, c)) for f in [E, G, *divisors]]

    def singular_polynomial(f):
        return str(f).replace('**', '^')

    source = ('LIB "elim.lib";\nring R=0,(q,v,c),dp;\nideal I=' +
              ','.join(map(singular_polynomial, generators)) + ';\npoly C=' +
              singular_polynomial(S.expand(C.subs(p, 1))) + ';\n' +
              'list L=sat_with_exp(I,ideal(C));\nideal B=std(L[1]);\n' +
              'if (size(B)==1 && B[1]==1 && L[2]==7)\n' +
              '{print("PASS_NULL_RANK_QQ_SATURATION_EXPONENT_7");}\n' +
              'else {print("FAIL_NULL_RANK_QQ_SATURATION");}\nquit;\n')
    if args.emit_singular:
        args.emit_singular.write_text(source, encoding='utf-8')
    result = subprocess.run([executable, '-q'], input=source, text=True,
                            capture_output=True, check=True)
    assert 'PASS_NULL_RANK_QQ_SATURATION_EXPONENT_7' in result.stdout, result.stdout+result.stderr
    assert 'FAIL_NULL_RANK_QQ_SATURATION' not in result.stdout
    print(json.dumps({
        'status': 'PASS', 'coefficient_field': 'QQ',
        'matrix_shape': list(M.shape), 'minor_rows_zero_based': rows,
        'divided_minor_weights': [14, 16], 'common_minor_factor': 'C^2',
        'p1_saturation': '(E,G,D1,D2):C^infinity=(1)',
        'saturation_exponent': 7,
        'extra_trace_zero_point': {'t': '23/29760', 'p': 0, 'q': '188*t', 'v': '-t', 'c': 't'},
        'extra_trace_zero_ranks': {'Jacobi': 4, 'with_mixed': 5, 'with_both': 6},
        'remaining_orbits': 'short point and verify_kuznetsov_null_boundary.py',
        'conclusion_with_boundary_classification': 'quadratic rank is 2 on every smooth null pair',
        'scope': 'exact computer algebra; not a formal proof assistant certificate or an NC quartic computation'
    }, indent=2))


if __name__ == '__main__':
    main()
