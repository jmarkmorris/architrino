"""Independent Cartesian ray shooting for an oblique, zero-impact three-member encounter."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

U, W, V = 2.5, 3.75, 3.625
T = 3.

class TrialOutside(Exception):
    def __init__(self,time,position,emitter,lag,age,residual):
        self.record=dict(time=float(time),position=list(position),emitter=getattr(emitter,'label',emitter.__name__),
                         longitudinal_gap=float(lag),minimum_age=float(age),minimum_residual=float(residual))

class StepResolution(Exception):
    def __init__(self,sol):
        self.record=dict(time=float(sol.t[-1]),state=sol.y[:,-1].tolist(),detail=sol.message)


def scalar(u, lag):
    d1,d2=lag/(u-1),lag/(u+1)
    return d1/(1+d1*d1)**1.5/(u-1)-d2/(1+d2*d2)**1.5/(u+1)


def direct(t, position, emitter, vmin=1.65):
    pos=np.asarray(position)
    here, _=emitter(t)
    L=here[0]-pos[0]
    if L<=2e-13:
        return np.zeros(2), []
    def chord(d):
        e,v=emitter(t-d)
        return pos-e, v
    def h(d):
        r,_=chord(d)
        return np.hypot(*r)-d
    upper=L/(vmin-1)*1.001
    center=brentq(lambda d:chord(d)[0][0],0,upper,xtol=8e-15)
    if h(center)>=0:
        closest=minimize_scalar(h,bounds=(0,upper),method='bounded',options={'xatol':1e-13})
        if closest.fun>=0:raise TrialOutside(t,pos,emitter,L,closest.x,closest.fun)
        center=closest.x
    assert h(upper)>0
    ds=[brentq(h,a,b,xtol=8e-15) for a,b in ((0,center),(center,upper))]
    total=np.zeros(2); records=[]
    for d in ds:
        r,v=chord(d); n=r/d; J=1-n@v
        total+=r/(abs(J)*(1+d*d)**1.5)
        records.append((d,n[0],n[1],J))
    return total,records


def integrate(fun,window,initial,precision):
    sol=solve_ivp(fun,window,initial,method='DOP853',rtol=precision,atol=precision*1e-2,dense_output=True)
    if not sol.success:raise StepResolution(sol)
    return sol


def line(speed):
    def src(t):return np.array([speed*t,0.]),np.array([speed,0.])
    src.label=f'coasting at {speed}'
    return src


def run(args):
    eps=args.transverse; past=args.past; future=args.future
    preB=integrate(lambda s,z:[z[1],scalar(U,z[0])],(0,8*past+50),[0,W-U],1e-12)
    laterA=integrate(lambda t,z:[z[1],scalar(W,z[0])],(0,T),[0,W-U],1e-12)
    coastA=line(U); coastB=line(W)
    def A(t):
        if t<=0:return coastA(t)
        lag,p=laterA.sol(t)
        return np.array([W*t-lag,0]),np.array([W-p,0])
    def B(t):
        if t>=0:return coastB(t)
        lag,p=preB.sol(-t)
        return np.array([U*t-lag,0]),np.array([U+p,0])
    origin=A(T)[0]; vel=np.array([V,eps])
    state=np.r_[origin,vel]
    def pre_rhs(t,z):
        ra,_=direct(t,z[:2],A); rb,_=direct(t,z[:2],B)
        return np.r_[z[2:],ra-rb]
    c_past=None;past_exit=None;past_limit=None
    if args.branch!='future':
        try:c_past=integrate(pre_rhs,(T,-past),state,args.tol)
        except TrialOutside as exc:past_exit=exc.record
        except StepResolution as exc:past_limit=exc.record
    def after_rhs(t,z):
        rb,_=direct(t,z[:2],coastB)
        return np.r_[z[2:],-rb]
    c_future=None
    if args.branch!='past':c_future=integrate(after_rhs,(T,T+future),state,args.tol)
    def c(t):
        if t<T:
            # A is then ahead of C. This branch is used by the broad root bracket.
            if c_past is None:
                # Positive-age hits to the post-contact rear member are all
                # younger than T. A superwake extension supplies the outer
                # bracket in that empty part of the cone.
                return origin+(t-T)*vel,vel
            z=c_past.sol(t)
        else:z=c_future.sol(t)
        return z[:2],z[2:]
    def alone(t,z):
        if t>T+1e-8:assert z[0]-origin[0]>t-T
        rc,_=direct(t,z[:2],c); rb,_=direct(t,z[:2],coastB)
        return np.r_[z[2:],rc-rb]
    a_initial=np.r_[origin,A(T)[1]]
    a_future=None;future_exit=None;future_limit=None
    if args.branch!='past':
        try:a_future=integrate(alone,(T,T+future),a_initial,args.tol)
        except TrialOutside as exc:future_exit=exc.record
        except StepResolution as exc:future_limit=exc.record
    def snapshot(t,r,sources):
        return dict(time=t,position=r[:2].tolist(),velocity=r[2:].tolist(),
                lags=[float(f(t)[0][0]-r[0]) for f in sources],
                transverse_offsets=[float(r[1]-f(t)[0][1])for f in sources],
                receptions=[direct(t,r[:2],f)[1] for f in sources])
    rec=dict(transverse=eps, second_contact=state.tolist())
    if c_past is not None:rec['past']=snapshot(-past,c_past.sol(-past),[A,B])
    if a_future is not None:rec['future']=snapshot(T+future,a_future.sol(T+future),[c,coastB])
    if c_future is not None:rec['c_terminal']=c_future.y[:,-1].tolist()
    if past_exit:rec['past_trial_loss']=past_exit
    if future_exit:rec['future_trial_loss']=future_exit
    if past_limit:rec['past_step_resolution']=past_limit
    if future_limit:rec['future_step_resolution']=future_limit
    print(json.dumps(rec),flush=True)
    if args.out:args.out.write_text(json.dumps(rec,indent=2)+'\n')
    if args.trace:
        assert c_past is not None and a_future is not None
        times=np.unique(np.r_[np.linspace(-min(past,80),0,801),np.linspace(0,T,121),
                              np.linspace(T,T+future,int(future*16)+1)])
        rows=[]
        for t in times:
            aa=A(t)[0] if t<=T else a_future.sol(t)[:2]
            bb=B(t)[0]
            cc=c_past.sol(t)[:2] if t<=T else c_future.sol(t)[:2]
            rows.append((t,*aa,*bb,*cc))
        np.savetxt(args.trace,rows,delimiter=',',header='time,ax,ay,bx,by,cx,cy',comments='')


def controls():
    for u,d in [(2.5,3.),(3.75,4.),(5.,7.)]:
        a,roots=direct(0,[-d,0],line(u))
        assert abs(a[0]-scalar(u,d))<1e-14 and a[1]==0
        assert np.allclose([r[0] for r in roots],[d/(u+1),d/(u-1)],atol=1e-14,rtol=1e-14)
    a,roots=direct(0,[1.,.25],line(3.75))
    assert not roots and not a.any()
    print('Exact coasting two-ray ages, signed axial accelerations and no upstream hits passed.',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--transverse',type=float,default=.03125);p.add_argument('--past',type=float,default=8192)
    p.add_argument('--future',type=float,default=100);p.add_argument('--tol',type=float,default=1e-9)
    p.add_argument('--branch',choices=['both','past','future'],default='both')
    p.add_argument('--out',type=Path)
    p.add_argument('--trace',type=Path)
    args=p.parse_args()
    if args.controls:controls()
    else:run(args)
