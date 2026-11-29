#!/usr/bin/env python3
"""Audit the grading and periodicization used for the intrinsic point window.

2026-11-30 / v0.31.  Python 3 and SymPy, exact rational polynomial arithmetic.

This imports the exact point matrix factorization,
then independently reconstructs the finite P-resolution and Shamash tail.
The categorical Orlov comparison is a manuscript proof, not a CAS result.
"""
import importlib.util
from pathlib import Path
import sympy as s

source = Path(__file__).resolve().with_name("verify_kuznetsov_point_input.py")
spec = importlib.util.spec_from_file_location("point_input", source)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

D, indices, ids = m.D, m.indices, m.ids
hdeg = [3 - parity - mask.bit_count() for parity, mask, v in indices]
internal = [2*mask.bit_count() + v for parity, mask, v in indices]
gen = [d + 3*n - 4 for d, n in zip(internal, hdeg)]
parity = [(e + mask.bit_count()) % 2 for e, mask, v in indices]
assert all(p == (1-n) % 2 for p, n in zip(parity, hdeg))
partial, homotopy = s.zeros(16), s.zeros(16)
for row in range(16):
    for col in range(16):
        if not D[row, col]:
            continue
        delta = hdeg[row]-hdeg[col]
        assert delta in (-1, 1)
        target = partial if delta == -1 else homotopy
        target[row, col] = D[row, col]
        expected = gen[col] - gen[row] + (0 if delta == -1 else 6)
        assert all(ix+iu+2*iy+3*iz == expected
                   for (ix,iu,iy,iz), coeff in
                   s.Poly(D[row,col],m.x,m.u,m.y,m.z).terms())
assert (partial*partial).applyfunc(s.expand) == s.zeros(16)
assert (homotopy*homotopy).applyfunc(s.expand) == s.zeros(16)
assert (partial*homotopy+homotopy*partial-m.F*s.eye(16)).applyfunc(m.reduce_c) == s.zeros(16)

expected_E = [[0,1], [1,1,2,2,3,4], [2,3,4,4,5,5], [5,6]]
actual_E = [sorted(gen[k] for k in range(16) if hdeg[k] == n)
            for n in range(4)]
assert actual_E == expected_E
t = s.symbols("t")
numerator = s.expand(sum((-1)**n * sum(t**d for d in ds)
                         for n,ds in enumerate(actual_E)))
assert s.expand(numerator-(1+t)*(1-t)**2*(1-t**3)) == 0
assert s.cancel(numerator/((1-t)**2*(1-t*t)*(1-t**3))-1/(1-t)) == 0

augmentation = s.zeros(1,16)
augmentation[0,ids[1,3,0]] = 1
augmentation[0,ids[1,3,1]] = m.t
assert (augmentation*partial).subs(m.evaluation).applyfunc(s.expand) == s.zeros(1,16)

def shamash_basis(n):
    return [(k,(n-hdeg[k])//2) for k in range(16)
            if hdeg[k] <= n and (n-hdeg[k]) % 2 == 0]

def shamash_map(n):
    source, target = shamash_basis(n), shamash_basis(n-1)
    result=s.zeros(len(target),len(source))
    for row,(rk,rj) in enumerate(target):
        for col,(ck,cj) in enumerate(source):
            if rj == cj:
                result[row,col] += partial[rk,ck]
            if rj == cj-1:
                result[row,col] += homotopy[rk,ck]
    return result

W = [0,1,2,2,3,3,4,5]
for n in range(3,9):
    basis=shamash_basis(n)
    assert sorted(gen[k]+6*j for k,j in basis) == [d+3*n-4 for d in W]
    assert all(parity[k] == (1-n)%2 for k,j in basis)
for n in range(2,9):
    # Over A=P/(F), the squared Shamash differential is zero.
    square = shamash_map(n-1)*shamash_map(n)
    square = square.applyfunc(m.reduce_c)
    assert all(s.rem(entry,m.F,m.z).expand() == 0 for entry in square)

even = [k for k in range(16) if parity[k] == 0]
odd = [k for k in range(16) if parity[k] == 1]
assert [k for k,j in shamash_basis(3)] == even
assert [k for k,j in shamash_basis(4)] == odd
assert shamash_map(4) == D.extract(even,odd)

print("PASS: finite P-resolution generator degrees, square-zero homotopy and augmentation")
print("PASS: Hilbert series of the finite resolution is 1/(1-t)")
print("PASS: Shamash tail G3=W(-5), G4=W(-8), d4=d_10(-5)")
print("PASS: differential squares modulo F through degree eight")
print("Scope: exact polynomial/grading audit; the window equivalence is proved separately")
