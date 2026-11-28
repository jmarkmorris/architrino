"""Rigidly precessing tilted populations at fixed radius on the laboratory sphere."""
import argparse
import ctypes
import json
from concurrent.futures import ProcessPoolExecutor,as_completed

import numpy as np
from scipy.optimize import least_squares
from search import OUT,PTR

LIB=ctypes.CDLL(str(OUT/'precess-sphere.dylib'))
I32=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
LIB.precess_eval.argtypes=[ctypes.c_int,PTR,PTR,ctypes.c_int,I32,ctypes.c_int,PTR]+[ctypes.c_double]*4+[PTR]*4


def rows(x,q,rep,t,R,k,l,b):
    def double(v):return np.ascontiguousarray(v,float)
    rep=np.ascontiguousarray(rep,np.int32);r=np.zeros((len(t),len(rep),3));a=np.zeros_like(r);f=np.zeros_like(r);d=np.zeros(3)
    st=LIB.precess_eval(len(x),double(x),double(q),len(rep),rep,len(t),double(t),R,k,l,b,r,a,f,d)
    if st:raise ArithmeticError(st)
    return r,a,f,d


def geom(m,kind,lat,twist):
    phi=np.arange(m)*2*np.pi/m
    def ring(u,p):return np.column_stack((np.sin(u)*np.cos(p),np.sin(u)*np.sin(p),np.full(m,np.cos(u))))
    alt=(-1.)**np.arange(m)
    if kind=='equator':return ring(np.pi/2,phi),alt,[0]
    if kind=='single':return ring(lat,phi),alt,[0]
    x=np.vstack((ring(lat,phi),ring(np.pi-lat,phi+twist*np.pi/m)))
    if kind=='two_uniform':q=np.r_[np.ones(m),-np.ones(m)]
    else:q=np.r_[alt,alt*(1 if kind=='two_alt_same' else -1)]
    return x,q,[0,m]


def eval_case(p,m,kind,sign,phases,full=False):
    # k and l are physical radius times precession and spin rate, respectively.
    R,total,mix,b=p[:4];k,l=total*mix,total*(1-mix)*sign
    lat=p[4] if kind!='equator' else np.pi/2;tw=p[5] if kind.startswith('two') else 0.
    xyz,q,rep=geom(m,kind,lat,tw)
    if full:rep=list(range(len(q)))
    r,a,f,d=rows(xyz,q,rep,phases,R,k,l,b)
    den=max(np.sqrt(np.mean(a*a)),1e-8)
    return r.ravel()/den,dict(R=R,k=k,l=l,tilt=b,latitude=lat,twist=tw,
           rms=float(np.sqrt(np.mean(r*r))/den),max=float(np.max(abs(r))/den),a_rms=den,
           min_gap=d[0],min_D=d[1],root_residual=d[2])


def controls():
    # No precession and a fixed diametric pair give an independently evaluable
    # one-dimensional lag. The rotating ring formula uses the exact lag root.
    from scipy.optimize import brentq
    x=np.array([[1.,0,0],[-1.,0,0]]);q=[1.,-1.]
    R=.72;l=.34
    d=brentq(lambda d:d-2*np.cos(l*d/2),0.,2.,xtol=1e-15)
    n=np.array([1+np.cos(l*d),-np.sin(l*d),0.]);v=l*np.array([-np.sin(l*d),-np.cos(l*d),0.])
    D=1-n@v/d
    f=-R*R*n/((1+(R*d)**2)**1.5*D)
    r,a,g,dd=rows(x,q,[0],[0.],R,0.,l,0.)
    err=np.max(abs(g[0,0]-f));ae=np.max(abs(a[0,0]-[-l*l,0,0]));assert err<2e-14 and ae<1e-15
    # Geometry control for two noncommuting axes: finite differencing the
    # actual rotation composition must recover the analytical acceleration.
    k=.21;L=-.32;b=.67;u=.38
    def f0(t):
        rot=lambda z:np.array([[np.cos(z),-np.sin(z),0],[np.sin(z),np.cos(z),0],[0,0,1]])
        by=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]])
        return rot(k*t)@by@rot(u+L*t)@x[0]
    _,a,_,_=rows(x,q,[0],[u],R,k,L,b)
    h=.0002;err2=np.max(abs((f0(h)-2*f0(0)+f0(-h))/h**2-a[0,0]));assert err2<2e-8
    print(json.dumps(dict(controls='pass',exact_rotating_pair_error=err,required_acceleration_error=ae,
                     noncommuting_axis_differentiation=err2)),flush=True)


def scan(m,kind,sign,seed,starts):
    rng=np.random.default_rng(seed);ph=2*np.pi*(np.arange(11)+.127)/11
    lower=[.08,.06,.11,.22];upper=[8.,.96,.89,1.53]
    if kind!='equator':lower.append(.20);upper.append(1.49 if kind.startswith('two') else 1.52)
    if kind.startswith('two'):lower.append(0.);upper.append(1.)
    lo,hi=np.array(lower),np.array(upper)
    retained=[]
    for j in range(starts):
        p=rng.uniform(lo,hi);p[0]=np.exp(rng.uniform(np.log(lo[0]),np.log(hi[0])))
        fit=least_squares(lambda t:eval_case(t,m,kind,sign,ph)[0],p,bounds=(lo,hi),max_nfev=160,
                        xtol=3e-11,ftol=3e-11,gtol=3e-11,x_scale='jac')
        rr,meta=eval_case(fit.x,m,kind,sign,2*np.pi*(np.arange(73)+.4737)/73,True)
        if not any(abs(meta['rms']-u['rms'])<1e-7 and np.linalg.norm(fit.x-np.array(u['parameters']))<.03 for u in retained):
            meta.update(parameters=fit.x.tolist(),distance_from_bounds=float(min(np.r_[fit.x-lo,hi-fit.x])),evaluations=fit.nfev)
            retained.append(meta)
    retained.sort(key=lambda x:x['rms'])
    return dict(m=m,kind=kind,sign=sign,starts=starts,seed=seed,best=retained[:3])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','scan']);p.add_argument('--workers',type=int,default=4);p.add_argument('--starts',type=int,default=12)
    a=p.parse_args();controls()
    if a.mode=='scan':
        jobs=[]
        for kind in ['equator','single','two_alt_same','two_alt_opposite','two_uniform']:
            for m in ([2,3,4,5,6,8,12] if kind=='two_uniform' else [2,4,6,8,12]):
                for sign in [-1,1]:jobs.append((m,kind,sign))
        out=OUT/f'precess-sphere-{a.starts}.jsonl'
        with ProcessPoolExecutor(max_workers=a.workers) as ex,out.open('w',buffering=1) as fh:
            fs=[ex.submit(scan,*j,733179+i,a.starts) for i,j in enumerate(jobs)]
            for i,f in enumerate(as_completed(fs)):
                r=f.result();fh.write(json.dumps(r)+'\n');print(i+1,len(fs),r['kind'],r['m'],r['best'][0]['rms'],flush=True)
