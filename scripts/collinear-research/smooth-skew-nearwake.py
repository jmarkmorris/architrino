"""Matched near-wake scaling and first downward-wake time in the exact two-row chart."""
import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

path=Path(__file__).with_name('smooth-skew-fast-pair.py')
spec=importlib.util.spec_from_file_location('two_root_reference',path)
fast=importlib.util.module_from_spec(spec)
spec.loader.exec_module(fast)


def matched(s):
    x=s[0]
    y=s[1:]
    rho2=np.dot(y,y)
    potential=x*x/8+rho2/4+rho2*rho2/(8*x*x)+1/x
    acc=np.array([-x/4+rho2*rho2/(4*x**3)+1/x**2,*(-(.5+rho2/(2*x*x))*y)])
    return float(potential),acc


def first_contact(velocity,acceleration,state,T):
    def rhs(t,z):return np.r_[z[3:],acceleration(z[:3])]
    def downward(t,z):return np.linalg.norm(velocity(z[3:]))-1
    downward.terminal=True
    downward.direction=-1
    trajectory=solve_ivp(rhs,(0,T),state,method='DOP853',rtol=5e-13,atol=3e-15,
                         max_step=T/32,events=downward)
    if not trajectory.success or len(trajectory.t_events[0])!=1:
        raise ValueError('first decreasing speed event not found')
    t=float(trajectory.t_events[0][0])
    state=trajectory.y_events[0][0]
    vel=velocity(state[3:])
    accel=acceleration(state[:3])
    return t,state,float(-np.dot(vel,accel)/np.linalg.norm(vel))


def known():
    _,g=matched(np.array([4**(1/3),0.,0.]))
    assert np.linalg.norm(g)<4e-16
    _,g=matched(np.array([1.,0.,0.]))
    assert np.array_equal(g,[.75,0,0])
    case=np.array([0.,0.,0.,1.25,.0,.0])
    t,z,b=first_contact(lambda v:v,lambda x:np.array([-.5,0.,0.]),case,1.)
    assert abs(t-.5)<3e-14 and abs(z[0]-.5625)<5e-14 and b==.5
    print('Matched axial equilibrium and signed 3/4 acceleration; constant-deceleration event time 1/2 and position 9/16 passed.')


def cases():
    for inverse in (4,8,16,32,64,128,256):
        a=1/inverse
        U=1+a**3
        yield dict(id=f'descent-{inverse}',D=a,X=[[0,0,0],[-a,0,0]],v0=[U,0,0],v1=[U,a,0])


def event(case):
    U=case['v0'][0];a=case['D']
    v0=np.array(case['v0'],float)
    z0=np.r_[np.array(case['X'][1],float),np.array(case['v1'])-v0]
    t,z,b=first_contact(lambda p:p+v0,lambda q:fast.fields(q,U)[1],z0,max(6*a,.5))
    V,accel,ages=fast.fields(z[:3],U)
    return dict(id=case['id'],a=a,t=t,t_over_a=t/a,b=b,b_over_a=b/a,true_ages=ages,
                predicted_t=2*a/3,predicted_b=.75*a,reception=z[:3].tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--cases',type=Path);p.add_argument('--events',type=Path)
    args=p.parse_args()
    if args.controls:known()
    else:
        with args.cases.open('x') as f, args.events.open('x') as g:
            for c in cases():
                print(json.dumps(c),file=f)
                print(json.dumps(event(c)),file=g,flush=True)
