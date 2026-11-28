"""Survey and reproduce spatial two-member releases with complete affine subwake histories."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import csv
import io
import json
import math
import os
from pathlib import Path
import subprocess
import time

import numpy as np


def descriptors(t, x, v):
    q=x[:,1]-x[:,0]
    p=v[:,1]-v[:,0]
    d=np.linalg.norm(q,axis=1)
    speeds=np.linalg.norm(v,axis=2)
    rate=np.einsum('ij,ij->i',q,p)/np.maximum(d,1e-300)
    positive=rate>0
    extrema=np.flatnonzero(positive[:-1]!=positive[1:])+1
    axis=v[-1].mean(axis=0)
    axis=axis/max(np.linalg.norm(axis),1e-300)
    j=np.einsum('ij,j->i',np.cross(q,p),axis)
    turns=0.
    if np.linalg.norm(axis)>.5:
        ref=np.eye(3)[np.argmin(abs(axis))]
        unit=np.cross(axis,ref);unit/=np.linalg.norm(unit)
        angle=np.unwrap(np.arctan2(np.einsum('ij,j->i',q,np.cross(axis,unit)),np.einsum('ij,j->i',q,unit)))
        turns=float((angle[-1]-angle[0])/(2*np.pi))
    end=t>.6*t[-1]
    old=t>.85*t[-1]
    wake=[]
    for i in range(2):
        signs=speeds[:,i]>1
        wake.append([[float(t[k+1]),int(signs[k+1])] for k in np.flatnonzero(signs[1:]!=signs[:-1])[:20]])
    return dict(t=float(t[-1]),end_positions=x[-1].tolist(),end_velocities=v[-1].tolist(),
                speed_range=np.stack([speeds.min(axis=0),speeds.max(axis=0)]).tolist(),
                wake=wake,min_gap=float(d.min()),end_gap=float(d[-1]),end_rate=float(rate[-1]),
                end_window=[float(d[end].min()),float(d[end].max())],radial_turns=int(len(extrema)),
                last_extrema=[[float(t[k]),float(d[k])] for k in extrema[-8:]],
                angular_projection_window=[float(j[old].min()),float(j[old].max())],turns_about_final_axis=turns)


def controls():
    t=np.linspace(0,8*np.pi,1025)
    leader=np.outer(t,[2,0,0]);trailer=leader+np.column_stack([-2*np.ones_like(t),np.cos(t),np.sin(t)])
    v0=np.tile([2,0,0],(len(t),1));v1=v0+np.column_stack([0*t,-np.sin(t),np.cos(t)])
    a=descriptors(t,np.stack([leader,trailer],axis=1),np.stack([v0,v1],axis=1))
    assert max(abs(x-np.sqrt(5)) for x in a['end_window'])<2e-15
    assert abs(a['turns_about_final_axis']-4)<1e-12
    assert a['end_rate']==0
    t=np.linspace(0,4,101);z=t*0; xa=np.zeros((101,3));xb=np.stack([1+t,z,z],axis=1)
    r=descriptors(t,np.stack([xa,xb],axis=1),np.stack([xa,np.tile([1,0,0],(101,1))],axis=1))
    assert r['end_gap']==5 and r['end_rate']==1 and r['radial_turns']==0
    print('Known four-turn circular helix relative to straight leader and monotone straight departure passed')


def sample_cases(seed,n):
    rng=np.random.default_rng(seed)
    gaps=[.0625,.125,.25,.5,1,2,4,6]
    for k in range(n):
        D=gaps[k%len(gaps)]
        va=rng.uniform(.025,.98);vb=rng.uniform(.025,.98)
        ca,cb=rng.uniform(-1,1,2);az=rng.uniform(-np.pi,np.pi)
        A=[va*ca,va*math.sqrt(1-ca*ca),0.]
        B=[vb*cb,vb*math.sqrt(1-cb*cb)*np.cos(az),vb*math.sqrt(1-cb*cb)*np.sin(az)]
        yield dict(id=f'r{seed}-{k:04}',D=float(D),v0=list(map(float,A)),v1=list(map(float,B)))


def panel_run(job):
    binary,case,h,T,order,stride,out=job
    u=case['v0'];v=case['v1'];D=case['D']
    args=[D,u[0],0,u[1],v[1],h,T,order,0,u[2],v[2],v[0]]
    env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=str(stride))
    time0=time.perf_counter()
    result=subprocess.run([binary,*map(str,args)],env=env,capture_output=True,text=True)
    if out is not None:
        with (out/(case['id']+'.csv')).open('x') as f:f.write(result.stdout)
    data=list(csv.DictReader(io.StringIO(result.stdout)))
    rec=dict(**case,h=h,order=order,horizon=T,elapsed=time.perf_counter()-time0,
             exitcode=result.returncode,stderr=result.stderr.strip())
    if len(data)>1:
        def vector(prefix,i):
            return np.array([[float(row[prefix+c+str(i)]) for c in 'xyz'] for row in data])
        x=np.stack([vector('',i) for i in range(2)],axis=1)
        vel=np.stack([vector('v',i) for i in range(2)],axis=1)
        t=np.array([float(row['t']) for row in data])
        x=np.concatenate([np.array([[[0.,0,0],[D,0,0]]]),x]);vel=np.concatenate([[np.array([u,v])],vel])
        rec['fate']=descriptors(np.r_[0,t],x,vel)
    return rec


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--binary',type=Path)
    parser.add_argument('--seed',type=int,default=117)
    parser.add_argument('--n',type=int,default=256)
    parser.add_argument('--h',type=float,default=1/64)
    parser.add_argument('--T',type=float,default=64)
    parser.add_argument('--order',type=int,default=8)
    parser.add_argument('--cadence',type=float,default=.125)
    parser.add_argument('--workers',type=int,default=5)
    parser.add_argument('--cases',type=Path)
    parser.add_argument('--retain',type=Path)
    parser.add_argument('--out',type=Path)
    a=parser.parse_args()
    if a.controls:controls()
    else:
        cases=list(sample_cases(a.seed,a.n)) if not a.cases else [json.loads(row) for row in a.cases.read_text().splitlines()]
        if a.retain:a.retain.mkdir(parents=True,exist_ok=True)
        with a.out.open('x') as out,ProcessPoolExecutor(a.workers) as pool:
            jobs=[pool.submit(panel_run,(a.binary,c,a.h,a.T,a.order,a.cadence,a.retain)) for c in cases]
            for n,job in enumerate(as_completed(jobs),1):
                rec=job.result();print(json.dumps(rec),file=out,flush=True)
                if n%8==0 or n==len(cases):print(f'{n}/{len(cases)} cases',flush=True)
