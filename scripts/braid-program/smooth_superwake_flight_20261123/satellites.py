"""Relative circular trajectories of a trailing member in the two-root field of an affine leader."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from math import sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp


def circle(U,s):
    A=U*U-1
    k=A/(2*U)
    b=(U*U+1)/(2*U)
    d=k*(s+1)
    v2=A*s-d*d
    Q=s*(b*s-k)/(k*s-b)
    C=Q**(2/3)
    t=sqrt((C-1)/(s*s-C))
    D=t*d
    rho=t*sqrt(v2)
    w2=2*U/(A*(b*s-k)*(1+t*t)**1.5)
    return D,rho,sqrt(w2)


def cone_rows(U,position):
    # position is physical receiver minus current leader, in all three coordinates.
    D=-position[0]
    A=U*U-1
    h2=D*D-A*np.dot(position[1:],position[1:])
    if D<=0 or h2<=0:
        raise ValueError('outside ordinary two-root cone')
    h=sqrt(h2)
    # Rationalized short root avoids cancellation near U=1.
    short=(D*D+np.dot(position[1:],position[1:]))/(U*D+h)
    long=(U*D+h)/A
    response=np.zeros(3)
    for age in [short,long]:
        ray=position.copy()
        ray[0]+=U*age
        response-=age*ray/(h*(1+age*age)**1.5)
    return response,1/sqrt(1+long*long)-1/sqrt(1+short*short)


def test():
    U=2.
    response,V=cone_rows(U,np.array([-3.,0.,0.]))
    assert abs(response[0]-(-3/(10*sqrt(10))+1/(3*sqrt(8))))<3e-15
    assert abs(V-(1/sqrt(10)-1/sqrt(2)))<3e-15
    print('Known affine two-root field at ages one and three passed')


def run_case(arg):
    U,z,eps,periods,tol=arg
    s0=(U*U+sqrt(2*U*U-1))/(U*U-1)
    s1=(U+1)/(U-1)
    s=s0+(s1-s0)*z
    D,rho,w=circle(U,s)
    c=(D*D+rho*rho)/(2*D)
    initial=np.array([-D,rho,0.,0.,0.,rho*w])
    # Generic perturbation contains both meridional displacement and velocity,
    # plus changes to angular momentum and azimuth.
    initial+=eps*np.array([D,-rho,.3*rho,.2*(U-1),.4*rho*w,-.2*rho*w])
    T=2*np.pi/w
    def rhs(t,y):
        return np.r_[y[3:],cone_rows(U,y[:3])[0]]
    sample=np.linspace(0,periods*T,round(24*periods)+1)
    traj=solve_ivp(rhs,[0,sample[-1]],initial,t_eval=sample,method='DOP853',rtol=tol,atol=tol*.1)
    if not traj.success:raise RuntimeError(traj.message)
    p=traj.y[:3].T;v=traj.y[3:].T
    R=np.linalg.norm(p[:,1:],axis=1);lag=-p[:,0]
    V=np.array([cone_rows(U,x)[1] for x in p])
    E=.5*np.sum(v*v,axis=1)+V
    angular=p[:,1]*v[:,2]-p[:,2]*v[:,1]
    ideal=cone_rows(U,np.array([-D,rho,0.]))[0]-np.array([0.,-rho*w*w,0.])
    return dict(U=float(U),fraction=float(z),s=float(s),lag=D,rho=rho,w=w,T=T,sphere_radius=c,
          perturbation=eps,periods=periods,tol=tol,nfev=traj.nfev,
          nominal_vector_defect=max(abs(ideal)),min_x_speed=float(min(U+v[:,0])),
          max_meridional_deviation=float(max(np.hypot(lag-D,R-rho))),
          max_sphere_relative_error=float(max(abs(np.hypot(lag-c,R)-c))/c),
          max_energy_drift=float(max(abs(E-E[0]))),max_angular_drift=float(max(abs(angular-angular[0]))))


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--out',type=Path)
    p.add_argument('--periods',type=int,default=20)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--tol',type=float,default=3e-9)
    p.add_argument('--speeds',type=float,nargs='+',default=[1.15,1.5,2.,3.,6.])
    p.add_argument('--fractions',type=float,nargs='+',default=[.05,.25,.5,.75,.97])
    p.add_argument('--eps',type=float,nargs='+',default=[0.,1e-5,1e-3])
    a=p.parse_args()
    if a.controls: test();return
    jobs=[(u,s,eps,a.periods,a.tol) for u in a.speeds for s in a.fractions for eps in a.eps]
    with a.out.open('x') as stream,ProcessPoolExecutor(max_workers=a.workers) as pool:
        for i,r in enumerate(pool.map(run_case,jobs),1):
            print(json.dumps(r,separators=(',',':')),file=stream,flush=True)
            if i%8==0 or i==len(jobs): print(f'{i}/{len(jobs)} trajectories',flush=True)


if __name__=='__main__':main()
