"""Test a fixed Frobenius-class rule on squarefree inputs in actual windows.

The field is the splitting field of T^3-2. E, T, R denote the identity,
transpositions and three-cycles. No Lean installation is needed.
"""
from collections import Counter, deque
from fractions import Fraction
from itertools import permutations, product
from math import exp, fsum, gamma, isqrt, log, log1p, pi

from check_shtuka_windows import window


def expect(test, detail):
    if not test:
        raise ArithmeticError(detail)


def compose(a, b):
    return tuple(a[i] for i in b)


def invariants(elements, mul):
    """Return conjugacy classes and (stabilizer size, delta, b) for each.

    Saturated subsets represent subsets of the quotient by the target's
    translation stabilizer. Keep only products from which the target can
    actually be reached. Enumerate every such product, including translates.
    """
    one = elements[0]
    inv = {a: next(b for b in elements if mul(a, b) == one) for a in elements}
    classes = []
    for a in elements:
        c = frozenset(mul(mul(g, a), inv[g]) for g in elements)
        if c not in classes:
            classes.append(c)

    def times(a, b):
        return frozenset(mul(g, h) for g in a for h in b)

    for a, b in product(classes, repeat=2):
        counts = Counter(mul(g, h) for g in a for h in b)
        for c in classes:
            expect(len({counts[g] for g in c}) == 1, "noncentral product law")

    info = {}
    for target in classes:
        h = frozenset(g for g in elements if times({g}, target) == target)
        good = set()
        for cl in classes:
            if len(times(cl, h)) == len(h):
                good.update(cl)
        graph, reverse = {}, {}
        queue = deque([h])
        while queue:
            state = queue.popleft()
            if state in graph:
                continue
            graph[state] = set()
            for cl in classes:
                new = times(state, cl)
                if len(new) > len(target):
                    continue
                cost = int(not cl.issubset(good))
                graph[state].add((new, cost))
                reverse.setdefault(new, set()).add(state)
                queue.append(new)
        relevant = {target}
        queue = deque([target])
        while queue:
            current = queue.popleft()
            for prev in reverse.get(current, set()) - relevant:
                relevant.add(prev)
                queue.append(prev)
        best = {h: 0}
        queue = deque([h])
        while queue:
            state = queue.popleft()
            for new, cost in graph[state]:
                if new not in relevant:
                    continue
                if cost:
                    expect(len(new) > len(state), "noncentral step without growth")
                if best.get(new, -1) < best[state] + cost:
                    best[new] = best[state] + cost
                    queue.append(new)
        expect(best[target] <= len(target) // len(h) - 1, "step bound")
        info[target] = len(h), Fraction(len(good), len(elements)), best[target]
    return classes, info


def group_tests():
    s3 = list(permutations(range(3)))
    classes, info = invariants(s3, compose)
    named = {len(c): c for c in classes}
    for name, size, expected in (("E", 1, (1, Fraction(1, 6), 0)),
                                 ("T", 3, (3, Fraction(1), 0)),
                                 ("R", 2, (1, Fraction(1, 6), 1))):
        row = info[named[size]]
        expect(row == expected, name)
        print("S3", name, "stabilizer size", row[0], "delta", row[1], "b", row[2])
    both = list(product(s3, repeat=2))
    _, doubled = invariants(both, lambda a, b: (compose(a[0], b[0]), compose(a[1], b[1])))
    for c, d in product(classes, repeat=2):
        a, b = info[c], info[d]
        expect(doubled[frozenset(product(c, d))] == (a[0] * b[0], a[1] * b[1], a[2] + b[2]),
               "product group")
    print("S3 x S3, nine classes checked, (R,R) has delta 1/36 and b 2")
    for group in (list(permutations(range(4))), list(permutations(range(5)))):
        cls, data = invariants(group, compose)
        print("Group of order", len(group), "classes checked", len(cls),
              "max b", max(t[2] for t in data.values()))


def prime_type(p):
    if p % 3 == 2:
        return 1
    return 0 if pow(2, (p - 1) // 3, p) == 1 else 2


def state_tables(limit):
    # 0, 1, 2 represent E, T, R. 3 is a non-single-class support.
    # 4 means the number is excluded or, in the second table, not a prime here.
    step = ((0, 1, 2, 3, 4), (1, 3, 1, 1, 4), (2, 1, 3, 3, 4))
    prime = bytearray([1]) * (limit + 1)
    for i in range(2, isqrt(limit) + 1):
        if prime[i]:
            prime[i*i::i] = bytes((limit - i*i) // i + 1)
    states = bytearray(limit + 1)
    actual = bytearray([4]) * (limit + 1)
    for stride in [2, 3] + [i * i for i in range(5, isqrt(limit) + 1) if prime[i]]:
        states[::stride] = bytes([4]) * (limit // stride + 1)
    for p in range(5, limit + 1, 2):
        if prime[p]:
            kind = prime_type(p)
            actual[p] = kind
            if kind:
                transition = step[kind]
                for m in range(p, limit + 1, p):
                    states[m] = transition[states[m]]
    return states, actual


def check_small(states, actual):
    """Recompute using direct root counts and two normalized characters."""
    sign = [1, -1, 1]
    trace = [Fraction(1), Fraction(0), Fraction(-1, 2)]
    signatures = list(zip(sign, trace))
    for n in range(5, 3001):
        if actual[n] != 4:
            roots = sum(pow(x, 3, n) == 2 for x in range(n))
            expect(roots == [3, 1, 0][actual[n]], ("root count", n))
        if n % 2 == 0 or n % 3 == 0 or any(n % (d*d) == 0 for d in range(2, isqrt(n) + 1)):
            expect(states[n] == 4, ("eligibility", n))
            continue
        parity, character = 1, Fraction(1)
        for d in range(5, n + 1, 2):
            if n % d == 0 and actual[d] != 4:
                parity *= sign[actual[d]]
                character *= trace[actual[d]]
        key = (parity, character)
        expected = signatures.index(key) if key in signatures else 3
        expect(states[n] == expected, ("character product", n))
    print("Root counts and normalized character check through 3000 passed")
    lo, hi = window(20)
    expect(lo <= 7927 < 31 * 277 <= hi, "example window")
    for p in (31, 277, 7927):
        roots = [x for x in range(p) if x**3 % p == 2]
        expect(actual[p] == 0 and len(roots) == 3, "split prime example")
        print("Three roots modulo", p, roots)
    expect(states[7927] == states[8587] == 0 and actual[8587] == 4, "example labels")
    print("7927 and 8587 = 31 * 277 have the same E signature in window 20")


def leading_terms(states, actual, level):
    lo, hi = window(level)
    # Finite Euler product only. Include the excluded primes 2 and 3.
    log_product = -log(3) / 6 + fsum(
        log1p(-1 / p) / 6 + (log1p(1 / p) if actual[p] == 0 else 0)
        for p in range(5, hi + 1, 2) if actual[p] != 4
    )
    v = log(level)**2
    e = gamma(7 / 6) / exp(log_product) / v**(1 / 6)
    print("Heuristic finite comparison at level", level, "(no Euler-product tail bound)")
    print("Truncated central product", format(exp(log_product), ".8f"))
    for j, trend in enumerate((e, pi**2 / (3 * v), 6 * e / log(v))):
        observed = actual.count(j, lo, hi + 1) / states.count(j, lo, hi + 1)
        print("ETR"[j], "precision %.6f, leading expression %.6f" % (observed, trend))


def main():
    group_tests()
    levels = (10, 15, 20, 25, 30, 40, 50)
    states, actual = state_tables(window(max(levels))[1])
    check_small(states, actual)
    print("Squarefree and coprime to 6. Each fraction is genuine primes / all matching integers.")
    print("level   lower    upper    E                T                R")
    for n in levels:
        lo, hi = window(n)
        row = []
        for j in range(3):
            hits = states.count(j, lo, hi + 1)
            truth = actual.count(j, lo, hi + 1)
            expect(hits >= truth, "counts")
            row.append(f"{truth}/{hits}")
        print(f"{n:5d} {lo:8d} {hi:8d}    " + "   ".join(k.ljust(14) for k in row).rstrip())
    leading_terms(states, actual, max(levels))


if __name__ == "__main__":
    main()
