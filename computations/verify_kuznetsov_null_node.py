#!/usr/bin/env python3
"""Exact certificate for the local quadratic-null incidence at the short d1 pair.

SymPy is used over QQ. This checks coefficient identities and the transverse
quadratic form; it does not compute the actual fourth-order NC obstruction.
"""
import json
import sympy as S


def main():
    x, u = S.symbols('x u')
    aa = S.symbols('a0:5')
    bb = S.symbols('b0:7')
    p, q, r, s = S.symbols('p q r s')
    variables = (*aa, *bb, p, q, r, s)
    A = sum(aa[i]*x**i*u**(4-i) for i in range(5))
    B = sum(bb[i]*x**i*u**(6-i) for i in range(7))
    V = lambda f: S.expand((p*x+q*u)*S.diff(f, x)+(r*x+s*u)*S.diff(f, u))
    first = S.Poly(V(A)-2*S.diff(B, x, 2), x, u)
    second = S.Poly(V(B)+2*A*S.diff(A, x, 2)+S.diff(A, x)**2, x, u)
    equations = [first.coeff_monomial(x**i*u**(4-i)) for i in range(5)]
    equations += [second.coeff_monomial(x**i*u**(6-i)) for i in range(7)]
    point = [-21, 0, 0, 1, 0, 42, 0, 0, -7, 0, 0, S.Rational(1,60), 0, 0, 1, 0]
    base = dict(zip(variables, point))
    assert all(e.subs(base) == 0 for e in equations)
    jac = S.Matrix(equations).jacobian(variables).subs(base)
    assert jac.rank() == 11
    rows = list(jac.T.rref()[1])
    cols = list(jac[rows, :].rref()[1])
    minor = S.factor(jac.extract(rows, cols).det())
    assert minor != 0

    # The group action is pullback by M, with N -> alpha^2 M^-1 N M.
    alpha, beta, gamma = S.symbols('alpha beta gamma', nonzero=True)
    M = S.Matrix([[alpha, beta], [0, gamma]])
    N0 = S.Matrix([[0, 0], [1, 0]])
    transport = S.simplify(alpha**2*M.inv()*N0*M)
    orbit = S.Matrix([transport[1,0], transport[1,1], alpha**3*gamma])
    orbit_jac = orbit.jacobian([alpha, beta, gamma]).subs({alpha:1,beta:0,gamma:1})
    assert orbit_jac.det() == 6
    # Direct normalization, valid on r*(r*a3-4*s*a4) != 0 after a sixth root.
    N = S.Matrix([[p,q],[r,s]])
    Mn = S.Matrix([[alpha,-alpha**3*s],[0,alpha**3*r]])
    Nn = S.simplify(alpha**2*Mn.inv()*N*Mn)
    assert S.cancel(Nn[1,0]-1) == 0 and S.cancel(Nn[1,1]) == 0
    transformed_A = S.Poly(A.subs({x:alpha*x-alpha**3*s*u,u:alpha**3*r*u},simultaneous=True),x,u)
    assert S.expand(transformed_A.coeff_monomial(x**3*u)-alpha**6*(r*aa[3]-4*s*aa[4])) == 0

    # Exact polynomial slice r=1, s=0, a3=1. All divisions are constants.
    v = S.symbols('v')
    a4, a3 = v, S.Integer(1)
    a2 = -8*p*p*v-S.Rational(7,2)*p-2*q*v-800*v*v
    b6 = (1+4*v*p)/60
    b5 = (2*a2+3*p+4*v*q)/40
    a1 = -240*v-S.Rational(2,3)*a2*p-q-20*p*b5-24*q*b6
    b4 = (3*a1+2*a2*p+3*q)/24
    a0 = -21-44*a2*v-(a1*p+2*a2*q)/4-4*p*b4-5*q*b5
    b3 = (4*a0+a1*p+2*a2*q)/12
    b2 = a1*q/4
    b1 = -(24*a0*v+18*a1+8*a2*a2+2*p*b2+3*q*b3)/5
    b0 = -(12*a0+8*a1*a2+p*b1+2*q*b2)/6
    Avals, Bvals = (a0,a1,a2,a3,a4), (b0,b1,b2,b3,b4,b5,b6)
    subs = dict(zip(aa, Avals)) | dict(zip(bb, Bvals)) | {r:1,s:0}
    residuals = [S.factor(e.subs(subs, simultaneous=True)) for e in equations]
    active = [i for i, e in enumerate(residuals) if e != 0]
    assert active == [5, 8]
    G, E = residuals[5], residuals[8]
    assert S.diff(E,p).subs({v:0,q:0,p:0}) == -119
    t = S.symbols('t')
    Et = S.Poly(S.expand(E.subs({v:t*v,q:t*q,p:t*p})),t)
    Gt = S.Poly(S.expand(G.subs({v:t*v,q:t*q,p:t*p})),t)
    E1, E2 = Et.nth(1), Et.nth(2)
    G1, G2 = Gt.nth(1), Gt.nth(2)
    assert E1 == -119*p
    assert S.expand(E2+S.Rational(8,5)*(q+100*v)*(q+188*v)) == 0
    p2 = -S.Rational(8,595)*(q+100*v)*(q+188*v)
    quad = S.factor(G1.subs(p,p2)+G2.subs(p,0))
    expected = S.Rational(8,85)*(536400*v*v+7080*v*q+77*q*q)
    assert S.expand(quad-expected) == 0
    form = S.Rational(85,8)*quad
    discriminant = S.discriminant(form,q)
    assert S.expand(discriminant + 720**2*222*v*v) == 0
    hess_det = S.hessian(form,(v,q)).det()
    assert hess_det == 115084800
    assert S.hessian(form,(v,q))[0,0] > 0

    # Stabilizer mu_3: (v,q,p) -> (zeta*v,zeta*q,zeta^2*p).
    # Check the character by reducing the exponent modulo 3, no numeric roots.
    def character(f, weight):
        return all((i+j+2*k-weight)%3 == 0 for (i,j,k), c in S.Poly(f,v,q,p).terms())
    assert character(E,2) and character(G,2)
    assert [character(c,w) for c,w in zip(Avals,(0,1,2,0,1))] == [True]*5
    assert [character(c,w) for c,w in zip(Bvals,(0,1,2,0,1,2,0))] == [True]*7
    sn, tn = 77*q+3540*v, 360*v
    assert S.expand(sn*sn+222*tn*tn-77*form) == 0

    # Two algebraic branch charts over Q(sqrt(-222)).
    k, ell = S.symbols('k ell')
    Et = S.cancel(E.subs({q:k*v,p:ell*v*v},simultaneous=True)/v**2)
    Gt = S.cancel(G.subs({q:k*v,p:ell*v*v},simultaneous=True)/v**2)
    assert S.denom(Et).free_symbols == set() and S.denom(Gt).free_symbols == set()
    e0, g0 = S.expand(Et).subs(v,0), S.expand(Gt).subs(v,0)
    ell0 = -S.Rational(8,595)*(k+100)*(k+188)
    assert S.expand(e0.subs(ell,ell0)) == 0
    assert S.expand(g0.subs(ell,ell0)-S.Rational(8,85)*(77*k*k+7080*k+536400)) == 0
    branchdet = S.factor(S.Matrix([e0,g0]).jacobian((ell,k)).det())
    assert S.expand(branchdet+S.Rational(112,5)*(77*k+3540)) == 0
    branch_roots = [(-3540+sign*360*S.sqrt(-222))/77 for sign in (1,-1)]
    assert all(S.simplify(77*a*a+7080*a+536400) == 0 for a in branch_roots)
    assert all(S.simplify(branchdet.subs(k,a)) != 0 for a in branch_roots)

    print(json.dumps({
        'status':'PASS', 'incidence_variables':16, 'coefficient_equations':12,
        'jacobian_rank':11, 'jacobian_minor_rows':rows,
        'jacobian_minor_cols':cols, 'jacobian_minor':str(minor),
        'orbit_slice_determinant':6, 'exact_slice_active_equations':active,
        'implicit_derivative':-119,
        'slice_quadratic':'(8/85)*(536400*v^2+7080*v*q+77*q^2)',
        'quadratic_discriminant':'720^2*(-222)', 'hessian_determinant':115084800,
        'rational_splitting_field':'Q(sqrt(-222))',
        'mu3_weights':{'v':1,'q':1,'p':2},
        'exact_gauge_open':'r*(r*a3-4*s*a4) != 0',
        'algebraic_branch_jacobian':'-(112/5)*(77*k+3540)',
        'coarse_node':'W^2+222*U^2',
        'scope':'local quadratic-null incidence; no new NC fourth computation'
    },ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
