"""Separate ball-arithmetic checks for note 04. Requires python-flint 0.9.0.

Run after the two standard-library checks. This script reads their
transcripts only after computing all three answers independently.
"""
from pathlib import Path
from flint import arb, ctx, fmpz

BASE = Path(__file__).resolve().parents[1] / "research" / "note-04"


def require(condition, explanation):
    if not condition:
        raise ArithmeticError(explanation)


def min_log10():
    # Obtain a directly from the closed form for Y_32(33).
    root = arb(33**2-1).sqrt()
    unit = 33 + root
    ai = ((unit**32 - unit**-32)/(64*root) - 1).unique_fmpz()
    require(ai is not None, "isolate the integer a")
    a = arb(ai)
    r = a + (a*a-1).sqrt()
    w = r**(16*ai)  # Arb exponents can exceed a machine word.
    u = (w + 1/w)/2
    B = a + u*u*(u*u-a)
    c = ((2*B*B-1) - (2*a*a-1))/u
    return c.log() / arb(10).log()


def analytic_values():
    # Independent Mobius inversion, using a different cutoff.
    # log zeta(s) <= 3*2^(-s) for real s >= 2.
    cutoff = 320
    log_zeta = {s: arb(s).zeta().log() for s in range(2, cutoff+1)}
    tail = arb(0, (3, -cutoff))
    series = {}
    for s in range(2, cutoff+1):
        series[s] = tail + sum(
            fmpz(m).moebius_mu()*log_zeta[s*m]/m
            for m in range(1, cutoff//s + 1)
        )
    numerator = arb(0, (cutoff+1, -2*(cutoff-1))) + sum(
        (s-1)*series[s]/2**(s-2) for s in series
    )
    return series[2], 1 - numerator/arb.pi()**2


def decimal_bin(x):
    a = (x*10**60).floor().unique_fmpz()
    require(a is not None and 0 < x < 1, "isolate a decimal interval")
    return "0." + str(a).zfill(60)


def main():
    ctx.prec = 480
    c_log = min_log10()
    floor = c_log.floor().unique_fmpz()
    require(floor is not None, "determine the digit count")
    p2, half = analytic_values()
    height = (BASE / "height-check.txt").read_text(encoding="utf-8")
    spectrum = (BASE / "spectrum-check.txt").read_text(encoding="utf-8")
    require(str(floor+1) in height.splitlines(), "digit count comparison")
    require("P(2)       = " + decimal_bin(p2) in spectrum, "prime zeta comparison")
    require("A_0(1/2)   = " + decimal_bin(half) in spectrum, "entire function comparison")
    print("Decimal digits of c from the Pell unit:", floor+1)
    print("Fractional part of log10(c):", (c_log-floor).str(24))
    print("P(2) from Mobius inversion:", decimal_bin(p2))
    print("A_0(1/2) from Mobius inversion:", decimal_bin(half))
    print("All three comparisons passed.")


if __name__ == "__main__":
    main()
