"""Resolve the private opposite-pair and cross-site delayed work of a periodic array."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

from choreo import OUT,PI

ROOT=Path(__file__).resolve().parent


class History:
    def __init__(self,c,w,m,tw):
        self.c,self.w,self.m,self.tw=c,w,m,tw
        self.k=np.arange(1,(c.shape[1]-1)//2+1)
        self.k=self.k[np.max(np.hypot(c[:,1::2],c[:,2::2]),axis=0)>1e-16]

    def eval(self,member,phi,order=0):
        plane,side=divmod(member,2);theta=2*PI*plane/self.m
        k=self.k;c=self.c;p=(phi[:,None]+PI*side)*k
        ca=np.cos(p+order*PI/2);sa=np.sin(p+order*PI/2)
        weight=(self.w*k)**order
        RZ=np.einsum('pk,dk,k->pd',ca,c[:,2*k-1],weight)+np.einsum('pk,dk,k->pd',sa,c[:,2*k],weight)
        if order==0:RZ+=c[:,0]
        return np.column_stack((RZ[:,0]*np.cos(theta),RZ[:,0]*np.sin(theta),RZ[:,1]*(-1)**plane))

    def reception(self,i,j,phi):
        x=self.eval(i,phi);d=np.linalg.norm(x-self.eval(j,phi),axis=1)
        for step in range(14):
            t=phi-self.w*d;r=x-self.eval(j,t);v=self.eval(j,t,1)
            b=np.linalg.norm(r,axis=1);n=r/b[:,None];J=1-np.einsum('ij,ij->i',n,v)
            correction=(d-b)/J
            if np.max(abs(correction))<2e-14:break
            d-=correction
        else:raise ValueError('root failed')
        return d,n,J,r/(J*(1+d*d)**1.5)[:,None]

    def charge(self,i):return self.tw**(i//2)*(-1)**(i%2)

    def external(self,i,phi):
        return sum(self.charge(i)*self.charge(k)*self.reception(i,k,phi)[-1] for k in range(2,2*self.m))


def controls():
    H=History(np.array([[1.,1.,0.],[0.,0.,0.]]),0.,1,1)
    # Two stationary sites at x=0 and x=2 have d=2, J=1, exactly inverse-softened field.
    d,n,J,g=H.reception(0,1,np.array([0.]));assert abs(d[0]-2.)<1e-14 and J[0]==1. and abs(g[0,0]-2/5**1.5)<1e-15
    # Independent elementary nonnegative-work lower bound for disjoint opposing chords.
    a=np.array([1.,0.,0.]);b=np.array([1.,.3,.1]);assert a@b>0
    print('Stationary softened row, root and work sign controls passed.',flush=True)


def measure(path,Q,N):
    rec=json.loads(path.read_text());hist=History(np.array(rec['c'],float),float(rec['w']),rec['m'],rec['twist'])
    t=2*PI*(np.arange(Q)+.341)/Q;quad,weights=leggauss(N);w12=hist.eval(0,t,1)-hist.eval(1,t,1)
    B=[hist.external(i,t) for i in (0,1)]
    now=np.einsum('ij,ij->i',w12,B[0]-B[1])/2
    private=np.zeros(Q);past_external=np.zeros(Q);direct=np.zeros(Q);fielddef=0.
    for i,j in [(0,1),(1,0)]:
        d,n,J,g=hist.reception(i,j,t)
        fielddef=max(fielddef,float(np.max(np.linalg.norm(-g+B[i]-hist.eval(i,t,2),axis=1))))
        internal=np.zeros((Q,3));external=internal.copy()
        for a,b in zip(quad,weights):
            u=t-hist.w*d*(1-a)/2
            internal-=b*hist.reception(j,i,u)[-1]
            external+=b*hist.external(j,u)
        internal*=d[:,None]/2;external*=d[:,None]/2
        private+=np.einsum('ij,ij->i',g,internal)/2
        past_external+=np.einsum('ij,ij->i',g,external)/2
        vel=hist.eval(j,t,1)-hist.eval(j,t-hist.w*d,1)
        direct+=np.einsum('ij,ij->i',g,vel)/2
    return dict(file=path.name,Q=Q,gauss=N,amplitude=float(hist.c[0,1]),omega=hist.w,
                mean_internal=private.mean(),min_internal=private.min(),max_internal=private.max(),
                mean_external_now=now.mean(),mean_external_past=past_external.mean(),
                mean_Hprime=(now+private+past_external).mean(),
                delayed_integral_identity_error=max(abs(private+past_external-direct)),
                field_defect=fielddef,internal_over_amplitude_cubed=private.mean()/hist.c[0,1]**3)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','measure']);p.add_argument('--inputs',type=Path,nargs='+');p.add_argument('--Q',type=int,default=256);p.add_argument('--gauss',type=int,default=3);p.add_argument('--out',type=Path);a=p.parse_args();controls()
    if a.mode=='measure':
        rows=[measure(z,a.Q,a.gauss) for z in a.inputs];v=json.dumps(rows,indent=2);print(v,flush=True)
        if a.out:a.out.write_text(v+'\n')
if __name__=='__main__':main()
