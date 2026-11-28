"""Search transverse third-member passages for stronger capture and shorter bound paths."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import runpy
import numpy as np
from scipy.integrate import solve_ivp

reference=runpy.run_path(str(Path(__file__).with_name('smooth-third-member-path.py')))


def solve(case):
    eta,age,y,z,depth,angle,vertical=case
    nx=(1-eta**2)/(1+eta**2);ny=-2*eta/(1+eta**2);w=(3*nx-1)/(-ny)
    n=np.array([nx,ny,0.]);wc=np.array([3.,w,0.]);a=8+w*w;u=np.array([0.,w,0.])
    q=np.array([age*(nx-3),y,z]);c0=q-age*(n-wc)
    if 3*nx-1<=np.sqrt(1-2*depth):return None
    def energy(q,p):
        d=q[0]**2-8*(q[1]**2+q[2]**2)
        if d<=0 or q[0]>=0:raise ValueError('A cone')
        return p@p/2+reference['scaled_rows'](q,0,np.sqrt(d))[1]
    try:V=energy(q,np.zeros(3))
    except ValueError:return None
    if V>=-depth:return None
    direction=np.array([np.cos(angle),np.sin(angle),vertical]);direction/=np.linalg.norm(direction)
    p=direction*np.sqrt(2*(-depth-V))
    def rhs(s,x):
        t=x[0];r=x[1:4]-c0-u*t;p=x[4:7];k=x[7]
        age0=-wc@r/a;ds=age0+np.array([-k,k])/a
        if min(ds)<=0:raise ValueError('wrong time direction')
        fc=-((ds/np.hypot(1,ds)**3)[:,None]*(r+ds[:,None]*wc)).sum(axis=0)
        G=2*(wc*(wc@r)-a*r)@(p-u)
        return np.r_[-k,-k*p,-k*reference['a_only'](t,x[1:7])[3:]-fc,-G/2]
    def event(s,x):return x[7]
    event.terminal=True;event.direction=-1
    start=np.r_[0,q,p,0]
    if rhs(0,start)[-1]<=0:return None
    try:
        sol=solve_ivp(rhs,(0,3),start,method='DOP853',rtol=3e-9,atol=3e-11,events=event)
        if not sol.success or not len(sol.t_events[0]):return None
        x=sol.y[:,-1];e=energy(x[1:4],x[4:7])
    except (ValueError,RuntimeError):return None
    if min(3+sol.y[4])<=1 or max(sol.y[1])>=0:return None
    r=x[1:4]-c0-u*x[0];old_age=-wc@r/a;m=r/old_age+wc
    return dict(parameters=case,energy_in=e,energy_out=-depth,entry=x[:7].tolist(),C=c0.tolist(),
                velocity_C=wc.tolist(),exit=start[:7].tolist(),early_exclusion_margin=m@u-np.sqrt(max(0,1+2*e)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    p.add_argument('--draws',type=int,default=1600);p.add_argument('--workers',type=int,default=5);a=p.parse_args()
    if a.controls:
        c=solve([1/3,1,0,.25,.002,np.arctan2(-.6,.8),0])
        assert abs(c['energy_in']-.02392386176)<4e-8 and abs(c['entry'][0]+.678138031891)<2e-8
        print('Independent parameterization recovered both known folds and positive incoming energy.',flush=True)
    else:
        rng=np.random.default_rng(7751206)
        cases=[]
        for j in range(a.draws):
            eta=rng.integers(13,32)/64;age=rng.integers(8,51)/16
            y,z=rng.integers(-12,13,size=2)/32
            depth=rng.integers(5,38)/200
            angle=rng.integers(-56,33)/48;vertical=rng.integers(-16,17)/32
            cases.append([eta,age,y,z,depth,angle,vertical])
        with ProcessPoolExecutor(max_workers=a.workers) as pool:
            rows=[r for r in pool.map(solve,cases,chunksize=8) if r is not None]
        hits=sorted((r for r in rows if r['energy_in']>.002 and r['early_exclusion_margin']>.01),key=lambda r:-r['energy_out'],reverse=True)
        a.out.write_text(json.dumps(dict(draws=len(cases),ordinary_exits=len(rows),positive_incoming=len(hits),strongest=hits[:12]),indent=2)+'\n')
        print(len(rows),len(hits),[r['energy_out'] for r in hits[:3]],flush=True)
