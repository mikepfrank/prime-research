"""Floating checks of the positive trace majorant, no geometric oracle.

Uses the 520 rounded positive ordinates in the archived experiment. The
real-part and completeness assumptions in this diagnostic are not proofs.
"""
from pathlib import Path
import csv
import math

import numpy as np
from scipy.integrate import quad
from scipy.special import digamma, i0, i1, roots_legendre

from check_christoffel import zeros_from_literal

ROOT = Path(__file__).resolve().parents[1]
NODES, WEIGHTS = roots_legendre(64)


def check(n, omega, gammas, table):
    lo = math.log(1.5)
    a, b = (math.log(n+1)-lo)/2, (math.log(n+1)+lo)/2

    def p(t):
        # Evaluate the actual autocorrelation over the overlap.
        t = abs(t)
        if t >= a:
            return 0.
        u = (a-t)*NODES/2
        left = np.sqrt(np.maximum(0, (a/2)**2-(u+t/2)**2))
        right = np.sqrt(np.maximum(0, (a/2)**2-(u-t/2)**2))
        corr = (a-t)/2 * (WEIGHTS @ (i0(omega*left)*i0(omega*right)))
        r = math.sqrt(a*a-t*t)
        return 2*a*corr - r*i1(omega*r)/omega

    # Total positive trace from geometry's explicit formula. The weights
    # below e^a were decoded earlier. Here they come from the checked CSV.
    p0 = p(0)
    pole = 4*quad(lambda t: math.cosh(t/2)*p(t), 0, a)[0]
    local = (digamma(.25) - math.log(math.pi))*p0
    def arch(t):
        return 2*math.exp(-t/2)*(p0-p(t))/(-math.expm1(-2*t))
    arch_sum = quad(arch, 0, a, epsabs=1e-10)[0]+quad(arch, a, np.inf)[0]
    prime_sum = sum(2*table[m]*p(math.log(m))/math.sqrt(m)
                    for m in range(2,n) if math.log(m) <= a)
    total = pole+local+arch_sum-prime_sum

    # Use small omega in this separate numerical test. Every supplied
    # mode is on the trigonometric side of the transition.
    root = np.sqrt(gammas**2-omega**2)
    v = a*root
    h = 2*(np.sin(v)-v*np.cos(v))/root**3
    wa = (2*np.sin(v/2)/root)**2
    maj = 2*a*wa-h
    assert np.all(maj >= np.abs(h)-1e-13)
    square_integral = a/2*((2*np.sin((NODES[:,None]+1)*v/4)/root)**2*WEIGHTS[:,None]).sum(axis=0)
    # A fixed quadrature is reliable only for low frequencies.
    diff = max(abs((a*wa-square_integral-h)[v<70]))
    assert diff < 1e-12
    mass = 2+np.euler_gamma-np.log(4*np.pi)-np.sum(2/(.25+gammas**2))
    T = gammas[-1]
    tail_bound = 8*a/(1-(omega/T)**2)*(1+1/T**2)*mass
    deficit = total-2*maj.sum()
    assert 0 < deficit < tail_bound
    # Compare the old zero method and a projection onto a strict subset.
    omit = np.arange(len(gammas)) % 7 == 0
    err = abs(2*(h[omit]*np.cos(gammas[omit]*b)).sum())
    loss = 2*maj[omit].sum()
    assert err <= loss
    print(f"{n:3}  {omega:3}  {diff:.2e}  {deficit:10.6f}  {tail_bound:10.6f}"
          f"  {err:10.6f}  {loss:10.6f}")


if __name__ == "__main__":
    gamma = zeros_from_literal()
    with (ROOT/"research/note-03/recovered.csv").open(encoding="utf-8") as file:
        rows = [(int(r["n"]),int(r["exponent"])) for r in csv.DictReader(file)]
    values = {n: math.log(n)/e if e else 0 for n,e in rows}
    print("n  omega  max error   deficit       bound  subset err  subset loss")
    for n, w in [(2,3), (17,2), (64,1), (127,2), (256,2), (348,1), (500,2)]:
        check(n,w,gamma,values)
