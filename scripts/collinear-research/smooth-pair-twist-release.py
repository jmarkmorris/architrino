"""Measure angular shear on the free Cartesian return map without a variational equation."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'braid-program'/'smooth_superwake_flight_20261123'))
from satellites import cone_rows


def returns(case, u, v):
    if case[0]=='harmonic':
        w=.7
        def rhs(t,x):
            return [x[2],x[3],-x[0],-w*w*x[1]-.3*x[1]**3]
        T=2*np.pi;d0=0.;speed=.25
        p=np.sqrt(speed**2-v*v-w*w*u*u-.15*u**4)
    else:
        U,fraction=case
        a=U-1;b=U+1
        d0=(a*b)**(1/3)*np.sqrt(a**(2/3)+b**(2/3))
        phi=cone_rows(U,np.array([-d0,0.,0.]))[1]
        E=phi+fraction*min(-phi,a*a/2)
        p=np.sqrt(2*(E-cone_rows(U,np.array([-d0,u,0.]))[1])-v*v)
        T=2*np.pi/np.sqrt(3*d0*d0*a/(a*a+d0*d0)**1.5*(1/(a*a+d0*d0)-1/(b*b+d0*d0)))
        def rhs(t,x):
            acc=cone_rows(U,np.array([-x[0],x[1],0.]))[0]
            return [x[2],x[3],-acc[0],acc[1]]
    def section(t,x):
        return x[0]-d0
    section.direction=1
    run=solve_ivp(rhs,(0.,T*1.8),[d0,u,p,v],method='DOP853',rtol=2e-13,
                  atol=1e-15,max_step=T/420,events=section)
    if not run.success or len(run.t_events[0])<2:
        raise ArithmeticError('failed free return')
    return run.y_events[0][1,[1,3]]


def angular_shear(case,r):
    basis=np.eye(2);eps=5e-5
    A=np.array([(4*returns(case,*v*eps/2)*2-returns(case,*v*eps))/(3*eps) for v in basis]).T
    c=np.trace(A)/2
    s=np.copysign(np.sqrt(1-c*c),A[0,1])
    alpha=(A[0,0]-A[1,1])/(2*s);b=np.sqrt(A[0,1]/s)
    S=np.array([[b,0.],[-alpha/b,1/b]])
    diff=[]
    for j in range(8):
        t=j*np.pi/8
        point=r*S@np.array([np.cos(t),np.sin(t)])
        z=np.linalg.solve(S,returns(case,*point))
        lin=np.linalg.solve(S,A@point)
        angle=np.arctan2(lin[0]*z[1]-lin[1]*z[0],lin@z)
        diff.append(angle)
    return float(np.mean(diff)/(np.pi*r*r))


def controls():
    v=angular_shear(('harmonic',0.),.003)
    exact=-.9/1.96
    if abs(v-exact)>1e-5:
        raise ArithmeticError(f'Duffing twist mismatch {v}')
    print('Known Duffing return shear recovered within',abs(v-exact))


def case(job):
    fraction,r=job
    return dict(fraction=fraction,amplitude=r,signed_twist=angular_shear((2.,fraction),r))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,default=4)
    a=p.parse_args()
    if a.controls:
        controls()
    else:
        jobs=[(b,e) for b in [.0005,.002,.01,.04,.1,.2] for e in [.01,.005,.0025]]
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for row in pool.map(case,jobs):
                print(json.dumps(row),file=out,flush=True)
