#!/usr/bin/env python3
"""Exact mu4-character checks at the three trace-zero, c=0 null orbits.

2026-11-30 / v0.31. Python 3 and SymPy 1.14.
Checks the three conjugate surfaces simultaneously over QQ[t]/(P3), using
minors coprime to P3. This does not compute any actual NC fourth-order value.
"""
import itertools
import json
import sympy as s
from verify_kuznetsov_null_global import slice_data


def main():
    (p, q, v, c), aa, bb, E, G = slice_data()
    x, u, y, t = s.symbols('x u y t')
    P = 3*t**3 + 944*t**2 + 143600*t + 4400000
    point = {p: 0, q: t, v: 1, c: 0}
    A = s.expand(sum(a.subs(point)*x**i*u**(4-i) for i, a in enumerate(aa)))
    B = s.expand(sum(b.subs(point)*x**i*u**(6-i) for i, b in enumerate(bb)))
    assert s.expand(A-x**4+2*(t+400)*x**2*u**2-(t*t+688*t+35200)*u**4) == 0
    assert s.expand(B+40*x**5*u-(96*t+s.Rational(35200, 3))*x**3*u**3
                    +(344*t*t+77312*t+5964800)*x*u**5/5) == 0
    assert E.subs(point) == 0
    assert s.expand(G.subs(point)+s.Rational(128, 5)*P) == 0
    assert s.gcd(P, s.diff(P, t)) == 1
    # A cubic over F_17 is irreducible iff it has no F_17 root.
    assert all(P.subs(t, i) % 17 for i in range(17))
    for f in (A, B):
        assert s.expand(f.subs({x: s.I*x, u: -s.I*u}, simultaneous=True)-f) == 0

    mons = [x**i*u**(6-i) for i in range(7)] + [y*x**i*u**(4-i) for i in range(5)]
    chars = [-(-1)**i for i in range(7)] + [(-1)**i for i in range(5)]
    plus = [i for i, ch in enumerate(chars) if ch == 1]
    minus = [i for i, ch in enumerate(chars) if ch == -1]
    assert len(plus) == len(minus) == 6

    def vector(f):
        h = s.Poly(s.expand(f), x, u, y)
        return s.Matrix([s.rem(h.coeff_monomial(m), P, t) for m in mons])

    Fx, Fu = y*s.diff(A, x)+s.diff(B, x), y*s.diff(A, u)+s.diff(B, u)
    J = s.Matrix.hstack(*map(vector, (x*Fx, u*Fu, u*Fx, x*Fu)))
    Hxx = 2*y*s.diff(B, x, 2)-2*A*s.diff(A, x, 2)-s.diff(A, x)**2
    U = 4*y*s.diff(B, x, u)-4*A*s.diff(A, x, u)-2*s.diff(A, x)*s.diff(A, u)
    V = 2*y*s.diff(B, u, 2)-2*A*s.diff(A, u, 2)-s.diff(A, u)**2
    uv, vv = vector(U), vector(V)
    assert vector(Hxx) == vector(t*u*Fx+x*Fu)
    assert J.extract(minus, (0, 1)) == s.zeros(6, 2)
    assert J.extract(plus, (2, 3)) == s.zeros(6, 2)
    assert uv.extract(minus, (0,)) == s.zeros(6, 1)
    assert vv.extract(plus, (0,)) == s.zeros(6, 1)

    def unit_minor(M):
        r = M.cols
        for rows in itertools.combinations(range(M.rows), r):
            determinant = s.rem(M.extract(rows, range(r)).det(), P, t)
            if s.gcd(determinant, P) == 1:
                return {'rows': list(rows), 'determinant_mod_P3': str(determinant)}
        raise AssertionError('No full-column minor is a unit modulo P3')

    jp, jm = J.extract(plus, (0, 1)), J.extract(minus, (2, 3))
    certificates = {
        'Jacobian_plus_rank2': unit_minor(jp),
        'Jacobian_minus_rank2': unit_minor(jm),
        'Jacobian_plus_U_rank3': unit_minor(jp.row_join(uv.extract(plus, (0,)))),
        'Jacobian_minus_V_rank3': unit_minor(jm.row_join(vv.extract(minus, (0,))))
    }
    # The ambiguity covariant remains nonzero even after quotienting by U.
    C4 = y*(4*A*s.diff(A, x, 4)+2*s.diff(A, x)*s.diff(A, x, 3)
            -2*s.diff(A, x, 2)**2)
    cv = vector(C4)
    assert cv.extract(minus, (0,)) == s.zeros(6, 1)
    certificates['Jacobian_plus_U_C4_rank4'] = unit_minor(
        jp.row_join(uv.extract(plus, (0,))).row_join(cv.extract(plus, (0,))))
    C4I = y*(2*A*s.diff(A, x, 4)-2*s.diff(A, x)*s.diff(A, x, 3)
             +s.diff(A, x, 2)**2)
    assert s.expand(C4I-64*(t*t+716*t+66400)*y*u**4) == 0
    civ = vector(C4I)
    certificates['Jacobian_plus_U_C4I_rank4'] = unit_minor(
        jp.row_join(uv.extract(plus, (0,))).row_join(civ.extract(plus, (0,))))
    certificates['Jacobian_plus_U_C4_C4I_rank5'] = unit_minor(
        jp.row_join(uv.extract(plus, (0,))).row_join(cv.extract(plus, (0,)))
        .row_join(civ.extract(plus, (0,))))
    # Universal identity; unlike C4, this covariant vanishes on the short orbit.
    a = s.symbols('a0:5')
    dx, du = s.symbols('dx du')
    ag = sum(a[j]*x**j*u**(4-j) for j in range(5))
    dg = lambda f: dx*s.diff(f, x)+du*s.diff(f, u)
    I = 12*a[0]*a[4]-3*a[1]*a[3]+a[2]**2
    assert s.expand(2*ag*dg(dg(dg(dg(ag))))
                    -2*dg(ag)*dg(dg(dg(ag)))+dg(dg(ag))**2
                    -4*I*(dx*u-du*x)**4) == 0
    assert I.subs({a[0]: -21, a[1]: 0, a[2]: 0, a[3]: 1, a[4]: 0}) == 0
    print(json.dumps({
        'status': 'PASS', 'orbits': 3, 'P3': str(P),
        'P3_irreducibility_prime': 17,
        'source_characters': ['i', '-i'], 'target_character_dimensions': [4, 4],
        'mixed_image_character': 1, 'square_image_character': -1,
        'quartic_obstruction_dimension': 3, 'quartic_quotient_characters': [3, 3],
        'ambiguity_C4_nonzero_mod_J_and_U': True,
        'ambiguity_C4I_nonzero_mod_J_and_U': True,
        'ambiguity_C4_C4I_independent_mod_J_and_U': True,
        'C4I_vanishes_on_short_orbit': True,
        'unit_minor_certificates': certificates,
        'scope': 'exact coefficient and character checks; no actual NC quartic value'
    }, indent=2))


if __name__ == '__main__':
    main()
