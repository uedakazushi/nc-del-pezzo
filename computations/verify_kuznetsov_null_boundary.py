#!/usr/bin/env python3
"""Exact boundary classification for the degree-one quadratic-null incidence.

2026-11-30 / v0.29.  Python 3 and SymPy 1.14.
Checks the two r=0 orbits and the nine r!=0, K=0 geometric orbits.
No actual noncommutative fourth-order obstruction is evaluated here.
"""
import json
import sympy as s
from sympy.polys.agca.extensions import MonogenicFiniteExtension
from verify_kuznetsov_null_global import slice_data, mod_power

x, u, y, p, q, v, c = s.symbols('x u y p q v c')
Q = s.Rational


def chart():
    # Shared coefficient reconstruction; all syzygies are checked again below.
    _, aa, bb, E, G = slice_data()
    A = s.expand(sum(a*x**i*u**(4-i) for i, a in enumerate(aa)))
    B = s.expand(sum(b*x**i*u**(6-i) for i, b in enumerate(bb)))
    return A, B, E, G


def tensor_columns(A, B):
    Fx = s.diff(A, x)*y+s.diff(B, x)
    Fu = s.diff(A, u)*y+s.diff(B, u)
    J = [x*Fx, u*Fx, x*Fu, u*Fu]
    Hxx = 2*y*s.diff(B, x, 2)-2*A*s.diff(A, x, 2)-s.diff(A, x)**2
    Hxu = 4*y*s.diff(B, x, u)-4*A*s.diff(A, x, u)-2*s.diff(A, x)*s.diff(A, u)
    Huu = 2*y*s.diff(B, u, 2)-2*A*s.diff(A, u, 2)-s.diff(A, u)**2
    return J, [Hxx, Hxu, Huu]


mons = [x**i*u**(6-i) for i in range(7)] + [y*x**i*u**(4-i) for i in range(5)]


def vector(P):
    f = s.Poly(s.expand(P), x, u, y)
    return s.Matrix([f.coeff_monomial(m) for m in mons])


def eigenline_model(lam):
    if lam == -5:
        aa = [-s.Integer(14), s.Integer(21), -Q(21, 2), s.Integer(1), s.Integer(0)]
    else:
        assert lam == -9
        aa = [-Q(826453125, 3736177822), Q(275625, 215441), -Q(1575, 667), s.Integer(1), -Q(1, 100)]
    bb = [-(4*aa[0]*aa[2]+aa[1]**2)/(6*lam),
          -(12*aa[0]*aa[3]+8*aa[1]*aa[2])/(1+5*lam)]
    bb += [(i+(4-i)*lam)*aa[i]/(2*(i+2)*(i+1)) for i in range(5)]
    A = sum(z*x**i*u**(4-i) for i, z in enumerate(aa))
    B = sum(z*x**i*u**(6-i) for i, z in enumerate(bb))
    return A, B, aa, bb


# The classification's uppermost equations and the two smooth normal forms.
a4, a3, b6, b5, lam = s.symbols('a4 a3 b6 b5 lam')
topA = 4*p*a4-60*b6
topB = 6*p*b6+40*a4*a4
assert s.factor(topB.subs(b6, p*a4/15)) == Q(2, 5)*a4*(p*p+100*a4)
H = (lam-p)*a3-p*p*q/25
nextA = (3*p+lam)*a3+4*q*a4-40*b5
nextB = (5*p+lam)*b5+6*q*b6+60*a4*a3
subst = {a4: -p*p/100, b6: -p**3/1500,
         b5: ((3*p+lam)*a3-p*p*q/25)/40}
assert s.expand(40*nextB.subs(subst)-(lam+9*p)*H) == 0

aa_sym = s.symbols('a0:5')
bb_sym = s.symbols('b0:7')
rr, ss = s.symbols('r s')
Ag = sum(z*x**i*u**(4-i) for i, z in enumerate(aa_sym))
Bg = sum(z*x**i*u**(6-i) for i, z in enumerate(bb_sym))
Vg = lambda f: (p*x+q*u)*s.diff(f, x)+(rr*x+ss*u)*s.diff(f, u)
equations = []
for f, n in [(Vg(Ag)-2*s.diff(Bg, x, 2), 4),
             (Vg(Bg)+2*Ag*s.diff(Ag, x, 2)+s.diff(Ag, x)**2, 6)]:
    equations += [s.Poly(f, x, u).coeff_monomial(x**i*u**(n-i)) for i in range(n+1)]
