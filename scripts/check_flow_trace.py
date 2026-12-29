"""Finite algebra and normalization checks for research/note-02/flow-trace.md.

The extra compact type is synthetic. The test assumes the critical line for
the stored ordinates. It does not construct any points or verify any zeros.
"""
import math

import numpy as np
from scipy.integrate import quad_vec

from check_christoffel import params, zeros_from_literal


def check_trace(n, ordinates, rng):
    a, h, d, height = params(n)
    L = math.log(n)
    # Keep a small set of modes in and beyond the truncation interval.
    edge = int(np.searchsorted(ordinates, height, side="right"))
    assert 8 <= edge < len(ordinates) - 2
    ix = np.linspace(0, edge + 1, 12, dtype=int)
    frequencies = np.r_[ordinates[ix], -ordinates[ix]]
    count = len(frequencies)
    # The last character is odd under K = {+1, -1} and is removed by averaging.
    full = np.r_[frequencies, 0.]
    compact_average = (np.ones(count + 1) + np.r_[np.ones(count), -1.]) / 2
    v = rng.standard_normal((count + 1, 9)) + 1j * rng.standard_normal((count + 1, 9))
    v = (compact_average[:, None] * v)[:count]
    gram = v.conj().T @ v
    basis, _ = np.linalg.qr(v)
    loss = 1 - (abs(basis) ** 2).sum(axis=1)
    inside = abs(frequencies) <= height
    deficit = loss[inside].sum()
    assert deficit >= inside.sum() - v.shape[1] - 1e-12
    s = .5 + 1j * frequencies
    max_integral_error = max_trace_error = 0.
    for ell in range(d + 1):
        values = a * np.sqrt(np.pi / h) * np.exp(
            L * s + (a * s + 1j * np.pi * ell) ** 2 / (4 * h))

        def integrand(y):
            t = L + a * y / np.sqrt(h)
            weight = np.exp(-y*y + t/2 + 1j * np.pi * ell * y / np.sqrt(h))
            return a / np.sqrt(h) * weight * np.exp(1j * full * t) * compact_average

        integral, _ = quad_vec(integrand, -10, 10, epsabs=1e-12, epsrel=1e-12)
        assert integral[-1] == 0
        max_integral_error = max(max_integral_error, np.max(abs(integral[:-1] - values)))
        pairing = v.conj().T @ (integral[:-1, None] * v)
        compressed = np.trace(np.linalg.solve(gram, pairing))
        residual = values.sum() - compressed
        max_trace_error = max(max_trace_error, abs(residual - values @ loss))
        envelope = a * np.sqrt(np.pi * n / h) * np.exp(a*a / (16*h))
        assert abs(residual) <= envelope * deficit + abs(values[~inside]).sum() + 1e-10
    assert max_integral_error < 1e-10 and max_trace_error < 1e-10
    print(f"n={n}, l=0..{d}, integral error {max_integral_error:.3g}, "
          f"trace identity error {max_trace_error:.3g}")


def check_window():
    # Work in log coordinates to keep sizes within floating-point range.
    for L in (10., 40.1, 100., 300.8, 500.):
        for w in (math.log(L), math.sqrt(L), L):
            b = L * math.sqrt(w) * math.exp(-L/2)
            height = 32 * math.exp(L/2) / math.sqrt(w)
            assert math.isclose(b * height, 32 * L)
            assert 2 * math.ceil(L) / (b * height) <= 1/8
    print("15 smoothing cutoff checks passed")


if __name__ == "__main__":
    rng = np.random.default_rng(20261229)
    ordinates = zeros_from_literal()
    for n in (101, 251, 348, 500):
        check_trace(n, ordinates, rng)
    check_window()
