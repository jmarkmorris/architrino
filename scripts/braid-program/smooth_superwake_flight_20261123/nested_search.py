"""Search two independently sized interleaved polygons in the equatorial plane of a torus."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import ctypes as C
from functools import lru_cache
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares


@lru_cache(maxsize=1)
def evaluator(path):
    lib=C.CDLL(str(path.resolve()))
    f=lib.nested_balance
    f.argtypes=[C.c_int,C.c_int,C.c_int]+[C.c_double]*4+[C.POINTER(C.c_double),C.POINTER(C.c_int),C.POINTER(C.c_double)]
    f.restype=C.c_int
    return f


def eval_point(path,n,alt,sign,pars):
    logfast,logratio,phase,logr=pars
    fast=np.exp(logfast);slow=fast*np.exp(logratio);omega=fast*np.exp(-logr)
    output=(C.c_double*4)();counts=(C.c_int*2)();minj=C.c_double()
    status=evaluator(path)(n,alt,sign,fast,slow,phase*2*np.pi/n,omega,output,counts,C.byref(minj))
    return np.array(output) if not status else np.full(4,1e2),list(counts),minj.value


def sample(job):
    path,n,alt,sign,seed,gap,domain=job
    rng=np.random.default_rng(seed)
    # Independent seeds in subwake, mixed-speed, and double-superwake regions.
    beta=np.exp(rng.uniform(np.log(.16),np.log(12.)))
    if seed%4==0:beta=rng.uniform(1.01,1.9)
    ratio=np.exp(rng.uniform(np.log(.05),np.log(.985)))
    if seed%7==0:ratio=rng.uniform(.75,.985)
    radius=np.exp(rng.uniform(np.log(.08),np.log(18)))
    phase=rng.uniform(-.62,.62)
    if seed%11==0:
        beta=np.pi/2*rng.uniform(.97,1.03);ratio=rng.uniform(.25,.55);phase=(1-ratio)*n/4
        phase=(phase+.5)%1-.5
    init=[np.log(beta),np.log(ratio),phase,np.log(radius)]
    lo=[np.log(.045),np.log(.025),-1.1,np.log(.015)]
    hi=[np.log(15.),-.0003,1.1,np.log(150.)]
    def physical(x):
        if domain=='all':return x
        slow=1+np.exp(x[0]);fast=slow+np.exp(x[1])
        return [np.log(fast),np.log(slow/fast),x[2],x[3]]
    if domain=='super':
        init[:2]=rng.uniform(np.log(.0001),np.log(8.),2)
        if seed%3==0:
            init[2]=rng.choice([-1.,1.])*np.exp(rng.uniform(np.log(1e-5),np.log(.5)))
        lo[:2]=[np.log(1e-6)]*2
        hi[:2]=[np.log(12.)]*2
    def fn(x):return eval_point(path,n,alt,sign,physical(x))[0]
    sol=least_squares(fn,init,bounds=(lo,hi),gtol=5e-12,xtol=5e-12,ftol=5e-12,max_nfev=110)
    pars=physical(sol.x)
    f,counts,minj=eval_point(path,n,alt,sign,pars)
    if np.max(abs(f))>2e-8:return 'residual',None
    beta=np.exp(pars[0]);ratio=np.exp(pars[1]);r=np.exp(pars[3]);phi=pars[2]*2*np.pi/n
    if (1-ratio)<gap:return 'equal-radii',None
    if any(abs(b-1)<2e-6 for b in (beta,beta*ratio)):return 'sonic-limit',None
    return 'admitted',dict(seed=seed,n=n,alternating=alt,cross=sign,fast=beta,slow=beta*ratio,
          outer=r,inner=r*ratio,phase=phi,omega=beta/r,counts=counts,minj=minj,residual=float(max(abs(f))))


def block(args):
    path,n,alt,sign,start,length,gap,domain=args
    tally=Counter();families={}
    for s in range(start,start+length):
        key,res=sample((path,n,alt,sign,s,gap,domain));tally[key]+=1
        if res:
            phase=res['phase']*n/(2*np.pi)
            key=(round(res['fast'],6),round(res['slow'],6),round(res['outer'],6),round(phase%1,6))
            families[key]=res
    return dict(n=n,alternating=alt,cross=sign,start=start,domain=domain,tally=dict(tally),candidates=list(families.values()))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--lib',type=Path,required=True)
    p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path)
    p.add_argument('--members',type=int,nargs='+',default=[1,2,3,4,5,6,8])
    p.add_argument('--blocks',type=int,default=24)
    p.add_argument('--size',type=int,default=12)
    p.add_argument('--workers',type=int,default=6)
    p.add_argument('--start',type=int,default=0)
    p.add_argument('--domain',choices=['all','super'],default='all')
    a=p.parse_args()
    if a.controls:
        val,cnt,_=eval_point(a.lib,2,0,-1,[np.log(.4086824577102054),0,.5,np.log(.6854051159198988)])
        assert max(abs(val))<1e-12 and cnt==[3,3]
        print('Python solver wrapper reproduces independent alternating square and receiver counts');return
    families=[(n,alt,sign) for n in a.members for alt,sign in ([(0,-1),(1,1),(1,-1)] if n%2==0 else [(0,-1)])]
    jobs=[(a.lib,*family,520_000+a.start+i*a.size,a.size,.0005,a.domain) for i,family in enumerate(families*a.blocks)]
    start=time.monotonic()
    with a.out.open('x') as stream,ProcessPoolExecutor(max_workers=a.workers) as pool:
        for i,r in enumerate(pool.map(block,jobs),1):
            print(json.dumps(r,separators=(',',':')),file=stream,flush=True)
            if i%12==0 or i==len(jobs):print(f'{i}/{len(jobs)} after {time.monotonic()-start:.1f}s',flush=True)


if __name__=='__main__':main()
