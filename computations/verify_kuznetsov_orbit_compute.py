#!/usr/bin/env python3
"""Finite Koszul model for anticanonical orbit multiplication.

2026-11-29. Exact rational checks for the first orbit piece; optional
finite-field controls of the second tensor piece. This does not compute
the central hypersurface equation or its quadratic shadow discrepancy.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
import argparse

from verify_surface_kuznetsov import configuration, exponents, evaluation, general_position


class Jets:
    def __init__(self, prime=None):
        self.p = prime
        self.zero = (0, 0, 0)
        self.one = (1, 0, 0)

    def c(self, x):
        x = Fraction(x)
        return (x.numerator * pow(x.denominator, -1, self.p) % self.p
                if self.p else x)

    def scalar(self, x):
        return (self.c(x), 0, 0)

    def add(self, a, b):
        v = tuple(x+y for x, y in zip(a, b))
        return tuple(x % self.p for x in v) if self.p else v

    def neg(self, a):
        return tuple(-x % self.p for x in a) if self.p else tuple(-x for x in a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        v = (a[0]*b[0], a[0]*b[1]+a[1]*b[0],
             a[0]*b[2]+a[1]*b[1]+a[2]*b[0])
        return tuple(x % self.p for x in v) if self.p else v

    def inv(self, a):
        assert a[0]
        v = pow(int(a[0]), -1, self.p) if self.p else 1/Fraction(a[0])
        return self.mul((v, 0, 0),
                        (1, -a[1]*v, a[1]*a[1]*v*v-a[2]*v))

    def sum(self, values):
        out = self.zero
        for v in values:
            out = self.add(out, v)
        return out


def inverse(matrix, ring):
    n = len(matrix)
    a = [list(row)+[ring.scalar(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for j in range(n):
        k = next(k for k in range(j, n) if a[k][j][0])
        a[j], a[k] = a[k], a[j]
        q = ring.inv(a[j][j])
        a[j] = [ring.mul(q, x) for x in a[j]]
        for k in range(n):
            if k != j:
                q = a[k][j]
                a[k] = [ring.sub(x, ring.mul(q, y)) for x, y in zip(a[k], a[j])]
    return [row[n:] for row in a]


def nullspace(rows, coerce=Fraction):
    a = [[coerce(x) for x in row] for row in rows]
    pivots = []
    for j in range(len(a[0])):
        k = next((k for k in range(len(pivots), len(a)) if a[k][j]), None)
        if k is None:
            continue
        i = len(pivots)
        a[i], a[k] = a[k], a[i]
        q = a[i][j]
        a[i] = [x/q for x in a[i]]
        for k in range(len(a)):
            if k != i:
                q = a[k][j]
                a[k] = [x-q*y for x,y in zip(a[k], a[i])]
        pivots.append(j)
    out = []
    for j in range(len(a[0])):
        if j not in pivots:
            v = [coerce(0)]*len(a[0]); v[j] = coerce(1)
            for i,k in enumerate(pivots): v[k] = -a[i][j]
            out.append(v)
    return out


EXP = exponents(3)


def hessian_tensor(coefficients):
    """Return H[k][v][u], with Hess(Q)(v)u in output coordinate k."""
    out = [[[Fraction(0) for u in range(3)] for v in range(3)] for k in range(3)]
    for e,c in zip(EXP,coefficients):
        for k,u in product(range(3),repeat=2):
            f=list(e); a=f[k]; f[k]-=1
            if not a or f[u]<=0: continue
            a*=f[u]; f[u]-=1
            v=f.index(1); out[k][v][u]+=c*a
    return out


def epsilon(k,v,u):
    if len({k,v,u})<3:return 0
    return 1 if (k,v,u) in ((0,1,2),(1,2,0),(2,0,1)) else -1


def hessian_derivative(q, b):
    """D(det Hess)_q[b], as ten homogeneous cubic coefficients."""
    from itertools import permutations
    H=hessian_tensor(q); J=hessian_tensor(b)
    out={e:Fraction(0) for e in EXP}
    for perm in permutations(range(3)):
        sign=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        for pos in range(3):
            for vv in product(range(3), repeat=3):
                c=Fraction(sign)
                for row in range(3):
                    c *= (J if row==pos else H)[row][vv[row]][perm[row]]
                e=tuple(vv.count(i) for i in range(3));out[e]+=c
    return [out[e] for e in EXP]


class OrbitModel:
    def __init__(self, points, q, ring):
        self.r=len(points);self.points=points;self.ring=ring
        self.q=q;self.H=hessian_tensor(q)
        z=ring.zero;o=ring.one
        self.mu=[[(ring.c(epsilon(k,v,u)),ring.c(self.H[k][v][u]),0)
                  for v,u in product(range(3),repeat=2)] for k in range(3)]
        piv=[5,6,1];free=[i for i in range(9) if i not in piv]
        self.free=free
        inv=inverse([[self.mu[k][j] for j in piv] for k in range(3)],ring)
        self.relations=[]
        for f in free:
            vec=[z]*9;vec[f]=o
            for a,j in enumerate(piv):
                vec[j]=ring.neg(ring.sum(ring.mul(inv[a][k],self.mu[k][f]) for k in range(3)))
            self.relations.append(vec)
        self.k=[];self.ell=[];self.qbasis=[];self.coeff=[]
        for p in points:
            j=next(j for j in range(3) if p[j]);others=[u for u in range(3) if u!=j]
            M=[[ring.sum(ring.mul(ring.scalar(p[v]),self.mu[k][3*v+u]) for v in range(3))
                for u in range(3)] for k in range(3)]
            vec=[z]*3;vec[j]=ring.scalar(p[j])
            invM=inverse([[M[a][b] for b in others] for a in others],ring)
            for ii,a in enumerate(others):
                vec[a]=ring.neg(ring.sum(ring.mul(invM[ii][jj],ring.mul(M[b][j],vec[j]))
                                        for jj,b in enumerate(others)))
            left=[z]*3;left[j]=ring.scalar(p[j])
            invT=inverse([[M[b][a] for b in others] for a in others],ring)
            for ii,a in enumerate(others):
                left[a]=ring.neg(ring.sum(ring.mul(invT[ii][jj],ring.mul(M[j][b],left[j]))
                                         for jj,b in enumerate(others)))
            assert all(ring.sum(ring.mul(M[a][b],vec[b]) for b in range(3))==z for a in range(3))
            assert all(ring.sum(ring.mul(left[a],M[a][b]) for a in range(3))==z for b in range(3))
            self.k.append(vec);self.ell.append(left);self.qbasis.append((j,others))
            self.coeff.append([ring.mul(ring.scalar(p[f//3]),vec[f%3]) for f in free])
        self.basis=[];self.paths=defaultdict(list);self.src={};self.tgt={}
        def add(name,s,t):
            self.basis.append(name);self.src[name]=s;self.tgt[name]=t;self.paths[s,t].append(name)
        for v in range(self.r+3):add(('e',v),v,v)
        for j in range(3):add(('u',j),0,1);add(('v',j),1,2);add(('w',j),0,2)
        for i in range(self.r):
            add(('z',i),2,3+i);add(('l',i),0,3+i)
            for a in range(2):add(('b',i,a),1,3+i)
        self.gens=[];self.gs={};self.gt={};self.gdeg={};self.dg={}
        def gen(name,s,t,deg):
            self.gens.append(name);self.gs[name]=s;self.gt[name]=t;self.gdeg[name]=deg
        # gs/gt are endpoints of reversed arrows, not original Koszul tensors.
        for v in range(self.r+3):gen(('t',v),v,v,-2)
        for a in [x for x in self.basis if x[0] in ('u','v','z')]:gen(('a',)+a,self.tgt[a],self.src[a],-1)
        for a in range(6):gen(('rho',a),2,0,0)
        for i in range(self.r):gen(('tau',i),3+i,1,0);gen(('sig',i),3+i,0,1)
        for g in self.gens:self.dg[g]=[]
        def term(g,c,l,ng,r):
            if c!=z:self.dg[g].append((c,l,ng,r))
        for a in [x for x in self.basis if x[0] in ('u','v','z')]:
            s,t=self.src[a],self.tgt[a];ng=('a',)+a
            term(('t',s),o,a,ng,('e',s));term(('t',t),ring.neg(o),('e',t),ng,a)
        for a,R in enumerate(self.relations):
            for v,u in product(range(3),repeat=2):
                term(('a','u',u),R[3*v+u],('v',v),('rho',a),('e',0))
                term(('a','v',v),R[3*v+u],('e',2),('rho',a),('u',u))
            for i in range(self.r):term(('rho',a),self.coeff[i][a],('z',i),('sig',i),('e',0))
        for i,p in enumerate(points):
            for v in range(3):
                term(('a','v',v),ring.scalar(p[v]),('z',i),('tau',i),('e',1))
                term(('a','z',i),ring.scalar(p[v]),('e',3+i),('tau',i),('v',v))
                term(('tau',i),ring.neg(self.k[i][v]),('e',3+i),('sig',i),('u',v))

    @lru_cache(None)
    def mult(self,a,b):
        R=self.ring;z=R.zero
        if self.tgt[a]!=self.src[b]:return ()
        if a[0]=='e':return ((b,R.one),)
        if b[0]=='e':return ((a,R.one),)
        if a[0]=='u' and b[0]=='v':
            return tuple((('w',k),self.mu[k][3*b[1]+a[1]]) for k in range(3)
                         if self.mu[k][3*b[1]+a[1]]!=z)
        if a[0]=='v' and b[0]=='z':
            i=b[1];j,others=self.qbasis[i];v=a[1]
            if v in others:return ((('b',i,others.index(v)),R.one),)
            return tuple((('b',i,n),R.neg(R.mul(R.scalar(self.points[i][o]),R.inv(R.scalar(self.points[i][j])))))
                         for n,o in enumerate(others) if self.points[i][o])
        if a[0]=='w' and b[0]=='z':return ((('l',b[1]),self.ell[b[1]][a[1]]),)
        if a[0]=='u' and b[0]=='b':
            i=b[1];v=self.qbasis[i][1][b[2]];u=a[1]
            c=R.sum(R.mul(self.ell[i][k],self.mu[k][3*v+u]) for k in range(3))
            return ((('l',i),c),) if c!=z else ()
        raise AssertionError((a,b))

    @lru_cache(None)
    def words(self,m,start=0,end=0):
        if m==0:return tuple((a,) for a in self.paths[start,end])
        out=[]
        for g in self.gens:
            for a in self.paths[start,self.gs[g]]:
                for tail in self.words(m-1,self.gt[g],end):out.append((a,g)+tail)
        return tuple(out)

    def degree(self,w):return sum(self.gdeg[g] for g in w[1::2])

    def differential(self,w):
        R=self.ring;out={};sign=1
        for k,g in enumerate(w[1::2]):
            j=2*k+1
            for c,l,ng,r in self.dg[g]:
                for al,cl in self.mult(w[j-1],l):
                    for ar,cr in self.mult(r,w[j+1]):
                        nw=w[:j-1]+(al,ng,ar)+w[j+2:]
                        coeff=R.mul(c,R.mul(cl,cr))
                        if sign<0:coeff=R.neg(coeff)
                        out[nw]=R.add(out.get(nw,R.zero),coeff)
            if self.gdeg[g]%2:sign=-sign
        return {w:c for w,c in out.items() if c!=R.zero}

    def apply(self,cochain):
        R=self.ring;out={}
        for w,a in cochain.items():
            for nw,c in self.differential(w).items():out[nw]=R.add(out.get(nw,R.zero),R.mul(a,c))
        return {w:c for w,c in out.items() if c!=R.zero}

    def section(self,b):
        R=self.ring;H=hessian_tensor(b);DH=hessian_tensor(hessian_derivative(self.q,b));out={}
        # The global factor 1/6 identifies the special fibre with the
        # ordinary plane cubic b under v^T Hess(b)(v) v = 6 b(v).
        for a,rel in enumerate(self.relations):
            for k in range(3):
                c=R.sum(R.mul((R.c(H[k][v][u]/6),0,R.c(-DH[k][v][u]/36)),rel[3*v+u])
                        for v,u in product(range(3),repeat=2))
                if c!=R.zero:out[(('w',k),('rho',a),('e',0))]=c
        return out

    def cup(self,x,y):
        R=self.ring;out={}
        # Words record arrows in travel order. Endomorphism composition
        # and the right-module orbit product therefore reverse that order.
        # Our inputs are degree-zero cocycles, so the graded reversal sign
        # is one.
        for a,c in y.items():
            for b,d in x.items():
                for mid,e in self.mult(a[-1],b[0]):
                    w=a[:-1]+(mid,)+b[1:]
                    out[w]=R.add(out.get(w,R.zero),R.mul(c,R.mul(d,e)))
        return {w:c for w,c in out.items() if c!=R.zero}


def sparse_rank(columns,prime):
    piv={}
    for col in columns:
        v={i:int(c)%prime for i,c in col.items() if int(c)%prime}
        while v:
            i=min(v)
            if i not in piv:
                q=pow(v[i],-1,prime);piv[i]={j:c*q%prime for j,c in v.items()};break
            q=v[i]
            for j,c in piv[i].items():
                value=(v.get(j,0)-q*c)%prime
                if value:v[j]=value
                else:v.pop(j,None)
    return len(piv)


def boundary_reducer(columns, prime):
    """Keep exact source vectors for Gaussian elimination over F_p."""
    piv={}
    def subtract(v,w,c):
        for j,a in w.items():
            value=(v.get(j,0)-c*a)%prime
            if value:v[j]=value
            else:v.pop(j,None)
    for n,col in enumerate(columns):
        v={i:int(c)%prime for i,c in col.items() if int(c)%prime};source={n:1}
        while v:
            i=min(v)
            if i not in piv:
                q=pow(v[i],-1,prime)
                piv[i]=({j:c*q%prime for j,c in v.items()},
                        {j:c*q%prime for j,c in source.items()});break
            c=v[i];subtract(v,piv[i][0],c);subtract(source,piv[i][1],c)
    def reduce(col):
        v={i:int(c)%prime for i,c in col.items() if int(c)%prime};source={}
        for i in sorted(piv):
            if i in v:
                c=v[i];subtract(v,piv[i][0],c)
                subtract(source,piv[i][1],-c)
        return v,source
    return reduce


def check(r,full=False):
    points=configuration()[:r];assert general_position(points)
    basis=nullspace([evaluation(p,EXP) for p in points]);q=basis[0]
    model=OrbitModel(points,q,Jets())
    sections=[model.section(b) for b in basis]
    assert all(not model.apply(s) for s in sections)
    counts=defaultdict(int)
    for w in model.words(1):
        counts[model.degree(w)]+=1
        assert not model.apply(model.differential(w))
    assert dict(counts)=={-2:1,-1:9,0:18,1:r}
    print(f"PASS over Q[h]/h^3: r={r}, B1 complex ranks (1,9,18,{r}), {len(sections)} corrected section cocycles")
    if not full:return
    exact_products=[model.cup(a,b) for a,b in product(sections,repeat=2)]
    assert all(not model.apply(a) for a in exact_products)
    print(f"PASS over Q[h]/h^3: all {len(exact_products)} ordered products are explicit B2 cocycles")
    p=1000003;model=OrbitModel(points,q,Jets(p));sections=[model.section(b) for b in basis]
    words=model.words(2);bydeg=defaultdict(list)
    for w in words:bydeg[model.degree(w)].append(w)
    expected=[1,27,216,486+21*r,324+54*r+r*r,36*r+2*r*r,r*r]
    assert [len(bydeg[d]) for d in range(-4,3)]==expected
    ranks={}
    for d in range(-4,2):
        ids={w:i for i,w in enumerate(bydeg[d+1])}
        cols=[]
        for w in bydeg[d]:
            differential=model.differential(w)
            assert not model.apply(differential)
            cols.append({ids[x]:c[0] for x,c in differential.items() if c[0]})
        ranks[d]=sparse_rank(cols,p)
    cohom={d:len(bydeg[d])-ranks.get(d-1,0)-ranks.get(d,0) for d in range(-4,3)}
    assert all(v==(28-3*r if d==0 else 0) for d,v in cohom.items())
    products=[model.cup(a,b) for a,b in product(sections,repeat=2)]
    assert all(not model.apply(a) for a in products)
    ids={w:i for i,w in enumerate(bydeg[0])}
    boundaries=[{ids[x]:c[0] for x,c in model.differential(w).items() if c[0]} for w in bydeg[-1]]
    values=[{ids[x]:c[0] for x,c in a.items() if c[0]} for a in products]
    productrank=sparse_rank(boundaries+values,p)-sparse_rank(boundaries,p)
    assert productrank==len(basis)*(len(basis)+1)//2
    reducer=boundary_reducer(boundaries,p)
    first_order=[]
    boundary_jets=[model.differential(w) for w in bydeg[-1]]
    for a in range(len(basis)):
        for b in range(a+1,len(basis)):
            xy=products[a*len(basis)+b];yx=products[b*len(basis)+a]
            comm={w:model.ring.sub(xy.get(w,model.ring.zero),yx.get(w,model.ring.zero))
                  for w in set(xy)|set(yx)}
            constant={ids[w]:c[0] for w,c in comm.items() if c[0]}
            residue,preimage=reducer(constant);assert not residue
            first={ids[w]:c[1] for w,c in comm.items() if c[1]}
            for j,c in preimage.items():
                for w,value in boundary_jets[j].items():
                    n=ids[w];first[n]=(first.get(n,0)-c*value[1])%p
            quotient,_=reducer(first)
            if a==0:assert not quotient
            first_order.append(quotient)
    bracket_rank=sparse_rank(first_order,p)
    assert bracket_rank==(1 if r==7 else 0)
    print(f"PASS over F_{p}[h]/h^3: r={r}, B2 term ranks {expected}, differential ranks {ranks}")
    print(f"PASS: B2 cohomology {28-3*r}, all corrected products are cocycles, classical multiplication rank {productrank}")
    print(f"PASS over F_{p}: first-order commutator rank {bracket_rank}; the chosen cubic q is central in degree one")


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--full',action='store_true');args=parser.parse_args()
    for r in (7,8):check(r,args.full)
    print('Scope: orbit degrees one and two only; no shadow coefficient or central equation is claimed.')