Jfull = s.Matrix(equations).jacobian([*aa_sym, *bb_sym, p, q, rr, ss])
dr = s.zeros(1, 16)
dr[0, 14] = 1
eigen_reports = []
for sl in [-5, -9]:
    A, B, av, bv = eigenline_model(sl)
    V = lambda f: x*s.diff(f, x)+sl*u*s.diff(f, u)
    assert s.expand(V(A)-2*s.diff(B, x, 2)) == 0
    assert s.expand(V(B)+2*A*s.diff(A, x, 2)+s.diff(A, x)**2) == 0
    D = s.Poly((4*A**3+9*B**2).subs(u, 1), x)
    assert s.gcd(D, D.diff()).degree() == 0
    assert s.resultant(A.subs(u, 1), B.subs(u, 1), x) != 0
    y_inf = 0 if sl == -5 else -Q(1, 10)
    assert (s.diff(A, u)*y+s.diff(B, u)).subs({x: 1, u: 0, y: y_inf}) != 0
    JJ, HH = tensor_columns(A, B)
    M = s.Matrix.hstack(*map(vector, JJ))
    assert M.rank() == 4
    assert s.Matrix.hstack(M, vector(HH[0])).rank() == 4
    assert s.Matrix.hstack(M, vector(HH[1])).rank() == 5
    assert s.Matrix.hstack(M, *map(vector, HH)).rank() == 6
    point = {**dict(zip(aa_sym, av)), **dict(zip(bb_sym, bv)), p: 1, q: 0, rr: 0, ss: sl}
    MM = Jfull.subs(point)
    assert MM.rank() == 12 and MM.col_join(dr).rank() == 13
    eigen_reports.append({'slope': sl, 'jacobian_rank': 12, 'with_dr': 13,
                          'quadratic_rank': 2, 'affine_discriminant_degree': D.degree()})

A, B, E, G = chart()
Vchart = lambda f: (p*x+q*u)*s.diff(f, x)+x*s.diff(f, u)
assert s.expand(Vchart(A)-2*s.diff(B, x, 2)) == 0
assert s.expand(Vchart(B)+2*A*s.diff(A, x, 2)+s.diff(A, x)**2-G*u**6-E*x**3*u**3) == 0
E0, G0 = E.subs(c, 0), G.subs(c, 0)
assert A.subs({c: 0, v: 0}) == B.subs({c: 0, v: 0}) == 0
t = s.symbols('t')
P3 = 3*t**3+944*t**2+143600*t+4400000
assert s.expand(G0.subs({p: 0, v: 1, q: t})+Q(128, 5)*P3) == 0
assert s.gcd(P3, (8*t*t-15096*t-584000)*(9*t*t+1888*t+143600)) == 1
R6 = (628800914718720*v**6-547850531307520*v**5-20300773984256*v**4
      -272770360576*v**3-1589883936*v**2-3356892*v+243)
L = 118206581760*v**3+3063135040*v**2+25941392*v+71307
C = 10*(100*v+1)*(4484183040*v**3+48383680*v**2-107632*v-1431)
e = s.cancel(E0.subs(p, 1)/(-2*v/s.Integer(15)))
g = s.cancel(G0.subs(p, 1)/(8*v/s.Integer(45)))
assert s.expand(s.rem(g, e, q)+(L*q+C)/64) == 0
assert s.factor(s.resultant(e, g, q)) == 6300*(100*v+1)**2*R6
assert s.cancel(L*L*e.subs(q, -C/L)-403200*(100*v+1)**2*R6) == 0
assert s.gcd(R6, R6.diff(v)*L*v*(100*v+1)) == 1
assert s.factor(E0.subs({p: 1, v: -Q(1, 100)})) == q*(200*q-1)/18750
assert s.factor(G0.subs({p: 1, v: -Q(1, 100)})) == -q*q*(1650*q-17)/703125


