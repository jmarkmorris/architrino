"""Rouche disks in the actual positive-real-part paired FCC root sums."""
import argparse
import importlib.util
import json
import math
from pathlib import Path

from flint import acb,arb,ctx

loader=importlib.util.spec_from_file_location("shells",Path(__file__).with_name("smooth-checkerboard-enclosures.py"))
module=importlib.util.module_from_spec(loader);loader.loader.exec_module(module)


def valid(a,s,rad,R):
    rows=module.counts(R); D=s*s+2;Dp=2*s
    for j,count in rows:
        if j%2:continue
        r=a*arb(j).sqrt();p=1+r*r;h=1/(p*p*p.sqrt());g=r/(3*p*p.sqrt())
        e=2*count*(-s*r).exp()
        D+=e*(h-s*g);Dp+=e*(-r*h+(r*s-1)*g)
    q=1+math.isqrt(R*R//3);t=(-s.real*a).exp()
    tail=52*(1/(a**5*q**3)+abs(s)/(3*a*a))*t**q/(1-t)
    firstTail=52*t**q*((1/(a**4*q**2)+1/(3*a*a))/(1-t)+abs(s)/(3*a)*(q/(1-t)+t/(1-t)**2))
    t=(-(s.real-rad)*a).exp()
    M=2+52*(t/((1-t)*a**3)+2*t/(3*a*(1-t)**2)+(abs(s)+rad)*t*(1+t)/(3*(1-t)**3))
    residual=abs(D)+tail;linear=rad*(abs(Dp)-firstTail);remainder=rad*rad*M/2
    if not residual+remainder<linear:raise ValueError((residual,remainder,linear))
    return dict(centerReal=str(s.real),centerImag=str(s.imag),radius=str(rad),R=R,
                centerResidual=str(residual),quadraticRemainder=str(remainder),linearBoundaryLower=str(linear))


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--control",action="store_true");p.add_argument("--output",required=True,type=Path)
    args=p.parse_args();ctx.prec=96
    if args.control:
        # Rouché for z²+1 about i, with exact derivative and quadratic remainder.
        z=acb(0,1);r=arb('.01')
        assert abs(z*z+1)+r*r<r*abs(2*z)
        assert [m for j,m in module.counts(3) if j%2==0]==[12,6,24,12]
        out=dict(control="known simple imaginary polynomial root and FCC first shells")
    else:
        out=[]
        for a,re,im in [('2.25','.02989333','1.60881051'),('2.5','.07107530','1.55069621'),('3','.10097262','1.46081342')]:
            z=acb(arb(re),arb(im));radius=arb('.000002')
            R=math.ceil(51/(float(a)*float(re)))
            row=valid(arb(a),z,radius,R);row["spacing"]=a;print(row,flush=True);out.append(row)
    args.output.write_text(json.dumps(out,indent=2))
