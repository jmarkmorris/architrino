"""Independent Gaussian real-space filter in the periodic source-density field.

Temporal folding integrates the radial far field from zero to an explicit distance.
The angular Fourier transform and FCC density are evaluated before this quadrature.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.special import kv
from scipy.interpolate import CubicSpline

def far(a,w,z,R,kmax,near,radial_n):
    n=len(z);T=2*np.pi/w;h=T/radial_n
    p=np.arange(int(np.ceil((5.8*R)/T))+1)
    r=(p[:,None]*radial_n+np.arange(radial_n)[None,:])*h
    radial=(4*np.pi/3)*h*r*(1+r*r)**-1.5
    if near:radial*=(-np.expm1(-(r/1.2)**2))**5
    radial*=np.exp(-(r/R)**2)
    lim=int(kmax*a/np.pi);counts={}
    y=np.arange(-lim,lim+1)
    for i in range(1,lim+1):
        t=y[(y-i)%2==0];v,m=np.unique(i*i+t[:,None]**2+t[None,:]**2,return_counts=True)
        for k,number in zip(v,m):
            if k*(np.pi/a)**2>kmax*kmax:continue
            counts.setdefault(int(k),[]).append((i,number))
    xcount=max(i for vals in counts.values() for i,m in vals)
    transfers=np.zeros((xcount,n//2+1),dtype=complex)
    for ksq,entries in counts.items():
        k=np.pi/a*np.sqrt(ksq);kr=k*r
        kt=np.sum(radial*(np.sin(kr)/k-r*np.cos(kr)),axis=0)
        f=np.fft.rfft(kt)[:n//2+1]
        for i,m in entries:transfers[i-1]+=m*(i*np.pi/a)/(k*k)*f
    phase=np.arange(1,xcount+1)[:,None]*(np.pi/a*z)[None,:]
    return -6/a**3*np.sum(np.cos(phase)*np.fft.irfft(transfers*np.fft.rfft(np.sin(phase),axis=1),n=n,axis=1),axis=0)

def local(a,w,T,Z,Zp,R):
    z=Z(T);near=np.zeros(len(T));limit=12.5
    for x in range(-int(limit/a),int(limit/a)+1):
        ids=np.arange(-int(limit/a),int(limit/a)+1)
        yy=ids[:,None]**2+ids[None,:]**2
        vals,counts=np.unique(yy[(x+yy)%2==0],return_counts=True)
        for y,count in zip(vals,counts):
            if a*a*(x*x+y)>limit**2:continue
            for p in (-1,1):
                if x==y==0 and p==1:continue
                age=np.full_like(T,a*np.sqrt(x*x+y))
                for _ in range(38):
                    dx=z-a*x-p*Z(T-w*age);r=np.sqrt(dx*dx+a*a*y)
                    if max(abs(r-age))<1e-13:break
                    age=r
                n=np.divide(dx,r,out=np.zeros_like(T),where=r>0)
                J=1-p*w*Zp(T-w*r)*n
                near+=count*p*dx/(J*(1+r*r)**1.5)*np.exp(-(r/R)**2)*(1-(-np.expm1(-(r/1.2)**2))**5)
    return near

def main():
    pa=argparse.ArgumentParser();pa.add_argument('--a',type=float,default=2.);pa.add_argument('--R',type=float,nargs='+',default=[24,48])
    pa.add_argument('--kmax',type=float,default=36);pa.add_argument('--n',type=int,default=256);pa.add_argument('--radial-n',type=int,default=256)
    pa.add_argument('--spline',type=Path);pa.add_argument('--output',type=Path,required=True);pa.add_argument('--control',action='store_true');arg=pa.parse_args()
    if arg.radial_n<arg.n:raise ValueError('temporal frequency coverage')
    t=2*np.pi*np.arange(arg.n)/arg.n
    if arg.control:
        # Independent true-root Gaussian sum for a nonzero static optical shift.
        z=lambda x:np.full_like(x,.17);dz=lambda x:np.zeros_like(x);w=1.
        y=far(arg.a,w,z(t),8,arg.kmax,True,arg.radial_n)+local(arg.a,w,t,z,dz,8)
        # Direct independently grouped converged finite R=8 case from periodic-offset-control.csv.
        expected=-.22789290
        assert max(abs(y-expected))<2e-7,(y[0],expected)
        arg.output.write_text(json.dumps(dict(control='finite Gaussian stationary nonzero wave versus direct physical roots',value=y[0])));return
    v=json.loads(arg.spline.read_text());q=CubicSpline(v['knots'],v['q']);F=q.antiderivative();H=F.antiderivative();v0=-.5*F(np.pi);w=v['frequency']
    def s(x):return np.where(np.remainder(x,2*np.pi)<np.pi,1,-1)
    def z(x):u=np.remainder(x,np.pi);return s(x)*(H(u)+v0*u)
    def dz(x):return s(x)*(F(np.remainder(x,np.pi))+v0)
    rows=[t,z(t),w*w*s(t)*q(np.remainder(t,np.pi))];names=['phase','z','accel']
    for R in arg.R:
        y=far(arg.a,w,z(t),R,arg.kmax,True,arg.radial_n)+local(arg.a,w,t,z,dz,R)
        rows.append(y);names.append(f'R{int(R)}')
        print('R',R,'maximum sampled defect',max(abs(y-rows[2])),flush=True)
    np.savetxt(arg.output,np.stack(rows,axis=1),delimiter=',',header=','.join(names),comments='')
if __name__=='__main__':main()
