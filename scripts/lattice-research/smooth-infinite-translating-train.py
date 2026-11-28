"""A translating alternating train with no first site. Bloch coefficients use both retarded rays."""
import argparse
import json
from pathlib import Path

from flint import arb as A, acb as C, ctx
import numpy as np
from scipy.optimize import brentq,root

U=2
N=512


def f(d):return d/(1+d*d)**1.5

def df(d):return (1-2*d*d)/(1+d*d)**2.5


def axial(D):
    return f(D/(U-1))/(U-1)-f(D/(U+1))/(U+1)


def equilibrium(a):
    n=np.arange(1,N+1)
    return (-1.)**n @ axial(n*a)


def matrix(s,k,a,axis):
    n=np.arange(1,N+1)
    multiplier=np.exp(1j*k*n)
    terms=np.zeros(N,dtype=complex)
    for normal in (-1,1):
        b=U-normal;d=n*a/b;past=multiplier*np.exp(-d*s)
        if axis=='x':terms+=normal/b**2*((df(d)-s*f(d))*past-df(d))
        else:terms+=f(d)/(d*b)*(1-past)
    return s*s-((-1.)**n@terms)


def controls():
    assert abs(axial(3)-(3/10**1.5-1/(3*2**1.5)))<1e-15
    assert matrix(0,0,3,'x')==0 and matrix(0,0,3,'y')==0
    for axis in ('x','y'):
        s=.2+.4j;k=.8;a=2.1;direction=0 if axis=='x' else 1
        n=3;eps=1.e-5;S=lambda t: np.exp(s*t+1j*k*n).real
        # One real perturbation of the source at its own time and the receiver at zero.
        def signed_pair(e):
            def xj(t):
                x=np.array([n*a+U*t,0.]);x[direction]+=e*S(t);return x
            def vj(t):
                v=np.array([float(U),0]);v[direction]+=e*(s*np.exp(s*t+1j*k*n)).real;return v
            xi=np.zeros(2);xi[direction]=e
            result=np.zeros(2)
            for sigma in (-1,1):
                d=n*a/(U-sigma)
                h=brentq(lambda h: np.linalg.norm(xi-xj(-h))-h,d*.99,d*1.01,xtol=1e-14)
                vec=xi-xj(-h);u=vec/h
                result+=u*f(h)/abs(1-u@vj(-h))
            return result[direction]
        numeric=(signed_pair(eps)-signed_pair(-eps))/(2*eps)
        exact=0
        for normal in (-1,1):
            b=U-normal;d=n*a/b;past=np.exp(1j*k*n-d*s)
            exact+=normal/b**2*((df(d)-s*f(d))*past-df(d)) if axis=='x' else f(d)/(d*b)*(1-past)
        assert abs(exact.real-numeric)<1e-9,(axis,exact,numeric)
    print("Exact single-source acceleration, neutral translation and direct perturbed unsquared roots passed.")


def survey():
    a=brentq(equilibrium,.2,6)
    print('spacing',a,flush=True)
    all_modes=[]
    for axis in ['x','y']:
        for k in np.linspace(0,np.pi,49):
            found=[]
            for sig in [.002,.08,.25,.5]:
                for w in np.linspace(-1.5,1.5,11):
                    def fun(z):
                        if z[0]<-.003:return [100*z[0],100*z[1]]
                        val=matrix(z[0]+1j*z[1],k,a,axis)
                        return [val.real,val.imag]
                    ans=root(fun,[sig,w])
                    if ans.success and max(abs(np.array(fun(ans.x))))<1e-8 and ans.x[0]>1e-5 and all(np.linalg.norm(ans.x-v)>1e-4 for v in found):
                        found.append(ans.x)
            for val in found:all_modes.append([axis,float(k),*val.tolist()])
    return dict(spacing=a,modes=all_modes)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        res=survey();a.out.write_text(json.dumps(res,indent=2)+'\n');print(sorted(res['modes'],key=lambda v:-v[2])[:5])
