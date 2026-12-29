"""High-precision cross-checks on selected cases, with the SAME rounded ordinates.

Run after check_christoffel.py, using python -B scripts/verify_christoffel.py.
No extra zeros or prime information are used to build the estimator.
"""
import mpmath as mp
import numpy as np
from check_christoffel import estimate, params, prime_power_base, zeros_from_literal, zero_moments

mp.mp.dps = 45


def direct(n, gamma):
    L = mp.log(n)
    R = mp.root(n**3, 5)
    scale = R/n
    h = R/L**mp.mpf("1.5")
    d = int(mp.ceil((2 + 1/mp.sqrt(L))*R/L))
    height = (mp.pi*d + 4*h)/scale
    used = [mp.mpf(float(z)) for z in gamma if z <= height]
    assert d == params(n)[2] and len(used) == np.count_nonzero(gamma <= params(n)[3])
    # For each s, generate the F_l(s) using successive ratios in l.
    moments = [mp.mpc(0) for _ in range(d+1)]
    step = mp.exp(-mp.pi**2/(2*h))
    def add(s, sign):
        v = sign * scale*mp.sqrt(mp.pi/h)*mp.power(n, s)*mp.exp((scale*s)**2/(4*h))
        ratio = mp.exp((2*mp.j*mp.pi*scale*s - mp.pi**2)/(4*h))
        for i in range(d+1):
            moments[i] += v
            v *= ratio
            ratio *= step
    add(mp.mpf(1), 1)
    for y in used:
        add(mp.mpc(.5, y), -1)
        add(mp.mpc(.5, -y), -1)
    for k in range(1, int(mp.ceil(h))+1):
        add(mp.mpf(-2*k), -1)
    assert abs(moments[0].imag) < mp.mpf("1e-37")
    g = mp.matrix(d+1)
    for i in range(d+1):
        for j in range(d+1):
            g[i,j] = moments[j-i] if j >= i else moments[i-j].conjugate()
        g[i,i] += mp.exp(-h/2)
    inv = mp.lu_solve(g, mp.matrix([1]*(d+1)))
    return moments, (1/mp.fsum(inv)).real


def main():
    gamma = zeros_from_literal()
    print("45 decimal digits, multiprecision recurrence vs binary64 closed form.")
    print("All runs use the same rounded zeros. Spot checks only.")
    print("    n   max moment diff    mass diff    normalized score  primes at n-1,n+1")
    for n in [101, 228, 251, 270, 289, 348, 352, 360, 479, 500]:
        a, h, d, cap = params(n)
        m, _ = zero_moments(n, gamma)
        value, _ = estimate(m, h)
        m2, other = direct(n, gamma)
        em = float(max(abs(mp.mpc(complex(x))-y) for x, y in zip(m, m2)))
        ev = float(abs(value-other))
        print(f"{n:5d}   {em:13.3g}    {ev:9.3g}    {float(other/mp.log(n)):16.9f}   "
              f"{int(prime_power_base(n-1)==n-1)},{int(prime_power_base(n+1)==n+1)}")
        assert em < 1e-10 and ev < 1e-10
        assert (value/np.log(n) > .75) == (other/mp.log(n) > .75)


if __name__ == "__main__":
    main()
