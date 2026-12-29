"""Separate verifier of the 2..500 certificate, using python-flint 0.9.0.

No decoder imports, prime sieve, built-in zero finder or built-in zero count.
The 79 original decimals supply Newton starting points only. Checked signs
and an argument count establish the actual spectral input. FLINT's ball
arithmetic and special functions are common dependencies of both checks.
"""
import ast
import csv
from math import factorial
from pathlib import Path

import flint
from flint import acb, acb_series, arb, ctx

ROOT = Path(__file__).resolve().parents[1]
HEIGHT, OMEGA = 200, 176


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def phase(t):
    return acb(arb(1)/4, t/2).lgamma().imag - t * arb.pi().log()/2


def count():
    # Along the horizontal segment Re(zeta)>0, so the principal argument
    # agrees with the continuous branch from the right. The line sigma=2
    # has the same property by its absolutely convergent Dirichlet series.
    t = arb(HEIGHT)
    for k in range(16):
        # Cover [.5,2] with adjacent cells of width 3/32.
        box = arb(1)/2 + arb(3)*(2*k+1)/64 + arb(0, arb(3)/64)
        real = acb(box,t).zeta().real
        require(real > 0, "horizontal argument branch not verified")
    number = 1 + (phase(t)+acb(0.5, t).zeta().arg())/arb.pi()
    zcount = int(number.unique_fmpz())
    require(zcount == 79, "unexpected zero count")
    print("16 horizontal boxes at T=200 have positive real part, N(200)=79")
    return zcount


def hardy(t):
    value = acb(0, phase(t)).exp() * acb(0.5, t).zeta()
    require(value.imag.contains(0), "Hardy Z must be real")
    return value.real


def verify_zeros(num):
    text = (ROOT/"site/files/prime_sampling.py").read_text(encoding="utf-8")
    node, = [n for n in ast.parse(text).body if isinstance(n, ast.Assign) and
             any(isinstance(v, ast.Name) and v.id == "ORDINATES" for v in n.targets)]
    seeds = ast.literal_eval(node.value).split()[:num]
    require(len(seeds) == num, "missing seeds")
    cells = (ROOT/"research/note-03/ordinates-740.txt").read_text(encoding="ascii")
    integers = [int(line) for line in cells.splitlines()]
    require(len(integers) == num, "missing published cells")
    radius = arb(2)**(-960)
    prev = arb(0)
    zs = []
    for seed, cell in zip(seeds, integers):
        t = arb(seed)
        for _ in range(7):
            f = acb_series([acb(0.5,t), 1], 2).zeta()
            t = (t - (f[0]/f[1]).imag).mid()
        # Newton's method supplies a guess only. The sign test is the proof.
        left, right = t-radius, t+radius
        require(prev < left and right < HEIGHT, "overlapping/out-of-range brackets")
        require(hardy(left)*hardy(right) < 0, "no sign change")
        require(cell < left*2**740 and right*2**740 < cell+1, "incorrect 740-bit cell")
        zs.append(t+arb(0, radius))
        prev = right
    print("79 disjoint Hardy Z sign changes, radius 2^-960, inside the published cells")
    return zs


def uniform_bound(gammas):
    # One set of inequalities for the entire table. Checked at the two
    # endpoints in the only step requiring a monotonicity argument.
    lo = (arb(3)/2).log()
    a = (arb(501).log()-lo)/2
    b = a+lo
    x = arb(11595)/1000000
    for n in (2,500):
        require((arb(n).log()-lo)/(n+1) > x, "edge distance")
    cmin = x/(2*arb(500).sqrt()) * sum(
        (x*OMEGA**2/4)**j/factorial(j)/factorial(j+1) for j in range(17))
    require(cmin > 417, "diagonal lower bound")
    q = (1-(arb(OMEGA)/HEIGHT)**2).sqrt()
    multiplier = 2*(a + 1/(HEIGHT*q))*((b+a/q)/2).exp()/(q*q)
    s = (1+arb(1)/HEIGHT**2)*(2+arb.const_euler()-(4*arb.pi()).log()
                               -sum(2/(t*t+arb(1)/4) for t in gammas))
    require(0 < s < arb(711)/100000 and multiplier < 2883, "tail estimate")
    require(multiplier*s < arb(41)/2, "uniform spectral tail")
    sensitivity = 158*arb(501).log()*2*a*(a*OMEGA).exp()/OMEGA**2
    require(sensitivity*arb(2)**(-740) < arb(1)/20, "input error budget")
    mu = 2*353+arb(1)/2
    tbound = 2*a*(a*OMEGA**2/(2*mu)-lo*mu).exp()/mu**2/(1-(-2*lo).exp())
    require(tbound < arb(1)/1000, "uniform trivial tail")
    require(arb(20601)/1000/417 < arb(2).log()/14, "uniform rounding budget")
    require(8*a/(q*q)/20 < 6 and 6/arb(417) < arb(2).log()/14,
            "conditional point-span budget")
    print("Uniform check: (20.5 + 0.05 + 0.05 + 0.001)/417 < log(2)/14")


