#!/usr/bin/env python3
"""Compute and certify a five-jet of the degree-one AKO orbit relation.

The projective contractions and products are shared with the quadratic
checker.  The gluing parameter is P=Psi^{-1}((h Q+h^2 Q2)/6), and the first
orbit sections differentiate this inverse.  With --normalize-h2, all six
canonical commutator relations are verified modulo h^4 after solving the
two generator corrections.  The manuscript's normal-form comparison
proposition then identifies the relation with the true shadow modulo h^5
over characteristic-zero lifts.  Finite-field coefficients are exact
residues; they are never labelled an exact rational fourth value.

Without --normalize-h2 the output is only a raw relation in classically
normalized generators.  The separate fourth-obstruction extractor checks
the lower Jacobian classes and applies the exponential gauge correction.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product, permutations
from pathlib import Path
import argparse
import json
import time

import verify_kuznetsov_orbit_compute as low
import verify_kuznetsov_orbit_shadow as old


class Jets:
    """Exact k[h]/h^precision, with optional FLINT rational coefficients."""
    def __init__(self, prime=None, precision=5, field=None):
        if field is not None and field.p != prime:
            raise ValueError('The scalar field and jet characteristic must agree')
        self.p = prime
        self.field = field
        self.precision = precision
        if prime is None:
            from flint import fmpq
            self.fmpq = fmpq
        self.zero = (0,) * precision
        self.one = (1,) + (0,) * (precision - 1)
        self.unit_inverse_residues = []
        self.scalar_denominator_residues = set()

    def c(self, x):
        if self.field is not None:
            if isinstance(x, (int, Fraction)):
                self.scalar_denominator_residues.add(Fraction(x).denominator % self.p)
            return self.field(x)
        if self.p:
            x = Fraction(x)
            self.scalar_denominator_residues.add(x.denominator % self.p)
            return x.numerator * pow(x.denominator, -1, self.p) % self.p
        if isinstance(x, self.fmpq):
            return x
        x = Fraction(x)
        return self.fmpq(x.numerator, x.denominator)

    def scalar(self, x):
        return (self.c(x),) + (0,) * (self.precision - 1)

    def monomial(self, x, degree):
        return tuple(self.c(x) if i == degree else 0
                     for i in range(self.precision))

    def add(self, a, b):
        assert len(a) == len(b) == self.precision
        if self.p:
            return tuple((x+y) % self.p for x, y in zip(a, b))
        return tuple(x+y for x, y in zip(a, b))

    def neg(self, a):
        return tuple(-x % self.p for x in a) if self.p else tuple(-x for x in a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        assert len(a) == len(b) == self.precision
        values = [sum(a[i]*b[k-i] for i in range(k+1))
                  for k in range(self.precision)]
        return tuple(x % self.p for x in values) if self.p else tuple(values)

    def inv(self, a):
        assert a[0]
        if self.p:
            self.unit_inverse_residues.append(a[0] if self.field is not None else int(a[0]) % self.p)
        v = (self.field(a[0]).inverse() if self.field is not None else pow(int(a[0]), -1, self.p)) if self.p else self.fmpq(1)/a[0]
        b = [v]
        for k in range(1, self.precision):
            value = -v * sum(a[i]*b[k-i] for i in range(1, k+1))
            b.append(value % self.p if self.p else value)
        return tuple(b)

    def sum(self, values):
        out = self.zero
        for value in values:
            out = self.add(out, value)
        return out


EXP = low.EXP
PERMS = [(p, (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)))
         for p in permutations(range(3))]
HESS_BASIS = [low.hessian_tensor([Fraction(i == j) for i in range(len(EXP))])
              for j in range(len(EXP))]


def hessian(coefficients, R):
    return [[[R.sum(R.mul(R.scalar(HESS_BASIS[j][k][v][u]), coefficients[j])
                    for j in range(len(EXP)) if HESS_BASIS[j][k][v][u])
              for u in range(3)] for v in range(3)] for k in range(3)]


def determinant_hessian(coefficients, R, direction=None):
    """Cubic det Hess(P), or its directional derivative, over the jet ring."""
    H = hessian(coefficients, R)
    K = hessian(direction, R) if direction is not None else None
    out = {e: R.zero for e in EXP}
    for perm, sign in PERMS:
        for vv in product(range(3), repeat=3):
            e = tuple(vv.count(i) for i in range(3))
            for pos in (range(3) if K is not None else (None,)):
                c = R.scalar(sign)
                for row in range(3):
                    c = R.mul(c, (K if row == pos else H)[row][vv[row]][perm[row]])
                out[e] = R.add(out[e], c)
    return [out[e] for e in EXP]


def inverse_psi(Q, R, Q2=None):
    """Psi(P)=P+det Hess(P)/6=h Q/6, with Q a geometric cubic."""
    sixth = R.scalar(Fraction(1, 6))
    target = [R.monomial(R.c(c)*R.c(Fraction(1, 6)), 1) for c in Q]
    if Q2 is not None:
        target = [R.add(a, R.monomial(R.c(c)*R.c(Fraction(1, 6)), 2)) for a, c in zip(target, Q2)]
    P = target
    for _ in range(R.precision+1):
        det = determinant_hessian(P, R)
        new = [R.sub(a, R.mul(sixth, b)) for a, b in zip(target, det)]
        if new == P:
            return P
        P = new
    raise AssertionError('Psi inverse did not converge in the truncated ring')


def inverse_psi_derivative(P, b, R):
    """Solve D(Psi)_P(dot P)=b/6, hence an actual tangent to Z_p."""
    sixth = R.scalar(Fraction(1, 6))
    target = [R.scalar(R.c(c)*R.c(Fraction(1, 6))) for c in b]
    dot = target
    for _ in range(R.precision+1):
        derivative = determinant_hessian(P, R, dot)
        new = [R.sub(a, R.mul(sixth, c)) for a, c in zip(target, derivative)]
        if new == dot:
            return dot
        dot = new
    raise AssertionError('D(Psi) inverse did not converge')


class OrbitModel(low.OrbitModel):
    """The canonical finite Koszul model, with an arbitrary jet tensor mu."""
    def __init__(self, points, Q, ring, classical=False, Q2=None):
        self.r = len(points)
        self.points = points
        self.ring = ring
        self.Q = Q
        self.P = ([ring.zero]*len(EXP) if classical else inverse_psi(Q, ring, Q2))
        self.H = hessian(self.P, ring)
        z, o = ring.zero, ring.one
        self.mu = [[ring.add(ring.scalar(low.epsilon(k, v, u)), self.H[k][v][u])
                    for v, u in product(range(3), repeat=2)] for k in range(3)]
        piv = [5, 6, 1]
        free = [i for i in range(9) if i not in piv]
        self.free = free
        inv = low.inverse([[self.mu[k][j] for j in piv] for k in range(3)], ring)
        self.relations = []
        for f in free:
            vec = [z]*9
            vec[f] = o
            for a, j in enumerate(piv):
                vec[j] = ring.neg(ring.sum(ring.mul(inv[a][k], self.mu[k][f])
                                           for k in range(3)))
            self.relations.append(vec)
        self.k, self.ell, self.qbasis, self.coeff = [], [], [], []
        for p in points:
            j = next(j for j in range(3) if ring.c(p[j]))
            others = [u for u in range(3) if u != j]
            M = [[ring.sum(ring.mul(ring.scalar(p[v]), self.mu[k][3*v+u])
                           for v in range(3)) for u in range(3)] for k in range(3)]
            vec = [z]*3
            vec[j] = ring.scalar(p[j])
            invM = low.inverse([[M[a][b] for b in others] for a in others], ring)
            for ii, a in enumerate(others):
                vec[a] = ring.neg(ring.sum(ring.mul(invM[ii][jj],
                    ring.mul(M[b][j], vec[j])) for jj, b in enumerate(others)))
            left = [z]*3
            left[j] = ring.scalar(p[j])
            invT = low.inverse([[M[b][a] for b in others] for a in others], ring)
            for ii, a in enumerate(others):
                left[a] = ring.neg(ring.sum(ring.mul(invT[ii][jj],
                    ring.mul(M[j][b], left[j])) for jj, b in enumerate(others)))
            assert all(ring.sum(ring.mul(M[a][b], vec[b]) for b in range(3)) == z
                       for a in range(3)), ('right tail', p)
            assert all(ring.sum(ring.mul(left[a], M[a][b]) for a in range(3)) == z
                       for b in range(3)), ('left tail', p)
            self.k.append(vec)
            self.ell.append(left)
            self.qbasis.append((j, others))
            self.coeff.append([ring.mul(ring.scalar(p[f//3]), vec[f % 3]) for f in free])
        self.basis, self.paths, self.src, self.tgt = [], defaultdict(list), {}, {}

        def add(name, s, t):
            self.basis.append(name)
            self.src[name], self.tgt[name] = s, t
            self.paths[s, t].append(name)

        for v in range(self.r+3):
            add(('e', v), v, v)
        for j in range(3):
            add(('u', j), 0, 1)
            add(('v', j), 1, 2)
            add(('w', j), 0, 2)
        for i in range(self.r):
            add(('z', i), 2, 3+i)
            add(('l', i), 0, 3+i)
            for a in range(2):
                add(('b', i, a), 1, 3+i)
        self.gens, self.gs, self.gt, self.gdeg, self.dg = [], {}, {}, {}, {}

        def gen(name, s, t, deg):
            self.gens.append(name)
            self.gs[name], self.gt[name], self.gdeg[name] = s, t, deg

        for v in range(self.r+3):
            gen(('t', v), v, v, -2)
        arrows = [a for a in self.basis if a[0] in ('u', 'v', 'z')]
        for a in arrows:
            gen(('a',)+a, self.tgt[a], self.src[a], -1)
        for a in range(6):
            gen(('rho', a), 2, 0, 0)
        for i in range(self.r):
            gen(('tau', i), 3+i, 1, 0)
            gen(('sig', i), 3+i, 0, 1)
        self.dg = {g: [] for g in self.gens}

        def term(g, c, l, ng, r):
            if c != z:
                self.dg[g].append((c, l, ng, r))

        for a in arrows:
            s, t, ng = self.src[a], self.tgt[a], ('a',)+a
            term(('t', s), o, a, ng, ('e', s))
            term(('t', t), ring.neg(o), ('e', t), ng, a)
        for a, rel in enumerate(self.relations):
            for v, u in product(range(3), repeat=2):
                term(('a', 'u', u), rel[3*v+u], ('v', v), ('rho', a), ('e', 0))
                term(('a', 'v', v), rel[3*v+u], ('e', 2), ('rho', a), ('u', u))
            for i in range(self.r):
                term(('rho', a), self.coeff[i][a], ('z', i), ('sig', i), ('e', 0))
        for i, p in enumerate(points):
            for v in range(3):
                term(('a', 'v', v), ring.scalar(p[v]), ('z', i), ('tau', i), ('e', 1))
                term(('a', 'z', i), ring.scalar(p[v]), ('e', 3+i), ('tau', i), ('v', v))
                term(('tau', i), ring.neg(self.k[i][v]), ('e', 3+i), ('sig', i), ('u', v))

    def section(self, b):
        R = self.ring
        H = hessian(inverse_psi_derivative(self.P, b, R), R)
        out = {}
        for a, rel in enumerate(self.relations):
            for k in range(3):
                c = R.sum(R.mul(H[k][v][u], rel[3*v+u])
                          for v, u in product(range(3), repeat=2))
                if c != R.zero:
                    out[(('w', k), ('rho', a), ('e', 0))] = c
        assert not self.apply(out), 'The differentiated inverse is not a B1 cocycle'
        return out


class OrbitTower(old.OrbitTower):
    def __init__(self, points, prime=1000003, precision=5, Q=None, section_basis=None, Q2=None, field=None):
        self.prime, self.points = prime, list(points)
        self.R = Jets(prime, precision, field)
        coerce = self.R.c if field is not None else Fraction
        self.basis = low.nullspace([low.evaluation(p, EXP) for p in self.points], coerce)
        if Q is None:
            Q = self.basis[0]
        else:
            Q = [coerce(c) for c in Q]
            assert all(self.R.c(sum(c*x for c, x in zip(Q, low.evaluation(p, EXP)))) == 0
                       for p in self.points), 'Q must vanish at every marked point'
            basis = [Q]
            for b in self.basis:
                columns = [{i: self.R.c(c) for i, c in enumerate(v) if self.R.c(c)}
                           for v in basis+[b]]
                if old.field_reducer(columns, prime).rank > len(basis):
                    basis.append(b)
            assert len(basis) == len(self.basis)
            self.basis = basis
        self.Q = Q
        if section_basis is not None:
            self.basis = [[coerce(c) for c in b] for b in section_basis]
            assert len(self.basis) == 10-len(points)
            assert old.field_reducer([{i: self.R.c(c) for i, c in enumerate(b) if self.R.c(c)}
                                      for b in self.basis], prime).rank == len(self.basis)
            assert all(self.R.c(sum(c*x for c, x in zip(b, low.evaluation(point, EXP)))) == 0
                       for b in self.basis for point in self.points)
        self.Q2 = [coerce(c) for c in Q2] if Q2 is not None else None
        self.model = OrbitModel(self.points, Q, self.R, Q2=self.Q2)
        self.complexes = [old.ProjectiveComplex(self.model, {0: (0, 0)}, {})]
        self.tensor_keys, self.tensor_ids = [None], [None]
        self.template = defaultdict(list)
        for v in range(len(points)+3):
            for g in self.model.gens:
                for a in self.model.paths[v, self.model.gs[g]]:
                    self.template[v].append((a, g))

    def classical(self):
        out = object.__new__(OrbitTower)
        out.__dict__.update(self.__dict__)
        out.model = OrbitModel(self.points, self.Q, self.R, classical=True)
        out.R = out.model.ring

        def specialize(v):
            return {k: out.R.scalar(c[0]) for k, c in v.items() if c[0]}

        out.complexes = []
        for previous in self.complexes:
            C = old.ProjectiveComplex(out.model, previous.terms,
                                      {i: specialize(c) for i, c in previous.d.items()})
            C.original_terms = dict(previous.original_terms)
            C.records = [(a, b, specialize(repl), specialize(inc))
                         for a, b, repl, inc in previous.records]
            out.complexes.append(C)
        return out


def divided_h(T, v, degree):
    assert not T.corner_vector(degree, v, 0)
    # The undetermined highest coefficient is a permissible lift only AFTER
    # the required low-order noncommutative normalization has been certified.
    return {k: c[1:]+(0,) for k, c in v.items() if any(c[1:])}


def choose_generators(T, degree):
    x = T.sections()
    for a, b, c in [(x[0], x[-1], x[-1]), (x[-1], x[0], x[-1])]:
        lhs = T.append(2, T.append(1, a, 1, b), 1, c)
        rhs = T.append(1, a, 2, T.append(1, b, 1, c))
        assert lhs == rhs, 'Associativity of transferred first orbit products'
    if degree == 2:
        z = divided_h(T, old.commutator(T, 1, x[1], 1, x[2]), 2)
        weights, gens = (1, 1, 1, 2), x+[z]
    else:
        products = [T.append(1, a, 1, b) for a, b in product(x, repeat=2)]
        y = old.complement(T, 2, products)
        z = divided_h(T, old.commutator(T, 1, x[1], 2, y), 3)
        weights, gens = (1, 1, 2, 3), x+[y, z]
    S = old.SymmetricProducts(T, weights, gens)
    T0 = T.classical()
    gens0 = [{k: T.R.scalar(c[0]) for k, c in g.items() if c[0]} for g in gens]
    E, coeff, _ = old.SymmetricProducts(T0, weights, gens0).relation(4 if degree == 2 else 6)
    F0 = {a: c[0] for a, c in zip(E, coeff) if c[0]}
    assert not any(a[3] == 1 for a in F0)
    normalization = {'classical_only': True, 'normal_form_comparison_applied': False}
    if degree == 1:
        cubic = F0.get((0, 0, 3, 0), 0)
        assert cubic
        scale = T.R.c(3*cubic)
        a2 = {tuple(a[k]-(2 if k == 2 else 0) for k in range(4)): c
              for a, c in F0.items() if a[2] == 2}
        gens[2] = T.sum_vectors([T.scale_vector(gens[2], T.R.scalar(scale)), S.polynomial(a2)])
        gens[3] = T.scale_vector(gens[3], T.R.scalar(scale))
        normalization.update(y_z_scale=scale, y_depression=[[list(a), c] for a, c in a2.items()])
    return weights, gens, normalization


def input_checks(T):
    R = T.R
    old.check_general_position(T.points, T.prime)
    target = [R.monomial(R.c(c)*R.c(Fraction(1, 6)), 1) for c in T.Q]
    if T.Q2 is not None:
        target = [R.add(a, R.monomial(R.c(c)*R.c(Fraction(1, 6)), 2)) for a, c in zip(target, T.Q2)]
    det = determinant_hessian(T.model.P, R)
    assert [R.add(a, R.mul(R.scalar(Fraction(1, 6)), b))
            for a, b in zip(T.model.P, det)] == target
    for b in T.basis:
        T.model.section(b)
    for w in T.model.words(1):
        assert not T.model.apply(T.model.differential(w))
    print(json.dumps({'input_checks': 'PASS', 'precision': R.precision,
                      'points': len(T.points), 'B1_cocycles': len(T.basis)}), flush=True)


def normal_form_brackets(A, B, R):
    """Ordered canonical commutator/h polynomials, coefficients in R."""
    zero = (0, 0, 0, 0)
    z = (0, 0, 0, 1)
    y2 = (0, 0, 2, 0)
    result = {(0, 1): {}, (0, 2): {}, (0, 3): {}, (1, 2): {z: R.one}}
    result[1, 3] = {a: R.neg(c) for a, c in A.items()}
    result[1, 3][y2] = R.neg(R.one)
    r23 = {}
    for a, c in A.items():
        if a[1]:
            e = list(a)
            e[1] -= 1
            e[2] += 1
            r23[tuple(e)] = R.mul(R.scalar(a[1]), c)
    for a, c in B.items():
        if a[1]:
            e = list(a)
            e[1] -= 1
            k = tuple(e)
            r23[k] = R.add(r23.get(k, R.zero), R.mul(R.scalar(a[1]), c))
    result[2, 3] = r23
    return result


def normalize_degree_one(T, weights, generators, F0):
    """Solve the canonical commutator identities through h^3.

    This is an exact finite algebra calculation.  The comparison with true
    normal-form generators over characteristic zero is the manuscript's
    Proposition ku-d1-second-order-normalization-certificate; its proof uses
    the three-dimensional weighted triangular group, not a numerical guess.
    """
    assert weights == (1, 1, 2, 3) and T.R.precision >= 4
    R, p = T.R, T.prime
    P = old.Polynomials(p)
    A0 = {tuple(a[k]-(1 if k == 2 else 0) for k in range(4)): c
          for a, c in F0.items() if a[2] == 1 and not a[3]}
    B0 = {a: c for a, c in F0.items() if not a[2] and not a[3]}
    A, B = ({a: R.scalar(c) for a, c in F.items()} for F in (A0, B0))
    classical_brackets = {ij: {a: c[0] for a, c in poly.items() if c[0]}
                          for ij, poly in normal_form_brackets(A, B, R).items()}
    pairs = list(classical_brackets)
    offsets, offset = {}, 0
    for i, j in pairs:
        offsets[i, j] = offset
        offset += len(T.corner_basis(weights[i]+weights[j]))
    T0 = T.classical()
    classical_gens = [{k: R.scalar(c[0]) for k, c in g.items() if c[0]}
                      for g in generators]
    S0 = old.SymmetricProducts(T0, weights, classical_gens)

    def poisson(f, g):
        out = {}
        for (i, j), rij in classical_brackets.items():
            part = P.add(P.mul(P.diff(f, i), P.diff(g, j)),
                         P.scale(P.mul(P.diff(f, j), P.diff(g, i)), -1))
            out = P.add(out, P.mul(rij, part))
        return out

    variables = [{tuple(int(i == j) for i in range(4)): 1} for j in range(4)]
    unknowns = [('generator', i, a) for i, w in enumerate(weights)
                for a in old.exponents(weights, w)]
    unknowns += [('A', None, a) for a in old.exponents(weights, 4)
                 if not a[2] and not a[3]]
    unknowns += [('B', None, a) for a in old.exponents(weights, 6)
                 if not a[2] and not a[3] and a[1]]
    columns = []
    for kind, var, a in unknowns:
        col = {}
        f = {a: 1}
        parameter_change = None
        if kind != 'generator':
            paramA = {a: R.one} if kind == 'A' else {}
            paramB = {a: R.one} if kind == 'B' else {}
            # Subtract the zero-parameter expression to remove fixed y^2,z.
            par = normal_form_brackets(paramA, paramB, R)
            par0 = normal_form_brackets({}, {}, R)
            parameter_change = {ij: P.add({a: c[0] for a, c in poly.items()},
                P.scale({a: c[0] for a, c in par0[ij].items()}, -1))
                for ij, poly in par.items()}
        for i, j in pairs:
            if kind == 'generator':
                poly = P.scale(P.mul(f, P.diff(classical_brackets[i, j], var)), -1)
                if var == i:
                    poly = P.add(poly, poisson(f, variables[j]))
                if var == j:
                    poly = P.add(poly, poisson(variables[i], f))
            else:
                poly = P.scale(parameter_change[i, j], -1)
            vector = S0.polynomial(poly)
            for k, c in T0.corner_vector(weights[i]+weights[j], vector).items():
                col[offsets[i, j]+k] = c
        columns.append(col)
    reducer = old.field_reducer(columns, p)
    h = R.monomial(1, 1)

    def residuals(gens):
        S = old.SymmetricProducts(T, weights, gens)
        out = {}
        for (i, j), poly in normal_form_brackets(A, B, R).items():
            value = old.commutator(T, weights[i], gens[i], weights[j], gens[j])
            for a, c in poly.items():
                for k, v in S.sym(a).items():
                    T.add_vector(value, k, R.neg(R.mul(h, R.mul(c, v))))
            out[i, j] = value
        return out

    gens = list(generators)
    initial = residuals(gens)
    for ij, value in initial.items():
        degree = weights[ij[0]]+weights[ij[1]]
        assert not T.corner_vector(degree, value, 0)
        assert not T.corner_vector(degree, value, 1), ('wrong classical Poisson normalization', ij)
    certificates = []
    for r in (1, 2):
        residual = residuals(gens)
        target = {}
        for ij, value in residual.items():
            degree = weights[ij[0]]+weights[ij[1]]
            for k, c in T.corner_vector(degree, value, r+1).items():
                target[offsets[ij]+k] = P.norm(-c)
        remainder, solution = reducer(target)
        assert not remainder, ('normal form residual is not in the linearized image', r, remainder)
        S = old.SymmetricProducts(T, weights, gens)
        corrections = [dict() for _ in gens]
        saved = []
        for k, c in solution.items():
            kind, var, a = unknowns[k]
            saved.append({'kind': kind, 'variable': var, 'monomial': a, 'coefficient': c})
            scalar = R.monomial(c, r)
            if kind == 'generator':
                for key, value in S.sym(a).items():
                    T.add_vector(corrections[var], key, R.mul(scalar, value))
            else:
                param = A if kind == 'A' else B
                param[a] = R.add(param.get(a, R.zero), scalar)
        gens = [T.sum_vectors([g, correction]) for g, correction in zip(gens, corrections)]
        checked = residuals(gens)
        for ij, value in checked.items():
            degree = weights[ij[0]]+weights[ij[1]]
            for jet in range(r+2):
                assert not T.corner_vector(degree, value, jet), ('normalization failed', r, ij, jet)
        certificates.append({'correction_order': r, 'linear_rank': reducer.rank,
                             'linear_rows': offset, 'linear_columns': len(unknowns),
                             'corrections': saved, 'commutator_identity_through_order': r+1})
        print(json.dumps({'NC_normalization': 'PASS', 'correction_order': r,
                          'linear_rank': reducer.rank, 'rows': offset,
                          'columns': len(unknowns)}), flush=True)
    return gens, {'commutators_match_canonical_through_h3': True,
                  'normal_form_comparison_applied': True,
                  'normal_form_comparison_reference': 'prop:ku-d1-second-order-normalization-certificate',
                  'comparison_scope': 'characteristic-zero lifts; exact finite-field residue certificate',
                  'certificates': certificates,
                  'A_parameter_jets': [[a, c] for a, c in A.items()],
                  'B_parameter_jets': [[a, c] for a, c in B.items()]}


def run(points, prime, precision, output, check, Q=None, max_degree=None, normalize=False,
        section_basis=None, Q2=None, field=None):
    started = time.time()
    d = 9-len(points)
    assert d in (1, 2)
    e = 6 if d == 1 else 4
    T = OrbitTower(points, prime, precision, Q, section_basis, Q2, field)
    input_checks(T)
    T.build(max_degree or e, check)
    if max_degree and max_degree < e:
        print(json.dumps({'partial_degree': max_degree, 'seconds': time.time()-started}), flush=True)
        return T
    weights, gens, normalization = choose_generators(T, d)
    S = old.SymmetricProducts(T, weights, gens)
    E, coeff, matrix = S.relation(e)
    assert not any(a[2] == 2 or a[3] == 1 for a, c in zip(E, coeff) if c[0]) if d == 1 else True
    if normalize:
        assert d == 1, 'This prototype currently normalizes degree one only'
        F0 = {a: c[0] for a, c in zip(E, coeff) if c[0]}
        gens, certificate = normalize_degree_one(T, weights, gens, F0)
        normalization.update(certificate)
        normalization['classical_only'] = False
        S = old.SymmetricProducts(T, weights, gens)
        E, coeff, matrix = S.relation(e)
    report, _, _ = old.second_class(weights, E, coeff, prime)
    assert report.get('hessian_eighth_match'), report
    commutators = []
    for i, j in [(i, j) for i in range(4) for j in range(i+1, 4)
                 if weights[i]+weights[j] <= e]:
        value = old.commutator(T, weights[i], gens[i], weights[j], gens[j])
        commutators.append({'generators': [i, j], 'weight': weights[i]+weights[j],
                            'corner_jets': [T.corner_vector(weights[i]+weights[j], value, k)
                                            for k in range(precision)]})
    status = 'NORMALIZED_FIVE_JET_CERTIFICATE' if normalize else 'RAW_KERNEL_ONLY'
    data = {'status': status, 'actual_quartic_scalar_computed': False,
            'coefficient_field': (field.description() if field is not None else ('Q' if prime is None else f'F_{prime}')),
            'precision': precision, 'prime': prime, 'points': points,
            'plane_cubic_exponents': EXP, 'geometric_Q': T.Q,
            'section_basis': T.basis, 'geometric_Q2': T.Q2,
            'gluing_P_jets': T.model.P,
            'parameter_convention': 'Psi(P)=(h Q+h^2 Q2)/6; mu=C+Hess(P)',
            'B1_section_convention': 'Hess(DPsi_P^{-1}(b/6)) paired with relations',
            'full_chain_checks': check, 'normalization': normalization,
            'arithmetic_unit_checks': {
                'jet_unit_inverse_count': len(T.R.unit_inverse_residues),
                'all_jet_inverse_residues_nonzero': all(T.R.unit_inverse_residues),
                'scalar_denominator_residues': sorted(T.R.scalar_denominator_residues),
                'projective_pivot_counts': [len(C.records) for C in T.complexes[1:]],
                'scalar_field_reducers': 'Each pivot is selected from a nonzero residual; symmetrization denominators are at most 6.',
                'lifting_convention': 'Freeze the finite-field pivot indices over the Hensel lift; extra p-divisible entries are retained.'},
            'weights': weights, 'exponents': E, 'raw_kernel_jets': coeff,
            'matrices': [[[c[k] for c in row] for row in matrix] for k in range(precision)],
            'second_class_check': report, 'commutators': commutators,
            'seconds': time.time()-started}
    Path(output).write_text(json.dumps(data, indent=2, default=lambda x: x.to_pair() if hasattr(x, 'to_pair') else str(x))+'\n')
    print(json.dumps({'status': data['status'], 'degree': d, 'precision': precision,
                      'hessian_second_class': True, 'seconds': round(data['seconds'], 2),
                      'output': str(output), 'bytes': Path(output).stat().st_size}), flush=True)
    return T, weights, gens, E, coeff, matrix


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--r', type=int, choices=(7, 8), default=8)
    parser.add_argument('--prime', type=int, default=1000003)
    parser.add_argument('--rational', action='store_true')
    parser.add_argument('--quadratic-nonresidue', type=int, help='Use F_p[w]/(w^2-d); input scalars are pairs [a,b]')
    parser.add_argument('--precision', type=int, default=5)
    parser.add_argument('--configuration', choices=('moment', 'legacy'), default='moment')
    parser.add_argument('--input', help='JSON with points and optional geometric_Q in EXP order')
    parser.add_argument('--output', required=True)
    parser.add_argument('--no-chain-check', action='store_true')
    parser.add_argument('--max-degree', type=int)
    parser.add_argument('--normalize-h2', action='store_true')
    args = parser.parse_args()
    points = ([(1, t, t**3) for t in range(1, args.r+1)] if args.configuration == 'moment'
              else low.configuration()[:args.r])
    field = None
    if args.quadratic_nonresidue is not None:
        assert not args.rational, 'Choose rational or quadratic finite-field arithmetic'
        from quadratic_finite_field import QuadraticFiniteField
        field = QuadraticFiniteField(args.prime, args.quadratic_nonresidue)
    coerce = field if field is not None else Fraction
    Q = None
    section_basis = None
    Q2 = None
    if args.input:
        payload = json.loads(Path(args.input).read_text())
        points = [tuple(coerce(c) for c in p) for p in payload['points']]
        order = payload.get('cubic_monomial_order', EXP)
        perm = [order.index(list(e)) if isinstance(order[0], list) else order.index(e) for e in EXP]
        def reorder(v):
            return [v[i] for i in perm]
        Q = payload.get('geometric_Q', payload.get('Q_normalized', payload.get('Qu')))
        Q = reorder(Q) if Q is not None else None
        section_basis = payload.get('section_basis')
        if section_basis is None and 'Qu' in payload and 'Qx' in payload:
            section_basis = [payload['Qu'], payload['Qx']]
        if section_basis is not None:
            section_basis = [reorder(b) for b in section_basis]
        Q2 = payload.get('geometric_Q2')
        Q2 = reorder(Q2) if Q2 is not None else None
    run(points, None if args.rational else args.prime, args.precision,
        args.output, not args.no_chain_check, Q, args.max_degree, args.normalize_h2,
        section_basis, Q2, field)
