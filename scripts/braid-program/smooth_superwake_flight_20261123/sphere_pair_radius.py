"""Exact speed/radius feasibility for a pair on a fixed sphere. Units K=c_f=ell=1."""
import argparse
from fractions import Fraction
from sympy import Poly, QQ, symbols

y = symbols("y")


def certificate(q, r):
    # y = 1/sqrt(1+d^2), so 0<y<1. The inequality after squaring
    # has two negative endpoint values for q<1.
    poly = Poly(r*r*y*y*(4*q**6-(2*q*q-y+y**3)**2)-q**6*(1-y*y), y, domain=QQ)
    if not (poly.eval(0) < 0 and poly.eval(1) < 0):
        raise ValueError("expected an interior positive speed below one")
    return int(poly.count_roots(0, 1)), poly


def threshold(q):
    lo, hi = Fraction(0), Fraction(8)
    if certificate(q, hi)[0] == 0:
        raise ValueError("upper radius cannot witness feasibility")
    for _ in range(24):
        mid = (lo+hi)/2
        if certificate(q, mid)[0] == 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def controls():
    q = Fraction(4, 5)
    small, _ = certificate(q, Fraction(1, 4))
    large, poly = certificate(q, 8)
    assert small == 0 and large >= 2 and poly.eval(Fraction(4, 5)) > 0
    print("Analytic small-radius exclusion and explicit d=3/4 witness passed")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--controls", action="store_true")
    a = p.parse_args()
    if a.controls:
        controls()
    else:
        for s in (".707", ".72", ".75", ".778", ".8", ".825", ".85", ".875", ".9", ".925", ".95", ".975", ".99", ".999"):
            lo, hi = threshold(Fraction(s))
            print(s, f"{float(lo):.9f}", f"{float(hi):.9f}", lo, hi, flush=True)
