"""Independent audit of ridge-results.txt. Run python -B scripts/check_energy.py."""
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"

from fractions import Fraction
from math import gcd, prod, pi
from pathlib import Path

import numpy as np
from scipy.linalg import solve, toeplitz

TABLE = Path(__file__).resolve().parents[1] / "research/ridge-results.txt"
T = .02


def factors(w):
    out = []
    for p in range(2, w+1):
        if w % p == 0:
            w //= p
            assert w % p, "Expected squarefree modulus"
            out.append(p)
        if w == 1:
            break
    return out


def cyclotomic(ps):
    # Ascending coefficients. Phi_(pn)(z) = Phi_n(z^p)/Phi_n(z), p not dividing n.
    f = [-1, 1]
    for p in ps:
        g = [0] * ((len(f)-1)*p + 1)
        g[::p] = f
        h = [0] * (len(g)-len(f)+1)
        terms = [(i, a) for i, a in enumerate(f) if a]
        for j in reversed(range(len(h))):
            h[j] = g[j+len(f)-1]
            if h[j]:
                for i, a in terms:
                    g[i+j] -= a*h[j]
        assert not any(g) and h[-1] == 1
        f = h
    return f


def exact_trace(w):
    """Sum squared coefficients of z^j mod Phi_w for j<w, divided by phi(w)."""
    f = cyclotomic(factors(w))
    d = len(f)-1
    c = np.array(f[:-1], dtype=np.int64)
    bound = max(map(abs, f))
    # Before each multiply/add use the preceding maximum to certify int64 safety.
    row = np.zeros(d, dtype=np.int64)
    row[0] = 1
    total, peak, size = 0, 0, 1
    for _ in range(w):
        assert d * size**2 < 2**63 and (1+bound)*size < 2**63
        total += int(row @ row)
        peak = max(peak, size)
        top = int(row[-1])
        row[1:] = row[:-1]
        row[0] = 0
        if top:
            row -= top*c
        size = int(np.max(np.abs(row)))
    assert row[0] == 1 and np.count_nonzero(row) == 1
    return d, Fraction(total, d), peak


def ramanujan(w, d, m):
    # R=V V* with entries c_W(i-j)/d, V has normalization 1/sqrt(d).
    ps = factors(w)
    c = [prod(p-1 if i % p == 0 else -1 for p in ps) for i in range(m)]
    if not m:
        return np.array([1., 0., 1.])
    R = toeplitz(np.array(c, dtype=float) / d)
    S = solve(R + T*np.eye(m), np.eye(m), assume_a="pos")
    U = S @ R
    j = 1 - np.trace(U)/d
    e = 1 - (2*np.trace(U) - np.sum(U*U))/d
    b = np.sum(U*S)/d
    assert abs(j - e - T*b) < 2e-12
    return np.array([e, b, j])


def original_cell(w, d, m, s):
    # Direct complex least squares at a nonzero phase, original W scaling.
    residues = [a for a in range(w) if gcd(a, w) == 1]
    idx = np.arange(m) - m//2 + 2
    frequencies = (s + 2*pi*idx)/w
    A = np.exp(-1j*np.outer(frequencies, residues))/np.sqrt(w)
    delta = d/w
    lhs = np.vstack((A.T, np.sqrt(T*delta)*np.eye(m)))
    rhs = np.vstack((np.eye(d), np.zeros((m, d))))
    C = np.linalg.lstsq(lhs, rhs, rcond=None)[0].T if m else np.empty((d, 0))
    e = np.linalg.norm(C @ A - np.eye(d))**2 / d
    b = delta*np.linalg.norm(C)**2 / d
    return np.array([e, b, e + T*b])


def main():
    rows = [r.split() for r in TABLE.read_text().splitlines()[1:] if r.strip()]
    assert len(rows) == 18
    errors, gaps = [], []
    print("      W     d   exact L_W       peak |coefficient|   worst table error (E,B,J)")
    for w in [1, 2, 6, 30, 210, 2310, 30030]:
        d, trace, peak = exact_trace(w)
        assert d == prod(p-1 for p in factors(w))
        local = []
        for v, dim, old, ratio, e, b, j in rows:
            if int(v) != w:
                continue
            assert int(dim) == d and abs(float(trace)-float(old)) <= 5.01e-5
            x = Fraction(ratio)*d
            m = int(x)
            ans = np.zeros(3)
            for length, weight in ((m, 1-(x-m)), (m+1, x-m)):
                if not weight:
                    continue
                this = ramanujan(w, d, length)
                if d <= 48:
                    other = original_cell(w, d, length, .817)
                    gaps.append(np.max(abs(this-other)))
                ans += float(weight)*this
            local.append(np.max(abs(ans-np.array([e, b, j], dtype=float))))
        errors.extend(local)
        worst = f"{max(local):.3g}" if local else "no old row"
        print(f"{w:7d} {d:5d} {str(trace):>13} {peak:16d} {worst:>23}")
    assert len(errors) == 18 and max(errors) < 5.01e-8 and max(gaps) < 1.e-11
    print(f"Passed 18 rounded rows. Largest direct complex discrepancy {max(gaps):.3g}.")


if __name__ == "__main__":
    main()
