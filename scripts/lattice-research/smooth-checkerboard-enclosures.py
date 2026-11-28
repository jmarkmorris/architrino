"""Directed Arb brackets for positive staggered roots using exact shell populations."""
import argparse
import json
import math
from pathlib import Path

from flint import arb, ctx, fmpz_poly


def counts(R, odd=False):
    one=[0]*(R*R+1)
    for n in range(-R,R+1):
        if not odd or n%2:one[n*n]+=1
    poly=fmpz_poly(one)**3
    return [(j,int(poly[j])) for j in range(1,R*R+1) if poly[j]]


def alias(a):
    # Fourier sum through odd integer radius R, with |k|=pi|m|/a.
    c=arb.pi()/a
    R=max(10,math.ceil(83/float(c)))
    exact=arb(0)
    for j,m in counts(R,True):
        k=c*arb(j).sqrt();exact+=m*k*k.bessel_k(1)
    q=1+math.isqrt(R*R//3)
    # K1(x) <= exp(-x) sqrt(pi/(2(x-1))) for x>1. The remaining
    # max-norm layers have at most 26 q² sites each, x exp(-x) decreases.
    assert c*q>2
    tail=26*c*q**3*(-c*q).exp()*arb.pi().sqrt()/(1-((-c).exp()*(arb(q+1)/q)**3))
    assert tail>0
    return (4*arb.pi()/(3*a**3))*(exact+arb(0,tail))


def characteristic(a,s,hold,limit,rows):
    out=hold-1-s*s
    for j,m in rows:
        r=a*arb(j).sqrt();p=1+r*r;root=p.sqrt()
        out+=m*(-s*r).exp()*(-1/(p*p*root)+s*r/(3*p*root))
    q=1+math.isqrt(limit*limit//3)
    tail=(26/(a**5*q**3)+26*s/(3*a*a))*(-s*a*q).exp()/(1-(-s*a).exp())
    return out+arb(0,tail)


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--control",action="store_true");ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args();ctx.prec=100
    if args.control:
        assert counts(2)==[(1,6),(2,12),(3,8),(4,6)]
        assert counts(4,True)==[(3,8),(11,24)]
        assert arb(2).bessel_k(1).contains(arb("0.13986588181652242728459880703541", "1e-31"))
        out=dict(control="exact first shells and independently tabulated K1(2)")
    else:
        out=[]
        intervals=[(".75",".24809262",".24809265"),("1",".35907883",".35907887"),
                   ("1.5",".39366925",".39366929"),("2",".34481598",".34481603"),
                   ("4",".17490934",".17490940"),("8",".07134936",".07134940")]
        for astr,lo,hi in intervals:
            a,l,u=map(arb,(astr,lo,hi));R=math.ceil(47/float(a*l))
            rows=counts(R);hold=alias(a)
            first=characteristic(a,l,hold,R,rows);last=characteristic(a,u,hold,R,rows)
            if not (first>0 and last<0):raise ValueError((astr,lo,hi,first,last))
            info=dict(spacing=astr,lower=lo,upper=hi,lowerF=str(first),upperF=str(last),shellRadius=R)
            print(info,flush=True);out.append(info)
    args.output.write_text(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
