"""Static balance and inversion-preserving delayed modes of alternating odd chains."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.optimize import least_squares,root

from search import OUT

mp.mp.dps=70
iv=mp.iv
iv.dps=55
FIRST={1:[.493429139],2:[.581994244,.949514751],3:[.444769236,1.07814028,1.38102286],
       4:[.49282663,.86456479,1.53305483,1.79462815]}


def charge(i):
    return -1 if abs(i)%2 else 1


def static_equations(x):
    m=len(x);centres=[-v for v in reversed(x)]+[0]+list(x)
    out=[];J=[]
    for i in range(1,m+1):
        field=0;row=[0 for _ in x]
        for j in range(-m,m+1):
            if i==j:continue
            r=x[i-1]-centres[j+m];d=1+r*r
            sign=charge(i)*charge(j)
            field+=sign*r/d**1.5
            h=sign*(1-2*r*r)/d**2.5
            row[i-1]+=h
            if j:row[abs(j)-1]-=h*(1 if j>0 else -1)
        out.append(field);J.append(row)
    return out,J


def find_geometry(m):
    rng=np.random.default_rng(4420+m)
    trials=[]
    if m in FIRST:trials.append(np.diff(np.r_[0.,FIRST[m]]))
    for k in range(90):
        gaps=rng.uniform(.24,.64,m)
        gaps[-1]=rng.uniform(.15,.4)
        if k%3==0:gaps[::2]*=1.15
        trials.append(gaps)
    def calc(g):
        f,j=static_equations(np.cumsum(g))
        return np.asarray(f),np.asarray(j)@np.tril(np.ones((m,m)))
    hit=None
    for g in trials:
        fitting=least_squares(lambda v:calc(v)[0],g,jac=lambda v:calc(v)[1],bounds=(.035,2.0),
                xtol=3e-14,ftol=3e-14,gtol=3e-14,max_nfev=220)
        if max(abs(fitting.fun))<2e-11 and min(fitting.x)>.04:
            hit=np.cumsum(fitting.x);break
    if hit is None:return dict(m=m,n=2*m+1,balance=False,starts=len(trials))
    z=mp.findroot(lambda *v:tuple(static_equations(v)[0]),tuple(mp.mpf(str(v)) for v in hit),tol=mp.mpf('1e-58'))
    z=list(z) if isinstance(z,mp.matrix) else [z]
    strings=[mp.nstr(q,62) for q in z]
    # Krawczyk interval in unscaled outer positions, with an approximate inverse
    # that is a fixed real matrix. The centre itself is a decimal rational.
    mids=[iv.mpf(v) for v in strings];eps=iv.mpf('1e-31')
    df=iv.mpf([-1,1])*eps
    box=[a+df for a in mids]
    F,_=static_equations(mids);_,J=static_equations(box)
    inv=np.linalg.inv(np.array(static_equations([float(v) for v in z])[1]))
    B=iv.matrix([[iv.mpf(str(inv[i,j])) for j in range(m)] for i in range(m)])
    Q=iv.eye(m)-B*iv.matrix(J)
    shifted=-B*iv.matrix(F)+Q*iv.matrix([df]*m)
    contraction=max(float(sum(abs(Q[i,j]) for j in range(m)).b) for i in range(m))
    ratio=max(float((abs(e)/eps).b) for e in shifted)
    assert max(ratio,contraction)<1
    return dict(n=2*m+1,m=m,balance=True,positions=strings,box_half_width='1e-31',
                contraction_upper=contraction,inclusion_ratio=ratio,
                minimum_gap=float(min(b-a for a,b in zip([0]+z,z))))


def matrix(positive,direction,z):
    x=np.asarray(positive,float);m=len(x)
    idx=np.arange(-m,m+1);centres=np.r_[-x[::-1],0.,x]
    d=np.abs(x[:,None]-centres)
    sig=np.array([[charge(i+1)*charge(j) for j in idx] for i in range(m)])
    sig[np.arange(m),m+1+np.arange(m)]=0
    w=sig/(1+d*d)**1.5
    h=w*(1-3*d*d/(1+d*d)) if direction=='axial' else w
    b=w*d if direction=='axial' else np.zeros_like(w)
    z=np.atleast_1d(z)[:,None,None]
    E=np.exp(-z*d)*(h-z*b)
    M=E[:,:,m+1:]-E[:,:,:m][:,:,::-1]
    M[:,np.arange(m),np.arange(m)]+=z[:,0,0,None]**2-np.sum(h,axis=1)
    return M


def roots_for(geo,direction):
    x=np.array(geo['positions'],float)
    def det(z):
        z=np.atleast_1d(z)
        return np.linalg.det(matrix(x,direction,z))/(1+abs(z))**(2*len(x))
    seeds=[complex(a,b) for a in np.linspace(.01,.9,7) for b in np.linspace(.05,3.2,30)]
    found=[]
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        for z0 in seeds:
            def F(v):
                d=det(complex(*v))[0]
                return [d.real,d.imag]
            v=root(F,[z0.real,z0.imag],tol=1e-11)
            z=complex(*v.x)
            if not v.success or z.real<1e-5 or z.real>8 or z.imag<-1e-6 or z.imag>9:continue
            if any(abs(z-o)<2e-5 for o in found):continue
            s=np.linalg.svd(matrix(x,direction,z)[0],compute_uv=False)[-1]
            if s<2e-9:found.append(z)
    found.sort(key=lambda z:-z.real)
    modes=[]
    for z in found:
        _,s,V=np.linalg.svd(matrix(x,direction,z)[0])
        v=V[-1].conj();v/=v[np.argmax(abs(v))]
        modes.append(dict(real=z.real,imag=z.imag,smallest=float(s[-1]),vector_re=v.real.tolist(),vector_im=v.imag.tolist()))
    return dict(n=geo['n'],m=geo['m'],direction=direction,modes=modes)


def controls():
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    F,J=static_equations([r])
    assert max(abs(v) for v in F)<2e-15
    z=.28+.74j
    h=lambda d:(1-2*d*d)/(1+d*d)**2.5
    w=lambda d:(1+d*d)**-1.5
    axial=z*z+h(r)-h(2*r)+(-h(2*r)+2*r*w(2*r)*z)*np.exp(-2*r*z)
    transverse=z*z+w(2*r)*(1-np.exp(-2*r*z))
    errors=[abs(matrix([r],label,z)[0,0,0]-val) for label,val in [('axial',axial),('transverse',transverse)]]
    # A separated two-coordinate analytic direction differentiates the static field.
    x=np.array([.44,1.1]);v=np.array([.13,-.25]);hstep=1e-6
    numerical=(np.array(static_equations(x+hstep*v)[0])-np.array(static_equations(x-hstep*v)[0]))/(2*hstep)
    err=float(np.max(abs(numerical-np.array(static_equations(x)[1])@v)))
    assert max(errors)<5e-15 and err<3e-10
    print(json.dumps(dict(controls='pass',exact_triple_static=max(abs(v) for v in F),
                          exact_triple_characteristic_errors=errors,static_jacobian_error=err)),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','balance','modes'])
    p.add_argument('--workers',type=int,default=4);p.add_argument('--outer',type=int,default=10)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    balance=OUT/f'chain-parity-balance-{args.outer}.jsonl'
    target=balance if args.mode=='balance' else OUT/f'chain-parity-modes-{args.outer}.jsonl'
    with ProcessPoolExecutor(max_workers=args.workers) as pool,target.open('w',buffering=1) as out:
        if args.mode=='balance':
            jobs=[pool.submit(find_geometry,m) for m in range(1,args.outer+1)]
        else:
            jobs=[pool.submit(roots_for,v,di) for line in balance.open() if (v:=json.loads(line))['balance']
                  for di in ['axial','transverse']]
        for i,f in enumerate(as_completed(jobs)):
            v=f.result();out.write(json.dumps(v)+'\n')
            print(i+1,len(jobs),v['n'],v.get('direction'),len(v.get('modes',[])),flush=True)


if __name__=='__main__':
    main()
