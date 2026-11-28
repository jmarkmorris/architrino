"""Reversible shooting for a freely winding, genuinely breathing two-root orbit."""
import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root

name=Path(__file__).with_name('smooth-skew-fast-pair.py')
spec=importlib.util.spec_from_file_location('reduced',name)
reference=importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def limiting_ratio(U):
    x=(U-1)**(2/3);y=(U+1)**(2/3)
    return (x*x+x*y+y*y)/math.sqrt(6*(x+y))


def family(U,k,amplitude,tolerance):
    c=reference.circle(U,k)
    center=np.array([c['D'],c['rho']])
    L=c['rho']**2*c['omega']
    def reduced(q):
        D,r=q
        if r<=0:raise ValueError('crossed meridional axis')
        _,acc,_=reference.fields(np.array([-D,r,0]),U)
        return np.array([-acc[0],acc[1]+L**2/r**3])
    H=np.empty((2,2))
    for j in range(2):
        e=np.eye(2)[j]*(1e-5*min(1,center[j]))
        H[:,j]=-(reduced(center+e)-reduced(center-e))/(2*e[j])
    val,vec=np.linalg.eigh((H+H.T)/2)
    frequencies=np.sqrt(val)
    axis=vec[:,0];axis*=np.sign(axis[0])
    def launch(b):return np.r_[center+amplitude*np.array([1,b]),0.,0.,0.]
    def rhs(t,z):return np.r_[z[2:4],reduced(z[:2]),L/z[1]**2]
    def integrate(T,b,pts=None):
        outcome=solve_ivp(rhs,(0,T),launch(b),method='DOP853',rtol=tolerance,atol=tolerance/30,
                          t_eval=pts,max_step=.5)
        if not outcome.success:raise ValueError(outcome.message)
        return outcome
    def meridional(y):
        T,b=y
        return integrate(T,b).y[2:4,-1]/amplitude
    res=root(meridional,[math.pi/frequencies[0],axis[1]/axis[0]],tol=3e-11)
    if np.linalg.norm(meridional(res.x),ord=np.inf)>3e-9:raise ValueError('half-period velocity residual')
    T,b=res.x
    final=integrate(T,b).y[:,-1]
    return dict(U=U,k=k,amplitude=amplitude,angular_momentum=L,center=center.tolist(),half_period=float(T),
                b=float(b),ratio=float(final[4]/math.pi),start=launch(b)[:2].tolist(),
                opposite_turn=final[:2].tolist(),meridional_frequencies=frequencies.tolist()),integrate


def known():
    U=2.;r=limiting_ratio(U)
    _,D=reference.minimum(U)
    expected=math.sqrt((D**2+1)*(D**2+9)/(6*D*D))
    assert abs(r-expected)<8e-16
    # Known harmonic system with frequency ratio sqrt(5) and a prescribed
    # independent azimuth reconstructs the period/commensurability convention.
    f=lambda z:np.array([-math.sin(z[0]),-math.sqrt(5)*z[1]*math.sin(math.sqrt(5)*z[0])])
    sol=root(f,[3.1,.1])
    assert abs(sol.x[0]-math.pi)<1e-11 and abs(sol.x[1])<1e-11
    assert abs(1.75*sol.x[0]/math.pi-7/4)<1e-11
    print('Exact U=2 mode ratio, reversible decoupled oscillator half-period and seven-turn/four-breath convention passed.')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--k',type=float,default=.05)
    p.add_argument('--amplitude',type=float,default=.05)
    p.add_argument('--ratio',type=float,default=1.75);p.add_argument('--breaths',type=int,default=4)
    p.add_argument('--lower-U',type=float,default=1.95);p.add_argument('--upper-U',type=float,default=2.22)
    p.add_argument('--tol',type=float,default=2e-12);p.add_argument('--out',type=Path)
    args=p.parse_args()
    if args.controls:known();return
    def misfit(U):return family(U,args.k,args.amplitude,args.tol)[0]['ratio']-args.ratio
    U=brentq(misfit,args.lower_U,args.upper_U,xtol=1e-13)
    rec,integrate=family(U,args.k,args.amplitude,args.tol)
    T=2*rec['half_period']*args.breaths
    ep=integrate(T,rec['b'],np.linspace(0,T,1025))
    D,r,dD,dr,az=ep.y;L=rec['angular_momentum']
    Q=np.c_[-D,r*np.cos(az),r*np.sin(az)]
    P=np.c_[-dD,dr*np.cos(az)-L/r*np.sin(az),dr*np.sin(az)+L/r*np.cos(az)]
    rec.update(windings=float((az[-1]-az[0])/(2*np.pi)),breaths=args.breaths,
               gap_range=[float(min(np.linalg.norm(Q,axis=1))),float(max(np.linalg.norm(Q,axis=1)))],
               D_range=[float(min(D)),float(max(D))],rho_range=[float(min(r)),float(max(r))],
               position_return_error=float(np.linalg.norm(Q[-1]-Q[0])),
               velocity_return_error=float(np.linalg.norm(P[-1]-P[0])),
               E=float(np.dot(P[0],P[0])/2+reference.fields(Q[0],U)[0]))
    rec['launch']=dict(id=args.out.stem,D=float(np.linalg.norm(Q[0])),X=[[0,0,0],Q[0].tolist()],
                       v0=[U,0,0],v1=(P[0]+[U,0,0]).tolist())
    with args.out.open('x') as f:json.dump(rec,f,indent=2)
    np.savetxt(args.out.with_suffix('.csv'),np.c_[ep.t,Q,P,az],delimiter=',',
               header='t,qx,qy,qz,px,py,pz,azimuth',comments='')
    print(json.dumps(rec))

if __name__=='__main__':main()
