"""Perturb incoming velocities at a common finite release and measure energy transfer."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.integrate import solve_ivp

sim=runpy.run_path(str(Path(__file__).with_name('smooth-third-member-path.py')))
W,DRIFT,geometry,regular,alone,scaled=[sim[k] for k in ['W','DRIFT','geometry','regular','a_only','scaled_rows']]
OPTS=dict(method='DOP853',rtol=1e-9,atol=2e-12)


def initial(entry):
    raw=json.loads(entry.read_text())
    state=np.array([float(sim['base']['arb'](z)) for z in raw['state']])
    sol=solve_ivp(alone,(state[0],-4),state[1:],**OPTS)
    assert sol.success
    return sol.y[:,-1]


def energy(t,y):
    r,d,_=geometry(t,y[:3],0)
    return y[3:]@y[3:]/2+scaled(r,0,np.sqrt(d))[1]


def case(task):
    z,dy,dz=task
    z=z.copy();z[4:6]+=[dy,dz]
    start=energy(-4,z)
    if start<=0:return dict(status='initially bound',dy=dy,dz=dz)
    def arriving(t,state):
        r,_,_=geometry(t,state[:3],1)
        return -W[1]@r-np.sqrt(W[1]@W[1]-1)*np.linalg.norm(r)
    arriving.terminal=True;arriving.direction=1
    try:
        approach=solve_ivp(alone,(-4,3),z,events=arriving,**OPTS)
        if not approach.success or not len(approach.t_events[0]):return dict(status='no encounter',dy=dy,dz=dz)
        origin=approach.t[-1];s0=np.r_[origin,approach.y[:,-1],0.]
        def forwards(s,x):return -regular(s,x)
        tip=solve_ivp(forwards,(0,.00001),s0,**OPTS)
        def leaving(s,x):return x[-1]
        leaving.terminal=True;leaving.direction=-1
        fly=solve_ivp(forwards,(.00001,3.),tip.y[:,-1],events=leaving,**OPTS)
        if not fly.success or not len(fly.t_events[0]):return dict(status='unresolved exit',dy=dy,dz=dz)
        t=fly.y[0,-1];y=fly.y[1:7,-1];e=energy(t,y)
        r,d,_=geometry(t,y[:3],1);c=-W[1]@r/(W[1]@W[1]-1)
        normal=r/c+W[1]
        margin=normal@(W[0]-W[1])-np.sqrt(max(0,1+2*e))
        assert abs(d)<2e-6 and abs(np.linalg.norm(normal)-1)<2e-6
        assert max(approach.y[0].max(),fly.y[1].max())<0 and min(approach.y[3].min(),fly.y[4].min())>-2
        return dict(status='negative, separated' if e<0 and margin>0 else 'positive or unresolved',
                    dy=dy,dz=dz,energy_before=start,energy_after=e,no_return_margin=margin)
    except (ValueError,RuntimeError,AssertionError):return dict(status='unresolved chart',dy=dy,dz=dz)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--entry',type=Path,required=True);p.add_argument('--controls',action='store_true')
    p.add_argument('--grid',type=int,default=31);p.add_argument('--range',type=float,default=.06)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--out',type=Path)
    a=p.parse_args();z=initial(a.entry)
    if a.controls:
        central=case((z,0.,0.))
        assert central['status']=='negative, separated' and abs(central['energy_after']+.002)<2e-8
        assert abs(central['energy_before']-.02392386176)<2e-8
        print('Center launch reproduces both independently interval-enclosed energies.',flush=True)
    else:
        v=np.linspace(-a.range,a.range,a.grid)
        with ProcessPoolExecutor(max_workers=a.workers) as pool:
            rows=list(pool.map(case,[(z,dy,dz) for dy in v for dz in v],chunksize=8))
        result=dict(launch_time=-4,nominal=z.tolist(),coordinate_range=a.range,grid=a.grid,rows=rows)
        a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        from collections import Counter
        print(Counter(r['status'] for r in rows),flush=True)
