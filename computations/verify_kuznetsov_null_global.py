#!/usr/bin/env python3
"""Exact global irreducibility certificate for the d1 quadratic-null slice.

2026-11-30 / v0.29.
SymPy over QQ is used to reconstruct the coefficient equations and resultant.
Irreducibility is certified by a degree-ten specialization modulo 71 and the
Rabin criterion, rather than by trusting an unreported multivariate factor call.
No NC fourth-order value is computed here.
"""
import json
import sympy as S


def slice_data():
    p, q, v, c = S.symbols('p q v c')
    a4, a3 = v, c
    a2 = -8*p*p*v-S.Rational(7,2)*p*c-2*q*v-800*v*v
    b6 = (c+4*v*p)/60
    b5 = (2*a2+3*p*c+4*v*q)/40
    a1 = -240*c*v-S.Rational(2,3)*a2*p-c*q-20*p*b5-24*q*b6
    b4 = (3*a1+2*a2*p+3*c*q)/24
    a0 = -21*c*c-44*a2*v-(a1*p+2*a2*q)/4-4*p*b4-5*q*b5
    b3 = (4*a0+a1*p+2*a2*q)/12
    b2 = a1*q/4
    b1 = -(24*a0*v+18*a1*c+8*a2*a2+2*p*b2+3*q*b3)/5
    b0 = -(12*a0*c+8*a1*a2+p*b1+2*q*b2)/6
    E = S.expand(32*a1*v+28*a2*c+4*b2+3*p*b3+4*q*b4)
    G = S.expand(4*a0*a2+a1*a1+q*b1)
    return (p,q,v,c), (a0,a1,a2,a3,a4), (b0,b1,b2,b3,b4,b5,b6), E, G


def mod_power(a, n, modulus):
    ans = S.Poly(1,a.gens[0],modulus=a.get_modulus())
    while n:
        if n & 1:
            ans = (ans*a).rem(modulus)
        a = (a*a).rem(modulus)
        n //= 2
    return ans


