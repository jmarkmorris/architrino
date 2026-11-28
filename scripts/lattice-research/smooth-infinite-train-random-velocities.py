"""Independent site velocities on the exact straight train, in its full transverse first variation."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad

SPACING = 2.946271478797150726
PREPARATION = 1/8


def prepared(t):
    return t*(1+t/PREPARATION)**2 if -PREPARATION < t < 0 else 0.


def coefficient(n,b):
    return (-1)**n*b*b/((n*SPACING)**2+b*b)**1.5


def local_coefficient():
    # Alternating remainder bounded by the first omitted decreasing term on each sheet.
    count=65536
    value=math.fsum(coefficient(n,b) for n in range(1,count+1) for b in (1.,3.))
    return value, sum(abs(coefficient(count+1,b)) for b in (1.,3.))


def green(end,step):
    local,tail=local_coefficient()
    omega=math.sqrt(-local)
    assert step<SPACING/3-PREPARATION
    count=math.ceil((end+PREPARATION)*3/SPACING)+2
    steps=round(end/step)
    assert abs(steps*step-end)<1e-10
    history=np.zeros((steps+1,count))
    history[1,0]=math.sin(omega*step)/omega
    clocks=[]
    for n in range(1,count):
        for b in (1.,3.):
            delay=n*SPACING/b
            near=math.floor(delay/step)
            clocks.append((delay,n,coefficient(n,b),near,delay/step-near))
    clocks.sort()
    for i in range(1,steps):
        t=i*step
        position=history[i]
        acceleration=local*position
        for delay,n,weight,near,fraction in clocks:
            if delay>t+PREPARATION:
                break
            if delay>t:
                acceleration[n]-=weight*prepared(t-delay)
            else:
                right=i-near
                old=(1-fraction)*history[right,:-n]+fraction*history[right-1,:-n]
                acceleration[n:]-=weight*old
        history[i+1]=2*position-history[i-1]+step**2*acceleration
    return history,tail


def controls():
    step=1/256
    history,err=green(6,step)
    local,_=local_coefficient()
    w=math.sqrt(-local)
    assert err<2e-15
    assert abs(history[-1,0]-math.sin(w*6)/w)<8e-7
    def source(t):
        return math.sin(w*t)/w if t>=0 else prepared(t)
    reference=0.
    for b in (1.,3.):
        delay=SPACING/b
        def forcing(s):
            return math.sin(w*(6-s))/w*source(s-delay)
        integral=quad(forcing,0,6,points=[delay-PREPARATION,delay],epsabs=1e-13)[0]
        reference-=coefficient(1,b)*integral
    assert abs(reference-history[-1,1])<2e-6
    # A unit impulse and a one-neighbor response give exact point and difference variances.
    h=np.array([1.,.5]); diff=np.diff(np.r_[0.,h,0.])
    assert h@h==1.25 and diff@diff==1.5
    print('Exact undriven site, independently integrated first driven site, and variance identities passed.')


def run(end,step,seed):
    history,tail=green(end,step)
    rng=np.random.default_rng(seed)
    velocities=rng.choice([-1.,1.],size=(48,2048))
    rows=[]
    for t in (4,10,20,32,40,48,60,64,72,80,end):
        if t>end or any(row['time']==t for row in rows):
            continue
        h=history[round(t/step)]
        difference=np.diff(np.r_[0.,h,0.])
        # Spatial period 2048 exceeds twice the finite causal reach.
        assert 2*len(h)<velocities.shape[1]
        state=np.zeros_like(velocities)
        for offset,value in enumerate(h):
            if value:
                state+=value*np.roll(velocities,offset,axis=1)
        sample=np.roll(state,1,axis=1)-state
        rows.append(dict(time=t,site_rms=float(np.linalg.norm(h)),
                         neighbor_rms=float(np.linalg.norm(difference)),
                         sampled_neighbor_rms=float(np.sqrt(np.mean(sample**2)))))
    return dict(step=step,end=end,seed=seed,preparation=PREPARATION,local_coefficient_tail=tail,
                independent_draws=int(velocities.size),rows=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--end',type=float,default=80);p.add_argument('--step',type=float,default=1/64)
    p.add_argument('--seed',type=int,default=815345);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        data=run(a.end,a.step,a.seed);a.out.write_text(json.dumps(data,indent=2)+'\n');print(data['rows'][-1])
