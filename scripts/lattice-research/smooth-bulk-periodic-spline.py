"""Piecewise acceleration collocation with the common contact fixed at phase zero."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq,root

loader=importlib.util.spec_from_file_location("bulk",Path(__file__).with_name("smooth-bulk-periodic-collocation.py"))
bulk=importlib.util.module_from_spec(loader);loader.loader.exec_module(bulk)


class Spline(bulk.Periodic):
    def __init__(self,a,count,n,kmax,split,m,old=None,adaptive=False):
        super().__init__(a,1,n,kmax,split,m)
        if adaptive and old is not None:
            x=np.rint(np.array(old["knots"])*n/(2*np.pi)).astype(int)
            self.rows=list(x[:-1])
            ranked=sorted(old["peaks"],key=lambda p:-p[1])
            for angle,value in ranked:
                i=round(angle*n/(2*np.pi))
                if i not in self.rows and 0<i<n//2:self.rows.append(i)
                if len(self.rows)>=count:break
            self.rows=np.array(sorted(self.rows))
        else:self.rows=np.rint(np.linspace(0,n//2,count+1)[:-1]).astype(int)
        self.xs=np.r_[self.theta[self.rows],np.pi];self.count=len(self.rows)
        basis=np.eye(self.count);values=np.vstack([basis,-basis[0]])
        Q=CubicSpline(self.xs,values,axis=0);F=Q.antiderivative();H=F.antiderivative()
        self.rule=H(np.pi)-.5*np.pi*F(np.pi)
        self.pivot=np.argmax(abs(self.rule));self.free=np.delete(np.arange(self.count),self.pivot)
    def coeff(self,v):
        q=np.empty(self.count);q[self.free]=v[:-1];q[self.pivot]=-np.sum(q[self.free]*self.rule[self.free])/self.rule[self.pivot]
        Q=CubicSpline(self.xs,np.r_[q,-q[0]]);F=Q.antiderivative();H=F.antiderivative()
        return (Q,F,H,-.5*F(np.pi)),None,float(v[-1])
    def series(self,arg,pack,unused=None):
        Q,F,H,v0=pack;theta=np.remainder(arg,2*np.pi);sgn=np.where(theta<np.pi,1.,-1.);theta=np.remainder(theta,np.pi)
        return sgn*(H(theta)+v0*theta),sgn*(F(theta)+v0)
    def residual(self,v,full=False):
        pack,_,w=self.coeff(v);Q=pack[0]
        val=w*w*np.where(self.theta<np.pi,1.,-1.)*Q(np.remainder(self.theta,np.pi))-self.acceleration(v)
        return val if full else val[self.rows]
    def seed(self,old):
        if "q" in old:
            Q=CubicSpline(old["knots"],old["q"]);return np.r_[Q(self.xs[:-1])[self.free],old["frequency"]]
        v=np.array(old["coefficients"]);M=len(v)//2;c=v[:M];s=np.r_[0,v[M:-1]];h=np.arange(1,2*M,2)
        def wave(x,c,s):return np.sum(np.cos(h*x[...,None])*c+np.sin(h*x[...,None])*s,axis=-1)
        xx=np.linspace(0,2*np.pi,100);vv=wave(xx,c,s);j=np.where((vv[:-1]<=0)&(vv[1:]>0))[0][0]
        zero=brentq(lambda t:wave(np.array(t),c,s),xx[j],xx[j+1])
        return np.r_[wave(zero+self.xs[:-1],-h*h*c,-h*h*s)[self.free],v[-1]]


def main():
    p=argparse.ArgumentParser();p.add_argument("--a",type=float,default=2.);p.add_argument("--count",type=int,default=16)
    p.add_argument("--n",type=int,default=192);p.add_argument("--kmax",type=float,default=24);p.add_argument("--split",type=float,default=1.2)
    p.add_argument("--m",type=int,default=5);p.add_argument("--guess",type=Path);p.add_argument("--output",type=Path,required=True)
    p.add_argument("--adaptive",action="store_true");p.add_argument("--control",action="store_true");args=p.parse_args()
    old=json.loads(args.guess.read_text()) if args.guess else None
    model=Spline(args.a,args.count,args.n,args.kmax,args.split,args.m,old,args.adaptive)
    if args.control:
        # q(theta)=-sin(theta), with y=sin(theta) and compatible joins.
        val=-np.sin(model.xs[:-1]);v=np.r_[val[model.free],1.];z,d=model.series(model.theta,*model.coeff(v)[:2])
        assert np.max(abs(z-np.sin(model.theta)))<1e-5 and np.max(abs(d-np.cos(model.theta)))<1e-5
        out=dict(control="contact-aligned twice integrated sinusoidal acceleration")
    else:
        guess=model.seed(old);print("initial residual",np.max(abs(model.residual(guess))),flush=True)
        sol=root(model.residual,guess,tol=1e-10);v=sol.x
        full=model.residual(v,True);pack,_,w=model.coeff(v);y,yp=model.series(model.theta,pack)
        peaks=[]
        for lo,hi in zip(np.r_[model.rows,args.n//2][:-1],np.r_[model.rows,args.n//2][1:]):
            i=lo+np.argmax(abs(full[lo:hi+1]));peaks.append([model.theta[i],abs(full[i])])
        out=dict(a=args.a,count=model.count,n=args.n,kmax=args.kmax,split=args.split,m=args.m,knots=model.xs.tolist(),q=pack[0](model.xs).tolist(),
                 frequency=w,period=2*np.pi/w,amplitude=max(abs(y)),peakSpeed=w*max(abs(yp)),peaks=peaks,
                 selectedDefect=max(abs(full[model.rows])),sampledDefect=max(abs(full)),rmsDefect=np.sqrt(np.mean(full*full)),success=bool(sol.success))
    print({k:value for k,value in out.items() if k not in ("peaks","knots","q")},flush=True)
    args.output.write_text(json.dumps(out,indent=2))


if __name__=="__main__":main()
