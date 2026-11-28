"""Directed disks around unstable longitudinal FCC modes using integer structure factors."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from flint import arb,acb,ctx


def factors(R,half):
    # n_x and n_x^2 are integers and +/-1,0 are the exact cos(q*n_x).
    j=np.arange(-R,R+1,dtype=np.int64)
    box=np.bincount((j[:,None]**2+j[None,:]**2).ravel(),minlength=R*R+1)
    A=np.zeros(R*R+1,dtype=np.int64);B=A.copy()
    table=(1,0,-1,0) if half else (1,-1)
    for x in range(R+1):
        yz=np.arange(x%2,R*R-x*x+1,2);n=yz+x*x
        m=(1 if x==0 else 2)*table[x%len(table)]*box[yz]
        A[n]+=m;B[n]+=m*x*x
    return [(int(i),int(A[i]),int(B[i])) for i in range(1,R*R+1) if A[i] or B[i]]


def disk(a,s,R,half,rad):
    d=s*s+2;der=2*s
    for n,N,B in factors(R,half):
        r=a*arb(n).sqrt();z=1+r*r;g=1/(z*z.sqrt())
        h=g*(N-3*a*a*B/z);v=g*a*a*B/r
        e=2*(-s*r).exp()
        d+=e*(h-s*v);der+=e*(-r*h+(s*r-1)*v)
    q=1+math.isqrt(R*R//3)
    t=(-s.real*a).exp()
    tail=52*t**q/(1-t)*(2/(a**3*q)+abs(s)/(a*a))
    tail1=52*t**q*(3/(a*a*(1-t))+abs(s)/a*(q/(1-t)+t/(1-t)**2))
    t=(-(s.real-rad)*a).exp()
    M=2+52*(4*t/(a*(1-t)**2)+(abs(s)+rad)*t*(1+t)/(1-t)**3)
    err=abs(d)+tail;lin=rad*(abs(der)-tail1);rem=rad**2*M/2
    assert err+rem<lin,(err,lin,rem)
    return dict(a=str(a),q_over_pi='.5' if half else '1',polarization='longitudinal',center=str(s),radius=str(rad),R=R,
                centerResidual=str(err),linearBoundaryLower=str(lin),quadraticRemainder=str(rem))


def main():
    p=argparse.ArgumentParser();p.add_argument('--control',action='store_true');p.add_argument('--output',required=True,type=Path)
    args=p.parse_args();ctx.prec=96
    if args.control:
        # First nonzero FCC shell (±1,±1,0); q=pi gives sum -4, weighted sum -8,
        # q=pi/2 gives 4 and 0. No cutoff ambiguity at radius sqrt(2).
        assert factors(2,False)[0]==(2,-4,-8) and factors(2,True)[0]==(2,4,0)
        out=dict(control='twelve explicit first-shell longitudinal FCC weights at pi and pi/2')
    else:
        rows=[('1','.6638355445','1.2349351451',True),('1.5','.3750001785','1.4153293119',False),
              ('2','.2401411244','1.2635818889',False),('2.25','.1823006088','1.2117905936',False)]
        out=[disk(arb(a),acb(arb(re),arb(im)),math.ceil(53/(float(a)*float(re))),half,arb('.000002')) for a,re,im,half in rows]
    args.output.write_text(json.dumps(out,indent=2));print(out,flush=True)
if __name__=='__main__':main()
