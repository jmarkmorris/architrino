"""Polish the crossing quartet in periodic acceleration coordinates.

Position and velocity are reconstructed by exact polynomial integration on
each panel. Two half-period crossing phases are fixed throughout.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.sparse.linalg import LinearOperator,gmres

from crossing_quartet import Spline

nodes=(np.polynomial.legendre.leggauss(4)[0]+1)/2
interp=np.linalg.inv(np.vander(nodes,4,increasing=True))
d=np.arange(4)


class Integrated:
    def __init__(self,vals):
        self.n=n=len(vals)//4
        self.h=h=1/n
        self.g=np.asarray(vals).reshape(n,4)@interp.T
        self.mean=np.mean(np.sum(self.g/(d+1),axis=1))
        self.g[:,0]-=self.mean
        increments=h*np.sum(self.g/(d+1),axis=1)
        v=np.r_[0.,np.cumsum(increments[:-1])]
        xquad=h*h*np.sum(self.g/((d+1)*(d+2)),axis=1)
        v-=np.mean(v+xquad/h)
        x=np.r_[0.,np.cumsum((h*v+xquad)[:-1])]
        x-=np.mean(x+h*v/2+h*h*np.sum(self.g/((d+1)*(d+2)*(d+3)),axis=1))-self.mean
        self.base_x=x;self.base_v=v

    def at(self,t):
        phase=np.asarray(t)
        u=np.remainder(phase,1.)*self.n
        i=np.floor(u).astype(int)%self.n
        z=u-np.floor(u)
        poly=self.g[i]*z[...,None]**d
        vz=self.h*z
        acc=np.sum(poly,axis=-1)
        v=self.base_v[i]+vz*np.sum(poly/(d+1),axis=-1)
        x=self.base_x[i]+vz*self.base_v[i]+vz*vz*np.sum(poly/((d+1)*(d+2)),axis=-1)
        return x,v,acc


class Residual:
    def __init__(self,vals,t):
        self.curve=m=Integrated(vals[:-1]);self.t=t
        self.T=T=vals[-1]
        x,v,acc=m.at(t)
        self.res=acc.copy();self.rows=[]
        self.dt=np.zeros(len(t))
        for shift,geom,pol in ((.5,1,-1),(0.,-1,-1),(.5,-1,1)):
            normal=np.sign(x-geom*m.at(t+shift)[0])
            age=abs(x-geom*m.at(t+shift)[0])
            for _ in range(12):
                phase=t+shift-age/T
                sx,sv,sa=m.at(phase)
                r=x-geom*sx;vel=geom*sv/T;den=1-normal*vel
                delta=(age-normal*r)/den
                if min(den)<.8:raise ArithmeticError('source speed bound')
                if max(abs(delta))<8e-15:break
                age-=delta
            else:raise ArithmeticError('source age')
            rho=pol/(1+r*r)**1.5
            A=rho*r/den
            hx=rho*((1-3*r*r/(1+r*r))/den**2-r*(geom*sa/T**2)/den**3)
            hv=rho*r*normal/den**2
            self.rows.append((phase,geom,hx,hv))
            self.res-=T*T*A
            self.dt+=T*(hx*age*vel+hv*(vel-age*geom*sa/T**2)-2*A)
        self.res=np.r_[self.res,m.at(0)[0]-m.at(.5)[0]]

    def derivative(self,v):
        m=Integrated(v[:-1])
        x,_,acc=m.at(self.t);T=self.T
        w=acc+self.dt*v[-1]
        for phase,geom,hx,hv in self.rows:
            dx,dv,_=m.at(phase)
            w-=T*T*(hx*(x-geom*dx)+hv*geom*dv/T)
        return np.r_[w,m.at(0)[0]-m.at(.5)[0]]


def controls():
    # Exact mean-free piecewise constant acceleration with known position.
    t=np.arange(16)/16
    m=Integrated(np.repeat(1+np.where(t<.5,2.,-2.),4))
    z=np.array([0.,.125,.375,.5,.875])
    w=np.where(z<=.5,-.5+2*z,.5-2*(z-.5))
    x=np.where(z<=.5,1-.5*z+z*z,1+.5*(z-.5)-(z-.5)**2)
    assert np.max(abs(m.at(z)[1]-w))<4e-14 and np.max(abs(m.at(z)[0]-x))<4e-14
    n=16;t=((np.arange(n)[:,None]+nodes)/n).ravel()
    a=np.r_[-1.29+.4*np.sin(2*np.pi*t),4.1]
    v=np.r_[np.cos(4*np.pi*t)+.1,.14]
    rr=Residual(a,t)
    want=(Residual(a+1e-6*v,t).res-Residual(a-1e-6*v,t).res)/2e-6
    assert max(abs(want-rr.derivative(v)))<2e-7
    print('Exact integrated periodic acceleration and full delayed derivative controls passed',flush=True)


def solve(source,out,panels):
    rec=json.loads(source.read_text().splitlines()[-1]);s=Spline(np.array(rec['vector']))
    T=s.T
    old=None
    with out.open('x') as file:
        for n in panels:
            t=((np.arange(n)[:,None]+nodes)/n).ravel()
            if old is None:
                x,_,acc,*_=s.evaluate(t);y=np.r_[acc+x.mean(),T]
            else:y=np.r_[old.at(t)[2]+old.mean,T]
            for it in range(8):
                rr=Residual(y,t);err=np.max(abs(rr.res))
                if err<3e-13:break
                op=LinearOperator((len(y),len(y)),matvec=rr.derivative,dtype=float)
                step,fail=gmres(op,-rr.res,rtol=1e-9,atol=2e-14,restart=55,maxiter=4)
                if fail and err>2e-11:raise ArithmeticError(('linear solve',fail,err))
                y+=step
            old=Integrated(y[:-1]);T=y[-1]
            grid=(np.arange(40*n)+.193)/(40*n);audit=Residual(y,grid).res
            result=dict(n=n,period=T,residual_sample_max=float(np.max(abs(audit))),residual_sample_rms=float(np.sqrt(np.mean(audit**2))),values=y.tolist())
            print(n,T,err,result['residual_sample_max'],result['residual_sample_rms'],flush=True)
            print(json.dumps(result),file=file,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--source',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--panels',nargs='+',type=int,default=[32,64,128,256,512,1024])
    a=p.parse_args()
    if a.controls:controls()
    else:solve(a.source,a.out,a.panels)
