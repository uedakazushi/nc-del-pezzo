#!/usr/bin/env python3
"""Exact divisor certificates for the mu_3 cover of the null septic.

2026-11-30 / v0.30.
All polynomial arithmetic is over QQ. The shared septic and birational inverse
come from verify_kuznetsov_null_curve. Its genus-nine normalization proof is
separate; this script verifies the Kummer divisor and the cover genus forty.
"""
import json
import sympy as S
from verify_kuznetsov_null_curve import septic_data


def main():
    data = septic_data()
    p, q, v, c = data['parameters']
    a = data['homogeneous_variables'][0]
    E, G = data['E'], data['G']
    E1, G1 = E.subs(p,1), G.subs(p,1)
    R1, D, J = data['R1'], data['D'], data['J']
    h = data['c_rational']

    def homogenize(f, degree):
        return S.Poly.from_dict({(degree-i-j, i, j): z
               for (i, j), z in S.Poly(f, q, v).terms()}, (a, q, v)).as_expr()

    R, Dh, Jh = data['R'], homogenize(D, 4), homogenize(J, 4)
    assert R == homogenize(R1,7)
    Q2 = 77*q*q+7080*q+536400
    P3 = 3*q**3+944*q*q+143600*q+4400000
    Ra, Rq = S.diff(R, a), S.diff(R, q)
    Da, Dq = S.diff(Dh, a), S.diff(Dh, q)
    infty = lambda f: S.expand(f.subs({a: 0, v: 1}))
    assert S.expand(infty(R)+147456*(q+188)**2*Q2*P3) == 0
    assert S.expand(infty(Dh)-6912*(q+100)*(q+188)*Q2) == 0
    assert S.gcd(Q2*P3*(q+188), S.diff(Q2*P3*(q+188), q)) == 1
    assert S.gcd(infty(Jh), Q2*P3*(q+188)) == 1
    assert S.gcd(infty(Dh), P3) == 1
    assert S.gcd(infty(Rq), Q2*P3) == 1

    # The point at q=-188 is smooth, tangent to a=0 to order two.
    pt = {a: 0, q: -188, v: 1}
    assert Ra.subs(pt) != 0 and S.diff(Rq, q).subs(pt) != 0
    assert Dq.subs(pt) != 0 and Jh.subs(pt) != 0

    # At either Q2-root, a is a uniformizer and D has a simple zero along R.
    transverse_D = infty(Da*Rq-Dq*Ra)
    assert S.gcd(Q2, transverse_D) == 1

    # h=c/p^3 = -4*v*J/(a*D) therefore has poles of orders 3,2,2,1,1,1.
    # It has no affine poles because E1 is monic in c up to the unit -119.
    pole_orders = [3, 2, 2, 1, 1, 1]
    assert sum(pole_orders) == 10

    # Four rational simple zeros, in addition to the six R6 points below.
    zero_points = [(S.Rational(5, 16), 0), (S.Rational(3, 4), 0),
                   (S.Integer(2), 0), (S.Integer(0), -S.Rational(1, 100))]
    expected_derivatives = [-3, -4, -S.Rational(48, 7), S.Rational(213200, 106607)]
    for (q0, v0), expected in zip(zero_points, expected_derivatives):
        point = {q: q0, v: v0}
        assert R1.subs(point) == 0 and D.subs(point) != 0
        assert (v*J).subs(point) == 0
        rq, rv = S.diff(R1, q).subs(point), S.diff(R1, v).subs(point)
        assert rq != 0
        # Differentiate h=-4vJ/D along q=q(v); the numerator vanishes at the point.
        deriv = S.factor(-4*(S.diff(v*J, v).subs(point)
                     -S.diff(v*J, q).subs(point)*rv/rq)/D.subs(point))
        assert deriv == expected

    R6 = (628800914718720*v**6-547850531307520*v**5-20300773984256*v**4
          -272770360576*v**3-1589883936*v*v-3356892*v+243)
    L6 = 118206581760*v**3+3063135040*v*v+25941392*v+71307
    J6 = 10*(100*v+1)*(4484183040*v**3+48383680*v*v-107632*v-1431)
    assert S.gcd(R6, S.diff(R6, v)*L6*v*(1+100*v)) == 1
    q6 = -J6/L6
    def reduce_at_six(f):
        numerator = S.fraction(S.cancel(f.subs(q, q6)))[0]
        return S.rem(numerator, R6, v)
    assert reduce_at_six(R1) == 0
    assert reduce_at_six(E1.subs(c, 0)) == reduce_at_six(G1.subs(c, 0)) == 0
    assert reduce_at_six(v*J) == 0
    assert S.gcd(R6, reduce_at_six(D)) == 1
    jac = S.det(S.Matrix([E1, G1]).jacobian([q, v])).subs(c, 0)
    assert S.gcd(R6, reduce_at_six(jac)) == 1
    assert S.gcd(R6, reduce_at_six(S.diff(R1, q))) == 1
    dh_numerator = S.diff(v*J, v)*S.diff(R1, q)-S.diff(v*J, q)*S.diff(R1, v)
    assert S.gcd(R6, reduce_at_six(dh_numerator)) == 1

    # This also checks the degree-ten c-map and all ten simple zeros.
    C = (c+4*p*v)**2+1600*v**3
    P = S.cancel(-S.Rational(60750, 7)*S.resultant(E, G, q)/C)
    P1 = P.subs(p, 1)
    assert S.degree(P1, v) == 10
    assert S.expand(P1.subs(c, 0)-256*v**3*(1+100*v)*R6) == 0
    zero_orders = [1]*10
    branch_points = sum(z % 3 != 0 for z in zero_orders+pole_orders)
    assert branch_points == 15
    base_genus = 9
    cover_genus = 3*base_genus-2+branch_points
    assert cover_genus == 40
    print(json.dumps({'status': 'PASS', 'degree_h': 10,
        'zero_orders': zero_orders, 'pole_orders': pole_orders,
        'kummer_degree': 3, 'branch_points': branch_points,
        'base_genus_input': base_genus, 'cover_genus': cover_genus,
        'scope': 'exact Kummer divisor; base genus proved independently'}, indent=2))


if __name__ == "__main__":
    main()
