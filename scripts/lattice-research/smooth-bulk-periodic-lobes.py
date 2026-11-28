"""Contact-aligned half-cycle collocation for the infinite collective breathing candidate."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import chebder,chebval
from scipy.optimize import brentq,root

loader=importlib.util.spec_from_file_location("profile",Path(__file__).with_name("smooth-bulk-periodic-collocation.py"))
periodic=importlib.util.module_from_spec(loader);loader.loader.exec_module(periodic)


class Lobe(periodic.Periodic):
    def __init__(self,a,p,n,kmax,split,m):
        super().__init__(a,1,n,kmax,split,m);self.p=p
        # P(1)=P(-1) and P'(1)=P'(-1) enforce C2 matching across antiphase lobes.
        self.indices=np.r_[0,np.arange(3,p+1)]
        grid=.5*(1-np.cos(np.pi*np.arange(p)/(p-1)))*(n//2)
        self.rows=np.rint(grid).astype(int)
        # The two opposite endpoints of the half cycle impose the same equation.
        self.rows[-1]=n//2-1
        if len(np.unique(self.rows))<p or self.rows[-1]==self.rows[-2]:
            self.rows=np.rint(.5*(1-np.cos(np.pi*(np.arange(p)+.5)/p))*(n//2-1)).astype(int)
        if len(np.unique(self.rows))<p:
            self.rows=np.rint(np.linspace(0,n//2-1,p)).astype(int)
    def coeff(self,v):
        c=np.zeros(self.p+1);c[self.indices]=v[:-1]
        odd=np.arange(3,self.p+1,2);even=np.arange(4,self.p+1,2)
        c[1]=-np.sum(c[odd]);c[2]=-np.sum(c[even]*even**2/4)
        return c,chebder(c),float(v[-1])
    def series(self,arg,c,dc):
        theta=np.remainder(arg,2*np.pi);sgn=np.where(theta<np.pi,1.,-1.)
        theta=np.remainder(theta,np.pi);x=2*theta/np.pi-1
        y=chebval(x,c);s=np.sin(theta);co=np.cos(theta)
        return sgn*s*y,sgn*(co*y+s*(2/np.pi)*chebval(x,dc))
    def second(self,v):
        c,dc,w=self.coeff(v);theta=np.remainder(self.theta,np.pi)
        sgn=np.where(self.theta<np.pi,1.,-1.);x=2*theta/np.pi-1;s=np.sin(theta);co=np.cos(theta)
        return w*w*sgn*(-s*chebval(x,c)+4/np.pi*co*chebval(x,dc)+s*(2/np.pi)**2*chebval(x,chebder(dc)))
    def residual(self,v,full=False):
        val=self.second(v)-self.acceleration(v)
        return val if full else val[self.rows]
    def seed(self,data):
        if "lobe" in data:
            oldp=data["degree"];old=np.r_[0,np.arange(3,oldp+1)]
            c=np.zeros(len(self.indices));c[:min(len(c),len(old))]=data["lobe"][:min(len(c),len(old))]
            return np.r_[c,data["frequency"]]
        values=np.array(data["coefficients"]);degree=len(values)//2;h=np.arange(1,2*degree,2)
        cs=values[:degree];ss=np.r_[0,values[degree:-1]]
        def y(theta):return np.sum(cs*np.cos(h*theta[...,None])+ss*np.sin(h*theta[...,None]),axis=-1)
        xx=np.linspace(0,2*np.pi,200);idx=np.where((y(xx[:-1])<=0)&(y(xx[1:])>0))[0][0]
        t0=brentq(lambda t:y(np.array(t)),xx[idx],xx[idx+1])
        q=np.linspace(.03,np.pi-.03,3*self.p)
        columns=[]
        for j in range(len(self.indices)):
            v=np.zeros(self.p);v[j]=1
            columns.append(self.series(q,*self.coeff(v)[:2])[0])
        coeff=np.linalg.lstsq(np.array(columns).T,y(t0+q),rcond=None)[0]
        return np.r_[coeff,values[-1]]


def main():
    p=argparse.ArgumentParser();p.add_argument("--control",action="store_true");p.add_argument("--a",type=float,default=2.)
    p.add_argument("--degree",type=int,default=12);p.add_argument("--n",type=int,default=192);p.add_argument("--kmax",type=float,default=23)
    p.add_argument("--split",type=float,default=1.2);p.add_argument("--m",type=int,default=5);p.add_argument("--guess",type=Path)
    p.add_argument("--output",type=Path,required=True);args=p.parse_args()
    model=Lobe(args.a,args.degree,args.n,args.kmax,args.split,args.m)
    if args.control:
        v=np.zeros(args.degree);v[0]=.2;v[-1]=1.4;c,dc,_=model.coeff(v);y,yp=model.series(model.theta,c,dc)
        assert max(abs(y-.2*np.sin(model.theta)))<2e-15 and max(abs(yp-.2*np.cos(model.theta)))<2e-15
        assert max(abs(model.second(v)+1.4**2*y))<3e-15
        out=dict(control="contact-aligned pure sine with both derivatives")
    else:
        guess=model.seed(json.loads(args.guess.read_text()));print("initial residual",max(abs(model.residual(guess))),flush=True)
        sol=root(model.residual,guess,tol=2e-10);v=sol.x
        full=model.residual(v,True);c,dc,w=model.coeff(v);yy,vv=model.series(model.theta,c,dc)
        out=dict(a=args.a,degree=args.degree,n=args.n,kmax=args.kmax,split=args.split,m=args.m,
                 lobe=v[:-1].tolist(),frequency=w,period=2*np.pi/w,amplitude=max(abs(yy)),peakSpeed=w*max(abs(vv)),
                 selectedDefect=max(abs(full[model.rows])),sampledDefect=max(abs(full)),rmsDefect=np.sqrt(np.mean(full**2)),success=bool(sol.success))
    print(out,flush=True);args.output.write_text(json.dumps(out,indent=2))


if __name__=="__main__":main()
