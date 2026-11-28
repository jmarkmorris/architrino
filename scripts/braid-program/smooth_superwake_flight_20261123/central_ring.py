"""Certify the tangential sign on the subwake speed/radius rectangle of a central ring."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

from flint import arb,ctx

ctx.prec=96
N=1<<16


@lru_cache(maxsize=32768)
def angle(m,j,b_index):
    """Bracket the unique root phi+2 b sin(phi/2)=theta by monotonicity."""
    b=arb(b_index)/N
    theta=2*j*arb.pi()/m
    if b_index==0:return theta
    # Start with unconstrained ordinary iteration only as a locator. The two
    # certified opposite signs below are the actual inclusion argument.
    import math
    t=float(theta.mid());bb=b_index/N;f=t
    for _ in range(8):
        f-=(f+2*bb*math.sin(f/2)-t)/(1+bb*math.cos(f/2))
    w=arb(1)/2**39
    low=arb(f)-w;high=arb(f)+w
    if not (low+2*b*(low/2).sin()<theta and high+2*b*(high/2).sin()>theta):
        raise ArithmeticError('phase bracket')
    return low.union(high)


def tangent(m,bl,bh,xl,xh,derivative):
    b=(arb(bl)/N).union(arb(bh)/N);x=(arb(xl)/N).union(arb(xh)/N)
    total=arb(0)
    for j in range(1,m):
        phi=angle(m,j,bh).union(angle(m,j,bl))
        sn,cs=(phi/2).sin_cos();c=2*sn
        sf=2*sn*cs;cf=1-2*sn*sn
        jac=1+b*cs;den=1+x*(c*c-1)
        if not den>0 or not jac>0:return None
        weight=1/(jac*den*den.sqrt())
        if derivative:
            dp=-c/jac
            dc=cs*dp;dj=cs-b*sn*dp/2
            total+=weight*(-cf*dp+sf*(3*x*c*dc/den+dj/jac))
        else:total-=sf*weight
    return total


def scan(m):
    # 5/8 exceeds sqrt(2/(3 sqrt(3))). First use dT/db on boxes
    # touching b=0, since T(0,x)=0 for the whole unrotating polygon.
    jobs=[(0,5*N//8,0,N)];counts=[0,0];worst=-1e20
    while jobs:
        bl,bh,xl,xh=jobs.pop()
        d=bl==0
        val=tangent(m,bl,bh,xl,xh,d)
        if val is not None and val<0:
            counts[int(d)]+=1
            worst=max(worst,float(val.upper()))
            continue
        if min(bh-bl,xh-xl)<2:raise ArithmeticError(f'unresolved box {m} {bl} {bh} {xl} {xh}')
        if (bh-bl)*8>(xh-xl)*5:
            k=(bl+bh)//2;jobs.extend([(bl,k,xl,xh),(k,bh,xl,xh)])
        else:
            k=(xl+xh)//2;jobs.extend([(bl,bh,xl,k),(bl,bh,k,xh)])
    return dict(m=m,regular=counts[0],near_zero=counts[1],largest_certified_upper=worst)


def controls():
    p=angle(4,1,0)
    assert (p-arb.pi()/2).contains(0)
    # At b=x=0 two opposite ring points give T'(0)=-2 exactly.
    v=tangent(2,0,0,0,0,True)
    assert v.contains(-2) and v<-1.99999999
    # At x=1, b=0 the exact derivative is -sum[1/chord^2]=-5/4 for a square.
    v=tangent(4,0,0,N,N,True)
    assert v.contains(arb(-5)/4) and v< -1.2499999
    print('Exact rest phases and the two- and four-point derivative controls passed')


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=4)
    a=p.parse_args()
    if a.controls:controls();return
    with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
        for r in pool.map(scan,range(2,8)):
            print(json.dumps(r),file=out,flush=True);print(r,flush=True)


if __name__=='__main__':main()