def audit(gammas):
    csvfile = ROOT/"research/note-03/recovered.csv"
    with csvfile.open(encoding="utf-8") as inp:
        proposed = list(csv.DictReader(inp))
    require([int(r["n"]) for r in proposed] == list(range(2,501)), "bad range")
    big = 2 + arb.const_euler() - (arb.pi()*4).log()
    require(big*(1+arb(1)/HEIGHT**2) < arb(1)/20, "coarse tail bound")
    baseline = (arb(3)/2).log()
    labels = []
    min_slack = arb(10)
    worst = None
    for n, row in enumerate(proposed,2):
        logx = arb(n).log()
        right = arb(n+1).log()
        a, b = (right-baseline)/2, (right+baseline)/2

        def time_kernel(t):
            r = (a*a-(t-b)**2).sqrt()
            return r*(OMEGA*r).bessel_i(1)/OMEGA

        def spectral_kernel(squared):
            return (2*a**3/3)*(a*a*(OMEGA**2+squared)/4).hypgeom_0f1(arb(5)/2)

        lhs = (b/2).exp()*spectral_kernel(arb(1)/4)
        for g in gammas:
            lhs -= 2 * (g*b).cos()*spectral_kernel(-g*g)
        # Sum a separate number of trivial terms. At the first omitted term
        # use u*cosh(u)-sinh(u) <= u*exp(u), then a geometric series.
        j = 1
        while True:
            y = 2*j + arb(1)/2
            z = (y*y + OMEGA**2).sqrt()
            e = a*z-b*y
            if e < -65:
                remainder = 2*a*e.exp()/(z*z*(1-(-2*baseline).exp()))
                break
            lhs -= ((a*z-1)*e.exp() + (a*z+1)*(-a*z-b*y).exp())/z**3
            j += 1
            require(j < 800, "trivial tail did not decay")
        for u, scaled_value in labels:
            lhs -= scaled_value*time_kernel(u)

        # Coarser than the main bound. Keep the entire Hadamard mass and
        # replace 2/kappa, 1/gap, 1/(2*sqrt(kappa)) by 10, 1/50, 11/10.
        excess = (a+arb(1)/50)*(b/2+11*a/10).exp()/2 + remainder
        coeff = time_kernel(logx)/arb(n).sqrt()
        candidates = [arb(0)] + [logx/j for j in range(1,n.bit_length())]
        selected = int(row["exponent"])
        require(0 <= selected < len(candidates), f"invalid exponent {n}")
        distance = abs(lhs/coeff-candidates[selected])
        gap = min(abs(x-candidates[selected]).lower() for j,x in enumerate(candidates)
                  if j != selected)
        slack = gap - distance - excess/coeff
        require(slack > 0, f"failed gap at {n}")
        require(not distance > excess/coeff, f"claimed value excluded at {n}")
        require(arb(row["lower"]) < candidates[selected] < arb(row["upper"]),
                f"decimal endpoints failed at {n}")
        if slack.lower() < min_slack:
            min_slack, worst = slack.lower(), n
        if selected:
            labels.append((logx,candidates[selected]*(-logx/2).exp()))
    print("499 rows confirmed by induction with the whole Hadamard mass")
    print(f"Smallest conservative slack at n={worst}: {min_slack.str(10)}")


if __name__ == "__main__":
    ctx.cap = 2
    ctx.prec = 128
    print(f"python-flint {flint.__version__}, count at 128 bits, arithmetic at 1088 bits")
    total = count()
    ctx.prec = 1088
    ordinates = verify_zeros(total)
    uniform_bound(ordinates)
    audit(ordinates)
