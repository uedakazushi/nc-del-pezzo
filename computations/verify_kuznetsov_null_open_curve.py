#!/usr/bin/env python3
"""Exact affine normalization and the thirteen omitted moduli points.

2026-11-30 / v0.31.  SymPy and Singular 4.4.1, rational arithmetic.
The full run includes a five-variable smoothness saturation (several minutes).
This computes classical geometry, not an NC fourth-order value.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess

import sympy as S
from verify_kuznetsov_null_global import slice_data
from verify_kuznetsov_null_curve import septic_data, normalization_polynomials


def affine_normalization():
    data = septic_data()
    p, q, v, c = data['parameters']
    K, T, alpha, beta, gamma = normalization_polynomials(q, v)
    f = (S.Rational(17, 420)*q*q + S.Rational(15742, 315)*q*v
         + S.Rational(692597, 483840)*q - S.Rational(61760, 63)*v*v
         - S.Rational(2386229, 36288)*v - S.Rational(708917, 580608))
    theta = 14515200*(c-f)
    equations = [S.expand(K*theta-gamma*T),
                 S.expand(T*theta+alpha*K+beta*T),
                 S.expand(theta**2+beta*theta+alpha*gamma)]
    return data, f, equations


def boundary_table(q):
    """Each row is (t, square-free polynomial in q); v=-t^2, c=4t^2+40t^3."""
    return [
        (S.Integer(0), (q-2)*(4*q-3)*(16*q-5)),
        (S.Rational(1, 4), 4*q-35),
        (-S.Rational(1, 4), 4*q-15),
        (-S.Rational(1, 8), 16*q-5),
        (-S.Rational(1, 10), q),
        (-S.Rational(1, 11), 121*q+10),
        (-S.Rational(1, 12), (144*q+19)
         *(139968*q**3-1052352*q*q+616320*q+28075)),
        (S.Rational(1, 22), 121*q-80),
        (-S.Rational(3, 32), 256*q+15),
        (S.Rational(1, 80), 64*q-9),
    ]


def primitive(f, variables):
    return S.Poly(S.expand(f), *variables).clear_denoms()[1].primitive()[1].as_expr()


def singular_polynomial(f):
    return str(f).replace('**', '^')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--singular', default=os.environ.get('SINGULAR', 'Singular'))
    ap.add_argument('--emit-singular', type=Path)
    args = ap.parse_args()
    executable = shutil.which(args.singular)
    if executable is None:
        ap.error('Singular 4.4.1 is required; use --singular or SINGULAR')
    data, f, equations = affine_normalization()
    p, q, v, c = data['parameters']
    E, G, R, D, J = [data[key] for key in ('E', 'G', 'R1', 'D', 'J')]
    K, T, alpha, beta, gamma = normalization_polynomials(q, v)
    identity = S.expand((f*K+gamma*T/S.Integer(14515200))*D+4*v*J*K)
    assert S.rem(identity, R, q, v) == 0
    C = (c+4*v)**2+1600*v**3
    jac = S.Matrix(equations).jacobian((q, v, c))
    table = boundary_table(q)
    table_by_t = {t: S.Poly(poly, q).monic() for t, poly in table}
    possible_t = [S.Integer(0)] + [sign*t for t in
        map(S.Rational, ('1/4', '1/8', '1/10', '1/11', '1/12', '1/22', '3/32', '1/80'))
        for sign in (1, -1)]
    support_size = 0
    for t in possible_t:
        at = {v: -t*t, c: 4*t*t+40*t**3}
        common = S.Poly(equations[0].subs(at), q)
        for g in equations[1:]:
            common = S.gcd(common, S.Poly(g.subs(at), q))
        expected = table_by_t.get(t, S.Poly(1, q))
        assert common.monic().as_expr() == expected.as_expr()
        assert S.gcd(expected, expected.diff()).degree() == 0
        support_size += expected.degree()
        if expected.degree():
            jac_at = jac.subs(at)
            unit = expected
            for rows in ((0, 1), (0, 2), (1, 2)):
                for cols in ((0, 1), (0, 2), (1, 2)):
                    unit = S.gcd(unit, S.Poly(jac_at.extract(rows, cols).det(), q))
            assert unit.degree() == 0
    assert support_size == 15
    retained = [(S.Rational(5, 16), S.Integer(0), S.Integer(0)),
                (S.Rational(9, 64), -S.Rational(1, 6400), S.Rational(9, 12800))]
    for point in retained:
        at = dict(zip((q, v, c), point))
        assert C.subs(at) == 0 and all(g.subs(at) == 0 for g in equations)

    # A polynomial in the boundary ideal excludes any further v-coordinate.
    Vpoly = (v**3*(16*v+1)*(64*v+1)*(100*v+1)*(121*v+1)**2
             *(144*v+1)**2*(484*v+1)*(1024*v+9)**3*(6400*v+1))
    fmt = lambda g: singular_polynomial(primitive(g, (c, q, v)))
    source = 'LIB "elim.lib";\nring R=0,(c,q,v),dp;\n'
    source += 'ideal I='+','.join(fmt(g.subs(p, 1)) for g in (E, G))+';\n'
    source += 'poly C='+fmt(C)+';\n'
    source += 'ideal N='+','.join(fmt(g) for g in equations)+';\n'
    source += 'list Z=sat_with_exp(I,ideal(C));\nideal M=std(Z[1]);\nideal NN=std(N);\n'
    source += ('if(Z[2]!=1 || size(reduce(M,NN)) || size(reduce(NN,M)))'
               '{print("FAIL_NORMALIZATION");quit;}\n')
    source += 'ideal Boundary=std(N+ideal(C));\npoly V='+fmt(Vpoly)+';\n'
    source += ('if(vdim(Boundary)!=23 || reduce(V,Boundary)!=0)'
               '{print("FAIL_BOUNDARY");quit;}\n'
               'print("PASS_AFFINE_NORMALIZATION_BOUNDARY_DEGREE_23");\n')

    # Any singular point with u != 0 has z=0 and F=Fx=Fy=0 in u=1.
    variables, aa, bb, _, _ = slice_data()
    x, y = S.symbols('x y')
    A = S.expand(sum(a.subs(p, 1)*x**i for i, a in enumerate(aa)))
    B = S.expand(sum(b.subs(p, 1)*x**i for i, b in enumerate(bb)))
    F = y**3/3+A*y+B
    polys = (E.subs(p, 1), G.subs(p, 1), F, S.diff(F, x), S.diff(F, y))
    fmt5 = lambda g: singular_polynomial(primitive(g, (x, y, c, q, v)))
    source += 'ring T=0,(x,y,c,q,v),dp;\nideal I='+','.join(map(fmt5, polys))+';\n'
    source += 'poly C='+fmt5(C)+';\noption(redSB);\nideal B=slimgb(I);\n'
    source += 'list Z=sat_with_exp(B,ideal(C));\nideal N=std(Z[1]);\n'
    source += ('if(size(N)!=1 || N[1]!=1 || Z[2]!=11)'
               '{print("FAIL_SURFACE_SMOOTHNESS");quit;}\n'
               'print("PASS_SURFACE_SMOOTHNESS_SATURATION_EXPONENT_11");\nquit;\n')
    if args.emit_singular:
        args.emit_singular.write_text(source, encoding='utf-8')
    result = subprocess.run([executable, '-q'], input=source, text=True,
                            capture_output=True, check=True)
    assert 'FAIL_' not in result.stdout, result.stdout+result.stderr
    for marker in ('PASS_AFFINE_NORMALIZATION_BOUNDARY_DEGREE_23',
                   'PASS_SURFACE_SMOOTHNESS_SATURATION_EXPONENT_11'):
        assert marker in result.stdout, result.stdout+result.stderr
    print(json.dumps({'status': 'PASS', 'coefficient_field': 'QQ',
        'regular_c': str(f)+' + theta/14515200',
        'main_component_saturation_exponent': 1,
        'surface_smoothness_saturation_exponent': 11,
        'boundary_scheme_degree': 23, 'boundary_geometric_support': support_size,
        'retained_rzero_points': [[str(z) for z in row] for row in retained],
        'omitted_geometric_points': support_size-2,
        'scope': 'classical normalization and boundary, not an NC quartic calculation'}, indent=2))


if __name__ == '__main__':
    main()
