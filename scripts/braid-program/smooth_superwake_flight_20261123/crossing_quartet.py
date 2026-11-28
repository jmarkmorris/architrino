"""Piecewise-cubic collocation for a standing quartet with two disjoint crossings.

One scalar curve x on the unit phase circle determines the four positions
x(t), x(t+1/2), -x(t), -x(t+1/2) with polarities +,-,-,+.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve


class Spline:
    def __init__(self, vector):
        self.n = (len(vector)-1)//2
        self.x = vector[:self.n]
        self.v = vector[self.n:2*self.n]
        self.T = vector[-1]
        self.vector = vector

    def evaluate(self,t):
        n=self.n
        scaled=np.remainder(t,1.)*n
        idx=np.floor(scaled).astype(int)
        z=scaled-idx
        i=idx%n
        j=(i+1)%n
        ids=np.array([i,j,i+n,j+n])
        h=np.array([(1+2*z)*(1-z)**2,z*z*(3-2*z),z*(1-z)**2/n,z*z*(z-1)/n])
        d=np.array([6*n*z*(z-1),6*n*z*(1-z),(1-z)*(1-3*z),z*(3*z-2)])
        dd=np.array([6*n*n*(2*z-1),6*n*n*(1-2*z),n*(6*z-4),n*(6*z-2)])
        vals=self.vector[ids]
        return (h*vals).sum(axis=0),(d*vals).sum(axis=0),(dd*vals).sum(axis=0),ids,h,d,dd

    def residual(self,t,derivative=True):
        n=self.n;T=self.T
        x,v,dd,ids,h,d,h2=self.evaluate(t)
        rows=np.arange(len(t)); ii=[];jj=[];data=[]
        def add(indices,values):
            ii.append(np.broadcast_to(rows,indices.shape).ravel())
            jj.append(indices.ravel());data.append(values.ravel())
        res=dd/T**2
        dt=-2*res/T
        if derivative:add(ids,h2/T**2)
        for shift,geom,polarity in ((.5,1,-1),(0.,-1,-1),(.5,-1,1)):
            start=x-geom*self.evaluate(t+shift)[0]
            normal=np.sign(start)
            delay=abs(start)
            for _ in range(14):
                sx,sv,sa,si,sh,sd,_=self.evaluate(t+shift-delay/T)
                vv=geom*sv/T
                rr=x-geom*sx
                den=1-normal*vv
                if np.min(den)<.05:raise ValueError('subwake emitter needed')
                correction=(delay-normal*rr)/den
                delay-=correction
                if np.max(abs(correction))<4e-14:break
            else:raise ValueError('unresolved retardation')
            r2=1+rr*rr
            g=polarity/(r2*np.sqrt(r2))
            res=res-g*rr/den
            if derivative:
                acc=geom*sa/T**2
                hx=g*((1-3*rr*rr/r2)/den**2-rr*acc/den**3)
                hv=g*rr*normal/den**2
                add(ids,-hx*h)
                add(si,geom*(hx*sh-hv*sd/T))
                dt+=(hx*delay*vv+hv*(vv-delay*acc))/T
        res=np.r_[res,self.x[0]-self.x[n//2]]
        if not derivative:return res
        add(np.full((1,len(t)),2*n),dt.reshape(1,-1))
        ii.append(np.array([len(t)]*2));jj.append(np.array([0,n//2]));data.append(np.array([1.,-1.]))
        return res,coo_matrix((np.concatenate(data),(np.concatenate(ii),np.concatenate(jj))),shape=(len(t)+1,2*n+1)).tocsc()

    def prolong(self,n):
        t=np.arange(n)/n
        x,v,*_=self.evaluate(t)
        return np.r_[x,v,self.T]


def controls():
    # Every Hermite segment represents an arbitrary cubic exactly at every point.
    n=16
    t=np.arange(n)/n
    f=lambda t:1+2*t-3*t*t+4*t**3
    v=lambda t:2-6*t+12*t*t
    m=Spline(np.r_[f(t),v(t),3.])
    s=np.array([.03,.137,.51,.86])
    x,w,d,*_=m.evaluate(s)
    assert max(abs(x-f(s)))<2e-14 and max(abs(w-v(s)))<8e-14 and max(abs(d-(-6+24*s)))<3e-12
    x=-1.4+.041*np.cos(2*np.pi*t)+.018*np.sin(4*np.pi*t)
    v=-.041*2*np.pi*np.sin(2*np.pi*t)+.018*4*np.pi*np.cos(4*np.pi*t)
    a=np.r_[x,v,4.3];m=Spline(a);t=(np.arange(2*n)+.189)/(2*n)
    F,J=m.residual(t)
    for k in (0,4,13,18,23,32):
        delta=np.zeros(len(a));delta[k]=2e-7
        check=(Spline(a+delta).residual(t,False)-Spline(a-delta).residual(t,False))/(2*delta[k])
        assert np.max(abs(check-J[:,k].toarray().ravel()))<2e-7
    print('Exact local cubic and six independent differentiation checks passed',flush=True)


def seed(path,n):
    rows=[r for r in map(json.loads,path.read_text().splitlines()) if r['signs']=='+--+' and r['rows']]
    candidate=min((r['rows'][-1] for r in rows if r['rows'][-1]['crossing']),key=lambda v:v['relative_rms'])
    c=np.asarray(candidate['c'])
    mean=(c[2,0]+c[0,0])/2
    coef=(c[0,1::2]-1j*c[0,2::2])
    k=np.arange(1,len(coef)+1)
    def pos(t):
        return c[0,0]-mean+(np.exp(2j*np.pi*np.asarray(t)[...,None]*k)*coef).real.sum(axis=-1)
    grid=np.arange(101)/100
    diff=pos(grid)-pos(grid+.5)
    i=np.flatnonzero(diff[:-1]*diff[1:]<0)[0]
    phase=brentq(lambda z:pos(z)-pos(z+.5),grid[i],grid[i+1])
    t=np.arange(n)/n+phase
    v=(np.exp(2j*np.pi*t[:,None]*k)*coef*2j*np.pi*k).real.sum(axis=-1)
    return np.r_[pos(t),v,2*np.pi/candidate['w']]


def polish(vector):
    m=Spline(vector);n=m.n
    t=(np.arange(n)[:,None]+np.array([.5-.5/np.sqrt(3),.5+.5/np.sqrt(3)]))/n
    t=t.ravel()
    for _ in range(9):
        r,j=m.residual(t);err=max(abs(r))
        if err<max(5e-13,n*n*2e-15):break
        step=spsolve(j,-r)
        for lam in (1.,.5,.25,.125,.0625):
            trial=Spline(m.vector+lam*step)
            if max(abs(trial.residual(t,False)))<err:break
        else:raise ValueError('Newton line search')
        m=trial
    sample=(np.arange(17*n)+.27)/(17*n)
    defect=m.residual(sample,False)[:-1]
    x,v,dd,*_=m.evaluate(sample)
    sep=x-m.evaluate(sample+.5)[0]
    return m,dict(n=n,period=m.T,max_relative=float(max(abs(defect))/max(abs(dd/m.T**2))),
                  rms_relative=float(np.linalg.norm(defect)/np.linalg.norm(dd/m.T**2)),
                  collocation_max=float(max(abs(m.residual(t,False)))),range=[float(x.min()),float(x.max())],
                  speed=float(max(abs(v))/m.T),central_separation=float(-2*max(x)),
                  crossings=int(np.sum(np.signbit(sep)!=np.signbit(np.roll(sep,1)))))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--source',type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--nodes',type=int,nargs='+',default=[32,64,128,256,512,1024,2048])
    a=p.parse_args()
    if a.controls:controls()
    else:
        vector=seed(a.source,a.nodes[0])
        with a.out.open('x') as o:
            for n in a.nodes:
                m,rec=polish(Spline(vector).prolong(n))
                print(rec,flush=True)
                print(json.dumps(dict(**rec,vector=m.vector.tolist())),file=o,flush=True)
                vector=m.vector
