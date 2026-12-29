"""Finite sensitivity of the fixed 79-zero calculation to independent input cells.

Requires python-flint 0.9.0. First run audit_table.py on the archived
input. The reported threshold concerns this particular interval model.
"""
import csv
from pathlib import Path

import flint
from flint import acb, arb, ctx

from recover_table import AmbiguousStep, bound_remainder, decode, decimal_bound

ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT/"research/note-03"
HEIGHT, W = 200, 176
LOW, HIGH = 704, 715


def require(check, error):
    if not check:
        raise ArithmeticError(error)


def check_amplification():
    # Three-slit comparison at n=500. M is the continuous absolute tail.
    T, v = HEIGHT, arb(84)/100
    delta = (arb(501)/500).log()
    A = arb(501).log()/2
    t = delta/A
    c = A*T
    # Use a<3, sqrt(T^2-W^2)>90 and the verified diagonal >417.
    M = 4*(3+arb(1)/90)/((1-(arb(W)/T)**2)*T)
    eps = arb(5)/10**6
    require(M/(417*arb(500).sqrt()*2*arb.pi()) < eps, "continuous tail bound")
    cap = c*(1-v*v)*arb.pi()/4
    near = c*((1-v*v)*2*t/(1-t/2)).sqrt()
    require(1-t>v and eps*near.exp() < 1-eps, "slit bound")
    require(eps*(cap.exp()-1) > arb(2)**189, "amplification")
    print("n=500, M/(2*pi*abs(k(L))) <= 5e-6 implies peak/target > 2^189")
    a = A-(arb(3)/2).log()/2
    r = (delta*(arb(500).log()-(arb(3)/2).log())).sqrt()
    B = a*(W*a).bessel_i(1)/(r*(W*r).bessel_i(1))
    print("Actual Bessel log2 peak/target at n=500:", (B.log()/arb(2).log()).str(12))


def derivative(g,a,b):
    d = W*W-g*g
    if d > 0:
        t = d.sqrt()
        s,c = (a*t).sinh_cosh()
        h = 2*(a*t*c-s)/t**3
    elif d < 0:
        t = (-d).sqrt()
        s,c = (a*t).sin_cos()
        h = 2*(s-a*t*c)/t**3
    else:
        raise ArithmeticError("transition at omega")
    dh = g*(3*h-2*a*a*s/t)/d
    sn,cs = (b*g).sin_cos()
    return 2*(b*sn*h-cs*dh)


def coordinates():
    integers = [int(x) for x in (NOTE/"ordinates-740.txt").read_text(encoding="ascii").splitlines()]
    mids = [(2*k+1)*arb(2)**(-741) for k in integers]
    require(len(mids)==79 and all(y.is_exact() for y in mids), "exact midpoints")
    boxes = {}
    for p in range(LOW,HIGH+1):
        unit = arb(2)**(-p)
        left = [(k>>(740-p))*unit - g for k,g in zip(integers,mids)]
        right = [u+unit for u in left]
        require(all(-unit < u < 0 < v < unit and u.is_exact() and v.is_exact()
                    for u,v in zip(left,right)), "cell alignment")
        boxes[p] = (unit,left,right)
    # A positive tail allowance is needed throughout even the largest box.
    coarse = [acb(0.5,g+arb(0,boxes[LOW][0])) for g in mids]
    require(mids[0]-boxes[LOW][0] > 1, "ordinate near zero")
    bound_remainder(coarse,HEIGHT)
    return [acb(0.5,g) for g in mids], boxes


def rerun(p):
    # Ordinary interval decoder. Discard the low bits before any arithmetic.
    ctx.prec=832
    data=(NOTE/"ordinates-740.txt").read_text(encoding="ascii")
    dyads=[int(line)>>(740-p) for line in data.splitlines()]
    require(len(dyads)==79,"number of cells")
    half=arb(2)**(-p-1)
    points=[acb(0.5,(2*k+1)*half+arb(0,half)) for k in dyads]
    zeros,budget=bound_remainder(points,HEIGHT)
    try:
        rows=decode(500,HEIGHT,W,zeros,budget)
        first=None
    except AmbiguousStep as exc:
        rows,first=exc.completed,exc.n
    with (NOTE/"recovered.csv").open(encoding="utf-8") as f:
        archived=list(csv.DictReader(f))
    require(len(archived)==499 and all(int(archived[r.n-2]["exponent"])==r.power for r in rows),
            "ordinary decoder mismatch")
    print(f"Ordinary decoder at 832 working bits, p={p}: {len(rows)} labels correct,",
          "all steps unique" if first is None else f"first ambiguous at {first}")
    return first


