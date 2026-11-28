"""General tangent histories on fixed spheres, including initial radial acceleration matching."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes as C
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.distance import pdist
from free_sphere import ARR,initial,simulate,library


from functools import lru_cache
@lru_cache(maxsize=1)
def raw_function(path):
    f=C.CDLL(str(path.resolve())).pathfield
    f.argtypes=[C.c_int,C.c_int,ARR,ARR,C.c_double,C.c_double,C.c_int,ARR,ARR,ARR]
    f.restype=C.c_int
    return f


def evaluate(path,c,q,R):
    n=len(q);out=np.zeros((n,3));diag=np.zeros(3)
    status=raw_function(path)(n,0,c,q,R,1.,1,np.zeros(1),out,diag)
    if status:raise ValueError(f'prescribed path error {status}')
    return np.sum(out*c[:,3:6],axis=1)


def case(a):
    lib,seed,n,style,mode,ref=a
    R,b,cyl,q,dirs=initial(seed,n,style)
    rng=np.random.default_rng(seed+92473)
    tang=rng.normal(size=(n,3));tang-=np.sum(tang*dirs,axis=1)[:,None]*dirs
    tang/=np.linalg.norm(tang,axis=1)[:,None]
    if style=='antipodal' and seed%2==0:tang[n//2:]=-tang[:n//2]
    c=np.ascontiguousarray(np.c_[np.zeros((n,3)),dirs,tang,np.full(n,b)],dtype=float)
    q=np.ascontiguousarray(q,dtype=float)
    if mode=='matched':
        def residual(v):
            c[:,9]=v
            return evaluate(lib,c,q,R)
        # The approximate normal balance is a preparation condition at t=0.
        # The free release then tests every component and all later times.
        sol=least_squares(residual,np.clip(b*rng.uniform(.4,1.4,n),.003,.92),
                          bounds=(.001,.955),max_nfev=55,gtol=3e-10,ftol=2e-10,xtol=2e-10)
        c[:,9]=sol.x
    else:
        c[:,9]=np.minimum(.955,b*rng.uniform(.35,1.35,n))
    defect=float(max(abs(evaluate(lib,c,q,R))))
    bmax=float(max(c[:,9]));record=dict(seed=seed,n=n,style=style,mode=mode,radius=R,beta=bmax,
        radial_relative_error=defect/max(bmax*bmax,1e-20),refinement=ref)
    if mode=='matched' and (record['radial_relative_error']>1e-5 or bmax<.025):
        return record|dict(status='unmatched')
    minsep=np.min(pdist(dirs))*R;T=2*np.pi*R/bmax
    h=min(T/(384*ref),.06/ref,minsep/(6*ref))
    steps=min(35000*ref,max(1,round(2*T/h)))
    return record|dict(cyl=cyl.tolist(),q=q.tolist(),curves=c.tolist(),
                       **simulate(lib,cyl,q,bmax/R,R,bmax,steps,h,.01,curves=c))


def controls(lib):
    beta=.4086824577102054;R=.6854051159198988
    phi=np.arange(4)*np.pi/2
    x=np.c_[np.cos(phi),np.sin(phi),np.zeros(4)];v=np.c_[-np.sin(phi),np.cos(phi),np.zeros(4)]
    c=np.ascontiguousarray(np.c_[np.zeros((4,3)),x,v,np.full(4,beta)])
    q=np.array([1.,-1.,1.,-1.])
    assert max(abs(evaluate(lib,c,q,R)))<3e-13
    cyl=np.c_[np.full(4,R),phi,np.zeros(4)]
    r=simulate(lib,cyl,q,beta/R,R,beta,256,.006,.01,curves=c)
    assert r['max_radius_error']<1e-10 and r['status']==0,r
    # One tangent member has no receptions and leaves the sphere on a straight path.
    h=.002
    r=simulate(lib,cyl[:1],q[:1],beta/R,R,beta,1000,h,.01,curves=c[:1])
    exact=R/beta*np.sqrt(1.01**2-1)
    assert r['status']==6 and exact<r['t']+1e-14 and r['t']<exact+h+1e-14
    print('Fully tangent square normal closure, independent short free release, and exact ballistic exit passed')


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--lib',type=Path,required=True);p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,default=5);p.add_argument('--members',type=int,nargs='+',default=[4,6,8,12])
    p.add_argument('--seeds',type=int,default=128);p.add_argument('--start',type=int,default=0)
    p.add_argument('--mode',choices=['matched','random'],default='matched')
    p.add_argument('--ref',type=int,default=1);p.add_argument('--repeat',type=Path)
    a=p.parse_args()
    if a.controls:controls(a.lib);return
    if a.repeat:
        prev=[json.loads(s) for s in a.repeat.read_text().splitlines()]
        chosen=sorted((r for r in prev if 'mean_arc'in r),key=lambda r:r['mean_arc'],reverse=True)[:60]
        jobs=[(a.lib,r['seed'],r['n'],r['style'],r['mode'],a.ref) for r in chosen]
    else:
        styles=['free','antipodal','latitudes','dipoles','fibonacci']
        jobs=[(a.lib,1_500_000+a.start+i*len(styles)*len(a.members)+j*len(styles)+k,n,style,a.mode,a.ref)
              for i in range(a.seeds) for j,n in enumerate(a.members) for k,style in enumerate(styles)]
    start=time.monotonic()
    with a.out.open('x') as stream,ProcessPoolExecutor(max_workers=a.workers) as pool:
        for i,r in enumerate(pool.map(case,jobs,chunksize=4),1):
            print(json.dumps(r,separators=(',',':')),file=stream,flush=True)
            if i%100==0 or i==len(jobs):print(f'{i}/{len(jobs)} after {time.monotonic()-start:.1f}s',flush=True)


if __name__=='__main__':main()
