"""Integer-only controls for the one-phase statement in note 04."""
from math import isqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def sieve(limit):
    values = bytearray([1])*(limit+1)
    values[:2] = b"\0\0"
    for p in range(2, isqrt(limit)+1):
        if values[p]:
            values[p*p::p] = bytes(1+(limit-p*p)//p)
    return values


def rates(limit=10_000_000):
    # x = {sqrt(n)}, y = {sqrt(n)+n/5}. Each passes if <3/5.
    # floor(5*sqrt(n)) is exact at all endpoints.
    primes = sieve(limit)
    counts = [[0]*5 for _ in range(5)]
    nonsquare_rejects = 0
    print("A: {sqrt(n)} < 3/5. B: {sqrt(n)+n/5} < 3/5.")
    print("Counts and joint acceptance fractions in reduced classes modulo 5")
    print("       X  r  integers   primes   both_N   both_P   rate_N    rate_P     limit")
    for n in range(1, limit+1):
        r = n % 5
        bucket = isqrt(25*n) % 5
        flags = (bucket < 3, (bucket+r) % 5 < 3)
        joint = flags[0] and flags[1]
        row = counts[r]
        row[0] += 1
        row[1] += primes[n]
        row[2] += joint
        row[3] += joint*primes[n]
        # One integer k with k < sqrt(n) < k+1. Misses the squares.
        if not bucket:
            k = isqrt(n)
            if k*k == n:
                require(not primes[n], "square accepted as prime by sieve")
                nonsquare_rejects += 1
                row[4] += 1
        if n in (10000, 100000, 1000000, limit):
            for a in range(1, 5):
                N, P, u, v, _ = counts[a]
                proportion = sum(j < 3 and (j+a) % 5 < 3 for j in range(5))/5
                print(f"{n:8} {a:2} {N:9} {P:8} {u:8} {v:8}  "
                      f"{u/N:.6f}  {v/P:.6f}  {proportion:7.1f}")
    require(nonsquare_rejects == isqrt(limit), "boundary count")
    coprime = sum(counts[r][4] for r in range(1, 5))
    require(coprime == isqrt(limit)-isqrt(limit)//5, "reduced-class boundaries")
    print(f"Open interval test rejects {nonsquare_rejects} squares through {limit}, "
          f"including {coprime} coprime to 5.")
    print("The open interval test rejects no primes.")


if __name__ == "__main__":
    rates()
