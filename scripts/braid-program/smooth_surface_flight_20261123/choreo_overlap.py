"""Free continuations through short delays with a dense, speed-checked RK stage history."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

from choreo import OUT, PI, unpack
from choreo_free import complex_coefficients, embedding, integrate
from search import PTR

LIB=ctypes.CDLL(str(OUT/'choreo-overlap.dylib'))
LIB.choreo_dense_release.argtypes=[ctypes.c_int,ctypes.c_int,PTR,PTR,PTR,ctypes.c_double,ctypes.c_double,
    PTR,ctypes.c_double,ctypes.c_double,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_double,
    ctypes.c_double,ctypes.c_double,PTR,PTR,PTR,PTR]
LIB.choreo_dense_release.restype=ctypes.c_int


def dense(c,E,q,w,vmax,kick,gamma,h,steps,stride,retention,major=0.,tube=1.,limit=0.):
    n=len(q);ns=steps//stride+4
    y=np.zeros((ns,n,6));ts=np.zeros(ns);initial=np.zeros((n,3));diagnostics=np.zeros(11)
    status=LIB.choreo_dense_release(n,(c.shape[1]-1)//2,np.ascontiguousarray(c,float),np.ascontiguousarray(E,float),
            np.ascontiguousarray(q,float),w,vmax,np.ascontiguousarray(kick,float),gamma,h,steps,stride,
            retention,major,tube,limit,y,ts,initial,diagnostics)
    count=int(diagnostics[1])
    if not count:raise RuntimeError(['invalid initial history',status])
    return status,ts[:count],y[:count],initial,diagnostics


def controls():
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    c=np.zeros((2,3));E=np.zeros((3,10));q=np.array([1.,-1.,1.])
    kick=np.array([[0.,0.,-r],[0.,0.,0.],[0.,0.,r]])
    st,t,y,field,d=dense(c,E,q,0.,0.,kick,0.,.7,10,1,3.)
    exact_static=float(np.max(abs(y-y[0])))
    assert st==0 and d[8]>0 and exact_static<4e-13 and np.max(abs(field))<4e-15
    # Direct stationary-root formula at release, plus a separately stepped
    # disjoint-history reference with 16 or more samples per shortest delay.
    sep=.024
    kick=np.array([[sep/2,0.,0.],[-sep/2,0.,0.]])
    q=np.array([1.,-1.])
    E=np.zeros((2,10))
    expected=-sep/(1+sep**2)**1.5
    ref=integrate(c,E,q,0.,0.,kick,0.,.001,480,480,3.)
    assert ref[0]==0 and abs(ref[3][0,0]-expected)<1e-14
    errs=[];counts=[]
    for h in [.08,.04,.02]:
        steps=round(.48/h)
        st,t,y,a,d=dense(c,E,q,0.,0.,kick,0.,h,steps,steps,3.)
        assert st==0 and abs(a[0,0]-expected)<1e-14
        errs.append(float(max(abs(y[-1]-ref[2][-1]).flat)));counts.append(int(d[8]))
    assert counts[0]>0 and counts[1]>0 and errs[0]<1e-5 and errs[1]<errs[0]/2 and errs[2]<errs[1]/2
    # At identical fixed paths the exact strict-past root set is empty.
    st,t,y,a,d=dense(c,E,q,0.,0.,np.zeros((2,3)),0.,.01,20,1,3.)
    assert st==0 and d[9]==160 and d[6]==0 and np.max(abs(y))==0
    print(json.dumps(dict(controls='pass',exact_triple_error=exact_static,refinement_to_disjoint_reference=errs,
                          within_stage_rows=counts,known_coincidences=int(d[9]))),flush=True)


def run(j):
    index,rec,factor,eps,seed,periods=j
    c,w,_=unpack(rec['H'],np.asarray(rec['pars']))
    E,q=embedding(rec['m'],rec['twist']);C=complex_coefficients(c)
    a=c[0,1];P=2*PI/w;g=rec['geometry'];major,tube=g['major'],g['tube']
    h=min(P/600,.23*rec['min_gap'])/factor
    kick=np.random.default_rng(seed).normal(size=(len(q),3));kick-=kick.mean(axis=0)
    kick*=eps*a/np.max(np.linalg.norm(kick,axis=1))
    st,t,y,_,d=dense(c,E,q,w,rec['speed_bound'],kick,.3,h,int(np.ceil(P*periods/h)),
                max(1,round(P/h/100)),40.,major,tube,.01)
    x=y[:,:,:3];rho=np.linalg.norm(x[:,:,:2],axis=2)
    miss=np.max(abs(np.hypot(rho-major,x[:,:,2])/tube-1),axis=1)
    jj=np.flatnonzero(miss>=.01)
    hit=None
    if len(jj):
        i=jj[0]
        hit=float(t[i] if i==0 else np.interp(.01,miss[i-1:i+1],t[i-1:i+1]))
    tag=f'choreo-dense-{index}-{factor}-{eps}-{seed}-{periods}'
    np.savez_compressed(OUT/(tag+'.npz'),t=t,x=x,v=y[:,:,3:],torus=miss)
    return dict(tag=tag,index=index,refine=factor,eps=eps,seed=seed,period=P,dt=h,
                status=st,final_time=t[-1],final_turns=t[-1]/P,accepted=int(d[0]),
                one_percent_turns=None if hit is None else hit/P,maximum_miss=float(max(miss)),
                rows=int(d[6]),generated=int(d[7]),within_stage_roots=int(d[8]),exact_coincidences=int(d[9]),
                speed_bound=d[4],minimum_D=d[2],minimum_delay=d[5],minimum_gap=d[10],maximum_root_defect=d[3])


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','screen','refine'])
    p.add_argument('--workers',type=int,default=5)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    rows={r['index']:r['refinements'][-1] for line in (OUT/'choreo-final.jsonl').open() if (r:=json.loads(line))}
    trials=[(1,1e-5,123),(2,1e-5,123),(1,1e-5,231),(1,1e-6,123),(1,0.,123)] if args.mode=='screen' else [(4,1e-5,123),(8,1e-5,123),(2,1e-6,123)]
    jobs=[(idx,rows[idx],f,e,s,240) for idx in [4,19] for f,e,s in trials]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'choreo-dense-{args.mode}.jsonl').open('w',buffering=1) as out:
        fut=[ex.submit(run,j) for j in jobs]
        for j,f in enumerate(as_completed(fut)):
            r=f.result();out.write(json.dumps(r)+'\n')
            print(j+1,len(fut),r['tag'],r['status'],r['final_turns'],r['within_stage_roots'],flush=True)


if __name__=='__main__':main()
