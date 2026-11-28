"""A certified integrated chord-angle lower bound for a fixed-midpoint antipodal subwake pair."""
import argparse
import json
from fractions import Fraction as Fr
from pathlib import Path
from flint import arb,ctx

ctx.prec=112
OUT=Path(__file__).resolve().parents[3]/'.local-data/smooth-reception-flight-2026-11-23/surfaces'


def A(x):
    return arb(x.numerator)/x.denominator if isinstance(x,Fr) else arb(x)


def lower(q,eta):
    left=1-2*q*eta/(1+q);right=1+2*q*eta/(1-q)
    e=2*eta-1;a=1-q*q;b=-2*q*q*e;c=1-q*q*e*e
    # C alpha = (a alpha²+b alpha+c)/2 and C/alpha² = same/alpha³.
    def F(x):return (A(a)*x*x+A(b)*x+A(c))/2
    def G(x):return F(x)/(x*x*x)
    x=min(max(-b/(2*a),left),right)
    small=F(A(x)).min(G(A(left))).min(G(A(right)))
    discr=b*b-3*a*c
    if b<0 and discr>0:
        cand=(-A(b)-A(discr).sqrt())/A(a)
        cand=cand.max(A(left)).min(A(right))
        small=small.min(G(cand))
    return (small/A(1+q)).min(small/A(1-q))


def certify(q,n):
    assert 0<=q<1 and n>0
    val=sum(lower(q,Fr(j,n)) for j in range(1,n+1))/n
    return dict(scope="fixed midpoint inversion",speed_ceiling=str(q),subintervals=n,integral_lower=float(val.lower()),certified=bool(val>0))


def controls():
    for eta in [Fr(0),Fr(1,3),Fr(1)]:
        assert lower(Fr(0),eta).contains(1)
    # At eta=0 the causal interval collapses to alpha=1 for any q.
    q=Fr(3,5);assert lower(q,Fr(0)).contains(A(1/(1+q)))
    # At q=1/sqrt(2) the most adverse endpoint cosine is zero; using q=7/10
    # instead, direct rational evaluation at alpha=1 gives a strict upper
    # check on the computed minimum of the enclosing integrand.
    assert lower(Fr(7,10),Fr(1))<=A(Fr(1,85))+A('1e-23')
    print(json.dumps(dict(controls='pass',stationary_bound=1,collapsed_interval='1/(1+q)')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','certify']);a=p.parse_args();controls()
    if a.mode=='certify':
        vals=[certify(q,n) for q in [Fr(3,4),Fr(77,100),Fr(31,40),Fr(777,1000),Fr(389,500)] for n in [256,2048,8192]]
        print(json.dumps(vals),flush=True);(OUT/'pair-integrated-chord-bound.json').write_text(json.dumps(vals,indent=2)+'\n')