def main():
    (p,q,v,c), aa, bb, E, G = slice_data()
    x,u=S.symbols('x u')
    A=sum(aa[i]*x**i*u**(4-i) for i in range(5))
    B=sum(bb[i]*x**i*u**(6-i) for i in range(7))
    V=lambda f:S.expand((p*x+q*u)*S.diff(f,x)+x*S.diff(f,u))
    first=S.Poly(V(A)-2*S.diff(B,x,2),x,u)
    second=S.Poly(V(B)+2*A*S.diff(A,x,2)+S.diff(A,x)**2,x,u)
    equations=[S.factor(first.coeff_monomial(x**i*u**(4-i))) for i in range(5)]
    equations += [S.factor(second.coeff_monomial(x**i*u**(6-i))) for i in range(7)]
    assert [i for i,e in enumerate(equations) if e!=0] == [5,8]
    assert S.expand(equations[5]-G)==0 and S.expand(equations[8]-E)==0

    def weighted(f):
        return {i+2*j+2*k+3*l for (i,j,k,l),a in S.Poly(f,p,q,v,c).terms()}
    assert weighted(E)=={7} and weighted(G)=={10}
    C=(c+4*p*v)**2+1600*v**3
    resultant=S.resultant(E,G,q)
    P=S.cancel(-S.Rational(60750,7)*resultant/C)
    assert S.denom(P)==1
    P=S.Poly(P,p,v,c)
    assert P.domain == S.ZZ
    assert len(P.terms())==47
    assert {i+2*j+3*k for (i,j,k),a in P.terms()}=={23}
    assert S.expand(resultant+S.Rational(7,60750)*C*P.as_expr())==0

    P0=S.Poly(P.as_expr().subs(c,1),p,v)
    assert (P0.degree(p),P0.degree(v))==(17,10)
    coefficients=S.Poly(P0.as_expr(),v)
    assert coefficients.LC()==16097303416799232000*p**3
    assert coefficients.nth(7).subs(p,0)==469779915063951360
    # These two coefficients are coprime in QQ[p].
    assert S.Poly(coefficients.LC(),p,domain=S.QQ).gcd(S.Poly(coefficients.nth(7),p,domain=S.QQ)).monic()==S.Poly(1,p,domain=S.QQ)
    specialization=S.Poly(P0.as_expr().subs(p,1),v)
    assert specialization.degree()==10
    f=S.Poly(specialization.as_expr(),v,modulus=71).monic()
    expected=v**10-14*v**9-32*v**8+15*v**7+21*v**6-32*v**5+26*v**3-16*v**2-31*v+26
    assert f==S.Poly(expected,v,modulus=71)
    variable=S.Poly(v,v,modulus=71)
    frobenius=variable
    rabin={}
    for n in range(1,11):
        frobenius=mod_power(frobenius,71,f)
        if n in (2,5):
            difference=frobenius-variable
            gcd=S.gcd(difference,f).monic()
            assert gcd==S.Poly(1,v,modulus=71)
            h,j,d=S.gcdex(difference,f)
            assert d==S.Poly(1,v,modulus=71)
            assert h*difference+j*f==S.Poly(1,v,modulus=71)
            rabin[n]={'gcd':1,'frobenius_remainder':[int(z)%71 for z in frobenius.all_coeffs()]}
    assert frobenius==variable

    subres=S.subresultants(E,G,q)
    assert [S.degree(h,q) for h in subres]==[3,2,1,0]
    linear=S.Poly(subres[-2],q)
    L,M=S.factor(linear.nth(1)),S.factor(linear.nth(0))
    assert weighted(L)=={14} and weighted(M)=={16}
    assert L!=0
    # Directly certify the c=1 chart; cone irreducibility alone would not do so.
    assert S.Poly(L.subs(c,1),p,v).degree(p)==8
    eq2=S.factor(S.Poly(E,q).nth(2))
    eq3=S.factor(S.Poly(G,q).nth(3))
    assert S.expand(eq2+S.Rational(8,15)*(3*c+2*p*v))==0
    assert S.expand(eq3+S.Rational(8,15)*v*(p*p+144*v))==0
    for leading in (eq2,eq3):
        specialized=S.Poly(leading.subs(c,1),p,v)
        assert not specialized.is_zero and specialized.degree(p)<17
    e=3*c+2*p*v
    assert S.expand(9*C-e*(e+20*p*v)-100*v*v*(p*p+144*v))==0
    assert C.subs({p:0,v:0,c:1})==1

    # The small resultant factor is a geometric boundary at u=0.
    y=S.symbols('y')
    root_sub={v:-y*y,c:40*y**3+4*p*y*y}
    assert S.expand(C.subs(root_sub,simultaneous=True))==0
    assert S.expand((aa[3]*y+bb[5]).subs(root_sub,simultaneous=True))==0
    assert S.expand(bb[6].subs(root_sub,simultaneous=True)-S.Rational(2,3)*y**3)==0

    # Trace-zero locus: the short orbit and one further orbit when c != 0.
    assert S.expand(E.subs(p,0)+S.Rational(8,5)*c*(q+100*v)*(q+188*v))==0
    assert S.expand(G.subs({p:0,q:-100*v})-56320*v*v*(c*c+1600*v**3))==0
    assert S.expand(G.subs({p:0,q:-188*v})-S.Rational(39424,5)*v*v*(23*c*c+29760*v**3))==0
    assert S.expand(P.as_expr().subs(p,0)-15785615425536*c**3*v**4*(23*c*c+29760*v**3))==0
    t=S.Rational(23,29760)
    trace_point={p:0,q:188*t,v:-t,c:t}
    assert E.subs(trace_point)==0 and G.subs(trace_point)==0
    trace_affine={**trace_point,u:1}
    trace_A=S.Poly(A.subs(trace_affine),x,domain=S.QQ)
    trace_B=S.Poly(B.subs(trace_affine),x,domain=S.QQ)
    trace_delta=4*trace_A**3+9*trace_B**2
    assert trace_delta.degree()==12 and trace_delta.LC()!=0
    assert trace_delta.gcd(trace_delta.diff()).degree()==0

    print(json.dumps({
        'status':'PASS','slice_equations':12,'residual_equations':['G','E'],
        'weights':{'p':1,'q':2,'v':2,'c':3},'equation_weights':[7,10],
        'resultant_identity':'Res_q(E,G)=-(7/60750)*C*P',
        'C':'(c+4*p*v)^2+1600*v^3','P_terms':47,'P_weight':23,
        'P_c1_partial_degrees':[17,10],
        'P_c1_v_leading_coefficient':'16097303416799232000*p^3',
        'P_c1_v7_coefficient_at_p0':'469779915063951360',
        'irreducibility_prime':71,'monic_specialization':str(f.as_expr()),
        'rabin_gcd_checks':rabin,'frobenius_10_is_variable':True,
        'subresultant_degrees':[3,2,1,0], 'linear_subresultant_weights':[14,16],
        'linear_subresultant_c1_p_degree':8,
        'projection_finite_on_C_nonzero':True,
        'trace_zero_extra_point':{'t':'23/29760','p':0,'q':'188*t','v':'-t','c':'t'},
        'trace_zero_delta_degree':12,'trace_zero_delta_squarefree':True,
        'trace_zero_delta_leading_coefficient':str(trace_delta.LC()),
        'scope':'exact global slice and irreducibility certificate; not a new NC quartic calculation'
    },indent=2))


if __name__=='__main__':main()
