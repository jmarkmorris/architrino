"""Search for standing periodic chains with all member positions and phases free."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes
from functools import lru_cache
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'smooth_surface_flight_20261123'))
from choreo import basis
from search import PTR, ROOT

@lru_cache(maxsize=1)
def native(lib):
    f=ctypes.CDLL(str(lib.resolve())).general_chain
    f.argtypes=[ctypes.c_int,ctypes.c_int,PTR,PTR,ctypes.c_double,ctypes.c_int,PTR,ctypes.c_int,PTR,PTR,PTR]
    f.restype=ctypes.c_int
    return f


def call(lib,c,q,w,t,derivative):
    n,width=c.shape;H=(width-1)//2
    c,q,t=(np.ascontiguousarray(a,float) for a in (c,q,t))
    res=np.empty((len(t),n));jac=np.empty((len(t),n,n*width+1));diag=np.empty(4)
    status=native(lib)(n,H,c,q,w,len(t),t,int(derivative),res,jac,diag)
    return status,res,jac,diag


class Fit:
    def __init__(self,lib,signs,H,phasefix):
        self.lib=lib; self.q=np.array([1. if s=='+' else -1. for s in signs])
        self.n=len(signs);self.H=H;self.width=2*H+1;self.pivot=phasefix
        self.t=2*np.pi*(np.arange(5*H+9)+.183)/(5*H+9)
        self.project=basis(H,self.t)[0].T/len(self.t);self.project[1:]*=2
        self.free=[(j,k) for j in range(self.n) for k in range(1,self.width) if j!=phasefix or k>2]
        self.cache=None

    def unpack(self,x):
        n=self.n;m=self.width;a,w=np.exp(x[n-1:n+1])
        c=np.zeros((n,m));c[1:,0]=x[:n-1];c[self.pivot,1]=a
        D=np.zeros((c.size+1,len(x)));D[-1,n]=w
        for j in range(1,n):D[j*m,j-1]=1.
        for k,(i,j) in enumerate(self.free,n+1):
            c[i,j]=a*x[k];D[i*m+j,k]=a
        D[:-1,n-1]=np.where(np.arange(c.size)%m,c.ravel(),0.)
        return c,w,D

    def pack(self,c,w):
        a=c[self.pivot,1]
        return np.r_[c[1:,0]-c[0,0],np.log(a),np.log(w),[c[j,k]/a for j,k in self.free]]

    def evaluate(self,x):
        if self.cache is not None and np.array_equal(self.cache[0],x):return self.cache[1:]
        c,w,D=self.unpack(x);a=c[self.pivot,1]
        mag=np.hypot(c[:,1::2],c[:,2::2]);orders=np.arange(1,self.H+1)
        speeds=w*(mag@orders);j=speeds.argmax();bound=speeds[j]
        if bound>=.997:
            der=np.zeros(c.size+1);der[-1]=bound/w
            for k in orders:
                pair=c[j,2*k-1:2*k+1]
                if mag[j,k-1]:der[j*self.width+2*k-1:j*self.width+2*k+1]=w*k*pair/mag[j,k-1]
            F=np.full(c.size,5+bound);J=np.tile(der@D,(c.size,1))
        else:
            st,e,jac,_=call(self.lib,c,self.q,w,self.t,True)
            if st:raise ValueError('incomplete simple-root chart')
            F=(self.project@e).T.ravel()/(a*w*w)
            J=np.einsum('kt,tnj,jp->nkp',self.project,jac,D,optimize=True).reshape((c.size,len(x)))/(a*w*w)
            J[:,self.n-1]-=F;J[:,self.n]-=2*F
        self.cache=(x.copy(),F,J)
        return F,J

    def audit(self,c,w):
        t=2*np.pi*(np.arange(251)+.371)/251
        st,r,_,diag=call(self.lib,c,self.q,w,t,False)
        if st:raise ValueError('audit chart')
        b,_,dd=basis(self.H,t)
        x=b@c.T;acc=w*w*(dd@c.T)
        gaps=x[:,:,None]-x[:,None,:];mask=np.triu_indices(self.n,1)
        g=gaps[:,mask[0],mask[1]]
        return dict(c=c.tolist(),w=w,relative_rms=float(np.linalg.norm(r)/np.linalg.norm(acc)),
                    max_relative=float(np.max(abs(r))/np.max(abs(acc))),separation=float(np.min(abs(g))),
                    crossing=bool(np.any(g.min(axis=0)*g.max(axis=0)<0)),speed=diag[3],amplitude=float(max(np.ptp(x,axis=0))))


def controls(lib):
    t=np.arange(13)*.47; w=.9
    l=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    c=np.array([[-l,0,0],[0,0,0],[l,0,0]])
    st,r,j,d=call(lib,c,[1,-1,1],w,t,True)
    assert st==0 and max(abs(r).flat)<7e-16 and d[1]==1
    # A previously independent five-member harmonic solution, with the means
    # translated so member zero has mean zero.
    z=json.loads((ROOT/'scripts/braid-program/smooth_surface_flight_20261123/standing_five_waveform.json').read_text())
    xx=np.array(z['c']); c=np.stack([-xx[1],-xx[0],xx[0]*0,xx[0],xx[1]])
    st,r,j,d=call(lib,c,[1,-1,1,-1,1],z['w'],t,True)
    assert st==0 and max(abs(r).flat)<2e-9
    signs='+-+';p=Fit(lib,signs,2,0)
    cc=np.array([[0,.12,0,.004,.002],[.58,-.035,.023,-.003,.002],[1.14,.07,-.019,.003,-.001]])
    v=p.pack(cc,.91);F,J=p.evaluate(v)
    for i in range(len(v)):
        e=np.eye(len(v))[i]*2e-6
        got=(p.evaluate(v+e)[0]-p.evaluate(v-e)[0])/(4e-6)
        assert max(abs(got-J[:,i]))<4e-7
    print('Exact stationary triple, independent standing waveform and analytic Jacobian passed',flush=True)


def optimize(f,c,w):
    p=f.pack(c,w);n=f.n
    lo=np.r_[np.full(n-1,-10.),np.log(.016),np.log(.14),np.full(len(f.free),-3)]
    hi=np.r_[np.full(n-1,10.),np.log(3.),np.log(3.2),np.full(len(f.free),3)]
    p=np.clip(p,lo+1e-8,hi-1e-8)
    fit=least_squares(lambda z:f.evaluate(z)[0],p,jac=lambda z:f.evaluate(z)[1],bounds=(lo,hi),
            max_nfev=115,ftol=1e-11,xtol=1e-11,gtol=1e-11,x_scale='jac')
    c,w,_=f.unpack(fit.x)
    row=f.audit(c,w)
    row.update(projected=float(max(abs(fit.fun))),minimum_bound_distance=float(min(np.r_[fit.x-lo,hi-fit.x])),pivot=f.pivot)
    return row


def group(job):
    lib,signs,H,seed,starts=job
    rng=np.random.default_rng(seed);rows=[];n=len(signs)
    for _ in range(starts):
        c=np.zeros((n,2*H+1));c[1:,0]=np.cumsum(np.exp(rng.uniform(np.log(.045),np.log(1.5),n-1)))
        if rng.uniform()<.22:c[:,0]*=.1
        w=np.exp(rng.uniform(-.9,.8));amplitude=np.exp(rng.uniform(np.log(.028),np.log(.8)))
        c[:,1:]=rng.normal(0,amplitude,(n,2*H))/np.repeat(np.arange(1,H+1)**2.3,2)
        p=int(rng.integers(n));c[p,1]=amplitude;c[p,2]=0
        w=min(w,.78/np.max(np.hypot(c[:,1::2],c[:,2::2])@np.arange(1,H+1)))
        try:
            row=optimize(Fit(lib,signs,H,p),c,w)
            if row['projected']<.05:rows.append(row)
        except (ValueError,FloatingPointError):pass
    return dict(signs=signs,H=H,seed=seed,starts=starts,rows=sorted(rows,key=lambda a:a['relative_rms'])[:6])


def refine(args):
    lib,rec,signs,degrees=args
    res=[];c=np.array(rec['c']);w=rec['w'];pivot=rec['pivot']
    for deg in degrees:
        d=np.zeros((len(c),2*deg+1));d[:,:c.shape[1]]=c
        try:row=optimize(Fit(lib,signs,deg,pivot),d,w)
        except ValueError:break
        res.append(row);c=np.array(row['c']);w=row['w']
        if row['relative_rms']>.1:break
    return dict(signs=signs,seed=rec,rows=res)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--lib',type=Path,required=True);p.add_argument('--controls',action='store_true')
    p.add_argument('--workers',type=int,default=5);p.add_argument('--out',type=Path)
    p.add_argument('--batches',type=int,default=30);p.add_argument('--starts',type=int,default=8)
    p.add_argument('--signs',nargs='+',default=['+-+','++-','+--+','+-+-','++--','++-+','+-+-+','+-++-'])
    p.add_argument('--seed',type=int,default=826135)
    p.add_argument('--refine',type=Path);a=p.parse_args()
    if a.controls:controls(a.lib)
    else:
        if a.refine:
            seeds={}
            for rec in map(json.loads,a.refine.read_text().splitlines()):
                for v in rec['rows']:
                    if v['projected']>.004 or v['minimum_bound_distance']<1e-6:continue
                    key=(rec['signs'],round(v['w'],3),round(v['amplitude'],2))
                    if key not in seeds or v['relative_rms']<seeds[key][1]['relative_rms']:
                        seeds[key]=(a.lib,v,rec['signs'],[5,8,12])
            jobs=list(seeds.values());fn=refine
        else:
            jobs=[(a.lib,s,2,a.seed+i*811+j*37,a.starts) for i in range(a.batches)
                  for j,s in enumerate(a.signs)]
            fn=group
        with ProcessPoolExecutor(a.workers) as pool,a.out.open('x') as out:
            for i,row in enumerate(pool.map(fn,jobs),1):
                print(json.dumps(row),file=out,flush=True)
                if i%10==0 or i==len(jobs):print(i,len(jobs),flush=True)
