#!/usr/bin/env python3
"""Independent exact audit of a saved mu4 five-jet relation over F_(269^2).

2026-11-30 / v0.33. Standard-library arithmetic. Imports only the geometric
certificate's independent scalar class, never the orbit producer's reducer.
Checks the saved kernel, the classical equation, exponential gauges through
order two, the residual third class, and the fourth class in the positive
quotient by the full quadratic image. A transverse third class is allowed:
the manuscript proves that its resulting fourth-order square term is killed
by this quotient. Its predicted negative-character coefficient is checked.
The orbit construction and NC generator normalization are separate gates.
The input is bound to the independently checked geometric certificate.
Unit minors are computed explicitly for the characteristic-zero lift.
"""
import argparse
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path

from verify_kuznetsov_mu4_blowdown import F as Scalar, P


def q(value):
    if isinstance(value, Scalar):
        return value
    if isinstance(value, list):
        assert len(value) == 2
        return Scalar(*value)
    value = Fraction(value)
    return Scalar(value.numerator) / Scalar(value.denominator)


ZERO, ONE = q(0), q(1)


def add(*terms):
    result = {}
    for factor, f in terms:
        factor = q(factor)
        for e, c in f.items():
            result[e] = result.get(e, ZERO) + factor*c
    return {e:c for e,c in result.items() if c}


def mul(f, g):
    result = {}
    for e, c in f.items():
        for a, b in g.items():
            m = tuple(x+y for x,y in zip(e,a))
            result[m] = result.get(m,ZERO)+c*b
    return {e:c for e,c in result.items() if c}


def diff(f, i):
    result = {}
    for e,c in f.items():
        if e[i]:
            a = list(e); a[i] -= 1
            result[tuple(a)] = c*e[i]
    return {e:c for e,c in result.items() if c}


