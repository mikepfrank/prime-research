"""A direct weighted sum over zeta zeros for Note 06.

Install python-flint==0.9.0. Arb/Acb enclosures throughout the calculation.
No reference prime predicate is evaluated until every sum is enclosed.
"""

from math import comb, factorial, isqrt

from flint import acb, arb, ctx

from recover_table import spectrum

X = 64
LO = 8
H = X+1
K = 10
Y = 4*H*K
TRIVIAL = 12


def mobius(k):
    # Only used on exponents 1..6, by the divisor recurrence.
    return 1 if k == 1 else -sum(mobius(j) for j in range(1, k) if k % j == 0)


def peak():
    """Value at zero of the density of K independent U[-1/K,1/K] in sum."""
    v = sum((-1)**j * comb(K, j) * (K-2*j)**(K-1)
            for j in range(K//2+1))
    return arb(K*v) / (2**K * factorial(K-1))


def filters():
    local = {y*y % (3**8) for y in range(3**8)}
    return {
        "all": lambda m: True,
        "3-adic squares": lambda m: m in local,
        "squares": lambda m: isqrt(m)**2 == m,
        "square plus 1": lambda m: isqrt(m-1)**2 == m-1,
        "reciprocal B=20": lambda m: m <= 20,
    }


def inputs(logs):
    """Ordinary integer scores only. All coefficient vectors are finite."""
    out = {}
    T = logs[X]
    weights = {m: (-(1+1/T)*logs[m]).exp() for m in logs}
    for name, accepts in filters().items():
        for mode in ("count", "pole"):
            b = {m: arb(0) for m in logs}
            for m in logs:
                j, power = 1, m
                while power <= X:
                    if LO <= power and accepts(power):
                        base = 1/logs[power] if mode == "count" else weights[power]
                        b[m] += mobius(j)*base
                    j, power = j+1, power*m
            out[name, mode] = b
    # Control with the correction for higher powers deliberately disabled.
    out["squares", "uncorrected"] = {
        m: (weights[m] if m >= LO and isqrt(m)**2 == m else arb(0)) for m in logs}
    return out


def transform(s, normalization):
    v = s/(K*H)
    return normalization*(v.sinh()/v)**K


def dot(b, table):
    return sum((b[j]*table[j] for j in table), arb(0))


def spectral_table():
    """Only this function needs the nontrivial zeros."""
    logs = {m: arb(m).log() for m in range(2, X+1)}
    ordinates, remainder = spectrum(Y)
    print(f"X={X}  lower={LO}  H={H}  k={K}  height={Y}  precision={ctx.prec} bits")
    print("Positive zeros checked:", len(ordinates))
    print("Hadamard remainder bound:", remainder.str(10))
    normalization = 1/(H*peak())
    roots = {m: arb(m).sqrt() for m in logs}
    zero = {m: arb(0) for m in logs}
    for g in ordinates:
        c = 2*transform(acb(arb(1)/2, g), normalization)
        for m, lm in logs.items():
            sn, cs = (lm*g).sin_cos()
            zero[m] -= roots[m]*(c.real*cs-c.imag*sn)
    pole = {m: transform(arb(1), normalization)*m for m in logs}
    trivial = {m: arb(0) for m in logs}
    for j in range(1, TRIVIAL+1):
        factor = transform(arb(-2*j), normalization)
        for m in logs:
            trivial[m] -= factor/m**(2*j)
    # Bounds allow arbitrary real parts of omitted nontrivial zeros.
    growth = (arb(1)/H).exp()
    tail_factor = normalization*growth*Y**2*(arb(H*K)/Y)**K*remainder
    errors = {}
    for m in logs:
        t = (growth/m)**2
        errors[m] = tail_factor*m + normalization*t**(TRIVIAL+1)/(1-t)
    return logs, zero, pole, trivial, errors


def enclose():
    logs, zero, pole, trivial, errors = spectral_table()
    terms = inputs(logs)
    totals = {}
    print("Mask                statistic    enclosure                   integer")
    for key, b in terms.items():
        name, mode = key
        raw = dot(b, zero)
        center = raw+dot(b, pole)+dot(b, trivial)
        error = dot({m: abs(b[m]) for m in b}, errors)
        result = center+arb(0, error.upper())
        label = ""
        if mode == "count":
            singleton = result.unique_fmpz()
            if singleton is None:
                raise ArithmeticError("Integer count ambiguous", key, result)
            label = str(singleton)
        if mode == "pole":
            result /= logs[X]
        if mode == "uncorrected":
            result /= logs[X]
        totals[key] = result
        print(f"{name:19} {mode:11}  {result.str(9):27} {label}".rstrip())
    return totals


def audit(totals):
    """Separate trial-division and prime-power audit after the spectral pass."""
    ps = [m for m in range(2, X+1) if all(m % j for j in range(2, isqrt(m)+1))]
    T = arb(X).log()
    for (name, mode), result in totals.items():
        accepts = filters()[name]
        direct = arb(0)
        for p in ps:
            n = p
            while n <= X:
                if n >= LO and accepts(n):
                    if mode == "count":
                        direct += 1
                    else:
                        direct += arb(p).log()*(-(1+1/T)*arb(n).log()).exp()/T
                if mode != "uncorrected":
                    break
                n *= p
        if not result.contains(direct):
            raise ArithmeticError("Independent comparison failed", name, mode)
    print("All comparison values lie inside the spectral balls.")
    print("The square control is zero only after the prime-power correction.")


if __name__ == "__main__":
    ctx.prec = 128
    audit(enclose())
