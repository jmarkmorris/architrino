"""Opposite polarities at an isolated, finite-age grazing reception.

Integrate the incoming straight orbit's second, inward solution using its
monotone distance from the cone. Compare to the signed Cartesian row and energy.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp

U=2.;A=3.;k=np.sqrt(A);w=.25;rho0=1.;L=rho0*w
D0=k*rho0;b0=U*rho0

def physical(n,b):
    return (n+k*b)/U,(b-k*n)/U

def B(n,b):
    D,r=physical(n,b);m=U*D/A
    delta2=U*n*(D+k*r)/A**2
    S=1+m*m+delta2
    product=np.sqrt(S*S-4*m*m*delta2)
    return 4*U*D*np.sqrt(U*(D+k*r))/(A*A*product*np.sqrt(2*(S+product)))

def potential_grad(n,b):
    D,r=physical(n,b)
    h=1e-24
    return (-k/U)*(-L**2/r**3),(-L**2/r**3)/U,np.imag(B(n+1j*h,b))/h,np.imag(B(n,b+1j*h))/h

def integrate(u_max,steps,constant=None):
    B0=B(0,b0) if constant is None else constant
    def rhs(u,s):
        z,b,p,t,phi=s
        n=u*u
        if constant is None:
            Wn,Wb,Bn,Bb=potential_grad(n,b);bv=B(n,b)
        else:Wn=Wb=Bn=Bb=0.;bv=constant
        Z=z/u if u>0 else 2*B0
        rate=2*np.sqrt(u/Z)
        _,r=physical(n,b)
        return [2*bv+4*u*u*Bn-4*u*Wn,rate*p,rate*(-Wb+u*Bb),rate,rate*L/r**2]
    xs=np.linspace(0,u_max,steps+1)
    sol=solve_ivp(rhs,[0,u_max],[0.,b0,0.,0.,0.],t_eval=xs,method='DOP853',
                  atol=1e-14,rtol=2e-12,max_step=u_max/24)
    assert sol.success
    return xs,sol.y

def controls():
    us,(z,b,p,t,phi)=integrate(.1,64,constant=.7)
    assert np.max(abs(z-1.4*us))<1e-13
    assert np.max(abs(t-4*us**1.5/(3*np.sqrt(1.4))))<9e-13
    n=.01;bb=b0+1/16;D,r=physical(n,bb);a=np.sqrt(D*D-A*r*r)
    young,old=(U*D-a)/A,(U*D+a)/A
    direct=1/np.sqrt(1+young**2)-1/np.sqrt(1+old**2)
    assert abs(B(n,bb)*np.sqrt(n)-direct)<1e-14
    print('Constant square-root potential solution and direct two-age potential passed.')

def run(args):
    us,(z,b,p,t,phi)=integrate(.225,1024)
    n=us**2;D,r=physical(n,b)
    energy=z/2+p*p/2+L*L/(2*r*r)-us*B(n,b)
    direct_error=[]
    for i in [1,4,16,128,512,1024]:
        u=us[i];Wn,Wb,Bn,Bb=potential_grad(n[i],b[i])
        expected=np.array([-Wn+u*Bn+B(n[i],b[i])/(2*u),-Wb+u*Bb])
        h=np.sqrt(U*n[i]*(D[i]+k*r[i]))
        acc=np.zeros(2)
        for age in [(U*D[i]-h)/A,(U*D[i]+h)/A]:
            displacement=np.array([U*age-D[i],r[i]])
            acc-=displacement*age/((1+age*age)**1.5*h)
        DD=-acc[0];rr=acc[1]+L*L/r[i]**3
        direct_error.append(float(np.max(abs(expected-np.array([(DD-k*rr)/U,(k*DD+rr)/U])))))
    data=dict(leader_speed=U,initial_gap=U*rho0,initial_fold_age=U*D0/A,
              inward_coefficient=(3*np.sqrt(2*B(0,b0))/4)**(4/3),
              sample_ratios=(n[[1,4,16]]/t[[1,4,16]]**(4/3)).tolist(),max_energy_defect=float(np.max(abs(energy-energy[0]))),
              max_cartesian_acceleration_defect=max(direct_error),end=float(t[-1]),inward_distance=float(n[-1]),
              exterior_distance=float((D0-k*np.sqrt(rho0**2+(w*t[-1])**2))/U),spatial_separation=float(np.hypot(D[-1],r[-1])))
    args.out.write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:run(a)
