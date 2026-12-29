"""Sequential recovery of von Mangoldt weights by a compact Bessel kernel.

Requires python-flint 0.9.0. Run with python -B scripts/recover_table.py.
All decisions use Arb/Acb balls. Binary floats are used only for the report.
The verification sieve runs only after decoding the entire requested interval.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from time import perf_counter

import flint
from flint import acb, arb, ctx


@dataclass
class Result:
    n: int
    power: int
    value: arb
    radius: arb
    diagonal: arb
    tail: arb
    trivial: arb
    margin: arb


class AmbiguousStep(ArithmeticError):
    def __init__(self, n, hits, estimate, radius, completed):
        self.n = n
        self.hits = hits
        self.estimate = estimate
        self.radius = radius
        self.completed = completed
        super().__init__(f"n={n} has possible exponents {hits}. "
                         f"Center {estimate.str(9)}, radius {radius.str(9)}")


def spectrum(T: int, table=None):
    if table is not None:
        if T != 200:
            raise ValueError("The published input covers height 200")
        # The separate verifier proves these 79 cells complete. They can
        # also be used on their own without calling zeta or a zero counter.
        numbers = [int(s) for s in table.read_text(encoding="ascii").splitlines()]
        if len(numbers) != 79:
            raise ValueError("Expected 79 dyadic cells")
        unit = arb(2)**(-741)
        zeros = [acb(0.5,(2*k+1)*unit + arb(0,unit)) for k in numbers]
        return bound_remainder(zeros, T)
    count = arb(T).zeta_nzeros()
    if not count.is_exact() or count < 1:
        raise ArithmeticError("Need an unambiguous positive zero count")
    zeros = acb.zeta_zeros(1, int(count.unique_fmpz()))
    return bound_remainder(zeros, T)


def bound_remainder(zeros, T):
    previous = arb(0)
    budget = 2 + arb.const_euler() - (4 * arb.pi()).log()
    for z in zeros:
        if not (z.real == arb(1)/2 and previous < z.imag and z.imag < T):
            raise ArithmeticError("This finite test requires distinct critical-line enclosures")
        previous = z.imag
        budget -= 2 / (z.imag**2 + arb(1)/4)
    if not budget > 0:
        raise ArithmeticError("Invalid Hadamard remainder")
    return [z.imag for z in zeros], budget * (1 + arb(1)/T**2)


def transform(a, x):
    """Transform at a real or purely imaginary argument with x^2 = w^2 + s^2."""
    u = a*x
    sh, ch = u.sinh_cosh()
    return 2*(u*ch-sh)/x**3


def kernel(log_m, lo, hi, w):
    r2 = (hi-log_m)*(log_m-lo)
    if not r2 > 0:
        raise ArithmeticError("Weight needs positive argument")
    return (r2/2) * (r2*w**2/4).hypgeom_0f1(2)


def decode(limit, T, w, zeros, budget, lo=None, progress=False):
    lo = (arb(3)/2).log() if lo is None else lo
    if not (0 < lo < arb(2).log() and 0 < w < T):
        raise ValueError("Require 0 < lower endpoint < log 2 and 0 < w < T")
    gap = arb(T*T-w*w).sqrt()
    kappa = (gap/T)**2
    h0 = (arb(w*w)+arb(1)/4).sqrt()
    spectral = []
    for g in zeros:
        arg = w*w - g*g
        if arg > 0:
            spectral.append((g, arg.sqrt(), False))
        elif arg < 0:
            spectral.append((g, (-arg).sqrt(), True))
        else:
            raise ArithmeticError("A supplied zero overlaps the transition w")
    # The first omitted trivial term bounds the remaining geometric series.
    rates = []
    for j in range(1, 2*w+2):
        mu = 2*j + arb(1)/2
        rates.append((mu, (mu**2 + w*w).sqrt()))
    previous, results = [], []
    for n in range(2, limit + 1):
        ln, hi = arb(n).log(), arb(n+1).log()
        a, b = (hi-lo)/2, (hi+lo)/2
        total = (b/2).exp() * transform(a, h0)
        for g, z, oscillatory in spectral:
            if oscillatory:
                sine, cosine = (a*z).sin_cos()
                hf = 2*(sine-a*z*cosine)/z**3
            else:
                hf = transform(a, z)
            total -= 2*(b*g).cos()*hf

        for j, (mu, z) in enumerate(rates):
            term = (-b*mu).exp()*transform(a, z)
            if j == len(rates)-1:
                trivial = term / (1-(-2*lo).exp())
            else:
                total -= term
        for log_m, weight in previous:
            total -= weight * kernel(log_m, lo, hi, w)

        tail = budget * 2*(a + 1/gap) * ((b + a/kappa.sqrt())/2).exp() / kappa
        diagonal = kernel(ln, lo, hi, w) / arb(n).sqrt()
        estimate = total / diagonal
        radius = (tail+trivial) / diagonal
        # lambda(n) is either zero or log(n)/j, 1 <= j <= floor(log_2 n).
        candidates = [(0, arb(0))]
        candidates += [(j, ln/j) for j in range(1, n.bit_length())]
        margins = [(j, abs(estimate-x)-radius) for j, x in candidates]
        hits = [j for j, margin in margins if not margin > 0]
        if not hits:
            raise ArithmeticError(f"All possible values excluded at n={n}")
        if len(hits) > 1:
            raise AmbiguousStep(n, hits, estimate, radius, results)
        power = hits[0]
        margin = min(m.lower() for j, m in margins if j != power)
        if not (margin > 0 and diagonal > 0 and tail > 0 and trivial > 0):
            raise ArithmeticError(f"Lost enclosure at {n}")
        if power:
            previous.append((ln, ln/power/arb(n).sqrt()))
        results.append(Result(n, power, estimate, radius, diagonal, tail, trivial, margin))
        if progress and n % 100 == 0:
            print("decoded through", n, flush=True)
    return results


def verify(results):
    """Independent reference after all decisions, including powers and zeros."""
    limit = len(results) + 1
    reference = [0]*(limit+1)
    composite = bytearray(limit+1)
    for p in range(2, limit+1):
        if composite[p]:
            continue
        for m in range(2*p, limit+1, p):
            composite[m] = 1
        q, j = p, 1
        while q <= limit:
            reference[q] = j
            q, j = q*p, j+1
    for row in results:
        if row.power != reference[row.n]:
            raise ArithmeticError(f"Wrong decision at {row.n}")
    return sum(x == 1 for x in reference), sum(x > 1 for x in reference)


def decimal_bound(value, upper=False, places=12):
    """Round an enclosing endpoint outwards, using integer decimal units."""
    z = value * (10**places)
    units = z.upper().ceil() if upper else z.lower().floor()
    ix = int(units.unique_fmpz())
    digits = str(abs(ix)).zfill(places+1)
    return ("-" if ix < 0 else "") + digits[:-places] + "." + digits[-places:]


def write_csv(path, results):
    # The last two fields are rounded outwards. Others are display approximations.
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["n", "exponent", "center", "radius", "diagonal",
                         "spectral_tail", "trivial_tail", "exclusion_margin",
                         "lower", "upper"])
        for r in results:
            writer.writerow([r.n, r.power] + [x.mid().str(12, radius=False) for x in (
                r.value, r.radius, r.diagonal, r.tail, r.trivial, r.margin)]
                + [decimal_bound(r.value-r.radius), decimal_bound(r.value+r.radius, True)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--height", type=int, default=200)
    parser.add_argument("--omega", type=int, default=176)
    parser.add_argument("--bits", type=int, default=832)
    parser.add_argument("--ordinates", type=Path, help="Use the published 740-bit cells at height 200")
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--progress", action="store_true")
    args = parser.parse_args()
    if args.limit < 2 or args.bits < 32:
        parser.error("Set --limit >= 2 and --bits >= 32")
    ctx.prec = args.bits
    start = perf_counter()
    zeros, budget = spectrum(args.height, args.ordinates)
    print(f"python-flint {flint.__version__}, {ctx.prec} working bits")
    print(f"Positive zeros through {args.height}: {len(zeros)}, "
          f"last ordinate {zeros[-1].str(13)}, omega={args.omega}", flush=True)
    print("Upper bound on omitted inverse-square sum:", budget.str(12), flush=True)
    results = decode(args.limit, args.height, args.omega, zeros, budget, progress=args.progress)
    primes, proper = verify(results)
    print(f"Decoded 2..{args.limit}. Independent sieve agrees on all {len(results)} entries.")
    print(f"Primes {primes}, proper powers {proper}, zero weights {len(results)-primes-proper}")
    for key, function in [("margin", min), ("radius", max)]:
        r = function(results, key=lambda s: getattr(s, key).mid())
        print(f"{function.__name__} {key} at n={r.n}: {getattr(r,key).str(10)}")
    if args.csv:
        write_csv(args.csv, results)
    if args.progress:
        print(f"Elapsed {perf_counter()-start:.2f} s")


if __name__ == "__main__":
    main()
