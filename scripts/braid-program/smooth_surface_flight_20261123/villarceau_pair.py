"""Unconstrained release of an opposite pair around a prescribed Villarceau circle."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np
from twisted_release import free

w=np.sqrt(2.);period=2*np.pi/w


def profile(R,b):
    return R*np.array([[0,np.sqrt(1-b*b),0],[b,0,1],[0,b,0]])


def winding(x,R):
    rho=np.hypot(x[:,:,0],x[:,:,1])
    theta=np.unwrap(np.arctan2(x[:,:,1],x[:,:,0]),axis=0)
    phi=np.unwrap(np.arctan2(x[:,:,2],rho-R),axis=0)
    return (theta[-1]-theta[0])/(2*np.pi),(phi[-1]-phi[0])/(2*np.pi)


def controls():
    n=1024;b=.5;R=.03125
    t=np.arange(n+1)*2*np.pi/n
    c=profile(R,b)
    y=np.stack([c[:,0]+np.cos(t[:,None]+v)*c[:,1]+np.sin(t[:,None]+v)*c[:,2] for v in (0,np.pi)],axis=1)
    radial=np.hypot(np.linalg.norm(y[:,:,:2],axis=2)-R,y[:,:,2])
    assert abs(radial-b*R).max()<1e-15
    a,p=winding(y,R);assert abs(a-1).max()<1e-14 and abs(p+1).max()<1e-14
    st,ts,state,field,_=free(c,w,0.,(1,1,1,0),np.zeros((2,3)),period/n,2,1,0.,R,b*R,0.)
    assert st==0 and abs(state[0,:,:3]-y[0]).max()<1e-16
    # Independently invert d=2*R*cos(w*d/2) for this antipodal circular past.
    from scipy.optimize import brentq
    lag=brentq(lambda s:s-2*R*np.cos(w*s/2),0,2*R)
    past=c[:,0]-np.cos(w*lag)*c[:,1]+np.sin(w*lag)*c[:,2]
    pv=-w*(np.sin(w*lag)*c[:,1]+np.cos(w*lag)*c[:,2])
    chord=y[0,0]-past
    answer=-chord/((1+lag*lag)**1.5*(1-np.dot(chord,pv)/lag))
    assert abs(field[0]-answer).max()<2e-13
    print('Both Villarceau windings, fixed tube, initial positions and analytic delayed acceleration passed.')


def release(job):
    radius,b,steps,delta,seed=job
    pred=w/(2*np.pi)*delta*b/(1+delta*b)/radius
    horizon=int(np.ceil(1.1*pred+12))
    kick=np.zeros((2,3))
    if seed:
        common,opposite=np.random.default_rng(seed).normal(size=(2,3))
        common*=.1*radius**2/np.linalg.norm(common)
        opposite*=1e-4*radius/np.linalg.norm(opposite)
        kick=np.array([common+opposite,common-opposite])
    st,t,state,_,diag=free(profile(radius,b),w,0.,(1,1,1,0),kick,period/steps,
                         steps*horizon,max(1,steps//24),.75 if seed else 0.,radius,b*radius,delta)
    x=state[:,:,:3]
    wind,tube=winding(x,radius)
    if st!=6:raise RuntimeError((radius,steps,st,t[-1],diag.tolist()))
    return dict(radius=radius,tube=b*radius,tube_tolerance=delta,steps_per_period=steps,seed=seed,predicted_turns=pred,
                departure_period=t[-1]/period,azimuth=wind.tolist(),poloidal=tube.tolist(),
                speed_bound=float(diag[4]),directed_rows=int(diag[6]))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path);p.add_argument('--workers',type=int,default=12)
    p.add_argument('--radii',type=float,nargs='+',default=[.001,.0003,.0001,3e-5,1e-5,3e-6,1e-6,3e-7,1e-7])
    p.add_argument('--steps',type=int,nargs='+',default=[256,512,1024])
    p.add_argument('--seeds',type=int,nargs='+',default=[0])
    p.add_argument('--aspects',type=float,nargs='+',default=[.5])
    p.add_argument('--tolerances',type=float,nargs='+',default=[.01]);a=p.parse_args()
    if a.controls:controls()
    else:
        jobs=[(r,b,n,d,s) for r in a.radii for n in a.steps for s in a.seeds for b in a.aspects for d in a.tolerances]
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for row in pool.map(release,jobs):print(json.dumps(row),file=out,flush=True)
