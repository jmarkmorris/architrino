"""Independent local fold geometry and its divergent amplitude on a reconstructed 3D trajectory."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import root


def local(rx,src,guess):
    def residual(p):
        t,s=p
        r=rx(t)-src(s);v=src(s,1);age=t-s
        return [age*age-r@r,2*(r@v-age)]
    sol=root(residual,guess,tol=2e-12)
    if not sol.success or max(abs(np.array(residual(sol.x))))>1e-11:raise ValueError(sol.message)
    t,s=sol.x;r=rx(t)-src(s);age=t-s;v=src(s,1)
    gt=2*(age-r@rx(t,1));gss=2*(1-v@v+r@src(s,2))
    if not (t>s and gt>0 and gss<0):raise ValueError('not a positive-delay increasing fold')
    # Opposite polarities. This is the sum of the two newborn rows only.
    coeff=-4*age*r/((1+age**2)**1.5*np.sqrt(-2*gss*gt))
    return dict(t=float(t),s=float(s),age=float(age),normal=(r/age).tolist(),G_t=float(gt),G_ss=float(gss),
                source_offset_per_sqrt_time=float(np.sqrt(-2*gt/gss)),vector_per_inverse_sqrt_time=coeff.tolist())


def controls():
    v=2.;y=.25
    ts=np.array([0,1,2,3.])
    xp=np.c_[v*ts,ts*0,ts*0];vv=np.tile([v,0.,0.],(4,1))
    src=CubicHermiteSpline(ts,xp,vv)
    r=CubicHermiteSpline(ts,np.tile([2.,.6*y,.8*y],(4,1)),np.zeros_like(xp))
    a=local(r,src,[1.2,.9])
    T=1+y*np.sqrt(3)/2;S=1-y/(2*np.sqrt(3))
    assert abs(a['t']-T)<2e-13 and abs(a['s']-S)<2e-13 and abs(a['G_ss']+6)<1e-12
    print('Exact finite-radius oblique fold time, age and signed source curvature passed')


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--trajectory',type=Path);p.add_argument('--stride',type=int,default=1)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls();return
    x=np.genfromtxt(a.trajectory,delimiter=',',names=True)
    x=x[a.stride-1::a.stride]
    t=np.r_[0.,x['t']]
    def spline(i,x0,v0):
        cols=lambda f:np.array([x[f+c+str(i)] for c in 'xyz']).T
        return CubicHermiteSpline(t,np.vstack([x0,cols('')]),np.vstack([v0,cols('v')]))
    src=spline(0,[0,0,0],[.98828125,0,0]);rx=spline(1,[5.3125,.4375,0],[.98046875,-.0546875,-.046875])
    rec=local(rx,src,[3.8,3.6])
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec)


if __name__=='__main__':main()
