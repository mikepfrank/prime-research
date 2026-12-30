"""Small finite controls for Note 06, using only exact integer arithmetic.

Check given ordinary examples by enumerating tiny grids, independently on
the rational and residue sides. No Lean installation is used or required.
"""

from itertools import product
from math import gcd, isqrt


def centered(x, q):
    return (x+q//2) % q - q//2


def cost(z, q):
    """Minimum simultaneous multiplier cost on a small residue vector."""
    # The pivot is one. Larger multipliers cannot improve the current value.
    best = max(1, *(abs(centered(a, q)) for a in z))
    d = 2
    while d < best:
        best = min(best, max(d, *(abs(centered(d*a, q)) for a in z)))
        d += 1
    return best


def primitive_charts(ell, n, dim):
    """One point per unit orbit, pivot at the first unit."""
    q = ell**n
    for j in range(dim):
        for prefix in product(range(0, q, ell), repeat=j):
            for suffix in product(range(q), repeat=dim-j-1):
                yield prefix+(1,)+suffix


def check_linear():
    # a*y=c. Include inconsistent, degenerate and nonunit denominator cases.
    ell, n = 3, 6
    q = ell**n
    charts = list(primitive_charts(ell, n, 2))
    checked = 0
    for a, c in product(range(-8, 9), repeat=2):
        for B in (1, 2, 4, 8):
            assert q > (abs(a)+abs(c))*B and B < ell**(n//2)
            exact = {(b, y) for b in range(1, B+1) for y in range(-B, B+1)
                     if a*y == c*b and gcd(b, y) == 1}
            lifted = set()
            for z in charts:
                if z[0] % (ell**((n+1)//2)) == 0 or (a*z[1]-c*z[0]) % q:
                    continue
                for d in range(1, B+1):
                    b, y = (centered(d*v, q) for v in z)
                    if max(abs(b), abs(y)) > B:
                        continue
                    assert b and a*y == c*b
                    g = gcd(b, y)*(1 if b > 0 else -1)
                    lifted.add((b//g, y//g))
            assert lifted == exact
            checked += 1
    print("Linear cases, all primitive rational points vs local lifts:", checked)


def check_quadratic():
    # y^2=t, including t=7, which has 3-adic roots but no rational root.
    ell, n = 3, 8
    q, B = ell**n, 8
    charts = list(primitive_charts(ell, n, 2))
    assert q > (64+1)*B**2 and B < ell**(n//2)
    admitted, small = [], []
    for t in range(-9, 65):
        local = [z for z in charts if z[0] % (ell**((n+1)//2)) and
                 (z[1]**2-t*z[0]**2) % q == 0]
        if local:
            admitted.append(t)
        if any(cost(z, q) <= B for z in local):
            small.append(t)
    assert 7 in admitted and 7 not in small and small == [i*i for i in range(B+1)]
    print("y^2=t, -9 <= t <= 64, modulus", q, "budget", B)
    print("Ordinary local hits:", len(admitted), "short hits:", small)


def check_joint():
    # Independent exhaustive multiplier scan including nonunit multipliers.
    cnt = 0
    for n in range(1, 5):
        q = 3**n
        for z in primitive_charts(3, n, 3):
            h = cost(z, q)
            brute = min(max(d, *(abs(centered(d*a, q)) for a in z))
                        for d in range(1, q+1))
            ind = [cost((1, a), q) for a in z if a != 1]
            norm = 1
            for b in ind:
                norm *= b
            assert h == brute and max([1]+ind) <= h <= norm
            cnt += 1
    print("Two free coordinates, exhaustive joint costs at levels 1..4:", cnt)


def check_infinity():
    # F(y,z) = product((yz)^2 - k). For each prime choose a square k.
    for ell in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        for n in (2, 3, 4, 8, 16):
            q = ell**n
            z = (ell**(n-1), 1, 0)
            b, y, w = z
            assert all((y*y*w*w - k*b**4) % q == 0 for k in (13, 17, 221))
            assert b % q and not b % (ell**((n+1)//2)) and ell*b % q == 0
            assert cost(z, q) <= ell
    print("Infinity trap: all 50 points passed the naive nonzero test,")
    print("all 50 were rejected by the denominator-depth test.")


def check_rotations():
    # Exact comparisons in the coordinate example in orientations.md.
    print("3-adic digit tests (denominator unrestricted in joint cost)")
    print(" n             Q     5/2   sqrt(7)   floor(sqrt(Q))  least |u|, d<=n")
    z, q = 1, 3
    for n in range(2, 25):
        roots = [z+k*q for k in range(3) if ((z+k*q)**2-7) % (3*q) == 0]
        assert len(roots) == 1
        z, q = roots[0], 3*q
        if n % 4:
            continue
        rat = cost((1, 5*pow(2, -1, q)), q)
        h = cost((1, z), q)
        u = min(abs(centered(d*z, q)) for d in range(1, n+1))
        assert rat == 5 and q <= 7*h*h and h <= isqrt(q)
        print(f"{n:2d} {q:13d} {rat:7d} {h:9d} {isqrt(q):16d} {u:18d}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    check_linear()
    check_quadratic()
    check_joint()
    check_infinity()
    check_rotations()
