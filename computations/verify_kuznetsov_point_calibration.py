#!/usr/bin/env python3
"""Exact elliptic chart calculations for the intrinsic point model.

2026-11-30 / v0.32.  Rational polynomial/series arithmetic using SymPy.
This verifies geometric Poisson jets, the weighted-point Abel logarithm,
and a Hesse determinantal cokernel calculation.  It does not identify that
cokernel line bundle with the right-Ku gluing object, or compute an NC
quartic orbit coefficient.
"""
import json
import sympy as S


def truncate(f, variable, order):
    return S.series(f, variable, 0, order).removeO().expand()


def main():
    # On the formal cover t^2=-y/6, a=x/t and b=u/t.
    x, u, y, z, t, dx, du = S.symbols('x u y z t dx du')
    # {x,y}=dx*z, {u,y}=du*z, {x,u}=0 and dt/dy=-1/(12*t).
    tx = -dx*z/(12*t)
    tu = -du*z/(12*t)
    bracket = S.factor((-u*tx+x*tu)/t**3)
    expected = z*(dx*u-du*x)/(12*t**4)
    assert S.simplify(bracket-expected) == 0

    h, A, B = S.symbols('h A B')
    c = truncate(12*S.sqrt(1+A*h**4/12-B*h**6/72), h, 10)
    assert truncate(c*c-(144+12*A*h**4-2*B*h**6), h, 10) == 0
    log_point = S.integrate(truncate(12/c, h, 9), h)
    assert log_point == h-A*h**5/120+B*h**7/1008+A*A*h**9/3456

    r, s, k = S.symbols('r s k')
    X, Y, Z = S.symbols('X Y Z')
    F = X**3+Y**3+Z**3-3*k*X*Y*Z
    M = S.Matrix([[2*r*X, (s-1)*Z, (s+1)*Y],
                  [(s+1)*Z, 2*r*Y, (s-1)*X],
                  [(s-1)*Y, (s+1)*X, 2*r*Z]])
    relation = 4*r**3+s**3+3*s+3*k*r*(1-s*s)
    amplitude = 2*r*(1-s*s)
    assert S.expand(M.det()-amplitude*F-2*relation*X*Y*Z) == 0
    W0, W1, W2 = S.symbols('W0 W1 W2')
    v = S.Matrix([X, Y, Z])
    w = S.Matrix([W0, W1, W2])
    Mw = M.subs({X:W0, Y:W1, Z:W2})
    assert (M.T*w-Mw*v).applyfunc(S.expand) == S.zeros(3, 1)
    assert S.expand(Mw.det()-amplitude*F.subs({X:W0,Y:W1,Z:W2})
                    -2*relation*W0*W1*W2) == 0
    q = S.Matrix([2*r, s-1, s+1])
    assert S.expand(F.subs(dict(zip((X, Y, Z), q)))-2*relation) == 0
    assert (q.T*M.subs({X:0, Y:-1, Z:1})).applyfunc(S.expand) == S.zeros(1, 3)

    coefficients = S.symbols('c3 c5 c7')
    formal_s = -k*r+sum(cj*r**j for cj,j in zip(coefficients,(3,5,7)))
    rel_series = S.expand(relation.subs(s, formal_s))
    solved = {}
    for cj,j in zip(coefficients,(3,5,7)):
        solved[cj] = S.factor(S.solve(rel_series.coeff(r,j).subs(solved), cj)[0])
    formal_s = formal_s.subs(solved)
    assert truncate(relation.subs(s,formal_s),r,9) == 0
    hx = 2*r/(1+formal_s)
    hy = (formal_s-1)/(formal_s+1)
    eta = truncate(S.diff(hx,r)/(3*hy*hy-3*k*hx),r,7)
    log_three = S.integrate(3*eta,r)
    formal_h = truncate(amplitude.subs(s,formal_s),r,9)
    assert truncate(log_three-formal_h,r,5) == 0
    fifth = S.factor(S.expand(log_three-formal_h).coeff(r,5))
    assert S.simplify(fifth-S.Rational(2,5)*k*(k**3+8)) == 0
    assert truncate(log_three-formal_h-k*(k**3+8)*formal_h**5/80,r,7) == 0

    print(json.dumps({
        'status':'PASS', 'coefficient_ring':'QQ[A,B,kappa]',
        'weighted_chart_poisson':'{a,b}=(c/12)*(dx*b-du*a)',
        'weighted_abel_log':str(log_point),
        'hesse_relation':str(relation),
        'hesse_determinant_amplitude':str(amplitude),
        'hesse_cokernel_point':['2*r','s-1','s+1'],
        'hesse_s_jet':str(formal_s),
        'hesse_log_difference_degree5':str(k*(k**3+8)/80),
        'geometric_cubic_log_correction':0,
        'actual_right_ku_cokernel_identification_verified':False,
        'actual_nc_quartic_value_computed':False,
    },indent=2))


if __name__ == '__main__':
    main()
