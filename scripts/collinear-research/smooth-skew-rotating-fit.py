"""Search labelled unequal-radius/phase circular pairs with the complete rotating root ledger."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


class Field:
    def __init__(self,lib):
        self.lib=ctypes.CDLL(str(lib.resolve()))
        arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
        self.lib.circle_balance.argtypes=[ctypes.c_double]*4+[arr]
        self.lib.circle_balance.restype=ctypes.c_int
        self.lib.circle_hits.argtypes=[ctypes.c_double]*3+[ctypes.c_int,arr,ctypes.c_int]
        self.lib.circle_hits.restype=ctypes.c_int

    def hits(self,a,b,ph,self_pair):
        q=np.empty(1024)
        n=self.lib.circle_hits(a,b,ph,int(self_pair),q,len(q))
        if n<0:raise ValueError('root storage exhausted')
        return q[:n]

    def field(self,x):
        a,b,ph,omega=x
        out=np.empty(4)
        n=self.lib.circle_balance(a,b,ph,omega,out)
        if n<0:return 1e6*np.ones(4)
        return out

    def control(self):
        b=math.pi/(2*math.sqrt(2));z=self.hits(b,b,0,True);y=self.hits(b,b,-math.pi,False)
        assert len(z)==len(y)==1 and max(abs(z[0]-math.pi/2),abs(y[0]-math.pi/2))<2e-13
        q=self.hits(1,.5,-.5,False)
        assert len(q)==1 and abs(q[0]-.5)<2e-15
        w=1.5
        sig=1/(1+(math.pi/(2*w))**2)**1.5/w**2
        radial=1+sig*(1/(1-math.pi/4)-1/(1+math.pi/4))
        tangent=sig*(1/(1-math.pi/4)+1/(1+math.pi/4))
        assert np.max(abs(self.field((b,b,math.pi,w))-[radial,tangent,radial,tangent]))<1e-12
        print('Two exact equal-radius independent ages and signed component sums, unequal-radius known age 1/2 passed.')


def pipeline(job):
    lib,seed,limit=job
    ev=Field(lib);rng=np.random.default_rng(seed)
    # Log radial speeds permit two unequal rotating members without an order requirement.
    bounds=(np.array([-4.6,-4.6,1e-5,-10]),np.array([4.0,4.0,2*np.pi-1e-5,5.]))
    ans=[]
    for i in range(limit):
        high=np.exp(rng.uniform(-.2,3.6));ratio=np.exp(rng.uniform(-2.6,0))
        if i%3==0:ratio=1-rng.uniform(.0001,.08)
        omega=np.exp(rng.uniform(-3.6,.6))
        phase=rng.uniform(.01,2*np.pi-.01)
        if i%3==0:phase=rng.choice([1,2])*np.pi-rng.uniform(.0003,.5)
        x0=np.array([np.log(high),np.log(high*ratio),phase,np.log(omega)])
        def actual(z):return [np.exp(z[0]),np.exp(z[1]),z[2],np.exp(z[3])]
        f=lambda z:ev.field(actual(z))
        fit=least_squares(f,x0,bounds=bounds,max_nfev=150,ftol=2e-12,gtol=2e-12,xtol=5e-13)
        err=np.linalg.norm(fit.fun,ord=np.inf)
        if err<.06:
            a,b,ph,w=actual(fit.x)
            ans.append(dict(seed=seed,i=i,beta0=a,beta1=b,phase=ph,omega=w,max_residual=err,
                            counts=[len(ev.hits(s,t,angles,k)) for s,t,angles,k in
                                    [(a,a,0,1),(a,b,-ph,0),(b,a,ph,0),(b,b,0,1)]]))
    return ans


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--lib',type=Path,required=True);p.add_argument('--controls',action='store_true')
    p.add_argument('--n',type=int,default=128);p.add_argument('--seed',type=int,default=91)
    p.add_argument('--jobs',type=int,default=3);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:Field(a.lib).control()
    else:
        groups=min(a.n,32);block=[a.n//groups+(i<a.n%groups) for i in range(groups)]
        with ProcessPoolExecutor(a.jobs) as pool, a.out.open('x') as f:
            for k,ans in enumerate(pool.map(pipeline,[(a.lib,a.seed+i,n) for i,n in enumerate(block)])):
                for rec in ans:print(json.dumps(rec),file=f,flush=True)
                print('group',k+1,'/',len(block),'close fits',len(ans),flush=True)