def ff_rank(matrix, K):
    M = [r[:] for r in matrix]
    rank = 0
    for j in range(len(M[0])):
        k = next((i for i in range(rank, len(M)) if M[i][j] != K.zero), None)
        if k is None:
            continue
        M[rank], M[k] = M[k], M[rank]
        z = M[rank][j]
        M[rank] = [w/z for w in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][j] != K.zero:
                z = M[i][j]
                M[i] = [a-z*b for a, b in zip(M[i], M[rank])]
        rank += 1
    return rank


def ff_gcd_degree(f, g, K):
    # Ordinary Euclidean division in the verified finite field. SymPy's generic
    # PRS path for MonogenicFiniteExtension uses an unsuitable exact quotient.
    a, b = f.rep.to_list()[::-1], g.rep.to_list()[::-1]
    while b:
        z = a.copy()
        while z and len(z) >= len(b):
            sh, w = len(z)-len(b), z[-1]/b[-1]
            for j in range(len(b)):
                z[sh+j] -= w*b[j]
            while z and z[-1] == K.zero:
                z.pop()
        a, b = b, z
    return len(a)-1


def check_field_point(K, pv, qv, vv):
    def ev(f):
        ans = K.zero
        for (ip, iq, iv), cc in s.Poly(f, p, q, v).terms():
            ans += (K.convert(int(s.numer(cc)))/K.convert(int(s.denom(cc)))
                    * pv**ip*qv**iq*vv**iv)
        return ans
    def affine(f):
        ff = s.Poly(s.expand(f.subs({c: 0, u: 1})), x)
        return s.Poly.from_dict({m: ev(cc) for m, cc in ff.terms()}, (x,), domain=K)
    AA, BB = affine(A), affine(B)
    DD = 4*AA**3+9*BB**2
    assert DD.degree() == 12 and ff_gcd_degree(DD, DD.diff(), K) == 0
    assert vv != K.zero and pv*pv+K.convert(100)*vv != K.zero
    JJ, HH = tensor_columns(A, B)
    columns = [[ev(cc.subs(c, 0)) for cc in vector(f)] for f in JJ+HH]
    rows = list(map(list, zip(*columns)))
    assert ff_rank([r[:4] for r in rows], K) == 4
    assert ff_rank([r[:5] for r in rows], K) == 4
    assert ff_rank([r[:4]+[r[5]] for r in rows], K) == 5
    assert ff_rank(rows, K) == 6


roots31 = [j for j in range(31) if int(P3.subs(t, j)) % 31 == 0]
assert roots31 == [8, 10, 29]
for j in roots31:
    K = MonogenicFiniteExtension(s.Poly(t-j, t, modulus=31))
    check_field_point(K, K.zero, K.convert(j), K.one)
mod47 = s.Poly(R6, v, modulus=47).monic()
expected47 = v**6-5*v**5-19*v**4+20*v**3+7*v**2-3*v+15
assert mod47 == s.Poly(expected47, v, modulus=47)
var47 = s.Poly(v, v, modulus=47)
frob47 = var47
for i in range(1, 7):
    frob47 = mod_power(frob47, 47, mod47)
    if i in (2, 3):
        assert s.gcd(mod47, frob47-var47).degree() == 0
assert frob47 == var47
K = MonogenicFiniteExtension(mod47)
check_field_point(K, K.one, -K.convert(C)/K.convert(L), K.generator)

print(json.dumps({'status': 'PASS', 'r_zero_orbits': eigen_reports,
                  'K_zero_cubic': str(P3), 'K_zero_cubic_split_prime': 31,
                  'K_zero_cubic_residue_roots': roots31,
                  'K_zero_sextic_mod47': str(mod47.as_expr()),
                  'K_zero_geometric_orbits': 9, 'total_boundary_orbits': 11,
                  'all_boundary_quadratic_ranks': 2,
                  'scope': 'quadratic-null boundary; no new NC fourth-order value'},
                 indent=2))
