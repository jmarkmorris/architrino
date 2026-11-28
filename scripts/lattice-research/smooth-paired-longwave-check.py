"""Longitudinal FCC characteristic from shifted reciprocal modes, checked on physical shells."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq,root
from scipy.special import kv

def module(name,path):
    l=importlib.util.spec_from_file_location(name,Path(__file__).with_name(path));m=importlib.util.module_from_spec(l);l.loader.exec_module(m);return m
spectrum=module('fcc_original','smooth-paired-optical-spectrum.py')
realspace=module('fcc_shells','smooth-paired-bloch-spectrum.py')


def T(s,q):
    w=-1j*s
    lo=np.where(q>w.real,q-w,w-q);hi=q+w
    ba,bp=spectrum.B(lo);bb,bq=spectrum.B(hi)
    re=lo*kv(1,lo)+hi*kv(1,hi)+(w/q)*(kv(0,hi)-kv(0,lo))
    im=(ba-bb)/q+np.where(q>w.real,-bp,bp)+bq
    return (2*np.pi)*(re+1j*im)


class Axis:
    def __init__(self,a,k,cut=36):
        self.a=a;self.k=k;self.home=spectrum.Paired(a)
        j=np.arange(-int(a*cut/np.pi)-1,int(a*cut/np.pi)+2)
        K=[];Q=[];weight=[];direction=[];shift=[]
        for x in j:
            n=j[(j-x)%2==0]
            q,count=np.unique(n[:,None]**2+n[None,:]**2,return_counts=True)
            g2=(x*x+q)*(np.pi/a)**2
            use=(g2>0)&(g2<cut*cut)
            g2=g2[use];m=count[use];kx=x*np.pi/a
            shifted=g2+2*k*kx+k*k
            K.extend(np.sqrt(g2));Q.extend(np.sqrt(shifted));weight.extend(m);direction.extend(kx*kx/g2);shift.extend((kx+k)**2/shifted)
        listK=np.array(K);self.G,self.jG=np.unique(listK,return_inverse=True);self.Q,self.jQ=np.unique(Q,return_inverse=True)
        self.pG=np.bincount(self.jG,weights=np.array(weight)*direction)
        self.pQ=np.bincount(self.jQ,weights=np.array(weight)*shift)
    def value(self,s):
        return self.home.value(s)+(T(s,np.array([self.k]))[0]+np.dot(self.pQ,T(s,self.Q))-np.dot(self.pG,T(s,self.G)))/self.a**3
    def coeff(self):
        a=self.a;C=self.home.value(0).real*a**3;h=.00001;C1=(self.home.value(h)-self.home.value(-h)).real*a**3/(2*h)
        def L(c):return 4*np.pi*(1-c*.5*np.log1p(2/(c-1)))
        c=brentq(lambda u:C+L(u),1+3e-15,1e4)
        S=4*np.pi*(c/(c*c-1)-np.arctanh(1/c))
        return c,c*C1/S


def main():
    p=argparse.ArgumentParser();p.add_argument('--a',type=float,default=1);p.add_argument('--k',type=float,nargs='+',default=[.1,.05,.025,.0125])
    p.add_argument('--cut',type=float,default=30);p.add_argument('--control',action='store_true');p.add_argument('--output',type=Path,required=True);args=p.parse_args()
    if args.control:
        # Compare above and below the lowest emission threshold.
        a=1.2;k=.75;model=Axis(a,k,42);fun=realspace.characteristic(a,realspace.shell_tensors(70,a*k),'x')
        out=[]
        for s in (.51+.49j,.51+1.12j):
            value=model.value(s);truth=fun(s)[0];out.append(abs(value-truth))
        assert max(out)<.00005,out
        data=dict(control='shifted reciprocal against independent direct shells on both sides of the first threshold',maximumError=max(out))
    else:
        data=[]
        for k in args.k:
            m=Axis(args.a,k,args.cut);c,eta=m.coeff()
            def f(v):
                z=m.value(v[0]+1j*v[1]);return[z.real,z.imag]
            sol=root(f,[eta*k*k,c*k],tol=1e-11);assert sol.success,(k,sol)
            z=sol.x[0]+1j*sol.x[1];data.append(dict(k=k,a=args.a,sReal=z.real,sImag=z.imag,normalizedGrowth=z.real/k**2,
                phaseSpeed=z.imag/k,limitingPhaseSpeed=c,limitingGainCoefficient=eta))
            print(data[-1],flush=True)
    args.output.write_text(json.dumps(data,indent=2))
if __name__=='__main__':main()
