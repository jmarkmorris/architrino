"""Free rigid rotation with independently chosen azimuths, radii and optional heights."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'smooth_surface_flight_20261123'))
from search import field, controls as field_controls
from multiring import shapes


def geometry(family, x):
    m, flipped, signword, spatial, central = family
    w = np.exp(x[-1])
    b = x[:m]
    phi = np.r_[0., x[m:2*m-1]]
    if spatial:
        h = x[2*m-1:-1]
        if not flipped:
            h = np.r_[0., h]
    else:
        h = np.zeros(m)
    cyl = np.c_[b/w, phi, h/w]
    signs = np.array([1. if c=='+' else -1. for c in signword])
    if flipped:
        other = cyl.copy()
        other[:,1] += np.pi
        other[:,2] *= -1
        cyl = np.vstack([cyl, other])
        signs = np.r_[signs, flipped*signs]
    if central:
        cyl = np.vstack([cyl, [0,0,0]])
        signs = np.r_[signs, central]
    return cyl, signs, w


def residual(family, x, all_rows=False):
    cyl, signs, w = geometry(family, x)
    try:
        acc, diag = field(cyl, signs, w)
    except ValueError:
        return np.full(len(x) if family[1] or not family[3] else len(x)+1, 10.)
    acc[:,0] += w*w*cyl[:,0]
    acc /= w*w*max(cyl[:,0])
    if all_rows:
        return acc, diag
    return acc[:family[0], :3 if family[3] else 2].ravel()


def bounds(f):
    m, flipped, word, spatial, central = f
    heights = (m if flipped else m-1) if spatial else 0
    low = np.r_[np.full(m,.012),np.full(m-1,-2*np.pi),np.full(heights,-3.),np.log(.025)]
    high = np.r_[np.full(m,.985),np.full(m-1,3*np.pi),np.full(heights,3.),np.log(3.)]
    return low, high


def one(f, i, rng):
    m, flipped, word, spatial, central = f
    low, high = bounds(f)
    x = rng.uniform(low,high)
    x[:m] = np.exp(rng.uniform(np.log(.035),np.log(.93),m))
    if i%2==0:
        x[:m] = rng.uniform(.17,.74)*rng.uniform(.77,1.22,m)
    x[m:2*m-1] = np.arange(1,m)*(np.pi if flipped else 2*np.pi)/m+rng.uniform(-.9,.9,m-1)
    if spatial:
        x[2*m-1:-1] = rng.normal(0,.42,len(x[2*m-1:-1]))
    sol = least_squares(lambda t:residual(f,t),x,bounds=(low,high),ftol=5e-11,xtol=5e-11,gtol=1e-10,max_nfev=115)
    c,q,w = geometry(f,sol.x)
    if max(abs(sol.fun))>1e-8:
        return None
    check,diag = residual(f,sol.x,True)
    err=float(np.max(np.linalg.norm(check,axis=1)))
    if err>2e-8 or min(np.r_[sol.x-low,high-sol.x])<2e-5 or diag[3]<.025*max(c[:,0]):
        return None
    singular=np.linalg.svd(sol.jac,compute_uv=False)
    if singular[-1]<5e-6:
        return None
    xyz=np.c_[c[:,0]*np.cos(c[:,1]),c[:,0]*np.sin(c[:,1]),c[:,2]]
    distances=np.linalg.norm(xyz[:,None]-xyz[None,:],axis=2)
    key=tuple([round(w,5)]+list(np.round(np.sort((q[:,None]*q[None,:]*distances)[np.triu_indices(len(q),1)]),4)))
    fitted=shapes(c) if np.ptp(c[:,2])>1e-7*max(c[:,0]) else {}
    if not fitted and np.ptp(c[:,2])<1e-7*max(c[:,0]):
        rr=sorted(set(np.round(c[:,0],6)))
        if len(rr)==1: fitted={'sphere':rr[0]}
        if len(rr)==2 and rr[0]>0: fitted={'torus':[(rr[1]+rr[0])/2,(rr[1]-rr[0])/2]}
    return key, dict(family=f,cyl=c.tolist(),signs=q.tolist(),w=w,defect=err,jac_min=float(singular[-1]),shapes=fitted,minimum_gap=float(diag[3]))


def block(args):
    f,seed,n=args
    rng=np.random.default_rng(seed);found={};admitted=0
    for i in range(n):
        r=one(f,i,rng)
        if r:
            admitted+=1
            found[r[0]]=r[1]
    return dict(family=f,seed=seed,starts=n,admitted=admitted,roots=list(found.values()))


def families():
    # The parity is common to every inverted pair. A central member requires even polarity parity.
    for m in [2,3,4,5]:
        for flipped in [0,1,-1]:
            if (not flipped and m==2) or (flipped and m==5):
                continue
            for spatial in [False,True]:
                for neg in range(0 if flipped<0 else 1,(m//2 if not flipped else m-1)+1):
                    word=''.join('+-'[int((k*neg)%m < neg)] for k in range(m))
                    if not flipped and neg==1:
                        word='+'+'-'+'+'*(m-2)
                    for central in [0,-1] if flipped==1 and m<=3 else [0]:
                        yield (m,flipped,word,spatial,central)
                if m>=3 and flipped==1:
                    yield (m,flipped,'+'*m,spatial,-1)


def controls():
    field_controls()
    # No symmetry is imposed in this parameterization of the known alternating square.
    f=(4,0,'+-+-',False,0)
    w=.5962640899779436;b=.4086824577102054
    p=np.r_[np.full(4,b),np.arange(1,4)*np.pi/2,np.log(w)]
    assert max(abs(residual(f,p)))<1e-13
    # Two independent paired sites in 3D must reflect all three acceleration components.
    for parity in [-1,1]:
        f=(2,parity,'+-',True,0)
        p=np.array([.3,.5,.69,-.3,.2,np.log(.52)])
        all_a,_=residual(f,p,True)
        assert np.max(abs(all_a[:2]-all_a[2:]*[1,1,-1]))<1e-13
    print('Known rotating square and full Cartesian inversion rows passed',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=6)
    p.add_argument('--seeds',type=int,default=8);p.add_argument('--batches',type=int,default=3)
    p.add_argument('--start',type=int,default=0)
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        fs=list(dict.fromkeys(families()))
        jobs=[(f,1358923+1987*k+97*j,a.seeds) for k in range(a.start,a.start+a.batches) for j,f in enumerate(fs)]
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for i,record in enumerate(pool.map(block,jobs),1):
                print(json.dumps(record),file=out,flush=True)
                if i%10==0 or i==len(jobs):print(i,len(jobs),flush=True)
