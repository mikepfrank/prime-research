"""Direct finite box counts for Note 06. Fixed examples in dimension 2 and 3.

Tests only elementary arithmetic claims. No calls into a formal flag system.
"""

from itertools import product
from math import log, prod


def image_size(q, z, B):
    if len(z) == 1:
        a, = z
        return len({(x-a*d) % q for d, x in product(range(B), repeat=2)})
    a, b = z
    return len({((x-a*d) % q, (y-b*d) % q)
                for d, x, y in product(range(B), repeat=3)})


def cross(v, w):
    a, b, c = v
    x, y, z = w
    return (b*z-c*y, c*x-a*z, a*y-b*x)


def radii(q, z):
    """All small relation lengths for a line, by signed enumeration.

    In [-q+1,q-1] a relation other than zero can be signed so d>0.
    List every lift, including non-centered ones. q times the axes
    supply any remaining directions. Intended for a small toy grid.
    """
    vectors = []
    for d in range(1, q):
        choices = []
        for a in z:
            r = (d*a) % q
            choices.append((r, r-q) if r else (0,))
        for tail in product(*choices):
            v = (d,)+tail
            vectors.append((max(map(abs, v)), v))
    first, normal = None, None
    radii_found = []
    for norm, v in sorted(vectors):
        if first is None:
            first = v
        elif len(z) == 1:
            if first[0]*v[1] == first[1]*v[0]:
                continue
        elif normal is None:
            tmp = cross(first, v)
            if not any(tmp):
                continue
            normal = tmp
        elif not sum(a*b for a, b in zip(normal, v)):
            continue
        radii_found.append(norm)
        if len(radii_found) == len(z)+1:
            break
    return first, tuple(radii_found+[q]*(1+len(z)-len(radii_found)))


def check_grids():
    total = short = directions = 0
    extreme = [1.0, 1.0]
    # Every side from 1 to Q at the small levels. At Q=27 in the
    # projective plane include every side through 5 plus 9 and 27.
    for dim in (2, 3):
        for q in (3, 9, 27):
            sides = range(1, q+1) if dim == 2 or q < 27 else (1, 2, 3, 4, 5, 9, 27)
            for z in product(range(q), repeat=dim-1):
                w, lengths = radii(q, z)
                directions += 1
                for B in sides:
                    out = image_size(q, z, B)
                    if B == q:
                        assert out == q**(dim-1)
                    if 2*(B-1)**2 < q:
                        expected = B**dim-prod(max(0, B-abs(x)) for x in w)
                        assert out == expected
                        assert B**(dim-1)*min(B, lengths[0]) <= out
                        assert out <= dim*B**(dim-1)*min(B, lengths[0])
                        short += 1
                    predicted = prod(min(B, j) for j in lengths)
                    assert out * (4*(dim+1)**2)**(dim*dim) >= predicted
                    assert out <= (3*dim)**dim * predicted
                    total += 1
                    extreme[0] = min(extreme[0], out / predicted)
                    extreme[1] = max(extreme[1], out / predicted)
    print("Total directions:", directions, "image counts:", total)
    print("Exact chain formula checked:", short)
    print("Observed counts / product of clipped radii: %.6f to %.6f" % tuple(extreme))


def examples(n):
    # Choose the simple roots 1 and 0 at level one.
    a, b, q = 1, 0, 3
    for _ in range(1, n):
        a, = [a+i*q for i in range(3) if ((a+i*q)**2-7) % (3*q) == 0]
        b, = [b+i*q for i in range(3)
              if ((b+i*q)**3-(b+i*q)-3) % (3*q) == 0]
        q *= 3
    return ((2, 4), (a, 7), (b, b*b % q))


def check_examples():
    print("Successive radii for (1,2,4), (1,sqrt(7),7), (1,alpha,alpha^2)")
    for n in (3, 4, 5, 6, 7, 8, 9, 10):
        q = 3**n
        rows = []
        for j, z in enumerate(examples(n)):
            shortest, lengths = radii(q, z)
            assert prod(lengths) <= q*q
            if j == 0:
                assert lengths[0] == 4
            if j == 1:
                assert 7*lengths[0]**2 >= q
            if j == 2:
                # Norm of a(A^2-1)+bA+c in Z[A]/(A^3-A-3).
                a, b, c = shortest
                c0, c1, c2 = (c-a, b, a), (3*a, c, b), (3*b, 3*a+b, c)
                norm = sum(x*y for x, y in zip(c0, cross(c1, c2)))
                assert norm != 0 and norm % (q*q) == 0
            rows.append(lengths)
        print(f"n={n:2d}", *rows)
    n = 6
    q = 3**n
    print("Actual finite log_Q counts, Q=729 (not a model pairing)")
    print("t    rational quadratic     cubic")
    for t in range(5):
        y = [log(image_size(q, z, 3**t), q) for z in examples(n)]
        print(f"{t:1d} " + " ".join(f"{v:9.6f}" for v in y))
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    check_grids()
    check_examples()
