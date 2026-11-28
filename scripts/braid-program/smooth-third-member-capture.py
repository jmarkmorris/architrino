"""Construct a three-member energy transfer with a transverse departure from one wake."""
import argparse
import json
from pathlib import Path

from flint import arb, ctx, fmpq
import numpy as np
from scipy.integrate import solve_ivp

ctx.prec=192
def rat(a,b=1):return arb(fmpq(a,b))
A=[rat(3),rat(0),rat(0)]
C=[rat(3),rat(7,3),rat(0)]
C0=[rat(0),rat(44,15),rat(1,4)]
N=[rat(4,5),rat(-3,5),rat(0)]
Q0=[rat(-11,5),rat(0),rat(1,4)]


def dot(a,b):return sum(x*y for x,y in zip(a,b))
def plus(a,b):return [x+y for x,y in zip(a,b)]
def minus(a,b):return [x-y for x,y in zip(a,b)]
def scale(a,v):return [v*x for x in a]


def source(r,w,k):
    factor=dot(w,w)-1
    center=-dot(w,r)/factor
    ages=[center-k/factor,center+k/factor]
    assert min(ages)>0
    g=[1/(1+h*h).sqrt() for h in ages]
    weighted=[rat(0) for _ in r]
    for h,b in zip(ages,g):
        weighted=plus(weighted,scale(plus(r,scale(w,h)),-h*b**3))
    return g[1]-g[0],weighted


def geometry(q,w):
    a=dot(w,w)-1
    # For this fixed axial leader the rearranged discriminant avoids cancellation.
    if w is A:return q[0]*q[0]-a*(q[1]*q[1]+q[2]*q[2])
    return dot(w,q)**2-a*dot(q,q)


def initial(epsilon):
    k=geometry(Q0,A).sqrt();V,_=source(Q0,A,k)
    return [rat(0),*Q0,*scale(N,(-2*(V+epsilon)).sqrt())]


def rhs(k,state):
    t,*phase=state;q=phase[:3];p=phase[3:]
    u=minus(C,A)
    r=minus(q,plus(C0,scale(u,t)))
    a=dot(C,C)-1
    derivative=2*dot(minus(scale(C,dot(C,r)),scale(r,a)),minus(p,u))
    assert derivative<0
    dt=2*k/derivative
    ka=geometry(q,A).sqrt()
    pot,weighted_a=source(q,A,ka)
    assert ka>0
    _,weighted_c=source(r,C,k)
    dp=scale(plus(scale(weighted_a,k/ka),weighted_c),2/derivative)
    return [dt,*scale(p,dt),*dp],(dot(p,p)/2+pot,derivative,2*dot(p,weighted_c)/derivative)


def controls():
    # A unit-age tangent has n·C=1 and the regularized sum tends to -n/sqrt(2).
    r=minus(Q0,C0);k=geometry(r,C)
    assert k.contains(0) and dot(N,C).contains(1)
    _,weighted=source(r,C,rat(0))
    assert all(a.overlaps(-b/rat(2).sqrt()) for a,b in zip(weighted,N))
    # On the backward axis of the speed-three leader the ages at lag four are one and two.
    V,S=source([rat(-4),rat(0),rat(0)],A,rat(4))
    exact_V=1/rat(5).sqrt()-1/rat(2).sqrt()
    assert V.overlaps(exact_V)
    exact_weight=1/(2*rat(2).sqrt())-4/(5*rat(5).sqrt())
    assert S[0].overlaps(exact_weight)
    print('Exact single-axis ages, potential and vector rows, and unit-age fold limit passed.',flush=True)


def integrate(cells,epsilon):
    # Validated Picard enclosure in k. The vector field is analytic on these boxes,
    # including k=0. Interval-Euler encloses the integral, not a point approximation.
    y=initial(epsilon);step=rat(1,cells)
    minimum_speed=rat(100);minimum_gain=rat(100)
    previous_energy=-epsilon
    last_negative_time=y[0];crossing=None
    for j in range(cells):
        k0=j*step;K=k0.union((j+1)*step)
        f,_=rhs(k0,y)
        radii=[max((2*abs(v).upper()*step).upper(),rat(1,10000)*step) for v in f]
        for attempt in range(20):
            box=[v+arb(0,rr) for v,rr in zip(y,radii)]
            f,(_,G,de)=rhs(K,box)
            if all(step*abs(x)<rr for x,rr in zip(f,radii)):break
            radii=[max(rr,2*step*abs(x).upper()) for rr,x in zip(radii,f)]
        else:raise ValueError('Picard box failed')
        assert box[4]+3>1 and box[1]<0 and de>0 and G<0
        minimum_speed=min(minimum_speed,(box[4]+3).lower())
        minimum_gain=min(minimum_gain,de.lower())
        y=[a+step*b for a,b in zip(y,f)]
        previous_energy+=step*de
        if previous_energy<0:
            last_negative_time=y[0]
        elif previous_energy>0 and crossing is None:
            crossing=y[0].union(last_negative_time)
    _,(direct,_,_)=rhs(rat(1),y)
    energy=direct.intersection(previous_energy)
    assert energy>0 and crossing is not None and crossing<0
    u=minus(C,A);r=minus(y[1:4],plus(C0,scale(u,y[0])))
    assert geometry(r,C).contains(1)
    EC=dot(minus(y[4:],u),minus(y[4:],u))/2+source(r,C,rat(1))[0]
    assert EC>0
    return dict(steps=cells,release_time=str(y[0]),release_state=[str(k) for k in y],
                initial_A_energy=str(energy),initial_C_energy=str(EC),post_exit_A_energy=str(-epsilon),
                zero_A_energy_time=str(crossing),
                minimum_longitudinal_speed=str(minimum_speed),minimum_energy_derivative=str(minimum_gain))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    p.add_argument('--cells',type=int,default=1024);a=p.parse_args()
    if a.controls:controls()
    else:
        evidence=integrate(a.cells,rat(1,500));a.out.write_text(json.dumps(evidence,indent=2)+'\n')
        print(evidence,flush=True)
