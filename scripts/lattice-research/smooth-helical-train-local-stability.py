"""Stability of one site with the entire upstream screw lattice in rigid motion."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

J=np.array([[0.,0.,0.],[0.,0.,-1.],[0.,1.,0.]])
I=np.eye(3)
DATA=Path('.local-data/smooth-six-hour/lattice')


def geometry(d,n,r,a,k,w):
    angle=k*n-w*d
    c,s=np.cos(angle),np.sin(angle)
    return np.array([2*d-n*a,r*(1-c),-r*s]),np.array([2.,-r*w*s,r*w*c]),np.array([0.,-r*w*w*c,-r*w*w*s])


def age(n,r,a,k,w,short):
    mid=n*a*2/3
    def cone(d):
        return np.linalg.norm(geometry(d,n,r,a,k,w)[0])-d
    return brentq(cone,0.,mid) if short else brentq(cone,mid,n*a+1.)


def row(d,D,v,acc):
    # Differentiate the signed-age potential in receiver Cartesian position.
    N=D/d
    h=1-N@v
    grad=N/h
    B=I+np.outer(v,grad)
    normal=(I-np.outer(N,N))@B/d
    hgrad=-(v@normal)+(N@acc)*grad
    age_hessian=(normal-np.outer(grad,hgrad))/h
    f=d/(1+d*d)**1.5
    fp=(1-2*d*d)/(1+d*d)**2.5
    return np.sign(h)*(fp*np.outer(grad,grad)+f*age_hessian)


def local(r,a,k,w,N):
    L=np.zeros((3,3))
    for n in range(1,N+1):
        for short in (True,False):
            d=age(n,r,a,k,w,short)
            L+=(-1)**n*row(d,*geometry(d,n,r,a,k,w))
    assert np.max(abs(L-L.T))<1e-11
    A=np.block([[np.zeros((3,3)),I],[L-w*w*(J@J),-2*w*J]])
    return L,np.linalg.eigvals(A)


def controls():
    # An affine source three ahead has ages 1 and 3, and each arrival
    # gives isotropic transverse weight (1+d^2)^(-3/2)/|1-n v|.
    for short,d,b in [(True,1.,3.),(False,3.,1.)]:
        assert abs(age(1,0,3,0,0,short)-d)<1e-12
        L=row(d,*geometry(d,1,0,3,0,0));target=(1+d*d)**-1.5/b
        assert np.max(abs(L[1:,1:]-target*I[1:,1:]))<1e-14
    # Independently perturb receiver coordinates and recompute unsigned distance roots.
    args=(1,.25,4.,.8,-.35)
    for short in (True,False):
        d=age(*args,short);M=row(d,*geometry(d,*args))
        def actual(y):
            def cone(tau):
                return np.linalg.norm(geometry(tau,*args)[0]+y)-tau
            tau=brentq(cone,0,8/3) if short else brentq(cone,8/3,5)
            D,v,_=geometry(tau,*args);D+=y
            return D/(1+tau*tau)**1.5/abs(1-D@v/tau)
        found=np.column_stack([(actual(1e-5*e)-actual(-1e-5*e))/(2e-5) for e in I])
        assert np.max(abs(M-found))<2e-10
    print("Two affine ages and transverse curvatures, and both curved-source Cartesian finite differences passed.")


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--terms',type=int,default=80)
    p.add_argument('--out',type=Path);args=p.parse_args()
    if args.controls:controls()
    else:
        ans={}
        for r in [.1,.3,.5,.8]:
            pars=json.loads((DATA/f'helical-train-{r}.json').read_text())['center']
            H,s=local(r,*pars,args.terms)
            ans[str(r)]=dict(curvature=H.tolist(),eigenvalues=[[u.real,u.imag] for u in s])
        with args.out.open('x') as f:json.dump(ans,f,indent=2)
        print(json.dumps(ans))
