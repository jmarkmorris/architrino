"""Check the slow-pair monotone diagnostic on independently integrated spatial histories."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
import json
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq
from scipy.stats import qmc


def hit(t,receiver,source):
    x,_=receiver(t)
    def residual(d):
        return d-np.linalg.norm(x-source(t-d)[0])
    hi=np.linalg.norm(x-source(t)[0])*4+1.
    while residual(hi)<0:
        hi*=2
    d=brentq(residual,0,hi,xtol=1e-13)
    xs,vs=source(t-d)
    n=(x-xs)/d if d>0 else np.zeros(3)
    return d,n,1-n@vs,vs


def diagnostic(t,hist):
    H=np.linalg.norm(hist[0](t)[1]-hist[1](t)[1])**2/4
    G=0.
    for i,j in [(0,1),(1,0)]:
        d,n,J,vj=hit(t,hist[i],hist[j])
        H+=(1-1/np.hypot(1.,d))/2
        G+=d/(1+d*d)**1.5*(n@(hist[j](t)[1]-vj))/(2*J)
    return H,G


def controls():
    a=lambda t:(np.zeros(3),np.zeros(3))
    b=lambda t:(np.array([2.,0.,0.]),np.zeros(3))
    H,G=diagnostic(0.,[a,b])
    assert abs(H-(1-1/np.sqrt(5)))<1e-14 and G==0
    c=lambda t:(np.array([0.,t/2,0.]),np.array([0.,.5,0.]))
    age,n,J,_=hit(0.,b,c)
    assert abs(age-4/np.sqrt(3))<1e-13 and abs(J-.75)<1e-13
    print('Exact static-pair diagnostic and the oblique affine retarded age and source weight passed')


def evaluate(job):
    binary,D,b,u0,u1,vy0,vy1,vz0,vz1=job
    env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=str(1/32))
    proc=subprocess.run([str(binary),str(D),str(u0),str(b),str(vy0),str(vy1),str(1/512),
            '48','8','0',str(vz0),str(vz1),str(u1)],capture_output=True,text=True,env=env)
    raw=np.loadtxt(StringIO(proc.stdout),delimiter=',',skiprows=1,ndmin=2)
    t=np.r_[0,raw[:,0]]
    positions=[np.vstack(([0,0,0],raw[:,[1,2,12]])),np.vstack(([D,b,0],raw[:,[5,6,14]]))]
    speeds=[np.vstack(([u0,vy0,vz0],raw[:,[3,4,13]])),np.vstack(([u1,vy1,vz1],raw[:,[7,8,15]]))]
    hist=[]
    for x,v in zip(positions,speeds):
        spline=CubicHermiteSpline(t,x,v);der=spline.derivative()
        hist.append(lambda z,x=x,v=v,s=spline,d=der:(x[0]+v[0]*z,v[0]) if z<0 else (s(z),d(z)))
    # At first contact with the sample cap stop inspecting. All numerical
    # monotonicity claims are made only on these sampled histories.
    vmax=np.max([np.linalg.norm(v,axis=1) for v in speeds],axis=0)
    stops=np.flatnonzero(vmax>=.695)
    count=int(stops[0]) if len(stops) else len(t)
    if count<2:raise ArithmeticError('not initially in the selected chart')
    vals=np.array([diagnostic(tt,hist) for tt in t[:count]])
    return dict(initial=[D,b,u0,u1,vy0,vy1,vz0,vz1],horizon=float(t[count-1]),
                sample_count=count,max_speed=float(np.max(vmax[:count])),
                minimum_H_increment=float(np.min(np.diff(vals[:,0]))),minimum_derivative=float(np.min(vals[:,1])),
                H_start=float(vals[0,0]),H_end=float(vals[-1,0]),backend_endpoint=proc.returncode)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=4)
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        cases=[[256.,2.,-.30,.35,.12,-.10,.05,.08]]
        for x in qmc.Sobol(8,scramble=True,seed=305677).random_base2(5):
            cases.append([.75+9*x[0],.1+2*x[1],*(.48*(2*x[2:4]-1)),*(.32*(2*x[4:]-1))])
        with ThreadPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for r in pool.map(evaluate,[(a.binary,*c) for c in cases]):
                print(json.dumps(r),file=out,flush=True)
