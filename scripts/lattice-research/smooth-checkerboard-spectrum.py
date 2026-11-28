"""Gaussian subordination and reciprocal sums for the infinite staggered cubic mode."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.special import k1, roots_legendre
from scipy.optimize import brentq
from scipy.signal import fftconvolve


def shells(limit, odd):
    n = np.arange(-limit, limit+1)
    if odd:
        n = n[n%2 != 0]
    one=np.bincount(n*n,minlength=limit*limit+1)
    three = np.rint(fftconvolve(fftconvolve(one,one),one)).astype(np.int64)
    q=np.arange(len(three))
    mask=(q>0)&(q<=limit*limit)&(three>0)
    return np.sqrt(q[mask]),three[mask]


def static_alias(a, odd, cutoff=65, lattice="simple"):
    factor=(math.pi if odd and lattice=="simple" else 2*math.pi)/a
    maxn=max(4,math.ceil(cutoff/factor))
    n,w=shells(maxn,odd and lattice=="simple")
    if lattice=="body":
        use=(np.rint(n*n).astype(np.int64)%2==int(odd));n,w=n[use],2*w[use]
    k=n*factor
    return (4*math.pi/(3*a**3))*np.sum(w*k*k1(k))


def theta_kernel(x,lattice="simple"):
    values=np.asarray(x)
    out=np.empty_like(values)
    small=values<math.pi
    for reciprocal, mask in ((True,small),(False,~small)):
        if not np.any(mask):
            continue
        y=math.pi**2/values[mask] if reciprocal else values[mask]
        theta=np.ones_like(y)
        moment=np.zeros_like(y)
        for n in range(1,6):
            g=2*np.exp(-n*n*y)
            theta+=g
            moment+=n*n*g
        if reciprocal:
            out[mask]=(y/math.pi)**1.5*2*y*moment*theta**2
        else:
            out[mask]=theta**2*(theta-2*y*moment)
        if lattice=="body":
            if reciprocal:
                even=np.ones_like(y);odd=np.zeros_like(y);me=np.zeros_like(y);mo=np.zeros_like(y)
                for n in range(1,6):
                    term=2*np.exp(-n*n*y)
                    if n%2:odd+=term;mo+=n*n*term
                    else:even+=term;me+=n*n*term
                out[mask]=4*(y/math.pi)**1.5*y*(me*(even*even+odd*odd)+2*mo*even*odd)
            else:
                half=np.zeros_like(y);mh=np.zeros_like(y)
                for n in range(6):
                    q=(n+.5)**2
                    term=2*np.exp(-q*y);half+=term;mh+=q*term
                out[mask]+=half*half*(half-2*y*mh)
    return out


class Spectrum:
    def __init__(self, a, order=96, lattice="simple"):
        self.a=a
        self.hold=static_alias(a,True,lattice=lattice)
        self.szero=static_alias(a,False,lattice=lattice)
        base,quadrature=roots_legendre(max(8,order//3))
        edges=sorted(set(v for v in [0, .5/a, 1/a, 2/a, .5, 1, 2, 4, 7, 10] if v<=10))
        qz=np.concatenate([(l+r)/2+(r-l)/2*base for l,r in zip(edges,edges[1:])])
        wz=np.concatenate([(r-l)/2*quadrature for l,r in zip(edges,edges[1:])])
        z=qz**2
        wz*=4/math.sqrt(math.pi)*z*np.exp(-z)
        nodes,weights=roots_legendre(2*order)
        angle=(math.pi/4)*(nodes+1)
        self.u=np.tan(angle)
        self.wu=(math.pi/4)*weights*(1+self.u**2)
        x=a*a*z[:,None]
        self.factor=self.wu*np.sum(wz[:,None]*(theta_kernel(x+a*a/(4*self.u**2),lattice)-theta_kernel(x,lattice)),axis=0)
    def delta(self,s):
        return 2*s/math.sqrt(math.pi)*np.sum(self.factor*np.exp(-(s*self.u)**2))
    def value(self,s):
        return self.hold-self.szero-s*s-self.delta(s)
    def positive(self):
        return brentq(self.value,0,math.sqrt(self.hold),xtol=1e-100,rtol=2e-14)


def shell_symbol(a,s,unit,limit,lattice="simple"):
    n,w=shells(limit,False)
    if lattice=="body":
        m,wm=shells(2*limit,True);n=np.r_[n,m/2];w=np.r_[w,wm]
    r=a*n
    h=(1+r*r)**-2.5
    f=r/(1+r*r)**1.5
    return unit-1-s*s+np.sum(w*np.exp(-s*r)*(-h+s*f/3))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--control",action="store_true")
    p.add_argument("--lattice",choices=["simple","body"],default="simple")
    p.add_argument("--spacings",type=float,nargs="+",default=[.25,.5,1,2,4])
    p.add_argument("--order",type=int,default=96)
    p.add_argument("--output",type=Path,required=True)
    opt=p.parse_args()
    if opt.control:
        xs=np.array([.25,2.,math.pi,6.,20.])
        n=np.arange(-26,27)
        q=np.sum(np.square(np.array(np.meshgrid(n,n,n))),axis=0)
        reference=np.array([np.sum((1-2*x*q/3)*np.exp(-x*q)) for x in xs])
        np.testing.assert_allclose(theta_kernel(xs),reference,rtol=1e-12,atol=1e-14)
        if opt.lattice=="body":
            qshift=np.sum(np.square(np.array(np.meshgrid(n+.5,n+.5,n+.5))),axis=0)
            shift=np.array([np.sum((1-2*x*qshift/3)*np.exp(-x*qshift)) for x in xs])
            np.testing.assert_allclose(theta_kernel(xs,"body"),reference+shift,rtol=3e-12,atol=1e-14)
        r,w=shells(4,False)
        assert list(w[:4])==[6,12,8,6]
        r,w=shells(4,True)
        assert list(w[:2])==[8,24]
        out={"control":"direct 53^3 Gaussian divergence sums, exact first four cubic shells","theta":reference.tolist()}
    else:
        out=[]
        for a in opt.spacings:
            spec=Spectrum(a,opt.order,opt.lattice)
            s=spec.positive()
            row=dict(a=a,lattice=opt.lattice,lambdaPositive=s,heldStiffness=spec.hold-1,limitingF=spec.hold-spec.szero,order=opt.order)
            if 32/(s*a)<(650 if opt.lattice=="simple" else 310):
                limit=math.ceil(32/(s*a))
                row["realShellCutoff"]=limit
                row["realShellResidual"]=shell_symbol(a,s,spec.hold,limit,opt.lattice)
            print(row,flush=True)
            out.append(row)
    opt.output.write_text(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
