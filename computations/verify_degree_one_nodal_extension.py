#!/usr/bin/env python3
"""Exact finite certificates for the degree-one nodal boundary (2026-11-29 / v0.25).

Run with Python 3 and SymPy.  The general incidence, reflexivity and divisor
proofs are in papers/sections/kuznetsov_degree_one_nodal_extension.tex; this file checks their
explicit witnesses and the full coefficient-map Jacobian.  It does not compute
the actual categorical shadow jet or determine its remaining coefficient s.
"""

import json
import sys
import sympy as S

x, u, y, t, h, q = S.symbols("x u y t h q")


def val(poly, variable):
    p = S.Poly(poly, variable)
    assert p.as_expr() != 0
    return min(e[0] for e, coefficient in p.terms() if coefficient != 0)


def ell_discriminant(a, b):
    return S.expand(4 * a**3 + 9 * b**2)


def candidate_values(a, b, point):
    aa = S.diff(a, x)
    aaa = S.diff(a, x, 2)
    h1 = (2 * y * S.diff(b, x, 2) - 2 * a * aaa - aa**2) / 8
    r1 = 4 * a * aaa - 3 * aa**2
    return tuple(S.simplify(z.subs(point)) for z in (h1, r1))


checks = {}

# A minor proves that the universal 12-by-4 map is generically injective.
a0 = x**4 + u**4
fields = [(x, 0), (u, 0), (0, x), (0, u)]
monomials = [x**4, x**3 * u, x * u**3, u**4]
minor = S.Matrix([
    [S.Poly(fx * S.diff(a0, x) + fu * S.diff(a0, u), x, u).coeff_monomial(m)
     for fx, fu in fields]
    for m in monomials
])
assert minor.det() == 256
checks["generic_injective_minor"] = 256

# Ordinary node and a transverse deformation of the surface discriminant.
an = x**4 + x**2 - 1
bn = x**6 + S.Rational(2, 3) + t
dn = ell_discriminant(an, bn)
assert S.expand(dn.subs(t, 0) - x**2 * (13*x**10 + 12*x**8 - 8*x**4 + 12)) == 0
assert S.gcd(dn.subs(t, 0), S.diff(dn, x).subs(t, 0)) == x
rn = S.factor(S.resultant(an, bn, x))
assert rn == (9*t**2 - 24*t - 29)**2 / 81
disc_n = S.discriminant(dn, x)
assert val(disc_n, t) == 1
assert S.rem(S.Poly(disc_n, t), S.Poly(rn**3, t)).is_zero
assert candidate_values(an, bn.subs(t, 0), {x: 0, y: 1}) == (S.Rational(1, 2), -8)
assert S.det(S.hessian(y**3 / 3 + an*y + bn, (x, y))).subs({x: 0, y: 1}) == 4
checks["node"] = {
    "gcd_Delta_Delta_prime": "x",
    "resultant_at_zero": "841/81",
    "double_discriminant_order": 1,
    "H1_node_value": "1/2",
    "R1_node_value": -8,
}

# A cusp fibre of a smooth surface: the extra resultant divisor has exponent 3.
ac = x**4 + x
bc = x**6 + 2*x + t
dc = ell_discriminant(ac, bc)
assert S.gcd(dc.subs(t, 0), S.diff(dc, x).subs(t, 0)) == x
assert S.gcd(ac, bc.subs(t, 0)) == x
assert S.diff(bc, x).subs(x, 0) == 2
rc = S.factor(S.resultant(ac, bc, x))
assert S.expand(rc - t*(t-1)*(t**2 + 4*t + 7)) == 0
disc_c = S.discriminant(dc, x)
assert val(disc_c, t) == 3
quotient_c, remainder_c = S.div(S.Poly(disc_c, t), S.Poly(rc**3, t))
assert remainder_c.is_zero
assert quotient_c.eval(0) != 0
checks["smooth_cusp_fibre"] = {
    "gcd_Delta_Delta_prime": "x",
    "resultant_order": val(rc, t),
    "double_discriminant_order": val(disc_c, t),
    "surface_discriminant_quotient_nonzero": True,
}

# A nodal point with the same nonzero normal component for every coefficient s.
ar = -S.Integer(1)
br = x**6 + x**2 + S.Rational(2, 3)
dr = ell_discriminant(ar, br)
assert S.expand(dr - 3*x**2*(x**4+1)*(3*x**6+3*x**2+4)) == 0
assert S.Poly(S.gcd(dr, S.diff(dr, x)), x).monic().as_expr() == x
assert candidate_values(ar, br, {x: 0, y: 1}) == (S.Rational(1, 2), 0)
checks["root_lattice_witness"] = {"H1_node_value": "1/2", "R1_node_value": 0}

# Full twelve-parameter nodal chart, including the moving position of the node.
c, lam = S.symbols("c lam")
av = S.symbols("a1:5")
bv = S.symbols("b2:7")
ag = -c**2*u**4 + sum(av[i-1]*x**i*u**(4-i) for i in range(1, 5))
bg = (2*c**3/3+t)*u**6-c*av[0]*x*u**5+sum(bv[i-2]*x**i*u**(6-i) for i in range(2, 7))
ag = S.Poly(S.expand(ag.subs(x, x+lam*u)), x, u)
bg = S.Poly(S.expand(bg.subs(x, x+lam*u)), x, u)
coords = ([ag.coeff_monomial(x**i*u**(4-i)) for i in range(1, 5)]
          + [bg.coeff_monomial(x**i*u**(6-i)) for i in range(2, 7)]
          + [ag.coeff_monomial(u**4), bg.coeff_monomial(u**6), bg.coeff_monomial(x*u**5)])
variables = list(av) + list(bv) + [c, t, lam]
jac = S.Matrix(coords).jacobian(variables).subs({lam: 0, t: 0})
hes = 4*c*(c*av[1]+bv[0])-av[0]**2
assert S.expand(jac.det() + hes) == 0
checks["generic_nodal_chart_jacobian"] = "-(4*c*(c*a2+b2)-a1**2)"

# Weighted degrees in Disc_12(4A^3+9B^2)=constant*Res(A,B)^3*D1.
assert 12*22 - 3*(4*6+6*4) == 120
assert 12*11 - 3*4*6 == 60
checks["surface_discriminant_weights"] = {"scale": 120, "determinant_exponent": 60}

# The root-cover obstruction is exact coefficient comparison, not numerics.
a, b = S.symbols("a b")
root_square = S.expand((q+h*a+h**2*b)**2)
assert root_square.coeff(h, 1) == 2*q*a
assert root_square.coeff(h, 2) == a*a+2*q*b
checks["root_cover_coefficients"] = {"h": "2*q*a", "h2": "a**2+2*q*b"}

print(json.dumps({"all_checks_passed": True,
                  "python_version": sys.version.split()[0],
                  "sympy_version": S.__version__,
                  "checks": checks}, ensure_ascii=False, indent=2))
