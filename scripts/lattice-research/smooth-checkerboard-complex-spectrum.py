"""Nyquist measurements of the entire complex staggered characteristic for Re s>0."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import root

source=Path(__file__).with_name("smooth-checkerboard-spectrum.py")
loader=importlib.util.spec_from_file_location("spectral",source); spectral=importlib.util.module_from_spec(loader);loader.loader.exec_module(spectral)


def kernel(a,u,lattice):
    R=math.ceil(31/(u*a))
    if R>650:raise ValueError("This direct shell measurement needs too many shells for the chosen abscissa.")
    n,w=spectral.shells(R,False)
    if lattice=="body":
        half,count=spectral.shells(2*R,True);n=np.r_[n,half/2];w=np.r_[w,count]
    r=a*n;p=1+r*r
    return r,w/p**2.5,w*r/(3*p**1.5)


def sweep(a,u,kind,step):
    r,H,V=kernel(a,u,kind);A=spectral.static_alias(a,True,lattice=kind)-1
    damp=np.exp(-u*r);hb=H@damp;vb=V@damp
    bound=(vb+math.sqrt(vb*vb+4*(abs(A)+hb)))/2
    W=2*bound+8
    n=math.ceil(W/step);omega=np.linspace(0,W,n+1)
    # Successive temporal phases for a uniformly sampled vertical contour.
    factor=np.exp(-1j*omega[1]*r);phase=damp.astype(np.complex128)
    vals=[]
    for j,w in enumerate(omega):
        if j%128==0:phase=np.exp(-(u+1j*w)*r)
        s=u+1j*w
        D=s*s-A+np.sum(phase*(H-s*V))
        vals.append(D/(s+1)**2)
        phase*=factor
    g=np.array(vals)
    positive=np.unwrap(np.angle(g))
    count=int(round(-(positive[-1]-positive[0])/math.pi))
    def residual(s):
        z=complex(*s)
        d=z*z-A+np.sum(np.exp(-z*r)*(H-z*V))
        return [d.real,d.imag]
    roots=set()
    for idx in range(1,n):
        if abs(g[idx])<abs(g[idx-1]) and abs(g[idx])<abs(g[idx+1]):
            sol=root(residual,[u+.015,omega[idx]],tol=1e-10)
            if sol.success and sol.x[0]>=u and max(np.abs(residual(sol.x)))<1e-7:
                roots.add(tuple(round(float(q),9) for q in sol.x))
    return dict(a=a,abscissa=u,step=step,rootBound=float(bound),omegaMax=float(W),winding=count,
                minModulus=float(np.min(abs(g))),endPhase=float(positive[-1]),
                roots=sorted(roots),samples=n+1)


def main():
    p=argparse.ArgumentParser();p.add_argument("--control",action="store_true");p.add_argument("--lattice",choices=["simple","body"],default="simple")
    p.add_argument("--a",type=float,default=1.);p.add_argument("--u",type=float,default=.4);p.add_argument("--step",type=float,default=.025)
    p.add_argument("--output",type=Path,required=True);opt=p.parse_args()
    if opt.control:
        w=np.linspace(0,100,12001);s=.2+1j*w
        cases=[]
        for polynomial,expected in [((s-.5)*(s+1),1),((s-.6-2j)*(s-.6+2j),2),((s+.5)*(s+1),0)]:
            phase=np.unwrap(np.angle(polynomial/(s+1)**2))
            val=round(-(phase[-1]-phase[0])/math.pi)
            assert val==expected;cases.append(val)
        out=dict(control="known real and complex polynomial half-plane zero counts",counts=cases)
    else:out=sweep(opt.a,opt.u,opt.lattice,opt.step)
    print(out,flush=True);opt.output.write_text(json.dumps(out,indent=2))


if __name__=="__main__":main()
