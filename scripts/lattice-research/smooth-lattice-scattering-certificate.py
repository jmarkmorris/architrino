"""An exact dyadic prepared-history inlet and all-time dispersion certificate."""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

UNIT=2**24
DIRECTION=2**18
DEN=UNIT*DIRECTION
DELTA=Fraction(1,64)


def rational_directions(x,v,i,j):
    u=v[i]; c=v[j]; diff=u-c
    candidates=[x[i],u]
    if i!=j:
        candidates.append(diff)
        cc=c@c
        if cc>1:
            perp=u-(u@c/cc)*c
            if np.linalg.norm(perp)>1e-8:
                candidates.append(c/cc+math.sqrt(1-1/cc)*perp/np.linalg.norm(perp))
    directions=[]
    for q in candidates:
        q=np.rint((1-2e-5)*DIRECTION*q/np.linalg.norm(q)).astype(np.int64)
        assert int(q@q)<=DIRECTION**2
        directions.append(q)
    return directions


def bernstein_gap(x,v,tt,idx,src,e):
    # Clocks have denominator 8*DEN. Cubic controls have denominator 24*DEN.
    clock=8*(x[:,src]@e)-tt*DEN
    slope=v[:,src]@e-DEN
    dt=tt[1:]-tt[:-1]
    target=8*(x[-1,idx]@e)-tt[-1]*DEN
    controls=(3*clock[:-1],3*clock[:-1]+dt*slope[:-1],3*clock[1:]-dt*slope[1:],3*clock[1:])
    low=min(int(np.min(3*target-c[:(-1 if idx==src and k==3 else None)])) for k,c in enumerate(controls))
    return low


def verify(x,v,tt):
    N=x.shape[1]
    assert x.shape==v.shape and tt.shape==(len(x),) and tt[0]==-2 and tt[1]==0 and np.all(np.diff(tt)>0)
    # All intermediate int64 products are bounded independently by triangle inequalities.
    amp=max(int(np.max(np.abs(x))),int(np.max(np.abs(v))))
    assert 6*(24*amp*DIRECTION+int(np.max(np.abs(tt)))*DEN)<2**63
    assert np.all(v[0]==0) and np.all(x[0]==x[1])
    # Exact net old charge one and vanishing first signed position moment.
    signs=(-1)**np.sum(np.indices((3,3,3)).reshape(3,-1),axis=0)
    assert N==27 and int(signs.sum())==1 and np.all(signs@x[0]==0)
    old=x[0]
    expected=(np.indices((3,3,3)).reshape(3,-1).T-1)*(UNIT//2)
    assert np.array_equal(old,expected)
    assert all(sum(int(t)*int(t) for t in row)<=UNIT**2 for row in old)
    # The old sites are half-integers, so the exact Hessian constant is 162.
    assert np.all((old%(UNIT//2))==0)
    moment=sum(sum(int(q)*int(q) for q in row) for row in old)
    curvature=Fraction(12*moment,UNIT**2)
    assert curvature<=162
    X=x[-1]/UNIT; V=v[-1]/UNIT
    mag=24*DEN;delta=int(DELTA*DEN)
    min_gap,min_rx,min_pair,min_terminal=2**62,2**62,2**62,2**62
    radial=[]
    for i in range(N):
        normal=rational_directions(X,V,i,i)[0]
        R=Fraction(int(normal@x[-1,i]),DEN)
        U=Fraction(int(normal@v[-1,i]),DEN)
        bound=(1/R+curvature/(3*(R-1)**3))/(U-DELTA)
        assert R>1 and U>DELTA and bound<DELTA
        radial.append((R,U,bound))
        for j in range(N):
            ranked=[]
            for e in rational_directions(X,V,i,j):
                rx=int(v[-1,i]@e)-DEN
                rel=int((v[-1,i]-v[-1,j])@e) if i!=j else 4*DEN
                g=bernstein_gap(x,v,tt,i,j,e)
                if rx>delta and rel>2*delta and g>0:
                    ranked.append((min(rx-delta,rel-2*delta),rx,rel,g,e))
            if not ranked:raise ValueError(f"No exact separating plane for receiving {i}, source {j}")
            _,rx,rel,g,e=max(ranked,key=lambda r:r[0])
            min_gap=min(min_gap,g);min_rx=min(min_rx,rx)
            if i!=j:
                min_pair=min(min_pair,rel)
                min_terminal=min(min_terminal,int((x[-1,i]-x[-1,j])@e))
    return dict(sites=N,directedDistinctPairs=N*(N-1),T=float(tt[-1])/8,
                minHistoricalBernsteinGap=float(Fraction(min_gap,mag)),minRxMargin=float(Fraction(min_rx,DEN)),
                minPairProjectedSpeed=float(Fraction(min_pair,DEN)),minRadialPosition=float(min(r[0] for r in radial)),
                minRadialSpeed=float(min(r[1] for r in radial)),maxAllTimeVelocityChange=float(max(r[2] for r in radial)),
                minNonselfTerminalProjectedGap=float(Fraction(min_terminal,DEN)),delta=float(DELTA),curvature=float(curvature))


def build(path,T):
    data=np.loadtxt(path,delimiter=",",skiprows=1).reshape(-1,27,9)
    use=data[:,0,0]<=T
    data=data[use]
    assert data[-1,0,0]==T and np.all(data[:,:,1]==np.arange(27))
    tt=np.rint(8*data[:,0,0]).astype(np.int64);assert np.array_equal(tt,np.arange(len(tt)))
    xx=np.rint(UNIT*data[:,:,3:6]).astype(np.int64);vv=np.rint(UNIT*data[:,:,6:9]).astype(np.int64)
    return np.concatenate([xx[:1],xx]),np.concatenate([vv[:1]*0,vv]),np.r_[-2,tt]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--control",action="store_true");p.add_argument("--input",type=Path)
    p.add_argument("--T",type=float,default=64)
    p.add_argument("--receipt",type=Path,required=True);p.add_argument("--inlet",type=Path)
    opt=p.parse_args()
    if opt.control:
        e=np.array([DIRECTION,0,0]);tt=np.array([-2,0,1,2])
        x=np.zeros((4,2,3),dtype=np.int64);v=np.zeros_like(x)
        x[:,0,0]=2*UNIT*(tt+2)//8;v[:,0,0]=2*UNIT
        x[:,1,0]=-3*UNIT
        # At t=.25, x=1. Earlier own increasing-clock cubic controls have
        # least positive gap h/3=1/24. Stationary other maximum clock at t=-.25.
        assert bernstein_gap(x,v,tt,0,0,e)==DEN
        assert bernstein_gap(x,v,tt,0,1,e)==84*DEN
        result=dict(control="strict own terminal endpoint and analytic separated affine source",passControls=True)
    else:
        x,v,tt=build(opt.input,opt.T);result=verify(x,v,tt)
        if opt.inlet:
            np.savez_compressed(opt.inlet,x=x,v=v,clock_eighths=tt,position_velocity_denominator=UNIT)
            result["inletSHA256"]=hashlib.sha256(opt.inlet.read_bytes()).hexdigest()
        result["sourceSHA256"]=hashlib.sha256(opt.input.read_bytes()).hexdigest()
    opt.receipt.write_text(json.dumps(result,indent=2));print(result)


if __name__=="__main__":
    main()
