"""Exact examples and necessary bounds; not a replay of archived MIN1 certificates."""

from fractions import Fraction
from math import gcd, isqrt


def t_map(base, value):
    z = base * value
    return z - z.numerator // z.denominator


def s_map(base, value):
    z = base / value
    return 1 / (1 + z - z.numerator // z.denominator)


def digits(base, value, length):
    result = []
    for _ in range(length):
        z = base * value
        digit = z.numerator // z.denominator
        result.append(digit)
        value = z - digit
    return result


def is_prime(number):
    return number >= 2 and all(number % d for d in range(2, isqrt(number) + 1))


def main():
    examples = [
        (3, Fraction(13, 24), [Fraction(5, 8), Fraction(7, 8), Fraction(5, 8)]),
        (3, Fraction(5, 6), [Fraction(1, 2)]),
        (3, Fraction(2, 3), [Fraction(0)]),
        (6, Fraction(14, 15), [Fraction(3, 5), Fraction(3, 5)]),
    ]
    for base, start, expected in examples:
        value = start
        for successor in expected:
            value = t_map(base, value)
            assert value == successor
        print(base, start, digits(base, start, 12))

    # Check the contraction-coordinate formulas on the exact, relevant examples.
    for base, value, _ in examples:
        p, q = value.numerator, value.denominator
        t = t_map(base, value)
        if t:
            assert t.denominator == q // gcd(base, q)
        s = s_map(base, value)
        assert s.numerator == p // gcd(base, p)

    # Exact finite table derived from ell < (2 ell/(ell+1))**r.
    for r in range(2, 7):
        allowed = [
            ell for ell in range(3, 2**r)
            if is_prime(ell) and ell < Fraction(2 * ell, ell + 1) ** r
        ]
        print({"maximum_states": 2*r + 1, "primes_not_excluded_by_bound": allowed})
    assert Fraction(118, 60) ** 6 < 59
    print("PASS: exact examples and algebraic-bound table. Archived MIN1 certificate not replayed.")


if __name__ == "__main__":
    main()