def monomials(weights, degree):
    return [e for e in product(*(range(degree//w+1) for w in weights))
            if sum(a*w for a,w in zip(e,weights)) == degree]


def reduce_columns(columns, rhs):
    """Return a solution if one exists, rank, and an annihilator certificate."""
    n,m = len(rhs),len(columns)
    rows = [[q(columns[j][i]) for j in range(m)]+[q(rhs[i])]
            for i in range(n)]
    row_ops = [[q(i==j) for j in range(n)] for i in range(n)]
    pivots, pivot_values = [], []
    for j in range(m):
        k = next((k for k in range(len(pivots),n) if rows[k][j]),None)
        if k is None:
            continue
        i = len(pivots)
        rows[i],rows[k] = rows[k],rows[i]
        row_ops[i],row_ops[k] = row_ops[k],row_ops[i]
        pivot_values.append(rows[i][j])
        inverse = ONE/rows[i][j]
        rows[i] = [x*inverse for x in rows[i]]
        row_ops[i] = [x*inverse for x in row_ops[i]]
        for k in range(n):
            if k != i and rows[k][j]:
                c = rows[k][j]
                rows[k] = [x-c*y for x,y in zip(rows[k],rows[i])]
                row_ops[k] = [x-c*y for x,y in zip(row_ops[k],row_ops[i])]
        pivots.append(j)
    rank = len(pivots)
    annihilators, values = row_ops[rank:], [row[m] for row in rows[rank:]]
    assert all(not sum((l[i]*column[i] for i in range(n)),ZERO)
               for l in annihilators for column in columns)
    assert values == [sum((l[i]*rhs[i] for i in range(n)),ZERO)
                      for l in annihilators]
    solution = None
    if not any(values):
        solution = [ZERO]*m
        for i,j in enumerate(pivots):
            solution[j] = rows[i][m]
        assert [sum((columns[j][i]*solution[j] for j in range(m)),ZERO)
                for i in range(n)] == rhs
    return solution, rank, annihilators, values, pivot_values


def encode(value):
    if isinstance(value,Scalar):
        return value.pair()
    raise TypeError(type(value).__name__)


def unit_minor(columns):
    """Select independent original rows, then compute their square determinant."""
    n, m = len(columns[0]), len(columns)
    selected, echelon = [], {}
    for i in range(n):
        row = [q(column[i]) for column in columns]
        for j, basis in sorted(echelon.items()):
            coefficient = row[j]
            row = [a-coefficient*b for a,b in zip(row,basis)]
        j = next((j for j,a in enumerate(row) if a), None)
        if j is not None:
            inverse = ONE/row[j]
            echelon[j] = [a*inverse for a in row]
            selected.append(i)
            if len(selected) == m:
                break
    assert len(selected) == m, 'Columns must be independent'
    square = [[q(column[i]) for column in columns] for i in selected]
    determinant = ONE
    for j in range(m):
        k = next(k for k in range(j,m) if square[k][j])
        if j != k:
            square[j],square[k] = square[k],square[j]
            determinant = -determinant
        pivot = square[j][j]
        determinant *= pivot
        for k in range(j+1,m):
            coefficient = square[k][j]/pivot
            square[k] = [a-coefficient*b for a,b in zip(square[k],square[j])]
    assert determinant
    return {'rows':selected,'determinant':determinant}


def audit(path):
    raw = Path(path).read_bytes()
    data = json.loads(raw)
    assert data['prime'] == P == 269 and data['precision'] == 5
    assert data['status'] == 'NORMALIZED_FIVE_JET_CERTIFICATE'
    field = data['coefficient_field']
    assert field['prime'] == P and field['degree'] == 2
    assert field['modulus'] == [267,0,1]
    normalization = data['normalization']
    assert normalization['commutators_match_canonical_through_h3']
    assert normalization['normal_form_comparison_applied']
    assert [(c['correction_order'],c['linear_rank'],c['commutator_identity_through_order'])
            for c in normalization['certificates']] == [(1,23,2),(2,23,3)]
    assert data['arithmetic_unit_checks']['all_jet_inverse_residues_nonzero']
    assert data['arithmetic_unit_checks']['jet_unit_inverse_count'] > 0
    assert len(data['arithmetic_unit_checks']['projective_pivot_counts']) == 6
    assert 0 not in data['arithmetic_unit_checks']['scalar_denominator_residues']
    assert data['full_chain_checks']
    geometry_raw = (Path(__file__).parent/'certificates'/'ku_mu4_blowdown_p269_quadratic.json').read_bytes()
    geometry = json.loads(geometry_raw)
    assert [[q(c) for c in p] for p in data['points']] == [[q(c) for c in p] for p in geometry['points']]
    cubic_order = [tuple(e) for e in data['plane_cubic_exponents']]
    source_order = [tuple(e) for e in geometry['cubic_monomial_order']]
    permutation = [source_order.index(e) for e in cubic_order]
    reorder = lambda values: [q(values[i]) for i in permutation]
    assert [q(c) for c in data['geometric_Q']] == reorder(geometry['Q_normalized'])
    assert [[q(c) for c in b] for b in data['section_basis']] == [reorder(geometry['Qu']),reorder(geometry['Qx'])]
    # The arc may contain a second-order transverse correction, but it stays
    # in the same two-dimensional space of cubics through the eight points.
    q2 = [q(c) for c in (data.get('geometric_Q2') or [0]*len(cubic_order))]
    assert reduce_columns([[q(c) for c in b] for b in data['section_basis']],q2)[0] is not None
    p3_mod17 = [(3*t**3+944*t*t+143600*t+4400000) % 17 for t in range(17)]
    assert all(p3_mod17)
    weights = tuple(data['weights']); assert weights == (1,1,2,3)
    E = [tuple(e) for e in data['exponents']]
    assert len(E) == 23 and set(E) == set(monomials(weights,6))
    jets = [[q(c) for c in row] for row in data['raw_kernel_jets']]
    matrices = [[[q(c) for c in row] for row in M] for M in data['matrices']]
    assert len(jets) == 23 and all(len(row) == 5 for row in jets)
    assert len(matrices) == 5 and all(len(M) == 22 and
            all(len(row) == 23 for row in M) for M in matrices)
    for n in range(5):
        for row in range(22):
            assert not sum((matrices[i][row][j]*jets[j][n-i]
                            for i in range(n+1) for j in range(23)), ZERO)
    z2 = E.index((0,0,0,2))
    assert jets[z2] == [q('1/2'),ZERO,ZERO,ZERO,ZERO]
    free = [j for j in range(23) if j != z2]
    _,kernel_rank,_,_,kernel_pivots = reduce_columns(
        [[row[j] for row in matrices[0]] for j in free],[ZERO]*22)
    assert kernel_rank == 22
    F = [{e:jets[j][n] for j,e in enumerate(E) if jets[j][n]} for n in range(5)]
    A = {(0,4,0,0):ONE,(2,2,0,0):q(105),(4,0,0,0):q(123)}
    B = {(1,5,0,0):q(229),(3,3,0,0):q(125),(5,1,0,0):q(132)}
    y = {(0,0,1,0):ONE}
    U = add((4,mul(y,diff(diff(B,1),0))),(-4,mul(A,diff(diff(A,1),0))),
            (-2,mul(diff(A,1),diff(A,0))))
    expected = add((1,{(0,0,0,2):q('1/2'),(0,0,3,0):q('1/3')}),
                   (1,mul(A,y)),(1,B))
    assert F[0] == expected, ('classical polynomial mismatch',F[0])
    fields,columns,images = [],[],[]
    for i,w in enumerate(weights):
        for a in monomials(weights,w):
            fields.append((i,a))
            f = mul({a:ONE},diff(F[0],i)); images.append(f)
            columns.append([f.get(e,ZERO) for e in E])

    def preimage(f):
        solution,rank,_,values,pivots = reduce_columns(columns,[f.get(e,ZERO) for e in E])
        assert rank == 15
        return solution, values, pivots

    def act(v,f):
        return add(*[(c,mul({a:ONE},diff(f,i)))
                     for c,(i,a) in zip(v,fields) if c])

    v1,rem1,jacobian_pivots = preimage(F[1])
    assert v1 is not None, ('first class',rem1)
    g2 = add((1,F[2]),(-q('1/2'),act(v1,F[1])))
    g3 = add((1,F[3]),(-1,act(v1,F[2])),
             (q('1/3'),act(v1,act(v1,F[1]))))
    v2,rem2,_ = preimage(g2)
    v3,rem3,_ = preimage(g3)
    assert v2 is not None, ('second class',rem2)
    third_scalar = ZERO
    proposed_q2 = None
    if v3 is None:
        solution,mixed_rank,_,mixed_remainder,mixed_pivots = reduce_columns(
            columns+[[U.get(e,ZERO) for e in E]],[g3.get(e,ZERO) for e in E])
        assert mixed_rank == 16 and solution is not None, ('third class outside mixed image',mixed_remainder)
        v3,third_scalar = solution[:-1],solution[-1]
        c = 8*third_scalar
        kappa = q([258,155])
        # The saved raw relation has quadratic class -Hessian/8.
        # D_u corresponds to -Q_x/kappa. Adding c*D_u*h^2 cancels c*U/8.
        previous = data.get('geometric_Q2') or [0]*len(data['section_basis'][1])
        proposed_q2 = [q(a)-c*q(x)/kappa
                       for a,x in zip(previous,data['section_basis'][1])]
    G4 = add((1,F[4]),(-1,act(v1,F[3])),
             (q('1/2'),act(v1,act(v1,F[2]))),
             (-q('1/8'),act(v1,act(v1,act(v1,F[1])))),
             (-q('1/2'),act(v2,g2)))

    def exponential(series,v,power):
        result = [f.copy() for f in series]
        for i in range(5):
            term,factor = series[i],ONE
            for k in range(1,(4-i)//power+1):
                term = act(v,term); factor = -factor/q(k)
                result[i+k*power] = add((1,result[i+k*power]),(factor,term))
        return result

    transformed = exponential(exponential(exponential(F,v1,1),v2,2),v3,3)
    assert transformed[:4] == [F[0],{},{},add((third_scalar,U))]
    assert transformed[4] == G4

    def reduce_yz(f):
        out = {}
        for e,c in f.items():
            if e[3]:
                continue
            n,remainder = divmod(e[2],2)
            term = {(e[0],e[1],remainder,0):c}
            for _ in range(n):
                term = mul(term,add((-1,A)))
            out = add((1,out),(1,term))
        return out

    reduced = reduce_yz(G4)
    E12 = [(6-i,i,0,0) for i in range(7)]+[(4-i,i,1,0) for i in range(5)]
    chars = [-(-1)**i for i in range(7)]+[(-1)**i for i in range(5)]
    plus = [e for e,ch in zip(E12,chars) if ch == 1]
    minus = [e for e,ch in zip(E12,chars) if ch == -1]
    fx,fu = diff(F[0],1),diff(F[0],0)
    x,u = {(0,1,0,0):ONE},{(1,0,0,0):ONE}
    Jplus = [mul(x,fx),mul(u,fu)]
    Jminus = [mul(u,fx),mul(x,fu)]
    V = add((2,mul(y,diff(diff(B,0),0))),(-2,mul(A,diff(diff(A,0),0))),
            (-1,mul(diff(A,0),diff(A,0))))
    Hxx = add((2,mul(y,diff(diff(B,1),1))),(-2,mul(A,diff(diff(A,1),1))),
              (-1,mul(diff(A,1),diff(A,1))))
    assert Hxx == add((220,mul(u,fx)),(1,mul(x,fu)))
    assert all(not f.get(e,ZERO) for f in Jplus+[U] for e in minus)
    assert all(not f.get(e,ZERO) for f in Jminus+[V] for e in plus)
    vector = lambda f,es:[f.get(e,ZERO) for e in es]
    for js,es in ((Jplus,plus),(Jminus,minus)):
        assert reduce_columns([vector(f,es) for f in js],[ZERO]*6)[1] == 2
    assert reduce_columns([vector(f,minus) for f in Jminus+[V]],[ZERO]*6)[1] == 3
    quadratic_columns = columns+[[f.get(e,ZERO) for e in E] for f in (U,V)]
    assert reduce_columns(quadratic_columns,[ZERO]*23)[1] == 17
    minus_solution,_,_,minus_values,_ = reduce_columns(
        [vector(f,minus) for f in Jminus],vector(reduced,minus))
    minus_square_solution,_,_,minus_square_values,_ = reduce_columns(
        [vector(f,minus) for f in Jminus+[V]],vector(reduced,minus))
    assert minus_square_solution is not None, ('unexpected minus-character class modulo full quadratic image',minus_square_values)
    # In even Poisson coordinates the transverse second coefficient is
    # -8*third_scalar, so its only fourth negative-character contribution
    # is -(8*third_scalar)^2*V/8. No extra orbit run is needed to remove it.
    assert minus_square_solution[-1] == -8*third_scalar**2, (
        'fourth negative-character class disagrees with the cubic residual',
        minus_square_solution[-1],third_scalar)
    _,rank,annihilators,values,quotient_pivots = reduce_columns(
        [vector(f,plus) for f in Jplus+[U]],vector(reduced,plus))
    assert rank == 3 and len(annihilators) == 3
    assert values == [q(103),q(224),q(135)], ('published quartic residue mismatch',values)
    # The rows kill all Jacobian images, after reduction, and the mixed image.
    for f in images+[U]:
        vf = vector(reduce_yz(f),plus)
        assert all(not sum((a*b for a,b in zip(row,vf)),ZERO) for row in annihilators)
    da = [A]; db = [B]
    for _ in range(4):
        da.append(diff(da[-1],1)); db.append(diff(db[-1],1))
    C4 = mul(y,add((4,mul(da[0],da[4])),(2,mul(da[1],da[3])),(-2,mul(da[2],da[2]))))
    CI = mul(y,add((2,mul(da[0],da[4])),(-2,mul(da[1],da[3])),(1,mul(da[2],da[2]))))
    K1 = add((4,mul(da[0],db[4])),(-3,mul(da[1],db[3])))
    coordinates,coord_rank,_,_,covariant_pivots = reduce_columns(
        [vector(f,plus) for f in Jplus+[U,C4,CI,K1]],vector(reduced,plus))
    assert coord_rank == 6 and coordinates is not None
    result = {
        'status':'PASS','prime':P,'coefficient_field':field,
        'certificate_sha256':hashlib.sha256(raw).hexdigest(),
        'geometric_input_certificate_sha256':hashlib.sha256(geometry_raw).hexdigest(),
        'geometric_input_bound':True,
        'saved_five_jet_kernel_verified':True,'classical_relation_exactly_mu4':True,
        'classical_kernel_rank':kernel_rank,'Jacobian_rank':15,
        'first_two_gauged_jets_zero':True,
        'first_three_gauged_jets_zero':not bool(third_scalar),
        'third_gauged_jet_coefficient_relative_to_U':third_scalar,
        'optional_cubic_killing_geometric_Q2':proposed_q2,
        'exponential_gauge_checked':True,
        'corrected_G4_polynomial':[[e,c] for e,c in sorted(G4.items())],
        'corrected_G4_reduced_yz':[[e,c] for e,c in sorted(reduced.items())],
        'plus_monomial_order':plus,'plus_annihilator_rows':annihilators,
        'plus_quotient_values':values,
        'obstruction_negative_plus_quotient_values':[-v for v in values],
        'minus_class_zero_mod_Jacobian':minus_solution is not None,
        'minus_class_zero_mod_Jacobian_and_square_image':True,
        'minus_class_coefficient_relative_to_V':minus_square_solution[-1],
        'minus_class_equals_minus_eight_third_scalar_squared':True,
        'fourth_quotient_nonzero':any(values),
        'quartic_quotient_descends_to_prime_field':all(v.b == 0 for v in values),
        'covariant_basis':['C4','CI','K1'],
        'G4_covariant_coordinates_mod_J_and_U':coordinates[3:],
        'obstruction_negative_covariant_coordinates':[-c for c in coordinates[3:]],
        'mixed_image_convention':'U=4*y*B_xu-4*A*A_xu-2*A_x*A_u',
        'gauge_derivations':[[{'variable':i,'monomial':a,'coefficient':c}
                              for c,(i,a) in zip(v,fields) if c]
                             for v in (v1,v2,v3)],
        'independent_nonzero_pivot_residues':{
            'kernel':kernel_pivots,'Jacobian':jacobian_pivots,
            'plus_quotient':quotient_pivots,'covariant_basis':covariant_pivots},
        'independent_unit_minors':{
            'Jacobian':unit_minor(columns),
            'Jacobian_and_full_quadratic_image':unit_minor(quadratic_columns),
            'plus_Jacobian_and_U':unit_minor([vector(f,plus) for f in Jplus+[U]]),
            'minus_Jacobian_and_V':unit_minor([vector(f,minus) for f in Jminus+[V]]),
            'plus_Jacobian_U_and_G4':(unit_minor([vector(f,plus) for f in Jplus+[U,reduced]])
                                      if any(values) else None)},
        'P3_irreducibility_prime':17,'P3_values_mod17':p3_mod17,
        'scope':'Saved coefficient identities only. Orbit construction and NC normalization require their separate producer checks. The fourth class modulo the full quadratic image is intrinsic after the first two gauges, even if the third class is nonzero. Characteristic-zero lifting uses the unit and saturation arguments.'}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate',type=Path,nargs='?',default=Path(__file__).parent/'certificates'/'ku_mu4_degree_one_fourth_p269_quadratic.json')
    parser.add_argument('--output',type=Path)
    args = parser.parse_args()
    result = audit(args.certificate)
    body = json.dumps(result,indent=2,default=encode)+'\n'
    if args.output:
        args.output.write_text(body)
    print(body,end='')
