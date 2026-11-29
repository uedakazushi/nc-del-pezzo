"""Exact arithmetic in F_p[w]/(w^2-d), with an explicit scalar-pair format.

No integer encoding is used for extension elements.  The two coordinates
remain separate throughout addition, multiplication, inversion and JSON
serialization.  This small field adapter is used by the orbit calculation.
"""
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt


@dataclass(frozen=True, slots=True)
class QuadraticFiniteField:
    p: int
    d: int

    def __post_init__(self):
        if self.p < 3 or self.p % 2 == 0:
            raise ValueError("An odd prime is required")
        if any(self.p % q == 0 for q in range(3, isqrt(self.p)+1, 2)):
            raise ValueError("The characteristic must be prime")
        object.__setattr__(self, "d", self.d % self.p)
        if pow(self.d, (self.p-1)//2, self.p) != self.p-1:
            raise ValueError("d must be a quadratic nonresidue")

    def __call__(self, value=0, second=None):
        if isinstance(value, QuadraticElement):
            if value.field != self:
                raise TypeError("Incompatible quadratic fields")
            if second is not None:
                raise TypeError("Unexpected second coordinate")
            return value
        if second is not None:
            return QuadraticElement(self, self.base(value), self.base(second))
        if isinstance(value, (list, tuple)):
            if len(value) != 2:
                raise ValueError("An extension scalar must have two coordinates")
            return self(value[0], value[1])
        return QuadraticElement(self, self.base(value), 0)

    def base(self, value):
        q = Fraction(value)
        return q.numerator*pow(q.denominator, -1, self.p) % self.p

    def description(self):
        return {"prime": self.p, "degree": 2,
                "modulus": [(-self.d) % self.p, 0, 1],
                "scalar_format": "[a,b] means a+b*w, with w^2=d"}


@dataclass(frozen=True, slots=True, eq=False)
class QuadraticElement:
    field: QuadraticFiniteField
    a: int
    b: int

    def __bool__(self):
        return bool(self.a or self.b)

    def __eq__(self, other):
        try:
            other = self.field(other)
        except (TypeError, ValueError, ZeroDivisionError):
            return False
        return self.a == other.a and self.b == other.b

    def __hash__(self):
        return hash(self.a) if self.b == 0 else hash((self.field, self.a, self.b))

    def __neg__(self):
        p = self.field.p
        return QuadraticElement(self.field, -self.a % p, -self.b % p)

    def __add__(self, other):
        other = self.field(other)
        p = self.field.p
        return QuadraticElement(self.field, (self.a+other.a) % p, (self.b+other.b) % p)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.field(other))

    def __rsub__(self, other):
        return self.field(other) + (-self)

    def __mul__(self, other):
        other = self.field(other)
        p, d = self.field.p, self.field.d
        return QuadraticElement(self.field,
                                (self.a*other.a+d*self.b*other.b) % p,
                                (self.a*other.b+self.b*other.a) % p)

    __rmul__ = __mul__

    def inverse(self):
        if not self:
            raise ZeroDivisionError("Zero has no inverse")
        p, d = self.field.p, self.field.d
        norm = (self.a*self.a-d*self.b*self.b) % p
        inv = pow(norm, -1, p)
        return QuadraticElement(self.field, self.a*inv % p, -self.b*inv % p)

    def __truediv__(self, other):
        return self*self.field(other).inverse()

    def __rtruediv__(self, other):
        return self.field(other)*self.inverse()

    def __pow__(self, exponent, modulus=None):
        if modulus is not None and modulus != self.field.p:
            raise ValueError("The modulus must equal the field characteristic")
        if exponent < 0:
            return self.inverse()**(-exponent)
        result, base = self.field(1), self
        while exponent:
            if exponent & 1:
                result *= base
            base *= base
            exponent >>= 1
        return result

    def __mod__(self, modulus):
        if modulus != self.field.p:
            raise ValueError("Extension coefficients may only be reduced modulo their characteristic")
        return self

    def __int__(self):
        if self.b:
            raise TypeError("A non-prime-field element cannot be converted to an integer")
        return self.a

    def to_pair(self):
        return [self.a, self.b]

    def __repr__(self):
        return f"Fp2({self.field.p},{self.field.d};{self.a},{self.b})"
