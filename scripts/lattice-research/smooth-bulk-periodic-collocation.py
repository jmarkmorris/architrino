"""Independent periodic residual for coherently oscillating neutral FCC doublets.

The spatial summation is the outgoing Abel limit. A Gaussian spatial split keeps
the local nondifferentiability of paired crossings in actual retarded rows.
"""
import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.special import kv,roots_legendre
from scipy.optimize import root,brentq
from scipy.signal import find_peaks

path=Path(__file__).with_name("smooth-paired-optical-spectrum.py")
spec=importlib.util.spec_from_file_location("paired_spectrum",path)
paired=importlib.util.module_from_spec(spec);spec.loader.exec_module(paired)


def transform(k,omega):
    """Divergence transform S(i*omega,k), including the outgoing threshold."""
    lo=np.abs(k-omega);hi=k+omega
    if np.any(lo<1e-9):raise ValueError("reciprocal threshold intersects a time harmonic")
    re=lo*kv(1,lo)+hi*kv(1,hi)+(omega/k)*(kv(0,hi)-kv(0,lo))
    B1,d1=paired.B(lo);B2,d2=paired.B(hi)
    im=(B1-B2)/k+np.sign(omega-k)*d1+d2
    return (2*np.pi/3)*(re+1j*im)


def chi(r,length,order):
    q=np.exp(-(r/length)**2)
    value=np.ones_like(q)
    use=q<1
    value[use]=-np.expm1(order*np.log1p(-q[use]))
    return value


