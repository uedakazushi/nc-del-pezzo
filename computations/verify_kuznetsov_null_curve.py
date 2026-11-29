#!/usr/bin/env python3
"""Exact normalization/conductor certificate for the null-moduli plane septic.

2026-11-30 / v0.30.
The septic and its birational inverse are reconstructed from slice_data().
Irreducibility, all singular points, and the weighted normalization are checked
over QQ; no Singular installation is required.
"""
import json
import sympy as S
from verify_kuznetsov_null_global import slice_data, mod_power


def normalization_polynomials(q, v):
    K = (13824*q*q - 10119168*q*v - 661862400*v*v
         - 542748*q - 5598560*v + 321865)
    T = (11726878408704*q*v*v + 717850159349760*v**3
         + 837468223488*q*v + 24633781671936*v*v
         + 15163945260*q - 168699598880*v - 9132098981)
    A = 2*(306561024*q**3 + 688724508672*q*q*v
         + 18947181312*q*q - 509091267870720*q*v*v
         - 42713835402240*q*v - 866717728095*q
         - 61668960082329600*v**3 - 2581377883315200*v*v
         - 10585290798200*v + 439384058200)
    B = 25*(138240*q*q - 792576*q*v - 1642848*q
         - 4986132480*v*v - 111068800*v + 529595)
    C = 125*(6*q - 80*v - 5)
    return K, T, A, B, C


