"""Fixed-sphere residence of independently prepared free trajectories, measured at accepted endpoints."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes as C
from functools import lru_cache
import json
from pathlib import Path
import time

import numpy as np
from scipy.spatial.distance import pdist


ARR=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
@lru_cache(maxsize=1)
def library(path):
    lib=C.CDLL(str(path.resolve()))
    f=lib.release_paths
    f.argtypes=[C.c_int,ARR,ARR,C.c_double,ARR,C.c_double,C.c_double,C.c_int,C.c_int,ARR,ARR,ARR,ARR,
                C.c_int,ARR,C.c_double,C.c_double,C.c_double,C.c_double,C.c_double]
    f.restype=C.c_int
    return f


def simulate(lib,cyl,q,w,radius,beta,steps,h,cut,kick=None,curves=None):
    n=len(q);stride=max(1,steps//1500);ns=steps//stride+3
    data=np.zeros((ns,n,6));time_grid=np.zeros(ns);diag=np.zeros(8);initial=np.zeros((n,3))
    args=(-4,np.zeros(10*n),radius,0.,beta,0.,cut) if curves is None else (
          -5,np.ascontiguousarray(curves,dtype=float),radius,1.,beta,0.,cut)
    if kick is None:kick=np.zeros((n,3))
    status=library(lib)(n,np.ascontiguousarray(cyl,dtype=float),np.ascontiguousarray(q,dtype=float),
             w,np.ascontiguousarray(kick,dtype=float),.3,h,steps,stride,data,time_grid,initial,diag,
             *args)
    written=int(diag[1])
    if not written:raise RuntimeError(f'no accepted preparation, status={status}')
    samples=data[:written,:,:3]
    unit=samples/np.linalg.norm(samples,axis=2)[:,:,None]
    cosines=np.sum(unit[:-1]*unit[1:],axis=2)
    arc=np.sum(np.arccos(np.clip(cosines,-1,1)),axis=0)/(2*np.pi)
    end=time_grid[written-1]
    td=float(np.max(abs(np.linalg.norm(samples,axis=2)/radius-1)))
    shear=(float(np.max(abs(pdist(samples[-1])-pdist(samples[0]))))/radius) if n>1 else 0.
    return dict(status=status,t=float(end),turns_at_start_rate=float(end*w/(2*np.pi)),min_arc=float(min(arc)),
                mean_arc=float(np.mean(arc)),max_radius_error=td,relative_shape_change=shear,
                rows=int(diag[6]),generated_rows=int(diag[7]),speed_upper=diag[4],
                min_weight_denominator=diag[2],min_delay=diag[5],h=h,steps=int(diag[0]))


def controls(path):
    h=.002
    a=simulate(path,[[2.,0,0]],[1],.2,2.,.4,2000,h,.01)
    exact=np.sqrt(1.01**2-1)/.2
    assert a['status']==6 and exact<=a['t']+1e-13 and a['t']<=exact+h+1e-13,(a,exact)
    R=1.2138489833703026;v=.4545431340634045
    c=[[R,2*np.pi*j/6,0.] for j in range(6)]
    a=simulate(path,c,[1,-1,1,-1,1,-1],v/R,R,v,200,.004,.01)
    assert a['status']==0 and a['max_radius_error']<4e-10
    print('Exact tangent-line sphere exit bracket and known rotating hexagon short free release passed')


def initial(seed,n,style):
    rng=np.random.default_rng(seed)
    r=np.exp(rng.uniform(np.log(.06),np.log(12.)))
    beta=np.exp(rng.uniform(np.log(.04),np.log(.86)))
    def directions(k):
        d=rng.normal(size=(k,3));return d/np.linalg.norm(d,axis=1)[:,None]
    q=np.ones(n)
    q[:n//2]=-1
    rng.shuffle(q)
    if style=='free':
        x=directions(n)
    elif style=='antipodal':
        a=directions(n//2);x=np.concatenate([a,-a])
        if seed%2 :q=np.r_[q[:n//2],-q[:n//2]]
    elif style=='latitudes':
        p=n//2
        m=rng.uniform(.01,.94);angles=np.arange(p)*2*np.pi/p
        ang=np.r_[angles,angles+rng.uniform(0,2*np.pi/p)]+rng.normal(0,rng.uniform(.001,.24),n)
        z=np.r_[np.full(p,m),np.full(p,-m)]
        x=np.c_[np.sqrt(1-z*z)*np.cos(ang),np.sqrt(1-z*z)*np.sin(ang),z]
        if seed%3==0:q=np.where(np.arange(n)%2,1.,-1.)
    elif style=='dipoles':
        p=n//2; a=directions(p);b=directions(p);b-=a*np.sum(a*b,axis=1)[:,None]
        b/=np.linalg.norm(b,axis=1)[:,None];ang=np.exp(rng.uniform(np.log(.025),np.log(.35),p))
        x=np.r_[a,np.cos(ang)[:,None]*a+np.sin(ang)[:,None]*b]
        q=np.r_[np.ones(p),-np.ones(p)]
    else:
        z=1-2*(np.arange(n)+.5)/n
        angle=np.arange(n)*np.pi*(3-np.sqrt(5))
        x=np.c_[np.sqrt(1-z*z)*np.cos(angle),np.sqrt(1-z*z)*np.sin(angle),z]
        rot=np.linalg.qr(rng.normal(size=(3,3)))[0];x=x@rot
    cyl=np.c_[r*np.linalg.norm(x[:,:2],axis=1),np.arctan2(x[:,1],x[:,0]),r*x[:,2]]
    return r,beta,cyl,q,x


def job(item):
    path,seed,n,style,ref,cut,target_turns=item
    r,beta,cyl,q,x=initial(seed,n,style)
    w=beta/r; T=2*np.pi/w; minsep=r*np.min(pdist(x))
    h=min(T/(384*ref),.06/ref,minsep/(6*ref))
    budget=35000*ref
    steps=min(budget,max(1,round(target_turns*T/h)))
    rec=simulate(path,cyl,q,w,r,beta,steps,h,cut)
    return dict(seed=seed,n=n,style=style,radius=r,beta=beta,cut=cut,refinement=ref,target_turns=target_turns,
                capped=steps==budget,**rec)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--lib',type=Path,required=True);p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=8)
    p.add_argument('--seeds',type=int,default=72);p.add_argument('--start',type=int,default=0)
    p.add_argument('--members',type=int,nargs='+',default=[4,6,8,12,16])
    p.add_argument('--cut',type=float,default=.01);p.add_argument('--turns',type=float,default=2.)
    p.add_argument('--ref',type=int,default=1)
    p.add_argument('--repeat',type=Path,nargs='+');p.add_argument('--top',type=int,default=12)
    args=p.parse_args()
    if args.controls: controls(args.lib);return
    if args.repeat:
        best=[]
        for file in args.repeat:best.extend(json.loads(s) for s in file.read_text().splitlines())
        unique={(r['seed'],r['n'],r['style']):r for r in best}
        target=sorted(unique.values(),key=lambda r:r['mean_arc'],reverse=True)[:args.top]
        initial_data=[(r['seed'],r['n'],r['style']) for r in target]
    else:
        styles=['free','antipodal','latitudes','dipoles','fibonacci']
        initial_data=[(800_000+args.start+i*len(styles)*len(args.members)+j*len(styles)+k,n,style)
                      for i in range(args.seeds) for j,n in enumerate(args.members) for k,style in enumerate(styles)]
    jobs=[(args.lib,s,n,style,args.ref,args.cut,args.turns) for s,n,style in initial_data]
    start=time.monotonic()
    with args.out.open('x') as stream,ProcessPoolExecutor(max_workers=args.workers) as pool:
        for i,r in enumerate(pool.map(job,jobs,chunksize=4),1):
            print(json.dumps(r,separators=(',',':')),file=stream,flush=True)
            if i%100==0 or i==len(jobs):print(f'{i}/{len(jobs)} after {time.monotonic()-start:.1f}s',flush=True)


if __name__=='__main__':main()
