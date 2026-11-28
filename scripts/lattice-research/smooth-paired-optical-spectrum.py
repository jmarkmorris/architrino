"""Reciprocal continuation of the homogeneous FCC doublet optical characteristic."""
import argparse
import importlib.util
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import root
from scipy.special import gamma,kv,roots_legendre

loader=importlib.util.spec_from_file_location("spectral",Path(__file__).with_name("smooth-checkerboard-spectrum.py"))
spectral=importlib.util.module_from_spec(loader);loader.loader.exec_module(spectral)
q,w=roots_legendre(80)
angles=np.pi/4*(1+q);sines=np.sin(angles);weights=w*np.pi/4


@lru_cache(None)
def zeta(power):
    x=power/2;cut=.13
    short=math.pi**1.5/(4*(x-1.5))*cut**(x-1.5)-cut**x/x
    def integrand(t):
        q=np.arange(1,15)
        e=1+2*sum(np.exp(-4*t*q*q));o=2*sum(np.exp(-4*t*(q-.5)**2))
        # Avoid cancellation of theta-1 when the origin dominates.
        e0=2*sum(np.exp(-4*t*q*q))
        return t**(x-1)*(e0*(e*e+e+1)+o**3)
    return (short+quad(integrand,cut,3,epsabs=1e-14)[0]+quad(integrand,3,100,epsabs=1e-14)[0])/gamma(x)


def B(x):
    # x * integral_0^(pi/2) exp(-x sin(theta)) dtheta and its derivative.
    e=np.exp(-x[:,None]*sines)
    L=np.sum(e*weights,axis=1)
    return x*L, L-x*np.sum(e*(sines*weights),axis=1)


def asymptotic_coeff(omega,power):
    coeff=0.
    for n in range(1,power//2):
        l=power-2*n-1
        if l<1 or l%2==0:continue
        c=math.prod(range(1,2*n,2))**2
        coeff+=2*c*(math.comb(2*n+l-1,l)+2*n*math.comb(2*n+l,l))*omega**l
    return coeff


class Paired:
    def __init__(self,a,K=65,order=12):
        self.a=a;self.order=order
        m=math.ceil(K*a/math.pi)
        n,w=spectral.shells(m//2+1,False);k=2*n
        odd,wo=spectral.shells(m,True)
        n=np.r_[k,odd];w=np.r_[w,wo];k=math.pi/a*n;use=k<=K
        self.k,self.w=k[use],w[use]
        self.tail={}
        for p in range(4,order+1,2):
            full=(a/math.pi)**p*zeta(p)
            self.tail[p]=full-np.sum(self.w/self.k**p)
    def value(self,s):
        omega=-1j*s;k=self.k
        if abs(omega.real)>=k.min()*.995:raise ValueError("outside the first reciprocal threshold")
        a=k-omega;b=k+omega
        z0,z1=kv(0,a),kv(0,b)
        re=a*kv(1,a)+b*kv(1,b)+(omega/k)*(z1-z0)
        ba,bap=B(a);bb,bbp=B(b)
        im=(ba-bb)/k+bbp-bap
        tail=sum(asymptotic_coeff(omega,p)*v for p,v in self.tail.items())
        return s*s+(2*math.pi/3)/self.a**3*(np.sum(self.w*(re+1j*im))+1j*tail)
    def mode(self,guess):
        def fun(x):
            try:v=self.value(x[0]+1j*x[1])
            except ValueError:return [1e3,1e3]
            return [v.real,v.imag]
        sol=root(fun,guess,tol=2e-11);return sol.x,sol.success,max(abs(np.array(fun(sol.x))))


def main():
    p=argparse.ArgumentParser();p.add_argument("--control",action="store_true");p.add_argument("--a",type=float,nargs="+",default=[1,1.5,2])
    p.add_argument("--K",type=float,default=65);p.add_argument("--order",type=int,default=12);p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    if args.control:
        a=1.5;s=.45+.8j
        n,w=spectral.shells(90,False)
        use=np.rint(n*n).astype(int)%2==0;r=a*n[use];w=w[use]
        exact=s*s+2+2*np.sum(w*np.exp(-s*r)*((1+r*r)**-2.5-s*r/(3*(1+r*r)**1.5)))
        measured=Paired(a,args.K,args.order).value(s)
        assert abs(exact-measured)<3e-10,(exact,measured)
        out=dict(control="direct complete positive real-part complex shell sum",absoluteError=abs(exact-measured))
    else:
        out=[]
        for a in args.a:
            instrument=Paired(a,args.K,args.order)
            results=[]
            for guess in [[-.1,1.3],[.02,1.35],[-.28,.8],[-.3,.3],[.025,.8]]:
                z,ok,err=instrument.mode(guess)
                if ok and err<1e-7 and z[1]>1e-7 and not any(np.linalg.norm(z-np.array(x))<1e-5 for x in results):
                    results.append(z.tolist())
            row=dict(a=a,K=args.K,order=args.order,roots=results);print(row,flush=True);out.append(row)
    args.output.write_text(json.dumps(out,indent=2));print(out if args.control else "completed")


if __name__=="__main__":main()