def septic_data():
    """Reconstruct the septic and the rational c-coordinate from E and G.

    Return a dict with parameters (p,q,v,c), homogeneous variables (a,q,v),
    the homogeneous septic R, its a=1 slice R1, E and G, and quartics D,J.
    On R1=0 the inverse coordinate is c=-4*v*J/D.
    """
    (p,q,v,c), aa, bb, E,G = slice_data()
    boundary = p*v*(p*p+144*v)*((q+100*v)**2+100*p*p*v)
    resultant = S.resultant(E,G,c)
    raw_R = S.cancel(-S.Rational(202500,7)*resultant/boundary)
    assert S.denom(raw_R) == 1
    raw_poly = S.Poly(raw_R,p,q,v)
    assert raw_poly.domain == S.ZZ and len(raw_poly.terms()) == 36
    assert all(i % 2 == 0 and i+2*j+2*k == 14
               for (i,j,k), coefficient in raw_poly.terms())
    assert S.expand(resultant+S.Rational(7,202500)*boundary*raw_R) == 0
    a = S.symbols('a')
    R = S.Poly.from_dict({(i//2,j,k): coefficient
          for (i,j,k), coefficient in raw_poly.terms()},(a,q,v)).as_expr()
    assert S.Poly(R,a,q,v).total_degree() == 7
    R1 = R.subs(a,1)
    E1,G1 = E.subs(p,1),G.subs(p,1)
    assert S.Poly(E1,c).nth(2) == -119
    sub = S.subresultants(E1,G1,c)
    assert [S.degree(f,c) for f in sub] == [3,2,1,0]
    linear = S.Poly(sub[-2],c)
    D = S.cancel(-S.Rational(2700,7)*linear.nth(1))
    J = S.cancel(-S.Rational(675,7)*linear.nth(0)/v)
    assert S.denom(D) == S.denom(J) == 1
    assert [S.Poly(f,q,v).total_degree() for f in (D,J)] == [4,4]
    assert S.expand(linear.as_expr()+S.Rational(7,2700)*(D*c+4*v*J)) == 0
    h = -4*v*J/D
    assert S.rem(D,R1,q,v) != 0
    excluded_numerator = S.fraction(S.cancel((h+4*v)**2+1600*v**3))[0]
    assert S.rem(excluded_numerator,R1,q,v) != 0
    for relation in (E1,G1):
        numerator = S.fraction(S.cancel(relation.subs(c,h)))[0]
        assert S.rem(numerator,R1,q,v) == 0
    return {'parameters': (p,q,v,c), 'homogeneous_variables': (a,q,v),
            'R': R, 'R1': R1, 'E': E, 'G': G, 'D': D, 'J': J,
            'c_rational': h}


def main():
    data = septic_data()
    p,q,v,c = data['parameters']
    R = data['R1']
    # Constant leading coefficient makes the degree-seven specialization a
    # certificate of QQ-irreducibility. Rabin needs only n/7=1 and n=7.
    assert S.Poly(R,v).LC().is_Integer
    f = S.Poly(R.subs(q,1),v,modulus=17).monic()
    assert f == S.Poly(v**7+7*v**6-8*v**5-8*v**4+7*v-8,v,modulus=17)
    variable = S.Poly(v,v,modulus=17)
    frobenius = variable
    for n in range(1,8):
        frobenius = mod_power(frobenius,17,f)
        if n == 1:
            assert S.gcd(frobenius-variable,f).degree() == 0
    assert frobenius == variable
    point = {q:2,v:0}
    assert R.subs(point) == 0
    assert S.diff(R,q).subs(point) == -2677506300
    assert S.diff(R,v).subs(point) == -1000622354400
    # A QQ-smooth rational point on a QQ-irreducible curve forces geometric
    # irreducibility: otherwise it belongs to all conjugate components.
    K,T,A,B,C = normalization_polynomials(q,v)
    scale = 3439853568  # 2^19 * 3^8
    assert S.expand(A*K*K + B*K*T + C*T*T + scale*R) == 0
    assert [S.Poly(f,q,v).total_degree() for f in (K,T,A,B,C)] == [2,3,3,2,1]

    node_gb = S.groebner([K,T],q,v,order='grevlex')
    assert all(node_gb.reduce(f)[1] == 0 for f in (R,S.diff(R,q),S.diff(R,v)))
    H6 = S.Poly(S.resultant(K,T,q),v).primitive()[1]
    assert H6.degree() == 6
    assert S.gcd(H6,H6.diff()).degree() == 0
    assert S.groebner([K,T,C],q,v,order='grevlex') == S.groebner([1],q,v,order='grevlex')
    delta = S.expand(B*B - 4*A*C)
    assert S.groebner([K,T,delta],q,v,order='grevlex') == S.groebner([1],q,v,order='grevlex')
    jac_kt = S.diff(K,q)*S.diff(T,v)-S.diff(K,v)*S.diff(T,q)
    assert S.groebner([K,T,jac_kt],q,v,order='grevlex') == S.groebner([1],q,v,order='grevlex')
    curve_jac = S.groebner([R,S.diff(R,q),S.diff(R,v)],q,v,order='grevlex')
    assert curve_jac == node_gb

    a,z,t = S.symbols('a z t')
    homogenize = lambda f: S.Poly(f,q,v).homogenize(a).as_expr()
    Kh,Th,Ah,Bh,Ch = map(homogenize,(K,T,A,B,C))
    Rh = homogenize(R)
    assert S.resultant(Kh.subs({a:0,v:1}),Th.subs({a:0,v:1}),q) != 0
    assert Kh.subs({a:0,v:0,q:1}) != 0
    assert S.det(S.hessian(Kh,(a,q,v))) != 0
    assert Rh.subs({a:0,v:0,q:1}) != 0
    f_inf = S.Poly(Rh.subs({a:0,v:1}),q)
    da_inf = S.Poly(S.diff(Rh,a).subs({a:0,v:1}),q)
    dq_inf = S.Poly(S.diff(Rh,q).subs({a:0,v:1}),q)
    assert S.gcd(S.gcd(f_inf,da_inf),dq_inf).degree() == 0

    # The projective normalization in P(1,1,1,2) has these equations.
    f1 = Kh*z-Ch*Th
    f2 = Th*z+Ah*Kh+Bh*Th
    f3 = z*z+Bh*z+Ah*Ch
    assert S.expand(Kh*f3-(z+Bh)*f1-Ch*f2) == 0
    assert S.expand(Th*f3+Ah*f1-z*f2) == 0
    matrix = S.Matrix([[-z-Bh,Ah],[-Ch,-z],[Kh,Th]])
    assert S.expand(matrix[:2,:].det()-f3) == 0
    assert S.expand(matrix.extract([0,2],[0,1]).det()+f2) == 0
    assert S.expand(matrix[1:,:].det()-f1) == 0
    H = (1-2*t**4-t**5+t**6+t**7)/((1-t)**3*(1-t*t))
    Q = 1+t+2*t*t+2*t**3+t**4
    assert S.cancel(H-Q/(1-t)**2) == 0
    assert Q.subs(t,1) == 7
    assert S.diff(Q,t).subs(t,1) == 15
    # For n >> 0: dim B_n = Q(1)(n+1)-Q'(1) = 7n-8.
    # Arithmetic genus is therefore 9; smoothness gives geometric genus 9.
    difference = H-(1-t**7)/(1-t)**3
    assert S.cancel(difference-t*t*(1-t*t)*(1-t**3)/(1-t)**3) == 0

    line = 6*q-80*v-5
    conic_intersection = S.Poly(S.resultant(K,line,q),v)
    assert conic_intersection.degree() == 2
    assert S.gcd(conic_intersection,conic_intersection.diff()).degree() == 0
    assert S.gcd(conic_intersection,H6).degree() == 0
    print(json.dumps({'status': 'PASS', 'septic_terms': 36,
           'absolute_irreducibility': 'mod17 Rabin + smooth QQ point',
           'normalization_weighted_degrees': [1,1,1,2],
           'relations': [4,4,5], 'syzygies': [6,7],
           'node_conductor_length': 6, 'normalization_genus': 9,
           'full_jacobian_equality_checked': True}, indent=2))


if __name__ == '__main__':
    main()
