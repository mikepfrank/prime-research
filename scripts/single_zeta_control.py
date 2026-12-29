"""One real zeta value as a control for the analytic interpolation experiment.

Standard Python 3.11+. All arithmetic in the producer and decoder is integral.
No prime list, zeta routine or primality call is used. See note-04/no-prime-list.md.
"""
from math import factorial


def tangent_number(k):
    """T[k] is the derivative of order 2*k-1 of tan(x) at x=0."""
    t = [0, 1]
    for j in range(2, k + 1):
        degree = 2*j - 2
        choose = degree  # binomial(degree, 1)
        total = 0
        for i in range(1, j):
            total += choose * t[i] * t[j-i]
            r = 2*i - 1
            choose = choose * (degree-r) * (degree-r-1) // ((r+1)*(r+2))
        t.append(total)
    return t[k]


def atan_inv(q, bits):
    """Integer bounds for 2^bits * atan(1/q) by the alternating series."""
    term = (1 << bits) // q
    j = total = 0
    while term:
        u = term // (2*j + 1)
        total += u if j % 2 == 0 else -u
        term //= q*q
        j += 1
    return total - j - 1, total + j + 1


def pi_power(s, bits):
    """Bound 2^bits * pi^s by outward-rounded binary exponentiation."""
    a, b = atan_inv(5, bits)
    c, d = atan_inv(239, bits)
    lo, hi = 16*a - 4*d, 16*b - 4*c
    low = high = 1 << bits
    while s:
        if s & 1:
            low = low*lo >> bits
            high = -((-high*hi) >> bits)
        s >>= 1
        if s:
            lo = lo*lo >> bits
            hi = -((-hi*hi) >> bits)
    return low, high


def zeta_input(s, bits):
    """Produce the floor of 2^bits*zeta(s) without Euler product factors."""
    if s < 2 or s % 2:
        raise ValueError("A positive even exponent is needed.")
    t = tangent_number(s//2)
    denominator = 2*((1 << s)-1)*factorial(s-1)
    guard = 64
    while True:
        low, high = pi_power(s, bits + guard)
        left = (low*t) // (denominator << guard)
        right = (high*t) // (denominator << guard)
        if left == right:
            return left
        guard *= 2


def decode(limit, s, bits, z):
    """Read only a dyadic input and its parameters. No previous labels loaded."""
    if s <= 2*limit or 1 << bits < 8*limit**s:
        raise ValueError("Insufficient exponent or precision for this proof.")
    guard = limit.bit_length() + 1
    unit = 1 << (bits + guard)
    current = z << guard
    found = []
    min_distance = unit
    for n in range(2, limit+1):
        power = n**s
        decision = 4*power*(current-unit) - 3*unit
        min_distance = min(min_distance, abs(decision))
        if decision > 0:
            found.append(n)
            current -= (current + power - 1)//power
    # For the proved bound the score must be farther than 1/16 from 3/4.
    if 4*min_distance <= unit:
        raise ArithmeticError("Insufficient observed decision margin.")
    return found


def run(limit):
    s = 2*limit + 2
    bits = (limit**s).bit_length() + 3
    z = zeta_input(s, bits)
    result = decode(limit, s, bits, z)
    print(f"Through {limit}: zeta({s}), {bits} fractional bits, {len(result)} positives")
    print("Results:", " ".join(map(str, result)))
    return result


if __name__ == "__main__":
    run(51)
    run(500)