class Periodic:
    def __init__(self,a,harmonics=5,n=128,kmax=23,split=1.2,m=5):
        self.a=a;self.n=n;self.length=split;self.m=m;self.harm=np.arange(1,2*harmonics,2)
        self.theta=2*np.pi*np.arange(n)/n
        lim=math.ceil(kmax*a/np.pi);ids=np.arange(-lim,lim+1)
        raw=[]
        for x in range(1,lim+1):
            trans=ids[(ids-x)%2==0]
            qx=x*x+trans[:,None]**2+trans[None,:]**2
            index,count=np.unique(qx[qx*(np.pi/a)**2<=kmax*kmax],return_counts=True)
            for q,w in zip(index,count):raw.append((x,q,w))
        raw=np.array(raw)
        self.coordinate=np.unique(raw[:,0])*np.pi/a
        norms,ind=np.unique(raw[:,1],return_inverse=True);self.knorm=np.sqrt(norms)*np.pi/a
        self.group=np.zeros((len(self.coordinate),len(norms)))
        for (x,q,w),j in zip(raw,ind):
            self.group[x-1,j]+=w*(x*np.pi/a)/(self.knorm[j]**2)
        # Radial integration for the near kernel's Fourier transform.
        R=8.5*split
        zz,ww=roots_legendre(max(180,math.ceil((kmax+1.2*n)*R/2)+60))
        rr=(zz+1)*R/2;ww=ww*R/2
        self.rr=rr
        K=self.knorm[:,None];arg=K*rr
        self.near_transform=(4*np.pi/3)*ww*rr/(1+rr**2)**1.5*chi(rr,split,m)*(np.sin(arg)/K-rr*np.cos(arg))
        nr=math.ceil((R+1.5)/a);non=[]
        ids=np.arange(-nr,nr+1)
        for x in ids:
            q=ids[:,None]**2+ids[None,:]**2
            vals,counts=np.unique(q[((q+x)%2==0)&(a*a*(x*x+q)<=(R+1.5)**2)],return_counts=True)
            for v,w in zip(vals,counts):
                for sign in (1,-1):
                    if x==0 and v==0 and sign==1:continue
                    non.append((a*x,a*a*v,sign,w))
        self.near=np.array(non).T
        self.lastfreq=None;self.transfer=None
    def coeff(self,v):
        cs=v[:len(self.harm)];ss=np.r_[0.,v[len(self.harm):-1]]
        return cs,ss,float(v[-1])
    def series(self,arg,cs,ss):
        val=np.zeros_like(arg);der=np.zeros_like(arg)
        for h,c,s in zip(self.harm,cs,ss):
            si=np.sin(h*arg);co=np.cos(h*arg)
            val+=c*co+s*si;der+=h*(s*co-c*si)
        return val,der
    def far(self,omega,z):
        if omega!=self.lastfreq:
            # Time harmonics above the working bandwidth carry tiny density
            # amplitudes. The independently refined run changes this cutoff too.
            modes=np.arange(self.n//2+1)
            stacks=[]
            near_grid=np.einsum("kr,lr->kl",self.near_transform,np.exp(-1j*(modes*omega)[:,None]*self.rr),optimize=True)
            for ell in modes:
                sigma=ell*omega
                full=transform(self.knorm,sigma)
                near=near_grid[:,ell]
                stacks.append(np.sum(self.group*(full-near),axis=1))
            self.transfer=np.array(stacks).T;self.lastfreq=omega
        K=self.coordinate[:,None];density=np.fft.rfft(np.sin(K*z),axis=1)
        back=np.fft.irfft(self.transfer*density,n=self.n,axis=1)
        return -6/self.a**3*np.sum(np.cos(K*z)*back,axis=0)
    def acceleration(self,v):
        cs,ss,omega=self.coeff(v);z,_=self.series(self.theta,cs,ss)
        x,rho,sign,multip=self.near;target=z[:,None]
        R=np.sqrt((target-x-sign*target)**2+rho)
        for it in range(12):
            y,yp=self.series(self.theta[:,None]-omega*R,cs,ss)
            dx=target-x-sign*y;r=np.sqrt(dx*dx+rho);nx=np.divide(dx,r,out=np.zeros_like(r),where=r>0)
            jac=1-sign*omega*yp*nx
            if np.min(jac)<=.08:raise ValueError("profile leaves subwake chart")
            err=R-r
            if np.max(np.abs(err))<2e-13:break
            R=np.maximum(0,R-err/jac)
        if np.max(np.abs(err))>5e-11:raise ValueError("near-source age failed")
        near=np.sum(multip*sign*dx*chi(R,self.length,self.m)/((1+R*R)**1.5*jac),axis=1)
        return near+self.far(omega,z)
    def residual(self,v,full=False):
        cs,ss,omega=self.coeff(v)
        zdd,_=self.series(self.theta,-cs*self.harm**2*omega**2,-ss*self.harm**2*omega**2)
        d=zdd-self.acceleration(v)
        if full:return d
        out=np.fft.rfft(d)/self.n
        return np.r_[2*out[self.harm].real,-2*out[self.harm].imag]
    def solve(self,guess):
        # Finite differences in waveform parameters should not rebuild the
        # frequency-dependent transfer each time a trial is repeated.
        sol=root(self.residual,guess,tol=4e-10)
        return sol.x,sol.success,float(np.max(np.abs(self.residual(sol.x))))


def fitted(data,harm,T0):
    d=np.loadtxt(data,delimiter=",",skiprows=1);d=d[d[:,0]>=T0]
    idx=find_peaks(d[:,1])[0]
    if len(idx)<3:raise ValueError("three late maxima required")
    omega=2*np.pi/np.median(np.diff(d[idx,0]));x=d[:,0];y=d[:,1]-np.mean(d[:,1])
    def regression(freq):
        B=np.stack([q for h in harm for q in (np.cos(h*freq*x),np.sin(h*freq*x))],axis=1)
        coeff=np.linalg.lstsq(B,y,rcond=None)[0]
        return coeff,np.linalg.norm(np.sum(B*coeff,axis=1)-y)
    from scipy.optimize import minimize_scalar
    omega=minimize_scalar(lambda f:regression(f)[1],bounds=(omega*.965,omega*1.035),method="bounded").x
    coeff,_=regression(omega);c,s=coeff[::2],coeff[1::2];phase=np.arctan2(s[0],c[0])
    cc=c*np.cos(harm*phase)+s*np.sin(harm*phase)
    ss=-c*np.sin(harm*phase)+s*np.cos(harm*phase)
    return np.r_[cc,ss[1:],omega]


def main():
    p=argparse.ArgumentParser();p.add_argument("--control",action="store_true");p.add_argument("--a",type=float,default=2.)
    p.add_argument("--harmonics",type=int,default=4);p.add_argument("--n",type=int,default=96);p.add_argument("--kmax",type=float,default=20.)
    p.add_argument("--split",type=float,default=1.2);p.add_argument("--m",type=int,default=5)
    p.add_argument("--trace",type=Path);p.add_argument("--guess",type=Path);p.add_argument("--T0",type=float,default=90)
    p.add_argument("--output",type=Path,required=True);args=p.parse_args()
    if args.control:
        a=2.;omega=1.41;model=Periodic(a,1,48,20,1.2,5);eps=1e-6;v=np.array([eps,omega])
        obs=model.residual(v)/eps
        reference=paired.Paired(a).value(1j*omega)
        # local pair produces a genuine O(epsilon) cusp in the per-amplitude residual.
        assert abs(obs[0]-reference.real)<3e-5 and abs(obs[1]+reference.imag)<3e-5,(obs,reference)
        out=dict(control="full nonlinear derivative versus independent paired spatial characteristic",maxError=float(np.max(abs(obs-[reference.real,-reference.imag]))))
    else:
        model=Periodic(args.a,args.harmonics,args.n,args.kmax,args.split,args.m)
        if args.guess:
            old=json.loads(args.guess.read_text());nn=(len(old["coefficients"]))//2;v=old["coefficients"]
            cs=np.zeros(args.harmonics);ss=np.zeros(args.harmonics-1);q=min(nn,args.harmonics);cs[:q]=v[:q];ss[:q-1]=v[nn:nn+q-1]
            guess=np.r_[cs,ss,v[-1]]
        else:guess=fitted(args.trace,model.harm,args.T0)
        print("initial",guess,"projected residual",np.max(abs(model.residual(guess))),flush=True)
        sol,ok,err=model.solve(guess);full=model.residual(sol,True);z,vel=model.series(model.theta,*model.coeff(sol)[:2])
        out=dict(a=args.a,harmonics=args.harmonics,n=args.n,kmax=args.kmax,split=args.split,order=args.m,
                 coefficients=sol.tolist(),frequency=float(sol[-1]),period=float(2*np.pi/sol[-1]),
                 amplitude=float(max(abs(z))),peakSpeed=float(max(abs(vel))*sol[-1]),projectedError=err,
                 sampledDefect=float(max(abs(full))),rmsDefect=float(np.sqrt(np.mean(full*full))),success=bool(ok))
    print(out,flush=True);args.output.write_text(json.dumps(out,indent=2))


if __name__=="__main__":main()
