#!/usr/bin/env python3
"""Exact singular-locus checks for the degree-one quadratic-null moduli curve.

2026-11-30 / v0.31. Python 3, SymPy 1.14, Singular 4.4.1.
The p=1 slice Jacobian ideal contains the boundary polynomial C itself.
The remaining r!=0, trace-zero points are checked over QQ. The two r=0
orbits use the full Jacobian calculation in verify_kuznetsov_null_boundary.py.
The known short slice is a node. No new NC fourth-order value is computed.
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
    return S.Poly(f, *variables).clear_denoms()[1].primitive()[1].as_expr()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--singular', default=os.environ.get('SINGULAR', 'Singular'))
    parser.add_argument('--emit-singular', type=Path)
    args = parser.parse_args()
    executable = shutil.which(args.singular)
    if executable is None:
        parser.error('Singular is required; use --singular or SINGULAR')

    (p, q, v, c), aa, bb, E, G = slice_data()
    jacobian = S.Matrix([E, G]).jacobian([p, q, v, c])
    t = S.Rational(23, 29760)
    extra = jacobian.subs({p: 0, q: 188*t, v: -t, c: t})
    extra_minor = S.factor(extra[:, [1, 3]].det())
    assert extra_minor == -S.Rational(125386397983, 8904811127040000000)

    # Three c=0 trace-zero orbits, all covered at v=1.
    P3 = 3*q**3+944*q**2+143600*q+4400000
    factors = (8*q*q-15096*q-584000)*(9*q*q+1888*q+143600)
    minor = jacobian[:, [0, 1]].det().subs({p: 0, c: 0, v: 1})
    assert S.expand(minor-S.Rational(256, 75)*factors) == 0
    assert S.gcd(P3, factors) == 1
    assert S.gcd(P3, S.diff(P3, q)) == 1
    assert S.expand(G.subs({p: 0, c: 0, v: 1})+S.Rational(128, 5)*P3) == 0

    # The exceptional short orbit and its two branches on the plane septic.
    short = jacobian.subs({p: 0, q: 0, v: 0, c: 1})
    assert short.rank() == 1
    Q2 = 77*q*q+7080*q+536400
    assert S.discriminant(Q2, q) == 720**2*(-222)
    K_infinity = 13824*q*q-10119168*q-661862400
    assert S.gcd(Q2, K_infinity) == 1

    # Keep transport and base-branch conventions together. Here F(x) is
    # transported to F(zeta^(-1)*x), while the Poisson null coordinate has
    # character zeta. The slice coordinates q,v have character zeta^2.
    x, u, y = S.symbols('x u y')
    point = {p: 0, q: 0, v: 0, c: 1}
    A = S.expand(sum(ai.subs(point)*x**i*u**(4-i) for i, ai in enumerate(aa)))
    B = S.expand(sum(bi.subs(point)*x**i*u**(6-i) for i, bi in enumerate(bb)))
    Fx, Fu = S.diff(A, x)*y+S.diff(B, x), S.diff(A, u)*y+S.diff(B, u)
    monomials = [x**i*u**(6-i) for i in range(7)]
    monomials += [y*x**i*u**(4-i) for i in range(5)]
    jacobi = S.Matrix.hstack(*[
        S.Matrix([S.Poly(f, x, u, y).coeff_monomial(m) for m in monomials])
        for f in [x*Fx, u*Fx, x*Fu, u*Fu]])
    W_characters = []
    for character in range(3):
        indices = [i for i, m in enumerate(monomials)
                   if (-S.degree(m, x)) % 3 == character]
        W_characters.append(len(indices)-jacobi[indices, :].rank())
    assert W_characters == [3, 2, 3]
    W_quotient = [W_characters[0]-1, W_characters[1]-1, W_characters[2]]
    F_characters = [W_quotient[(j+4) % 3] for j in range(3)]
    assert F_characters == [1, 3, 2]
    branch_weight = (-4) % 3
    exponents = [next(n for n in range(3) if n*branch_weight % 3 == j)
                 for j in range(3)]
    assert branch_weight == 2 and exponents == [0, 2, 1]

    e = primitive(E.subs(p, 1), (q, v, c))
    g = primitive(G.subs(p, 1), (q, v, c))
    C = S.expand((c+4*v)**2+1600*v**3)
    encode = lambda f: str(f).replace('**', '^')
    source = ('LIB "elim.lib";\nring R=0,(q,v,c),dp;\nideal I='
              + encode(e)+','+encode(g)+';\npoly C='+encode(C)+';\n'
              + 'matrix D=jacob(I); ideal J=I+minor(D,2);\n'
              + 'ideal B=std(J); list L=sat_with_exp(J,ideal(C));\n'
              + 'ideal K=std(L[1]);\n'
              + 'if (reduce(C,B)==0 && size(K)==1 && K[1]==1 && L[2]==1)\n'
              + '{print("PASS_NULL_COARSE_JACOBIAN_BOUNDARY_IN_IDEAL");}\n'
              + 'else {print("FAIL_NULL_COARSE_JACOBIAN");}\nquit;\n')
    if args.emit_singular:
        args.emit_singular.write_text(source, encoding='utf-8')
    result = subprocess.run([executable, '-q'], input=source, text=True,
                            capture_output=True, check=True)
    assert 'PASS_NULL_COARSE_JACOBIAN_BOUNDARY_IN_IDEAL' in result.stdout, result.stdout+result.stderr
    assert 'FAIL_NULL_COARSE_JACOBIAN' not in result.stdout
    print(json.dumps({
        'status': 'PASS', 'coefficient_field': 'QQ',
        'p1_jacobian_ideal': '(E,G)+I_2(d(E,G)/d(q,v,c))',
        'boundary_C_in_jacobian_ideal': True, 'saturation_exponent': 1,
        'extra_trace_zero_minor_q_c': str(extra_minor),
        'trace_zero_c0_minor_p_q': str(S.factor(minor)),
        'trace_zero_c0_gcd_with_P3': 1,
        'short_jacobian_rank': 1,
        'short_branch_polynomial': str(Q2),
        'short_branch_discriminant': -115084800,
        'branch_points_outside_septic_singular_locus': True,
        'short_W_characters_for_inverse_x_transport': W_characters,
        'short_quartic_bundle_characters': F_characters,
        'short_base_branch_character': branch_weight,
        'short_equivariant_lattice_exponents_by_character': exponents,
        'remaining_r0_input': 'verify_kuznetsov_null_boundary.py: full Jacobian ranks 12,12',
        'scope': 'exact singular-locus checks; quotient and node proofs are in the manuscript; no NC quartic value'
    }, indent=2))


if __name__ == '__main__':
    main()
