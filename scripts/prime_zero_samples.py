"""Evaluate the entire function of note 04 well beyond its initial Taylor disk.

The recovery uses alternating integer sums and the Euler product identity.
It never reads a prime table or calls a zeta, Moebius or primality routine.
Requires python-flint 0.9.0. See research/note-04/no-prime-list.md.
"""
from flint import arb, arb_poly, ctx

N, DEGREE, BITS = 51, 960, 5760


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def euler_sums(bits):
    """Midpoints in units of 2^-bits for 2^-s - 3^-s + ..., s=2..bits."""
    totals = [0]*(bits+1)
    weight, choose = 1 << bits, 1
    for i in range(bits):
        weight -= choose
        j = i+2
        term = weight // (j*j)
        s = 2
        sign = 1 if i % 2 == 0 else -1
        # Repeated floor division of a nonnegative integer is exact flooring.
        while term and s <= bits:
            totals[s] += sign*term
            term //= j
            s += 1
        choose = choose*(bits-i)//(i+1)
    require(weight == 1, "binomial tail")
    return totals


def moments(bits):
    # Euler inversion from high s to low s. The tail of the omitted
    # sum over ks > bits lies between 0 and 3 * 2^(-bits).
    raw = euler_sums(bits)
    P = [None]*(bits+1)
    tail = arb(0, (3, -bits))
    for s in range(bits, 1, -1):
        alt = arb((raw[s], -bits), (bits+1, -bits))
        z = arb((1, 1-s))
        log_zeta = ((z-alt)/(1-z)).log1p()
        P[s] = log_zeta - sum(P[s*k]/k for k in range(2, bits//s+1)) + tail
    return P


def interpolant(P):
    # Multiply the two germs BEFORE evaluating, then truncate at DEGREE.
    pi = arb.pi()
    squares = [arb(0)]*(DEGREE+1)
    squares[2] = arb(1)
    for j in range(4, DEGREE+1, 2):
        squares[j] = -squares[j-2]*(2*pi)**2/(j*(j-1))
    raw = arb_poly(squares)*arb_poly([(s-1)*P[s] for s in range(2, DEGREE+1)])
    poly = arb_poly([raw[j] for j in range(DEGREE+1)])
    # Parseval gives |1-A(z)| <= exp(2*pi*|z|). Apply Cauchy at 3*N.
    radius = 3*N
    bound = (2*pi*radius).exp() / (2*3**DEGREE)
    error = arb(0, bound.upper())
    return poly, error


def pair_code(n, sample):
    """Classify n-1 and n+1 using one A sample, correcting for even prime 2."""
    scale = 64*arb.pi()**2/27
    score = scale*(1-sample) - arb(16)/(3*n-5)**2
    residual = 16*arb.pi()**2/27 - 5
    bit_code = (score + (1-residual)/2).floor().unique_fmpz()
    require(bit_code in (0, 1, 4, 5), ("undecided", n, score.str(10)))
    return int(bit_code)


def recover():
    ctx.prec = BITS + 64
    P = moments(BITS)
    poly, err = interpolant(P)  # enclosure of 1-A
    print(f"Taylor degree {DEGREE}, zeta exponents 2..{BITS}, Arb bits {ctx.prec}")
    print("Uniform analytic remainder on |x| <= 51:", err.str(5))
    # Make pair decisions before evaluating A at any integer. The decoder
    # uses the elementary fact that 2 is the only even prime.
    print(" n  A(n+1/3)  code  n-1  n+1")
    pairs = []
    for n in range(2, N, 2):
        x = arb(n) + arb(1)/3
        a = 1 - (poly(x) + err)
        thousandths = (1000*a + arb(1)/2).floor().unique_fmpz()
        require(thousandths is not None, ("sample rounding", n))
        # Supply only the three-decimal observation with its rounding cell.
        observed = (arb(thousandths) + arb(0, (1, -1)))/1000
        flags = pair_code(n, observed)
        # Separately stress the decoder with a wider uncertainty interval.
        require(pair_code(n, a + arb(0, 3)/1000) == flags, ("margin", n))
        left, right = flags % 4, flags//4
        pairs.append((n, left, right))
        print(f"{n:2d}     0.{int(thousandths):03d}     {flags:d}    {left:d}    {right:d}")
    # Integer values use no previous labels or parity correction.
    selected = []
    for n in range(2, N+1):
        y = poly(arb(n)) + err
        bit = y.unique_fmpz()
        require(bit in (0, 1) and y.rad() < arb("1e-35"), ("integer", n, y.str(10)))
        if bit:
            selected.append(n)
    for n, left, right in pairs:
        require((left, right) == (int(n-1 in selected), int(n+1 in selected)),
                ("integer vs pair", n))
    print(f"Integer samples at 2..{N}, all radii below 1e-35.")
    print("Results:", " ".join(map(str, selected)))
    print("All 25 three-decimal samples and all +/-0.003 stress tests agree.")
    return selected


if __name__ == "__main__":
    recover()