def corners(points,boxes,rows):
    # Direct calculation for n=500 with the earlier labels fixed. The
    # derivative chooses the two corners, but no slope estimate enters
    # the evaluation. Use the other verifier's hypergeometric transform.
    L,R=arb(500).log(),arb(501).log()
    start=(arb(3)/2).log()
    a,b=(R-start)/2,(R+start)/2

    def spectrum(square):
        return 2*a**3/3*(a*a*(W*W+square)/4).hypgeom_0f1(arb(5)/2)

    def time(t):
        r=(a*a-(t-b)**2).sqrt()
        return r*(W*r).bessel_i(1)/W

    raw=(b/2).exp()*spectrum(arb(1)/4)
    for j in range(1,353):
        y=2*j+arb(1)/2
        raw-=(-b*y).exp()*spectrum(y*y)
    for row in rows[:-1]:
        if row.power:
            t=arb(row.n).log()
            raw-=t*time(t)/(row.power*arb(row.n).sqrt())
    cell,left,right=boxes[714]
    outputs=[]
    for upper in (False,True):
        total=raw
        for z,x,y in zip(points,left,right):
            t=z.imag
            u=t+(y if (derivative(t,a,b)>0)==upper else x)
            require(u.is_exact() and (u/cell).is_integer(),"corner coordinate")
            total-=2*(b*u).cos()*spectrum(-u*u)
        outputs.append(total*arb(500).sqrt()/time(L))
    lo,hi=outputs
    require(lo<0 and hi>L/6,"corner witness")
    print("n=500 with the first 498 labels given, p=714, no remainder added")
    print("Two exact input corners give",lo.str(14),"and",hi.str(14))
    print("The center alone crosses 0 and log(500)/j for j=6,7,8.")


def sweep():
    points, boxes = coordinates()
    zeros,budget = bound_remainder(points,HEIGHT)
    rows = decode(500,HEIGHT,W,zeros,budget)
    with (NOTE/"recovered.csv").open(encoding="utf-8") as f:
        reference = list(csv.DictReader(f))
    require(len(rows)==len(reference)==499 and all(
        r.power==int(s["exponent"]) and r.n==int(s["n"]) for r,s in zip(rows,reference)),
        "midpoint labels disagree with audited table")
    start = (arb(3)/2).log()
    failure = {}
    margins = {}
    sensitivity = {}
    for r in rows:
        L,R = arb(r.n).log(),arb(r.n+1).log()
        a,b = (R-start)/2,(R+start)/2
        slopes = [derivative(g,a,b)/r.diagonal for g in zeros]
        require(all(u>0 or u<0 for u in slopes), f"slope sign at {r.n}")
        sensitivity[r.n] = sum(abs(u) for u in slopes)
        # H(0) <= 2*a*exp(a*omega)/omega^2. The tail coefficient,
        # including the 1+1/T^2 factor, is uniformly less than 2884.
        curvature = R*R*2*a*(a*W).exp()/W**2
        candidates = [arb(0)] + [L/j for j in range(1,r.n.bit_length())]
        for p,(step,left,right) in boxes.items():
            if p in failure:
                continue
            error = 79*(curvature*step**2+4*2884*step)/r.diagonal
            require(error<arb(2)**-620, "Taylor remainder")
            lo = r.value-r.radius+sum(s*(x if s>0 else y)
                    for s,x,y in zip(slopes,left,right))
            hi = r.value+r.radius+sum(s*(y if s>0 else x)
                    for s,x,y in zip(slopes,left,right))
            # The exact lower and upper ends differ from lo and hi by <= error.
            # Require the selected value even in the inner interval.
            require(lo+error < candidates[r.power] < hi-error, f"true value missing at {r.n}")
            for j,q in enumerate(candidates):
                if j==r.power:
                    continue
                if q<lo-error or q>hi+error:
                    difference = lo-error-q if q<lo-error else q-hi-error
                    if p not in margins or difference.lower()<margins[p][0]:
                        margins[p] = (difference.lower(),r.n,j)
                elif lo+error < q < hi-error:
                    failure[p] = (r.n,j,lo-error,hi+error)
                    break
                else:
                    raise ArithmeticError(f"Undecided n={r.n}, p={p}, rival={j}")
    print("p | last unique | first ambiguous | one rival exponent")
    for p in boxes:
        if p in failure:
            n,j,_,_ = failure[p]
            print(f"{p} | {n-1:11d} | {n:15d} | {j}")
        else:
            print(f"{p} | {500:11d} | {'-':>15} | -")
    threshold = min(p for p in boxes if p not in failure)
    require(threshold==715 and all(p<threshold for p in failure),"threshold changed")
    print(f"First full success with independent dyadic cells: p={threshold}")
    n,j,lo,hi = failure[threshold-1]
    print(f"p={threshold-1}, n={n}, first ambiguity with j={j}, outer interval",
          decimal_bound(lo), decimal_bound(hi,True))
    require((n,j)==(498,8),"threshold witness changed")
    margin,n,j=margins[threshold]
    print(f"p={threshold}, smallest certified exclusion margin {margin.str(12)} at n={n}, rival j={j}")
    peak = max(sensitivity,key=lambda n:sensitivity[n].mid())
    require(all(peak==n or sensitivity[peak]>s for n,s in sensitivity.items()),"peak check")
    print(f"log2(sum absolute ordinate derivatives) at n={peak}:",
          (sensitivity[peak].log()/arb(2).log()).str(12))
    corners(points,boxes,rows)


if __name__ == "__main__":
    ctx.prec=960
    print(f"python-flint {flint.__version__}, arithmetic at {ctx.prec} bits")
    check_amplification()
    sweep()
    require(rerun(715) is None,"expected complete recovery")
    require(rerun(714)==497,"check ordinary interval inflation")
