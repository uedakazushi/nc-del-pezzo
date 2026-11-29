#!/usr/bin/env python3
"""Compute the Ku-fixed surface orbit product and its quadratic shadow class.

2026-11-29 / v0.25. Exact Q[h]/(h^3) and F_p[h]/(h^3) modes.
The rational mode uses python-flint; finite-field mode uses the standard library.
The input is the v0.24 Koszul inverse-dualizing complex. This script does not
infer characteristic-zero statements from finite-field output.

Rational calibration example (all arithmetic is exact):
    python computations/verify_kuznetsov_orbit_shadow.py --r 8 \
        --configuration moment --rational --no-chain-check --output result.json

The optional --no-chain-check skips the expanded chain-map checks, not the
orbit products, relation-kernel checks, or Jacobian-class checks.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import time
import argparse
import json

from verify_kuznetsov_orbit_compute import (
    OrbitModel, Jets, configuration, evaluation, EXP, nullspace, sparse_rank, inverse)
from extract_shadow_jet import exponents
from verify_surface_kuznetsov import general_position


class RationalJets(Jets):
    def __init__(self):
        super().__init__(None)
        from flint import fmpq
        self.fmpq = fmpq

    def c(self, x):
        if isinstance(x, self.fmpq):return x
        x=Fraction(x)
        return self.fmpq(x.numerator,x.denominator)

    def inv(self, a):
        v=self.fmpq(1)/a[0]
        return (v,-a[1]*v*v,a[1]*a[1]*v*v*v-a[2]*v*v)


class ProjectiveComplex:
    """A right-module basis f has vertex v and spans the right projective vA.

    A differential coefficient (g,a) means d(f) contains g*a, where a
    is a path from vertex(g) to vertex(f).  Algebra paths use travel order.
    """
    def __init__(self, model, terms, differential):
        self.model = model
        self.R = model.ring
        self.terms = dict(terms)  # id -> (cohomological degree, vertex)
        self.original_terms = dict(terms)
        self.d = {i: dict(differential.get(i, {})) for i in terms}
        self.inc = defaultdict(set)
        for s, col in self.d.items():
            for t, a in col:
                self.inc[t].add((s, a))
        self.records = []
        self.projection_cache = {}
        self.inclusion_cache = {}

    def add(self, s, t, a, c):
        if c == self.R.zero:
            return
        col = self.d[s]
        k = (t, a)
        v = self.R.add(col.get(k, self.R.zero), c)
        if v == self.R.zero:
            col.pop(k, None)
            self.inc[t].discard((s, a))
        else:
            col[k] = v
            self.inc[t].add((s, a))

    def remove_column(self, s):
        for t, a in tuple(self.d[s]):
            self.inc[t].discard((s, a))
        del self.d[s]

    def cancel(self, a, b, u):
        R = self.R
        iu = R.inv(u)
        va = self.terms[a][1]
        assert self.terms[b] == (self.terms[a][0]+1, va)
        # Projection sends b to -sum C_y*u^{-1}*y and a to zero.
        replacement = {(y, p): R.neg(R.mul(c, iu))
                       for (y, p), c in self.d[a].items() if y != b}
        # Inclusion sends a surviving x to x-a*u^{-1}*B_x.
        incoming = {}
        for x, p in tuple(self.inc[b]):
            if x != a:
                incoming[x, p] = R.neg(R.mul(iu, self.d[x][b, p]))
        self.records.append((a, b, replacement, incoming))
        for (x, p), minus_iub in incoming.items():
            for (y, q), c in tuple(self.d[a].items()):
                if y == b:
                    continue
                for qp, v in self.model.mult(q, p):
                    self.add(x, y, qp, R.mul(c, R.mul(minus_iub, v)))
        # All remaining arrows incident to the contractible pair disappear.
        for t in (a, b):
            for s, p in tuple(self.inc[t]):
                self.d[s].pop((t, p), None)
            self.inc.pop(t, None)
        self.remove_column(a)
        self.remove_column(b)
        del self.terms[a], self.terms[b]

    def minimize(self):
        last_notice=time.time()
        while True:
            candidates = []
            for a, col in self.d.items():
                v = self.terms[a][1]
                for (b, p), u in col.items():
                    if p == ('e', v) and u[0]:
                        markowitz=len(col)*len(self.inc[b])
                        if self.R.p:
                            score=(markowitz,)
                        else:
                            c=u[0]
                            height=(abs(int(c.numerator)).bit_length()+
                                    int(c.denominator).bit_length())
                            score=(0 if c in (1,-1) else 1,height,markowitz)
                        candidates.append((score, a, b, u))
            if not candidates:
                break
            _, a, b, u = min(candidates)
            self.cancel(a, b, u)
            if not self.R.p and time.time()-last_notice>20:
                print(json.dumps({'rational_cancellations':len(self.records),
                                  'remaining_projectives':len(self.terms)}),flush=True)
                last_notice=time.time()
        return self

    def vector_add(self, out, k, c):
        if c == self.R.zero:
            return
        v = self.R.add(out.get(k, self.R.zero), c)
        if v == self.R.zero:
            out.pop(k, None)
        else:
            out[k] = v

    def project(self, vector):
        out = dict(vector)
        for a, b, replacement, _ in self.records:
            touched = [(k, c) for k, c in out.items() if k[0] in (a, b)]
            for (x, p), c in touched:
                del out[x, p]
                if x == b:
                    for (y, q), d in replacement.items():
                        for qp, e in self.model.mult(q, p):
                            self.vector_add(out, (y, qp), self.R.mul(c, self.R.mul(d, e)))
        return out

    def project_basis(self, i):
        if i not in self.projection_cache:
            self.projection_cache[i] = self.project({(i, ('e', self.original_terms[i][1])): self.R.one})
        return self.projection_cache[i]

    def lift(self, vector):
        out = dict(vector)
        for a, b, _, incoming in reversed(self.records):
            by_x = defaultdict(list)
            for (x, p), c in incoming.items():
                by_x[x].append((p, c))
            added = {}
            for (x, q), d in tuple(out.items()):
                for p, c in by_x.get(x, ()):
                    for pq, e in self.model.mult(p, q):
                        self.vector_add(added, (a, pq), self.R.mul(c, self.R.mul(d, e)))
            for k, c in added.items():
                self.vector_add(out, k, c)
        return out

    def lift_basis(self, i):
        if i not in self.inclusion_cache:
            self.inclusion_cache[i] = self.lift({(i, ('e', self.terms[i][1])): self.R.one})
        return self.inclusion_cache[i]

    def apply(self, vector, differential=None):
        out = {}
        for (s, p), c in vector.items():
            for (t, q), d in (self.d if differential is None else differential)[s].items():
                for qp, e in self.model.mult(q, p):
                    self.vector_add(out, (t, qp), self.R.mul(c, self.R.mul(d, e)))
        return out

    def check(self):
        for i in self.terms:
            assert not self.apply(self.d[i]), ('d2', i)
        for i in self.terms:
            assert self.project(self.lift_basis(i)) == {(i, ('e', self.terms[i][1])): self.R.one}


class OrbitTower:
    def __init__(self, r=7, prime=1000003, gluing_scale=Fraction(1), points=None):
        self.prime = prime
        self.points = configuration()[:r] if points is None else list(points)
        assert len(self.points)==r
        self.basis = nullspace([evaluation(p, EXP) for p in self.points])
        self.gluing_scale=Fraction(gluing_scale)
        self.q=[self.gluing_scale*c for c in self.basis[0]]
        self.model = OrbitModel(self.points, self.q, Jets(prime) if prime else RationalJets())
        self.R = self.model.ring
        self.complexes = [ProjectiveComplex(self.model, {0: (0,0)}, {})]
        self.tensor_keys = [None]
        self.tensor_ids = [None]
        self.template = defaultdict(list)
        for v in range(r+3):
            for g in self.model.gens:
                for a in self.model.paths[v, self.model.gs[g]]:
                    self.template[v].append((a,g))

    def build_next(self, check=True):
        old = self.complexes[-1]
        M, R = self.model, self.R
        keys, terms = [], {}
        for f, (d, v) in old.terms.items():
            for a, g in self.template[v]:
                k = len(keys)
                keys.append((f, a, g))
                terms[k] = (d+M.gdeg[g], M.gt[g])
        ids = {k: i for i,k in enumerate(keys)}
        new = ProjectiveComplex(M, terms, {})
        for s, (f,a,g) in enumerate(keys):
            # Differential on the old projective complex.
            for (t,b), c in old.d[f].items():
                for ba, e in M.mult(b,a):
                    new.add(s, ids[t,ba,g], ('e',M.gt[g]), R.mul(c,e))
            # Differential on the new inverse-dualizing factor.
            sign = -1 if old.terms[f][0] % 2 else 1
            for c,l,ng,p in M.dg[g]:
                for al,e in M.mult(a,l):
                    ce = R.mul(c,e)
                    if sign<0:ce=R.neg(ce)
                    new.add(s,ids[f,al,ng],p,ce)
        raw = {i: dict(c) for i,c in new.d.items()}
        if check:
            for i in terms:
                assert not new.apply(raw[i], raw), ('raw d2', len(self.complexes), i)
        raw_count, raw_edges = len(terms), sum(map(len, new.d.values()))
        started = time.time()
        new.minimize()
        if check:
            new.check()
            for i in new.terms:
                lhs = new.apply(new.lift_basis(i), raw)
                rhs = new.lift(new.d[i])
                assert lhs==rhs, ('inclusion chain map',len(self.complexes),i)
        self.complexes.append(new)
        self.tensor_keys.append(keys)
        self.tensor_ids.append(ids)
        m = len(self.complexes)-1
        counts = defaultdict(int)
        for degree,v in new.terms.values():counts[degree,v]+=1
        corner = {degree:n for (degree,v),n in counts.items() if v==0}
        expected = 1+(9-M.r)*m*(m+1)//2
        assert corner=={0:expected}, (m,corner,expected)
        print(json.dumps({'m':m,'raw_projectives':raw_count,'raw_edges':raw_edges,
                          'minimal_projectives':len(new.terms),
                          'minimal_edges':sum(map(len,new.d.values())),
                          'corner_H0':expected,'cancellations':len(new.records),
                          'seconds':round(time.time()-started,3)}),flush=True)
        return new

    def build(self, upto, check=True):
        while len(self.complexes)<=upto:self.build_next(check)

    def classical(self):
        """Specialize all existing contractions at h=0 without changing bases."""
        out=object.__new__(OrbitTower)
        out.__dict__.update(self.__dict__)
        out.model=OrbitModel(self.points,[Fraction(0)]*len(EXP),
                            Jets(self.prime) if self.prime else RationalJets())
        out.R=out.model.ring
        def specialize(v):
            return {k:(c[0],0,0) for k,c in v.items() if c[0]}
        out.complexes=[]
        for old in self.complexes:
            C=ProjectiveComplex(out.model,old.terms,{i:specialize(c) for i,c in old.d.items()})
            C.original_terms=dict(old.original_terms)
            C.records=[(a,b,specialize(replacement),specialize(incoming))
                       for a,b,replacement,incoming in old.records]
            out.complexes.append(C)
        return out

    def corner_basis(self,m):
        return [i for i,(d,v) in self.complexes[m].terms.items() if v==0 and d==0]

    def corner_vector(self,m,vector,jet=0):
        ids={i:j for j,i in enumerate(self.corner_basis(m))}
        out={}
        for (i,p),c in vector.items():
            assert p==('e',0) and i in ids
            if c[jet]:out[ids[i]]=c[jet]
        return out

    def sections(self):
        out=[]
        for b in self.basis:
            raw={}
            for w,c in self.model.section(b).items():
                a,g,p=w
                raw[self.tensor_ids[1][0,a,g],p]=c
            v=self.complexes[1].project(raw)
            assert not self.complexes[1].apply(v)
            out.append(v)
        return out

    def add_vector(self,out,k,c):
        self.complexes[0].vector_add(out,k,c)

    def scale_vector(self,a,c):
        return {k:self.R.mul(v,c) for k,v in a.items() if self.R.mul(v,c)!=self.R.zero}

    def sum_vectors(self,parts):
        out={}
        for v in parts:
            for k,c in v.items():self.add_vector(out,k,c)
        return out

    def append(self,i,a,j,b):
        """Travel-order tensor a followed by b; the orbit product is b*a."""
        assert len(self.complexes)>i+j
        R,M=self.R,self.model
        cache={}
        def transport(k,f):
            if k==0:
                assert f==0
                return a
            key=(k,f)
            if key in cache:return cache[key]
            raw={}
            for (t,p),c in self.complexes[k].lift_basis(f).items():
                fprev,left,g=self.tensor_keys[k][t]
                previous=transport(k-1,fprev)
                for (u,q),d in previous.items():
                    for qleft,e in M.mult(q,left):
                        dst=self.tensor_ids[i+k][u,qleft,g]
                        self.add_vector(raw,(dst,p),R.mul(c,R.mul(d,e)))
            cache[key]=self.complexes[i+k].project(raw)
            return cache[key]
        out={}
        for (f,p),c in b.items():
            for (u,q),d in transport(j,f).items():
                for qp,e in M.mult(q,p):
                    self.add_vector(out,(u,qp),R.mul(c,R.mul(d,e)))
        assert not self.complexes[i+j].apply(out)
        return out


def rational(x):
    from flint import fmpq
    if isinstance(x,Fraction):return fmpq(x.numerator,x.denominator)
    return fmpq(x)


def check_general_position(points,p):
    if not p:
        assert general_position(points),'The rational point configuration is not general'
        return
    def rank(rows):
        return field_reducer([{i:c for i,c in enumerate(row) if c%p} for row in rows],p).rank
    assert all(rank(list(triple))==3 for triple in combinations(points,3))
    quadrics=[(i,j,2-i-j) for i in range(3) for j in range(3-i)]
    assert all(rank([evaluation(t,quadrics) for t in six])==6
               for six in combinations(points,6))
    if len(points)==8:
        values=[evaluation(t,EXP) for t in points]
        for t in points:
            derivatives=[]
            for i in range(3):
                row=[]
                for e in EXP:
                    a=list(e);c=a[i]
                    if c:
                        a[i]-=1
                        row.append(c*t[0]**a[0]*t[1]**a[1]*t[2]**a[2])
                    else:row.append(0)
                derivatives.append(row)
            assert rank(values+derivatives)==10


def field_reducer(columns,p):
    piv={}
    norm=(lambda x:x%p) if p else rational
    def add(out,j,c):
        v=norm(out.get(j,0)+c)
        if v:out[j]=v
        else:out.pop(j,None)
    for n,col in enumerate(columns):
        v={i:norm(c) for i,c in col.items() if norm(c)};src={n:1}
        while v:
            i=min(v)
            if i not in piv:
                inv=(v[i].inverse() if hasattr(v[i],"inverse") else pow(int(v[i]),-1,p)) if p else 1/v[i]
                piv[i]=({j:norm(c*inv) for j,c in v.items()},
                        {j:norm(c*inv) for j,c in src.items()});break
            c=v[i]
            for j,d in piv[i][0].items():add(v,j,-c*d)
            for j,d in piv[i][1].items():add(src,j,-c*d)
    def reduce(col):
        v={i:norm(c) for i,c in col.items() if norm(c)};src={}
        for i in sorted(piv):
            if i not in v:continue
            c=v[i]
            for j,d in piv[i][0].items():add(v,j,-c*d)
            for j,d in piv[i][1].items():add(src,j,c*d)
        return v,src
    reduce.rank=len(piv)
    reduce.pivots=piv
    return reduce


class SymmetricProducts:
    def __init__(self,tower,weights,generators):
        self.T=tower;self.weights=tuple(weights);self.generators=generators
        self.cache={(0,)*len(weights):{(0,('e',0)):tower.R.one}}

    def sym(self,e):
        e=tuple(e)
        if e in self.cache:return self.cache[e]
        N=sum(e);degree=sum(a*w for a,w in zip(e,self.weights))
        out={}
        for i,a in enumerate(e):
            if not a:continue
            f=list(e);f[i]-=1;f=tuple(f)
            if N==1:v=self.generators[i]
            else:v=self.T.append(degree-self.weights[i],self.sym(f),
                                 self.weights[i],self.generators[i])
            c=self.T.R.scalar(Fraction(a,N))
            for k,x in v.items():self.T.add_vector(out,k,self.T.R.mul(c,x))
        self.cache[e]=out
        return out

    def polynomial(self,poly):
        out={}
        for e,c in poly.items():
            for k,x in self.sym(e).items():self.T.add_vector(out,k,self.T.R.mul(self.T.R.scalar(c),x))
        return out

    def relation(self,degree):
        E=exponents(self.weights,degree);B=self.T.corner_basis(degree)
        ids={b:i for i,b in enumerate(B)};R=self.T.R
        matrix=[[R.zero]*len(E) for _ in B]
        started=time.time()
        for j,e in enumerate(E):
            v=self.sym(e)
            for (b,a),c in v.items():
                assert a==('e',0)
                matrix[ids[b]][j]=c
            if (j+1)%5==0:
                print(json.dumps({'relation_degree':degree,'columns':j+1,
                      'seconds':round(time.time()-started,2)}),flush=True)
        z2=E.index((0,)*(len(E[0])-1)+(2,))
        free=[j for j in range(len(E)) if j!=z2]
        inv=inverse([[row[j] for j in free] for row in matrix],R)
        coeff=[R.zero]*len(E);coeff[z2]=R.scalar(Fraction(1,2))
        for j,k in enumerate(free):
            coeff[k]=R.neg(R.mul(R.scalar(Fraction(1,2)),
                R.sum(R.mul(inv[j][i],matrix[i][z2]) for i in range(len(B)))))
        assert all(R.sum(R.mul(a,c) for a,c in zip(row,coeff))==R.zero for row in matrix)
        return E,coeff,matrix


def commutator(T,di,a,dj,b):
    # Right-module orbit product reverses travel-order tensor concatenation.
    return T.sum_vectors([T.append(dj,b,di,a),
                          T.scale_vector(T.append(di,a,dj,b),T.R.scalar(-1))])


def divided_h(T,v,degree):
    assert not T.corner_vector(degree,v,0)
    return {k:(c[1],c[2],0) for k,c in v.items() if c[1] or c[2]}


def complement(T,degree,span):
    p=T.prime;cols=[T.corner_vector(degree,v) for v in span]
    rank=field_reducer(cols,p).rank
    for j,b in enumerate(T.corner_basis(degree)):
        if field_reducer(cols+[{j:1}],p).rank>rank:return {(b,('e',0)):T.R.one}
    raise AssertionError('No complementary generator')


class Polynomials:
    def __init__(self,p,n=4):self.p=p;self.n=n
    def norm(self,x):return x%self.p if self.p else rational(x)
    def add(self,*polys):
        out={}
        for poly in polys:
            for e,c in poly.items():out[e]=self.norm(out.get(e,0)+c)
        return {e:c for e,c in out.items() if c}
    def scale(self,a,c):
        c=self.norm(c)
        return {e:self.norm(v*c) for e,v in a.items() if self.norm(v*c)}
    def mul(self,a,b):
        out={}
        for e,c in a.items():
            for f,d in b.items():
                ef=tuple(x+y for x,y in zip(e,f));out[ef]=self.norm(out.get(ef,0)+c*d)
        return {e:c for e,c in out.items() if c}
    def diff(self,a,i):
        out={}
        for e,c in a.items():
            if e[i]:
                f=list(e);f[i]-=1;out[tuple(f)]=self.norm(c*e[i])
        return out


def second_class(weights,E,coeff,p):
    P=Polynomials(p);F=[{e:c[j] for e,c in zip(E,coeff) if c[j]} for j in range(3)]
    ids={e:i for i,e in enumerate(E)}
    def vec(f):return {ids[e]:c for e,c in f.items() if c}
    columns=[];vectorfields=[]
    for i,w in enumerate(weights):
        df=P.diff(F[0],i)
        for a in exponents(weights,w):
            columns.append(vec(P.mul({a:1},df)))
            vectorfields.append((i,a))
    reduce=field_reducer(columns,p)
    residual,preimage=reduce(vec(F[1]))
    if residual:
        return {'first_order_geometric_residual':residual,'status':'FAIL'},F,None
    vf1={}
    for j,c in preimage.items():
        i,a=vectorfields[j]
        vf1=P.add(vf1,P.scale(P.mul({a:1},P.diff(F[1],i)),c))
    one_half=pow(2,-1,p) if p else Fraction(1,2)
    one_eighth=pow(8,-1,p) if p else Fraction(1,8)
    delta=P.add(P.scale(F[2],-1),P.scale(vf1,one_half))
    delta_class,_=reduce(vec(delta))
    if weights[2]==1:
        f={e:c for e,c in F[0].items() if e[3]==0}
        hess=P.add(P.mul(P.diff(P.diff(f,1),1),P.diff(P.diff(f,2),2)),
                    P.scale(P.mul(P.diff(P.diff(f,1),2),P.diff(P.diff(f,1),2)),-1))
        predicted=P.scale(hess,one_eighth)
        pred_class,_=reduce(vec(predicted))
        difference,certificate=reduce(vec(P.add(delta,P.scale(predicted,-1))))
        report={'Jacobian_rank':reduce.rank,'delta_class':delta_class,
                'hessian_eighth_class':pred_class,'difference':difference,
                'hessian_eighth_match':not difference,
                'status':'HESSIAN_MATCH' if not difference else 'HESSIAN_MISMATCH'}
    else:
        # Coordinates are (u,x,y,z), so D=partial_x.
        f={e:c for e,c in F[0].items() if e[3]==0}
        hess=P.add(P.mul(P.diff(P.diff(f,1),1),P.diff(P.diff(f,2),2)),
                    P.scale(P.mul(P.diff(P.diff(f,1),2),P.diff(P.diff(f,1),2)),-1))
        H=P.scale(hess,one_eighth)
        A={tuple(e[k]-(1 if k==2 else 0) for k in range(4)):c
           for e,c in f.items() if e[2]==1}
        R=P.add(P.scale(P.mul(A,P.diff(P.diff(A,1),1)),4),
                P.scale(P.mul(P.diff(A,1),P.diff(A,1)),-3))
        Hc,_=reduce(vec(H));Rc,_=reduce(vec(R))
        gap,certificate=reduce(vec(P.add(delta,P.scale(H,-1))))
        if Rc:
            k=next(iter(Rc));s=P.norm(gap.get(k,0)*(pow(Rc[k],-1,p) if p else 1/Rc[k]))
            remainder={k:P.norm(gap.get(k,0)-s*Rc.get(k,0)) for k in set(gap)|set(Rc)}
            remainder={k:c for k,c in remainder.items() if c}
        else:s=None;remainder=gap
        report={'Jacobian_rank':reduce.rank,'delta_class':delta_class,
                'H1_class':Hc,'R1_class':Rc,('s_mod_p' if p else 's_rational'):s,'remainder':remainder,
                'hessian_eighth_match':not gap,
                'status':'PENCIL_MATCH' if Rc and not remainder else 'PENCIL_MISMATCH'}
    report['first_order_derivation']=[{'variable':vectorfields[j][0],
         'monomial':vectorfields[j][1],'coefficient':c} for j,c in preimage.items()]
    report['delta_minus_hessian_jacobian_certificate']=[{'variable':vectorfields[j][0],
         'monomial':vectorfields[j][1],'coefficient':c} for j,c in certificate.items()]
    report['jacobian_quotient_pivots']=sorted(reduce.pivots)
    return report,F,delta


def run(r,prime,output,check=True,gluing_scale=Fraction(1,6),configuration='legacy'):
    points=[(1,t,t**3) for t in range(1,r+1)] if configuration=='moment' else None
    T=OrbitTower(r,prime,gluing_scale,points);d=9-r;e=4 if d==2 else 6
    check_general_position(T.points,prime)
    T.build(e,check)
    x=T.sections()
    # Verify the transferred multiplication, including a nontrivial regrouping.
    for a,b,c in [(x[0],x[-1],x[-1]),(x[-1],x[0],x[-1])]:
        lhs=T.append(2,T.append(1,a,1,b),1,c)
        rhs=T.append(1,a,2,T.append(1,b,1,c))
        assert lhs==rhs,'Associativity of transferred B1 products'
    if d==2:
        for b in x[1:]:
            c=commutator(T,1,x[0],1,b)
            assert not T.corner_vector(2,c,0) and not T.corner_vector(2,c,1)
        z=divided_h(T,commutator(T,1,x[1],1,x[2]),2)
        weights=(1,1,1,2);gens=x+[z]
    else:
        products=[T.append(1,a,1,b) for a,b in product(x,repeat=2)]
        y=complement(T,2,products)
        for degree,b in [(1,x[1]),(2,y)]:
            c=commutator(T,1,x[0],degree,b)
            assert not T.corner_vector(degree+1,c,0) and not T.corner_vector(degree+1,c,1)
        z=divided_h(T,commutator(T,1,x[1],2,y),3)
        weights=(1,1,2,3);gens=x+[y,z]
    S=SymmetricProducts(T,weights,gens)
    if d==1:
        T0=T.classical()
        gens0=[{k:(c[0],0,0) for k,c in g.items() if c[0]} for g in gens]
        E,coeff,matrix=SymmetricProducts(T0,weights,gens0).relation(e)
    else:E,coeff,matrix=S.relation(e)
    F0={a:c[0] for a,c in zip(E,coeff) if c[0]}
    # The Poisson-bracket definition of z is expected to be trace-free.
    linear_z={a:c for a,c in F0.items() if a[3]==1}
    assert not linear_z,('Poisson-normalized z has a linear term',linear_z)
    normalization={'z_from_poisson_bracket':True,'u_first_commutators_zero':True}
    if d==1:
        cubic=F0.get((0,0,3,0),0);assert cubic
        scale=(3*cubic)%prime if prime else 3*cubic
        a2={tuple(a[k]-(2 if k==2 else 0) for k in range(4)):c
            for a,c in F0.items() if a[2]==2}
        gens[2]=T.sum_vectors([T.scale_vector(gens[2],T.R.scalar(scale)),S.polynomial(a2)])
        gens[3]=T.scale_vector(gens[3],T.R.scalar(scale))
        normalization.update({'y_z_scale':scale,'y_depression':[[list(a),c] for a,c in a2.items()]})
        S=SymmetricProducts(T,weights,gens)
        E,coeff,matrix=S.relation(e)
        F0={a:c[0] for a,c in zip(E,coeff) if c[0]}
        assert F0[(0,0,3,0)]==T.R.c(Fraction(1,3))
        assert not any(a[2]==2 or a[3]==1 for a in F0)
    report,F,delta=second_class(weights,E,coeff,prime)
    concise={k:report[k] for k in ('Jacobian_rank','status','s_mod_p','s_rational') if k in report}
    concise['delta_nonzero']=bool(report.get('delta_class'))
    concise['R1_nonzero']=bool(report.get('R1_class'))
    print(json.dumps({'r':r,'prime':prime,'configuration':configuration,
                      'second_class':concise},default=str),flush=True)
    data={'r':r,'prime':prime,'coefficient_field':'Q' if prime is None else f'F_{prime}',
          'general_position_verified':True,'weights':weights,'relation_degree':e,
          'full_chain_checks':check,
          'source_orbit_model':'nc-del-pezzo v0.24 aaaa08abe747ba86ca2e464a3567732c9d5cad6a',
          'configuration':configuration,'points':T.points,'plane_cubic_exponents':EXP,
          'plane_cubic_basis':[[str(c) for c in b] for b in T.basis],
          'gluing_scale':str(gluing_scale),'gluing_q':[str(c) for c in T.q],
          'parameter_convention':'mu=C+h Hess(gluing_q); geometric cubic direction=6*gluing_q',
          'normalization':normalization,'exponents':E,'kernel_jets':coeff,
          'matrices':[[[c[k] for c in row] for row in matrix] for k in range(3)],
          'second_class':report,
          'delta_polynomial':[[list(a),c] for a,c in (delta or {}).items()]}
    Path(output).write_text(json.dumps(data,indent=2,default=str)+'\n')
    print('Saved '+str(output),flush=True)
    assert report.get('hessian_eighth_match'), 'The observed second class differs from the Hessian candidate; inspect the saved output'
    assert report.get('delta_class'), 'The observed second class is zero'
    if d==1:assert report.get('R1_class'),'The chosen point does not determine the candidate coefficient'


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--r',type=int,default=7)
    p.add_argument('--prime',type=int,default=1000003)
    p.add_argument('--rational',action='store_true')
    p.add_argument('--gluing-scale',default='1/6')
    p.add_argument('--configuration',choices=('legacy','moment'),default='moment')
    p.add_argument('--output',required=True)
    p.add_argument('--no-chain-check',action='store_true');a=p.parse_args()
    run(a.r,None if a.rational else a.prime,a.output,not a.no_chain_check,
        Fraction(a.gluing_scale),a.configuration)
