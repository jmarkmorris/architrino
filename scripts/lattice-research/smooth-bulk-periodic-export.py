"""Tabulate a periodic acceleration spline or a constant offset for the independent root sum."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline

p=argparse.ArgumentParser();p.add_argument('--spline',type=Path);p.add_argument('--constant',type=float)
p.add_argument('--points',type=int,default=16384);p.add_argument('--output',type=Path,required=True)
args=p.parse_args()
if args.constant is None:
    source=json.loads(args.spline.read_text());q=CubicSpline(source['knots'],source['q'])
    f=q.antiderivative();g=f.antiderivative();v0=-f(np.pi)/2
    x=np.arange(args.points)*2*np.pi/args.points;sgn=np.where(x<np.pi,1,-1)
    t=x%np.pi;w=source['frequency'];y=sgn*(g(t)+v0*t);v=w*sgn*(f(t)+v0);acc=w*w*sgn*q(t)
else:
    w=1.;y=np.full(args.points,args.constant);v=np.zeros_like(y);acc=v.copy()
with args.output.open('w') as out:
    out.write(f'{w:.17g}\n');np.savetxt(out,np.stack([y,v,acc],axis=1),fmt='%.17g')
