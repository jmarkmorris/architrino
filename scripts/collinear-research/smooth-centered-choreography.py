"""Periodic fixed-midpoint, strictly subwake line choreographies of alternating point polarities."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares


def basis(theta, harmonics):
    arc = np.asarray(theta)[...,None]*harmonics
    return np.stack((np.cos(arc),np.sin(arc)),axis=-1).reshape((*arc.shape[:-1],-1))


def coefficients(pars):
    amplitude, frequency = np.exp(pars[:2])
    wave = amplitude*np.r_[1.,0.,pars[2:]]
    derivatives = np.zeros((len(wave),len(pars)))
    derivatives[:,0] = wave
    derivatives[2:,2:] = amplitude*np.eye(len(pars)-2)
    dw = np.zeros(len(pars))
    dw[1] = frequency
    return wave,frequency,derivatives,dw


def shifted(c,k):
    return (c.reshape(-1,2)[:,::-1]*np.c_[k,-k]).ravel()


class Residual:
    def __init__(self,n,order,points,offset=.231,polarity='alternating'):
        self.n=n
        self.k = np.arange(1,2*order,2)
        self.theta = 2*np.pi*(np.arange(points)+offset)/points
        self.base = basis(self.theta,self.k)
        self.sources = self.theta[:,None]+2*np.pi*np.arange(1,n)/n
        self.polarity = ((-1.)**np.arange(1,n)) if polarity=='alternating' else np.ones(n-1)
        self.key=None

    def calc(self,p):
        if self.key is not None and np.array_equal(self.key,p):return self.prev
        c,w,dc,dw=coefficients(p)
        k=self.k
        v=shifted(c,k);acc=shifted(v,k)
        da=-(np.repeat(k,2)**2)[:,None]*dc
        dv=np.column_stack([shifted(col,k) for col in dc.T])
        x=self.base@c
        dist=x[:,None]-basis(self.sources,k)@c
        n=np.sign(dist)
        lo=np.zeros_like(dist)
        hi=np.full_like(dist,2*np.linalg.norm(c.reshape(-1,2),axis=1).sum()+1e-14)
        delay=abs(dist)
        for step in range(48):
            phi=self.sources-w*delay
            bs=basis(phi,k)
            source=bs@c
            vs=bs@v
            jac=1-n*w*vs
            mismatch=delay-n*(x[:,None]-source)
            if np.max(abs(mismatch))<2e-13:break
            hi=np.where(mismatch>0,delay,hi)
            lo=np.where(mismatch<0,delay,lo)
            trial=delay-mismatch/np.where(abs(jac)>1e-12,jac,1.)
            delay=np.where(abs(mismatch)<1e-14,delay,np.where((lo<trial)&(trial<hi),trial,(lo+hi)/2))
        f=delay/(1+delay**2)**1.5
        fp=(1-2*delay**2)/(1+delay**2)**2.5
        # Rough trial steps can cross the subwake limit. A smooth penalty below
        # steers the search back. A proposed orbit is admitted only after an
        # independent global coefficient speed bound and off-grid reevaluation.
        safe=np.maximum(jac,.05)
        ddelay=n[:,:,None]*((self.base@dc)[:,None,:]-bs@dc+
                 (delay*vs)[:,:,None]*dw)/safe[:,:,None]
        dsource_v=vs[:,:,None]*dw+w*(bs@dv)-(w*(bs@acc))[:,:,None]*(
                 delay[:,:,None]*dw+w*ddelay)
        req=w*w*(self.base@acc)
        phys=req-((n*f/safe)*self.polarity).sum(axis=1)
        dphys=(2*w*(self.base@acc))[:,None]*dw+w*w*(self.base@da)-(
                self.polarity[None,:,None]*((n*fp/safe)[:,:,None]*ddelay+
                      (n*n*f/safe**2)[:,:,None]*dsource_v)).sum(axis=1)
        scale=np.exp(p[0])*w*w
        delta=np.zeros(len(p));delta[0]=1;delta[1]=2
        speed_bound=w*np.sum(k*np.linalg.norm(c.reshape(-1,2),axis=1))
        phase_speed=w*self.base@v
        exceed=np.maximum(abs(phase_speed)-.97,0)
        penalty=8*exceed
        pjac=8*((exceed>0)*np.sign(phase_speed))[:,None]*(
                (self.base@v)[:,None]*dw+w*(self.base@dv))
        out=(np.r_[phys/scale,penalty],np.vstack([dphys/scale-(phys/scale)[:,None]*delta,pjac]),
               speed_bound,float(max(abs(mismatch).ravel())))
        self.key=p.copy();self.prev=out
        return out


def solve(job):
    n,h,seed,polarity=job
    rng=np.random.default_rng(seed)
    a=np.exp(rng.uniform(np.log(.12),np.log(6.)))
    beta=rng.uniform(.045,.87)
    p=np.r_[np.log(a),np.log(beta/a),rng.normal(0,.06,max(2*h-2,0))]
    lo=np.r_[np.log(.04),np.log(.004),np.full(len(p)-2,-.8)]
    hi=np.r_[np.log(16.),np.log(4.),np.full(len(p)-2,.8)]
    p=np.clip(p,lo+1e-6,hi-1e-6)
    points=max(24,6*h)
    R=Residual(n,h,points,polarity=polarity)
    fit=least_squares(lambda y:R.calc(y)[0],p,jac=lambda y:R.calc(y)[1],bounds=(lo,hi),
        max_nfev=96,gtol=2e-11,xtol=2e-11,ftol=2e-11)
    held=Residual(n,h,8*points,.713,polarity).calc(fit.x)
    return dict(n=n,h=h,seed=seed,polarity=polarity,pars=fit.x.tolist(),
         collocation_max=float(max(abs(fit.fun))),independent_phase_max=float(max(abs(held[0]))),
         upper_speed=float(held[2]),arrival_residual=held[3],evaluations=fit.nfev)


def controls():
    k=np.array([1,3]);c=np.array([1.,0.,0.,.2])
    assert np.allclose(shifted(c,k),[0.,-1.,.6,0.])
    p=np.array([np.log(.8),np.log(.4),.015,-.025])
    obj=Residual(4,2,23)
    val,j,_,_=obj.calc(p)
    finite=np.column_stack([(obj.calc(p+e*1e-6)[0]-obj.calc(p-e*1e-6)[0])/2e-6
                            for e in np.eye(4)])
    assert np.max(abs(j-finite))<8e-7
    # An opposite source momentarily across the origin, at zero receiver phase
    # speed, satisfies tau=A[1+cos(w*tau)] independently of the Fourier code.
    from scipy.optimize import brentq
    a=.6;w=.38
    d=brentq(lambda d:d-a*(1+np.cos(w*d)),0,2*a)
    vsrc=-w*a*np.sin(w*d)
    expected=(-w*w*a+d/(1+d*d)**1.5/(1-vsrc))/(a*w*w)
    out=Residual(2,1,1,0).calc(np.log([a,w]))
    assert abs(out[0][0]-expected)<2e-12,(out[0][0],expected)
    print('Exact harmonic derivatives, signed antipodal delay and analytic Jacobian passed')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true');parser.add_argument('--out',type=Path)
    parser.add_argument('--populations',nargs='+',type=int,default=[4,6,8,10,12])
    parser.add_argument('--order',type=int,default=2);parser.add_argument('--seeds',type=int,default=30)
    parser.add_argument('--workers',type=int,default=4)
    args=parser.parse_args()
    if args.controls:controls();return
    tasks=[(n,args.order,1100000+700*n+i,'alternating') for i in range(args.seeds) for n in args.populations]
    with ProcessPoolExecutor(max_workers=args.workers) as pool,args.out.open('x') as out:
        start=time.monotonic()
        for i,rec in enumerate(pool.map(solve,tasks),1):
            print(json.dumps(rec),file=out,flush=True)
            if i%50==0:print(i,len(tasks),round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':main()
