"""Independent Arb bounds for the limiting energy of the centered stationary quartet."""
import argparse
import json
import math
import re
from pathlib import Path

from flint import arb, ctx

ctx.prec = 144
A = arb(17)/8
B = arb(1)/8


def ball(lo, hi):
    return arb(lo).union(arb(hi))


def binary(value):
    num, den = float(value).as_integer_ratio()
    return arb(num)/den


def field(line, name):
    match = re.search(r"(?:^| )" + re.escape(name) + r" \[([^,]+),([^\]]+)\]", line)
    if not match:
        raise ValueError(f"missing interval {name}")
    return binary(match[1]).union(binary(match[2]))


def ends(x):
    return [math.nextafter(float(x.lower()), -math.inf), math.nextafter(float(x.upper()), math.inf)]


def phi(x):
    return 1/(1+x*x).sqrt()


def radial(x):
    return x*phi(x)**3


def radial_prime(x):
    return (1-2*x*x)*phi(x)**5


def old_potential(x):
    return phi(x-A)+phi(x+A)-phi(x-B)-phi(x+B)


def old_sum(x):
    return radial(x-A)+radial(x+A)-radial(x-B)-radial(x+B)


def well(D, u):
    a, b = u-1, u+1
    return a/(a*a+D*D).sqrt()-b/(b*b+D*D).sqrt()


def minimum(u):
    a, b = ((u-1)**2).root(3), ((u+1)**2).root(3)
    return (a*b*(a+b)).sqrt(), (a-b)/(a*a+a*b+b*b).sqrt()


def well_speed_derivative(d, u):
    return d*d*(((u-1)**2+d*d)**(-arb(3)/2)-((u+1)**2+d*d)**(-arb(3)/2))


def panels(lo, hi, count):
    for i in range(count):
        yield (lo+(hi-lo)*i/count).union(lo+(hi-lo)*(i+1)/count)


def ray_bound(dlow, dhigh, m, M):
    highest = arb(0)
    half = ball(0, arb(1)/2)
    for d in panels(dlow, dhigh, 256):
        # a(t) <= a(t-d), d <= xi <= d a(t-d)/a(t).
        speed = m.union(M)
        xi = d.union(d*M/m)
        # The old leader acceleration magnitude decreases during the flight.
        # Its time moment divided by d times its impulse is in [0,1/2].
        multiplier = d*(radial(d)/(speed*speed)+d*radial_prime(xi)*half/(speed*speed))
        if not multiplier > 0:
            raise ValueError("sign of received speed correction unresolved")
        highest = highest.max(multiplier.upper())
    return highest


def interval_controls():
    assert field("state p [0.25,0.5] J [-1.5,-1]", "p").contains(arb(3)/8)
    assert not field("state p [0.25,0.5] J [-1.5,-1]", "p").contains(arb(3)/4)
    assert radial_prime(arb(1)).contains(-1/(4*arb(2).sqrt()))
    # At d=1, frozen source scale 1, constant acceleration magnitude,
    # the dimensionless impulse coefficient is f(1)+f'(1)/2.
    expected = 3/(8*arb(2).sqrt())
    actual = radial(arb(1))+radial_prime(arb(1))/2
    assert (expected-actual).contains(0)
    assert ray_bound(arb(1),arb(1),arb(1),arb(1)) >= expected
    assert minimum(arb(2))[0] > 2 and minimum(arb(2))[1] < 0
    print("Exact binary receipt, unit-age kernel, constant-acceleration ray moment and separated minimum controls passed")


def check(receipt, focus):
    text = receipt.read_text().splitlines()
    if not any("T13 entrance and all-time bounds passed" in x for x in text):
        raise ValueError("T13 receipt has no full entrance")
    if any("independent site radius" in x and not x.endswith("radius 0") for x in text):
        raise ValueError("the exact ancient primitive below assumes the centered sites")
    row = next(x for x in text if x.startswith("quartet entrance t 13 "))
    L, trailer, D, u, J, buf = (field(row,k) for k in ("L","B","D","u","J","leader speed buffer"))
    if focus:
        lines = focus.read_text().splitlines()
        if not any("independent site radius 0" in x for x in lines):
            raise ValueError("missing centered receipt for final-fold cells")
        narrowed = next(x for x in lines if "covered final-fold state cells J13 " in x)
        J=J.intersection(field(narrowed,"J13"))
    # Correct the remotely prepared quartet potential with monotone endpoint
    # evaluations. S(x)>0 and decreases for x-A>2, by the exact double
    # integral of f'' and the sign of f'''.
    Q=old_potential(L.lower()).union(old_potential(L.upper()))
    uinf=(u*u-2*Q).sqrt()
    present=u.union(uinf)
    source=uinf.union(buf)
    um, uM=source.lower(),source.upper()
    coarse=J+ball("-0.00277430","0.00277430")
    root, depth=minimum(present)
    dlow,dhigh=arb("1.65"),arb("2.95")
    for edge in (dlow,dhigh):
        if not well(edge,present)-depth > coarse.upper():
            raise ValueError("sharpened gap barrier failed")
    if not (dlow<D.lower() and D.upper()<dhigh):
        raise ValueError("finite endpoint outside new barriers")
    pmax=(2*coarse.upper()).sqrt()
    cplus=ray_bound(dlow/(uM-1),dhigh/(um-1),um-1,uM-1)
    cminus=ray_bound(dlow/(uM+1),dhigh/(um+1),um+1,uM+1)
    rate=1-pmax/(um-1)
    if not 13-D.upper()/(um-1) > arb("10.5") or not rate > 0:
        raise ValueError("ancient emitter buffer insufficient")
    historical=(buf.upper()-uinf.lower())/rate
    # Both signed speed corrections to the *magnitudes* are nonpositive.
    # Subtracting the two magnitudes gives a bound by the larger coefficient.
    recent=pmax*cplus.max(cminus)*historical
    du=u-uinf
    old_trailer=old_potential(trailer.lower())/(um-pmax)
    ancient=pmax*(du.upper()+old_trailer)
    S0=old_sum(L.lower())+old_sum(trailer.lower())
    if not old_sum(L.upper())>0 or not old_sum(trailer.upper())>0:
        raise ValueError("ancient magnitudes not positive")
    # Integration by parts with reference D(13) eliminates the uncertain
    # sign of p in the infinite-horizon old impulse.
    old_effect=ball(-ancient.upper(),ancient.upper()).intersection(
        ball(-(dhigh-D.lower())*S0,(D.upper()-dlow)*S0))
    slope=arb(0)
    for interval in panels(dlow,dhigh,256):
        delta=well_speed_derivative(interval,present)-well_speed_derivative(root,present)
        slope=slope.max(delta.abs_upper())
    movement=slope*du.upper()
    limiting=J+old_effect+ball(-recent-movement,recent+movement)
    return {k:ends(v) for k,v in {"J13":J,"Uinf":uinf,"pmax":pmax,"Cplus":cplus,
              "Cminus":cminus,"integrated_historical_acceleration_bound":historical,
              "speed_derivative_difference":slope,"recent_energy_bound":recent,
              "old_relative_energy_change":old_effect,"speed_term_bound":movement,
              "Jinf":limiting}.items()}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--controls",action="store_true")
    group.add_argument("--receipt",type=Path)
    parser.add_argument("--focus",type=Path)
    args=parser.parse_args()
    if args.controls:
        interval_controls()
    else:
        print(json.dumps(check(args.receipt,args.focus),indent=2))
