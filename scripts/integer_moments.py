"""Recover a prime list from two moments, in standard Python integer arithmetic.

This independent check of witness_completeness.py takes no files as input.
Its sources are ordinary sums over integers for 20 zeta values. It calls
no primality, zeta, logarithm, root, sieve or special-function routines.
"""
from hashlib import sha256


WORK_BITS = 1960
UNIT = 1 << WORK_BITS
CUTOFF = 2048
LAST_TERM = 1024
CELL_BITS = 1840


def up(n, d):
    return -(-n // d)


def zeta_minus_one(s):
    """Outward bounds in units of 2^-1960 for zeta(s)-1."""
    if s < 201:
        raise ValueError("This experiment uses exponents >= 201.")
    lower = 0
    for n in range(2, LAST_TERM+1):
        term = UNIT // n**s
        if not term:
            break  # All subsequent floors are zero.
        lower += term
    tail = up(UNIT, (s-1)*LAST_TERM**(s-1))
    return lower, lower + (LAST_TERM-1) + tail


def log_zeta(s):
    """Use log(1+z) = sum_{j>=1} (z/(1+z))^j / j, with a geometric tail."""
    x, y = zeta_minus_one(s)
    a = (x*UNIT) // (UNIT+x)
    b = up(y*UNIT, UNIT+y)
    if not (0 <= a <= b <= UNIT//2):
        raise ArithmeticError("logarithm argument")
    v, w = a, b
    low = high = 0
    j = 1
    while w > 2:
        low += v // j
        high += up(w, j)
        v = v*a // UNIT
        w = up(w*b, UNIT)
        j += 1
    return low, high + 2*w


def moment_cell(s):
    """Return floor(2^CELL_BITS * P(s)) after enclosing both endpoints."""
    intervals = {}
    count = CUTOFF // s
    for j in range(count, 0, -1):
        a, b = log_zeta(s*j)
        a -= up(3*UNIT, 1 << CUTOFF)
        for k in range(2, count//j + 1):
            lower, upper = intervals[j*k]
            a -= up(upper, k)
            b -= lower // k
        intervals[j] = max(0, a), b
    low, high = intervals[1]
    cell = low >> (WORK_BITS-CELL_BITS)
    if cell != high >> (WORK_BITS-CELL_BITS):
        raise ArithmeticError("insufficient precision for a unique dyadic cell")
    return cell


def decode(limit, s, first_cell, second_cell):
    """Use only an upper bound for the first moment and a lower for the next."""
    upper = (first_cell+1) << (WORK_BITS-CELL_BITS)
    lower = second_cell << (WORK_BITS-CELL_BITS)
    found = []
    while lower > 0:
        candidate = upper // lower
        if candidate < 2 or (candidate-1)**s * upper >= UNIT:
            raise ArithmeticError("the two bounds did not isolate an integer")
        if candidate > limit:
            return found, candidate
        if found and candidate <= found[-1]:
            raise ArithmeticError("order")
        found.append(candidate)
        power = candidate**s
        upper -= UNIT // power
        lower -= up(UNIT, candidate*power)
    raise ArithmeticError("lost positivity")


def run():
    cells = [moment_cell(s) for s in (201, 202)]
    found, beyond = decode(500, 201, *cells)
    print(f"Integer sums through {LAST_TERM}, {WORK_BITS} working bits, {CELL_BITS} bits per moment")
    for s, cell in zip((201, 202), cells):
        key = sha256(str(cell).encode("ascii")).hexdigest()
        print(f"P({s}) truncated numerator SHA-256: {key}")
    print(f"Starting from empty: {len(found)} positives through 500, next {beyond}")
    print("Results:", " ".join(map(str, found)))
    return cells, found, beyond


if __name__ == "__main__":
    run()
