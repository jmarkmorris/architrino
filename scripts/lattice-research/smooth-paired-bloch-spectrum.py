"""Direct right-half-plane Bloch characteristics of exact neutral FCC doublets."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import root


def shell_tensors(R,q):
    j=np.arange(-R,R+1)
    u=j[:,None]**2+j[None,:]**2
    counts=np.bincount(u.ravel(),minlength=R*R+1)
    shell=np.zeros(R*R+1)
    xx=np.zeros_like(shell)
    for x in range(R+1):
        yy=np.arange(x%2,R*R-x*x+1,2)
        n=x*x+yy
        mult=(1 if x==0 else 2)*np.cos(q*x)*counts[yy]
        shell[n]+=mult
        xx[n]+=mult*x*x
    n=np.arange(1,R*R+1)
    use=(np.abs(shell[n])+np.abs(xx[n]))>0
    n=n[use]
    return n,shell[n],xx[n]


def characteristic(a,tensors,pol):
    n,count,xx=tensors
    r=a*np.sqrt(n); g=(1+r*r)**-1.5
    rr=a*a*(xx if pol=='x' else (n*count-xx)/2)
    A=2*g*(count-3*rr/(1+r*r)); B=2*g*rr/r
    def calc(s):
        E=np.exp(-s*r)
        return (s*s+2+np.dot(E,A-s*B),
                2*s+np.dot(E,(s*r-1)*B-r*A))
    return calc


def find(fun,guess):
    w=complex(*guess)
    for _ in range(32):
        if not (.02<w.real<4 and .15<w.imag<8):return
        d,dp=fun(w)
        if abs(d)<2e-10:return w
        if abs(dp)<1e-12:return
        w-=d/dp


def run():
    p=argparse.ArgumentParser();p.add_argument('--control',action='store_true')
    p.add_argument('--R',type=int,default=75);p.add_argument('--a',nargs='+',type=float,default=[1.,1.5,2.,2.25,3.])
    p.add_argument('--nq',type=int,default=8);p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    if args.control:
        # Compare tensor shells against every member of a seven-radius ball,
        # using oblique complex s and nontrivial q so both polarizations matter.
        a=1.2;R=7;q=.71;s=.43+1.36j;rows=[]
        for x in range(-R,R+1):
            for y in range(-R,R+1):
                for z in range(-R,R+1):
                    n=x*x+y*y+z*z
                    if n==0 or n>R*R or (x+y+z)%2:continue
                    r=a*np.sqrt(n);g=(1+r*r)**-1.5
                    rows.append([2*np.exp(-s*r+1j*q*x)*g*(1-(a*b)**2*(3/(1+r*r)+s/r)) for b in (x,y)])
        wanted=s*s+2+np.sum(rows,axis=0)
        got=np.array([characteristic(a,shell_tensors(R,q),pol)(s)[0] for pol in ('x','y')])
        assert max(abs(wanted-got))<1e-13
        out=dict(control='all Cartesian FCC members against radial tensor contraction',maximumError=max(abs(got-wanted)))
    else:
        out=[]
        for j in range(args.nq+1):
            q=j*np.pi/args.nq;tensors=shell_tensors(args.R,q)
            for a in args.a:
                for pol in ('x','y'):
                    fun=characteristic(a,tensors,pol);hits=[]
                    for re in (.08,.17,.27,.42):
                        for im in (.65,1.05,1.4,1.65,2.,2.4,3.,3.6,4.4):
                            w=find(fun,(re,im))
                            if w and w.real*a*args.R>12 and all(abs(w-z)>1e-5 for z in hits):hits.append(w)
                    if hits:
                        row=dict(a=a,q_over_pi=j/args.nq,polarization=pol,roots=[[w.real,w.imag] for w in hits])
                        print(row,flush=True);out.append(row)
    args.output.write_text(json.dumps(out,indent=2))
if __name__=='__main__':run()
