"""Trace the incoming, interacting, and bound portions of the three-member capture."""
import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks

base=runpy.run_path(str(Path(__file__).with_name('smooth-third-member-capture.py')))
W=np.array([[3.,0.,0.],[3.,7/3,0.]])
O=np.array([[0.,0.,0.],[0.,44/15,.25]])
DRIFT=W-W[0]


def geometry(t,q,i):
    r=q-O[i]-DRIFT[i]*t
    a=W[i]@W[i]-1
    return r,(W[i]@r)**2-a*(r@r),2*(W[i]*(W[i]@r)-a*r)


def scaled_rows(r,i,h):
    w=W[i];a=w@w-1
    ages=(-w@r+np.array([-h,h]))/a
    if min(ages)<=0:raise RuntimeError('nonretarded age')
    factors=1/np.hypot(1,ages)
    return -((ages*factors**3)[:,None]*(r+ages[:,None]*w)).sum(axis=0),factors[1]-factors[0]


def a_only(t,z):
    r,disc,_=geometry(t,z[:3],0)
    if disc<=0:raise ValueError('A fold')
    h=np.sqrt(disc);f,_=scaled_rows(r,0,h)
    return np.r_[z[3:],f/h]


def regular(s,z):
    t=z[0];q=z[1:4];p=z[4:7];k=z[7]
    r,_,gradient=geometry(t,q,1)
    fc,_=scaled_rows(r,1,k)
    return np.r_[-k,-k*p,-k*a_only(t,z[1:7])[3:]-fc,-gradient@(p-DRIFT[1])/2]


def trajectory(eps,end):
    z0=np.array([float(x) for x in base['initial'](eps)])
    # Use a short starting step to skip the already known t=0 root in event finding.
    opts=dict(method='DOP853',rtol=8e-12,atol=3e-14,dense_output=True)
    start=solve_ivp(regular,(0,.001),np.r_[z0,0.],**opts)
    def exit_other(s,z):return z[-1]
    exit_other.direction=-1;exit_other.terminal=True
    transition=solve_ivp(regular,(.001,2),start.y[:,-1],events=exit_other,**opts)
    assert transition.success and len(transition.t_events[0])==1
    entry=transition.y[:,-1]
    in_arc=solve_ivp(a_only,(entry[0],-512),entry[1:7],**opts)
    out_arc=solve_ivp(a_only,(0,end),z0[1:],**opts)
    assert in_arc.success and out_arc.success
    ts_in=np.linspace(-512,entry[0],4097)
    s_fly=np.linspace(transition.t[-1],0,1001)
    fly=np.column_stack([start.sol(s) if s<=.001 else transition.sol(s) for s in s_fly])
    # Resolve fast turns near periapsis by including all adaptive solver times.
    ts_out=np.unique(np.r_[out_arc.t,np.linspace(0,end,20001)])
    times=np.r_[ts_in[:-1],fly[0,:-1],ts_out]
    states=np.column_stack((in_arc.sol(ts_in[:-1]),fly[1:7,:-1],out_arc.sol(ts_out)))
    energy=np.empty(len(times))
    for i,t in enumerate(times):
        q=states[:3,i];p=states[3:,i]
        r,d,_=geometry(t,q,0)
        _,V=scaled_rows(r,0,np.sqrt(d))
        energy[i]=p@p/2+V
    lag=-states[0];radius=np.linalg.norm(states[:3],axis=0)
    take=times>=0
    phi=np.unwrap(np.arctan2(states[2,take],states[1,take]))
    peaks=find_peaks(radius[take],prominence=.1)[0]
    stats=dict(times=[float(entry[0]),0.,float(end)],incident_energy=float(energy[0]),final_energy=float(energy[-1]),
               maximum_outgoing_energy_variation=float(np.max(abs(energy[take]-energy[take][0]))),
               incoming_gap=float(radius[0]),outgoing_sampled_range=[float(radius[take].min()),float(radius[take].max())],
               outgoing_turns=float((phi[-1]-phi[0])/(2*np.pi)),maxima_times=times[take][peaks].tolist())
    return stats,dict(t=times,z=states,E=energy,radius=radius)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--end',type=float,default=100000)
    p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:
        r,d,_=geometry(0,np.array([-4.,0.,0]),0);f,V=scaled_rows(r,0,np.sqrt(d))
        assert abs(V-(1/np.sqrt(5)-1/np.sqrt(2)))<3e-16 and np.max(abs(f-[1/(2*np.sqrt(2))-4/(5*np.sqrt(5)),0,0]))<4e-16
        print('Direct two-ray instrument matches the independent analytic axis control.')
    else:
        stats,traces=trajectory(base['rat'](1,500),a.end);np.savez_compressed(str(a.out)+'.npz',**traces)
        a.out.write_text(json.dumps(stats,indent=2)+'\n');print(stats)
