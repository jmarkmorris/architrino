"""Complete sharp-root enumeration for regular uniformly rotating, alternating polygons."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from math import acos, atan, ceil, cos, floor, pi, sin, sqrt
from pathlib import Path
import time

import numpy as np
from scipy.optimize import brentq, least_squares

EPS=2.0e-13


@lru_cache(maxsize=8192)
def fold(n, m):
    if m==0:
        return 1.
    target=pi*m/n
    u=brentq(lambda v:v-atan(v)-target,target,target+pi/2)
    return np.hypot(1.,u)


def source_roots(beta, theta):
    """All u=omega*age/2 in (0,beta], one monotone interval at a time."""
    alpha=theta/2
    wc=acos(1/beta) if beta>1 else 0.
    roots=[]
    for k in range(floor(-alpha/pi),floor((beta-alpha)/pi)+1):
        start=alpha+k*pi
        left,right=max(0.,start),min(beta,start+pi)
        if right<=left:
            continue
        def h(u):
            if u==start or u==start+pi:
                return u
            return u-beta*sin(u-start)
        divisions=[left]
        if left<start+wc<right:
            divisions.append(start+wc)
        divisions.append(right)
        for lo,hi in zip(divisions,divisions[1:]):
            a,b=h(lo),h(hi)
            if a*b<0:
                r=brentq(h,lo,hi,xtol=1e-15,rtol=1.2e-15)
            elif a==0 and lo>0:
                r=lo
            elif b==0 and hi>0:
                r=hi
            else:
                continue
            if r>0 and (not roots or r!=roots[-1]):
                roots.append(r)
    return roots


@lru_cache(maxsize=256)
def rows(n,beta):
    angles=[]
    sources=[]
    us=[]
    for j in range(n):
        theta=2*pi*j/n
        for u in source_roots(beta,theta):
            angles.append(theta-2*u)
            us.append(u)
            sources.append(j)
    phi=np.array(angles)
    ages=np.array(us)
    chords=2*ages/beta
    J=1+beta*np.sin(phi)/chords
    if np.any(abs(J)<1e-10):
        raise ArithmeticError('too close to a fold')
    r=np.column_stack((2*np.sin(phi/2)**2,-np.sin(phi)))
    sign=np.where(np.asarray(sources)%2==0,1,-1)
    return dict(u=ages, phi=phi, j=np.asarray(sources), J=J, chords=chords,
                amplitudes=(sign/abs(J))[:,None]*r)


def balances(n,beta,radii):
    radii=np.atleast_1d(radii)
    data=rows(n,beta)
    summed=(1+(radii[:,None]*data['chords'])**2)**-1.5 @ data['amplitudes']
    summed*=radii[:,None]**2/beta**2
    summed[:,0]+=1
    return summed


def task(args):
    n,m,nr,nb,r_min,r_max=args
    lo,hi=fold(n,m),fold(n,m+1)
    # Include interior values and logarithmically spaced approaches to either fold.
    tails=np.geomspace(1e-9,.015,max(9,nb//4))
    y=np.unique(np.r_[tails,1-tails,np.linspace(.01,.99,nb)])
    xs=np.linspace(np.log(r_min),np.log(r_max),nr)
    radii=np.exp(xs)
    vals=np.stack([balances(n,lo+(hi-lo)*v,radii) for v in y])
    v00=vals[:-1,:-1]
    corners=[v00,vals[1:,:-1],vals[:-1,1:],vals[1:,1:]]
    crosses=np.all((np.min(corners,axis=0)<=0)&(np.max(corners,axis=0)>=0),axis=2)
    starts=[[(xs[j]+xs[j+1])/2,(y[i]+y[i+1])/2] for i,j in zip(*np.where(crosses))]
    # Also use interior local minima of the normalized residual norm.
    norms=np.linalg.norm(vals,axis=2)
    local=norms[1:-1,1:-1]<.6
    for i,j in ((0,1),(2,1),(1,0),(1,2),(0,0),(2,0),(0,2),(2,2)):
        local&=norms[1:-1,1:-1] <= norms[i:i+len(y)-2,j:j+len(xs)-2]
    starts.extend([[xs[j+1],y[i+1]] for i,j in zip(*np.where(local))])
    sols=[]
    for x,p in starts:
        logit=lambda t:np.log(t/(1-t))
        sigmoid=lambda t:1/(1+np.exp(-t))
        def residual(par):
            return balances(n,lo+(hi-lo)*sigmoid(par[1]),[np.exp(par[0])])[0]
        res=least_squares(residual,[x,logit(p)],
                          bounds=([xs[0],logit(y[0])],[xs[-1],logit(y[-1])]),
                          xtol=5e-14,ftol=5e-14,gtol=5e-14,max_nfev=150)
        rr=np.exp(res.x[0]); pp=sigmoid(res.x[1]); beta=lo+(hi-lo)*pp
        err=max(abs(res.fun))
        if err<2e-7 and all(abs(np.log(rr/s['r']))>1e-5 or abs(pp-s['fraction'])>1e-6 for s in sols):
            data=rows(n,beta)
            sols.append(dict(r=float(rr),beta=float(beta),omega=float(beta/rr),fraction=float(pp),residual=float(err),
                hits=len(data['j']),self=int(sum(data['j']==0)),min_abs_j=float(min(abs(data['J'])))))
    return dict(n=n,m=m,beta_lower=lo,beta_upper=hi,seeds=len(starts),hits=sols)


def controls():
    assert not source_roots(.5,0.)
    u=source_roots(.5,pi)
    assert len(u)==1 and abs(u[0]-.5*cos(u[0]))<1e-15
    for beta,count in [(pi/2,1),(3*pi/2,3)]:
        u=source_roots(beta,0.)
        assert len(u)==count and abs(u[-1]-beta)<2e-14
    # For a self emission at beta=pi/2, the source is exactly diametrically
    # opposite the receiver, its speed is tangent and the root denominator is one.
    d=rows(2,pi/2); i=np.where(d['j']==0)[0][0]
    assert np.max(abs(d['amplitudes'][i]-[2.,0.]))<1e-13 and abs(d['J'][i]-1)<1e-13
    for n in (2,4,6):
        for m in (1,2,3):
            a,b=fold(n,m),fold(n,m+1)
            before=len(rows(n,a-1e-5)['j'])
            after=len(rows(n,a+1e-5)['j'])
            assert after==before+2 and b>a
    print('Independent circular chord, exact one- and three-self-hit cases, diametric vector, and fold counts passed')


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--controls',action='store_true')
    ap.add_argument('--out',type=Path)
    ap.add_argument('--members',type=int,nargs='+')
    ap.add_argument('--max-beta',type=float,default=12)
    ap.add_argument('--nr',type=int,default=56);ap.add_argument('--nb',type=int,default=32)
    ap.add_argument('--rmin',type=float,default=.015);ap.add_argument('--rmax',type=float,default=150)
    ap.add_argument('--workers',type=int,default=6)
    a=ap.parse_args()
    if a.controls:
        controls();return
    jobs=[]
    for n in a.members:
        if n<2 or n%2:raise ValueError('alternating even populations required')
        m=0
        while fold(n,m)<a.max_beta:
            jobs.append((n,m,a.nr,a.nb,a.rmin,a.rmax)); m+=1
    a.out.parent.mkdir(parents=True,exist_ok=True)
    start=time.monotonic()
    with a.out.open('x') as stream,ProcessPoolExecutor(max_workers=a.workers) as pool:
        for k,r in enumerate(pool.map(task,jobs),1):
            print(json.dumps(r,separators=(',',':')),file=stream,flush=True)
            if k%15==0 or k==len(jobs):
                print(f'{k}/{len(jobs)} cells after {time.monotonic()-start:.1f}s',flush=True)


if __name__=='__main__': main()
