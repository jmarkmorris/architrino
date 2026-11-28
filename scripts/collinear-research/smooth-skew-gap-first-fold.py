"""Independent Cartesian first-young-arrival locator for a scaled subwake pair."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,minimize_scalar

wA=np.array([253/256,0,0])
wB=np.array([251/256,-7/128,-3/64])


def affine(x,t,P,w):
    q=x-P-w*t;b=1-w@w;qw=q@w;h=math.sqrt(qw*qw+b*(q@q))
    d=q@q/(h-qw) if qw<0 else (qw+h)/b
    return (q+w*d)*d/(h*(1+d*d)**1.5),d


def arrival(B,s,x,tmax):
    fn=lambda t:t-s-np.linalg.norm(B(t)[:3]-x)
    if fn(tmax)<0:return float('inf')
    return brentq(fn,s,tmax,xtol=4e-15,rtol=1e-15)


def controls():
    B=lambda t:np.array([9.,3,0,0,0,0])
    fn=lambda s:arrival(B,s,np.array([2*s,0,0]),15)
    m=minimize_scalar(fn,bounds=(1.,6.),method='bounded')
    s=(9-math.sqrt(3))/2;t=s+2*math.sqrt(3)
    assert abs(m.x-s)<1e-5 and abs(m.fun-t)<1e-12
    v=np.array([.5,0,0]);a,d=affine(np.array([1.5,0,0]),0,np.zeros(3),v)
    assert d==3 and abs(a[0]-6/10**1.5)<1e-15
    print('An independent affine emitter gives the exact first fold age, emission and reception time.')


def critical_order():
    n=np.array([85.,7.,0.]);n/=np.linalg.norm(n);O=np.zeros(3)
    def swing(radius,details=False):
        P=radius*n
        def rhs(t,z):return np.r_[z[3:],-affine(z[:3],t,P,wB)[0]]
        def event(t,z):return t-np.linalg.norm(z[:3]-P)
        event.terminal=True;event.direction=1
        sol=solve_ivp(rhs,(0.,radius),np.r_[O,wA],events=event,method='DOP853',
                      rtol=3e-14,atol=5e-16,max_step=radius/48)
        assert sol.success and len(sol.t_events[0])==1
        u=sol.y_events[0][0][3:];e=u@u-1
        return (sol.t_events[0][0],e) if details else e
    r=brentq(swing,.25,.34,xtol=5e-15,rtol=1e-15)
    return dict(radius=r,reception=swing(r,True)[0])


def run(rec,tmax=.875):
    scale=rec['scale'][0]/rec['scale'][1];P=np.array([85/16,7/16,0])*scale;O=np.zeros(3)
    jt=sum(rec['first_join'])/2;jx=np.mean(rec['position_join'],axis=1);jv=np.mean(rec['velocity_join'],axis=1)
    # The smooth old-row B arc is an auxiliary pre-event extension for event
    # location. Its physical validity ends at the first newly arriving A ray.
    ff=lambda t,z:np.r_[z[3:],-affine(z[:3],t,O,wA)[0]]
    Baux=solve_ivp(ff,(0,tmax),np.r_[P,wB],method='DOP853',dense_output=True,rtol=3e-13,atol=2e-15,max_step=.02)
    assert Baux.success and max(np.linalg.norm(q) for q in Baux.y[3:].T)<1
    B=Baux.sol
    def hit(t,x):
        if t<=np.linalg.norm(x-P):
            row,d=affine(x,t,P,wB);return row,t-d
        s=brentq(lambda u:t-u-np.linalg.norm(x-B(u)[:3]),0,t,xtol=3e-15,rtol=1e-15)
        b=B(s);r=x-b[:3];d=t-s
        return r/((1+d*d)**1.5*(1-r@b[3:]/d)),s
    def rhs(t,z):
        return np.r_[z[3:],affine(z[:3],t,O,wA)[0]-hit(t,z[:3])[0]]
    Aaux=solve_ivp(rhs,(jt,tmax),np.r_[jx,jv],method='DOP853',dense_output=True,rtol=3e-13,atol=2e-15,max_step=.01)
    assert Aaux.success
    A=Aaux.sol
    # Initial ray from a positive-time A emission. Grid the smooth arrival
    # map first to avoid treating a later stationary point as its first value.
    def ray(s):return arrival(B,s,A(s)[:3],tmax)
    grid=np.linspace(jt,tmax,2001);ts=np.array([ray(s) for s in grid]);i=int(np.argmin(ts))
    if not 0<i<len(ts)-1 or not np.isfinite(ts[i]):raise ValueError('No interior first event located')
    m=minimize_scalar(ray,bounds=(grid[i-1],grid[i+1]),method='bounded',options={'xatol':1e-14})
    s=float(m.x);t=float(m.fun);a=A(s);b=B(t);r=b[:3]-a[:3]
    gss=2*(1-a[3:]@a[3:]+r@rhs(s,a)[3:]);gt=2*(t-s-r@b[3:])
    trace=np.linspace(jt,t,2048);em=np.array([hit(u,A(u)[:3])[1] for u in trace]);sg=np.where(np.sign(em[:-1])!=np.sign(em[1:]))[0]
    switches=[brentq(lambda u:u-np.linalg.norm(A(u)[:3]-P),trace[i],trace[i+1]) for i in sg]
    return dict(t=t,s=s,age=t-s,curvature=gss,rate=gt,source_switches=switches,
                last_B_emission_used=float(em.max()),leader_vx=float(A(t)[3]),trailer_vx=float(b[3]),
                minimum_recent_normal=np.linalg.norm(r)/(t-s))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--critical',action='store_true');p.add_argument('--join',type=Path);p.add_argument('--out',type=Path);p.add_argument('--end',type=float,default=.875)
    a=p.parse_args()
    if a.controls:controls()
    else:
        d=critical_order() if a.critical else run(json.loads(a.join.read_text()),a.end);print(json.dumps(d,indent=2))
        if a.out:a.out.write_text(json.dumps(d,indent=2)+'\n')
