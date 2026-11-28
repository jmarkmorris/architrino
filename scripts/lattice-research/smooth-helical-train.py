"""Numerical rigid screw waves of the all-ahead, alternating translating train."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import root

U=2.
def residual(z,r,nmax):
    a,k,w=z
    n=np.arange(1,nmax+1);L=n*a;signs=(-1.)**n
    total=np.zeros(3)
    for sign in (-1,1):
        d=L/(U-sign)
        for _ in range(12):
            phase=k*n-w*d;c,s=np.cos(phase),np.sin(phase)
            dx=U*d-L;h=np.sqrt(dx*dx+2*r*r*(1-c));J=1-(U*dx-r*r*w*s)/h
            # v_emit=(-r*w*sin,r*w*cos) and chord=(r(1-c),-r*s).
            update=(h-d)/J;d=d+update
            if np.max(abs(update)/d)<2e-15:break
        assert np.max(abs(h-d)/d)<2e-13 and min(-sign*J)>.1
        scale=signs/((1+d*d)**1.5*abs(J))
        ref=L/(U-sign)
        total[0]+=np.sum(scale*dx - signs*sign*ref/((U-sign)*(1+ref*ref)**1.5))
        total[1]+=np.sum(scale*(1-c));total[2]-=np.sum(scale*s)
    # Complete affine sum by an alternating-pair extrapolation at large N.
    def affine(N):
        nn=np.arange(1,N+1)*a
        def f(x):return x/(1+x*x)**1.5
        return np.sum((-1.)**np.arange(1,N+1)*(f(nn)-f(nn/3)/3))
    total[0]+=(4*affine(1024)-affine(512))/3
    total[1]+=w*w
    return total


def controls():
    z=[2.94627147879715,1.36,.27]
    R=residual(z,0,1024)
    n=np.arange(1,1025);h=0j
    for sig in (-1,1):
        b=U-sig;d=n*z[0]/b
        h+=np.sum((-1.)**n/(b*(1+d*d)**1.5)*(1-np.exp(1j*n*z[1]-1j*z[2]*d)))
    h+=z[2]**2
    assert np.max(abs(R[1:]-[h.real,h.imag]))<2e-14
    # Single prescribed source, finite transverse radius. Check the actual worldline
    # velocity against the independent differential of the chord length in age.
    r=.4;k=1.1;w=-.5;d=1.4;a=2.8
    def distance(d):
        ang=k-w*d
        return np.linalg.norm(np.array([U*d-a,r,0])-r*np.array([0,np.cos(ang),np.sin(ang)]))
    q=k-w*d
    assert abs((distance(d+1e-6)-distance(d-1e-6))/2e-6-(U*(U*d-a)-r*r*w*np.sin(q))/distance(d))<1e-10
    print('Zero-radius Cartesian Bloch response and independent derivative of the helical emitting chord passed.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    args=p.parse_args()
    if args.controls:controls()
    else:
        rec=[]
        for N in [256,1024,4096]:
            guess=[2.94627,2.48,-.558]
            for r in [0,.05,.1,.2,.3,.4,.5,.6,.7,.8]:
                try:
                    sol=root(lambda z:residual(z,r,N),guess,tol=3e-11)
                    if not sol.success:break
                    err=residual(sol.x,r,N)
                    if max(abs(err))>1e-10:break
                except (AssertionError, FloatingPointError):break
                rec.append(dict(n=N,r=r,a=sol.x[0],k=sol.x[1],w=sol.x[2],residual=max(abs(err))))
                guess=sol.x
        args.out.write_text(json.dumps(rec,indent=2)+'\n');print([v for v in rec if v['n']==4096])
