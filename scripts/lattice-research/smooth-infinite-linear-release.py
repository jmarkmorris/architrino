"""Method of steps for compactly prepared staggered disturbances of the infinite lattice."""
import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np

spectral_path=Path(__file__).with_name("smooth-checkerboard-spectrum.py")
loader=importlib.util.spec_from_file_location("checkerboard_spectrum",spectral_path)
spectrum=importlib.util.module_from_spec(loader);loader.loader.exec_module(spectrum)


def release(a,h,T,L,held=False):
    assert 2*h<a and round(L/h)*h==L
    N=round(T/h); past=round(L/h)
    times=h*np.arange(-past,N+1);u=np.zeros_like(times);v=np.zeros_like(times)
    neg=times[:past+1];u[:past+1]=neg*(1+neg/L)**2;v[:past+1]=(1+neg/L)*(1+3*neg/L)
    A=spectrum.static_alias(a,True)-1
    maxage=N+past+4
    left=np.zeros(maxage);right=np.zeros(maxage)
    if not held:
        radius,counts=spectrum.shells(math.ceil((T+L)/a),False);r=a*radius
        use=r<=T+L;r=r[use];counts=counts[use]
        nodes=r/h;idx=np.floor(nodes).astype(int);q=nodes-idx
        for k,w in [(idx,1-q),(idx+1,q)]:
            np.add.at(left,k,-w*counts/(1+r*r)**2.5)
            np.add.at(right,k,w*counts*r/(3*(1+r*r)**1.5))
    for n in range(past,len(times)-1):
        # Implicit trapezoid on the local term A*u; all delayed data are earlier.
        f0=np.dot(left[:n+1],u[n::-1])+np.dot(right[:n+1],v[n::-1])
        f1=np.dot(left[1:n+2],u[n::-1])+np.dot(right[1:n+2],v[n::-1])
        un=(u[n]+h*v[n]+h*h/4*(A*u[n]+f0+f1))/(1-h*h*A/4)
        v[n+1]=v[n]+h/2*(A*(u[n]+un)+f0+f1);u[n+1]=un
    return A,times[past:],u[past:],v[past:]


def main():
    p=argparse.ArgumentParser();p.add_argument("--control",action="store_true");p.add_argument("--spacing",type=float,default=1.)
    p.add_argument("--step",type=float,default=.03125);p.add_argument("--T",type=float,default=70)
    p.add_argument("--output",type=Path,required=True);args=p.parse_args()
    if args.control:
        A,t,u,v=release(1.,.015625,8,.25,True);freq=math.sqrt(-A)
        expected=np.sin(freq*t)/freq
        assert np.max(abs(u-expected))<1.4e-4
        out=dict(control="isolated held-source harmonic return with unit initial velocity",
                 maxError=float(np.max(abs(u-expected))))
        args.output.write_text(json.dumps(out,indent=2));print(out);return
    A,t,u,v=release(args.spacing,args.step,args.T,.25)
    np.savetxt(args.output,np.stack((t,u,v),axis=1),delimiter=",",header="t,displacement,velocity",comments="")
    print("late log growth",math.log(abs(u[-1]/u[len(t)*3//4]))/(t[-1]-t[len(t)*3//4]))


if __name__=="__main__":
    main()
