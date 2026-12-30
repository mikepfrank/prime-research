"""Finite checks for the bounded-sum argument in Note 06.

Only the examples call a reference sieve.  cover() works on any supplied set.
Use Python 3.11+ with assertions enabled.  All arithmetic is integral.
"""

from collections import deque
from itertools import combinations
from math import gcd, isqrt


def primes(limit):
    sieve = bytearray(b"\1") * (limit + 1)
    sieve[0:2] = b"\0\0"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i::i] = bytes((limit - i*i)//i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def cover(X, A):
    """Certify representations by paths, retaining one quadruple per step."""
    assert A and all(1 <= a <= X for a in A)
    pairs = {}
    for j, b in enumerate(A):
        for a in A[:j+1]:
            pairs[a+b] = (a, b)
    sums = sorted(pairs)
    span = sums[-1] - sums[0]
    cap = (X + span + 1)//len(sums)
    bound = 2*cap - 1
    delta = {1: None}
    for j, b in enumerate(sums):
        for a in sums[j+1:]:
            if a-b > X:
                break
            delta[a-b] = pairs[a] + pairs[b]
    # Each marked bit refers to a vertex.  Shift a single adjacency mask
    # instead of scanning the entire edge set anew at each vertex.
    pattern = sum((1 << (X-d)) + (1 << (X+d)) for d in delta)
    unseen = (1 << (X+1)) - 2
    queue = deque([0])
    pred = [0] * (X+1)
    depth = [0] * (X+1)
    while unseen:
        v = queue.popleft()
        fresh = (pattern >> (X-v)) & unseen
        unseen ^= fresh
        while fresh:
            j = (fresh & -fresh).bit_length() - 1
            fresh &= fresh - 1
            pred[j], depth[j] = v, depth[v]+1
            queue.append(j)
    radius = max(depth)
    farthest = depth.index(radius)
    assert radius <= bound
    support = set(A)
    max_r = max_k = 0
    for n in range(1, X+1):
        j, value, r, k = n, 0, 0, 0
        path = [n]
        while j:
            diff = j - pred[j]
            step = delta[abs(diff)]
            sign = 1 if diff > 0 else -1
            if step is None:
                assert abs(diff) == 1
                r += diff
            else:
                a, b, c, d = step
                assert {a, b, c, d} <= support
                value += sign*(a+b-c-d)
                k += 1
            j = pred[j]
            path.append(j)
        assert len(path) == depth[n]+1 and k+abs(r) <= depth[n]
        assert value+r == n and -value-r == -n
        if n == farthest:
            even = path[::2]
            assert len(even) <= cap
            assert all(abs(i-j) not in delta for i, j in combinations(even, 2))
        max_r, max_k = max(max_r, abs(r)), max(max_k, k)
    return len(pairs), bound, radius, max_r, max_k


def direct_distances(X, A):
    """Independent definition.  Form each translate and intersect as sets."""
    translated = [{v+a+b for a in A for b in A} for v in range(X+1)]
    done, diameter = {0}, 0
    while len(done) <= X:
        done |= {i for i in range(X+1) if any(
            abs(i-j) == 1 or translated[i] & translated[j] for j in done)}
        diameter += 1
    return diameter


def main():
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    count = targets = 0
    for X in range(1, 11):
        for k in range(1, X+1):
            for A in combinations(range(1, X+1), k):
                result = cover(X, A)
                assert result[2] == direct_distances(X, A)
                count += 1
                targets += X
    print("Arbitrary nonempty subsets for X=1..10:", count)
    print("Positive targets checked there:", targets)
    X = 5000
    P = primes(X)
    print("Reference interval [1,%d], primes %d" % (X, len(P)))
    print("family           |A|  |A+A|  bound  radius  max|r|  max blocks")
    cases = [
        ("all", P), ("left cluster", P[:80]), ("right cluster", P[-80:]),
        ("two clusters", P[:40]+P[-40:]), ("every eighth", P[7::8]),
    ]
    for m in (6, 30, 210):
        cases.append(("1 mod %d" % m, [p for p in P if p % m == 1]))
    cases.append(("singleton", [P[-1]]))
    for name, A in cases:
        size, bound, depth, r, k = cover(X, A)
        print(f"{name:16s} {len(A):3d} {size:6d} {bound:6d} {depth:7d} {r:7d} {k:11d}")
        g = gcd(*(p-A[0] for p in A))
        if g:
            assert r >= min(X, g//2)
    print("All witnesses and congruence lower bounds passed.")


if __name__ == "__main__":
    main()
