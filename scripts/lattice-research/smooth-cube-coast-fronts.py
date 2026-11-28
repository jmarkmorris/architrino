"""One-sided launch-front predictions on a mirror-pair trajectory."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import brentq


def fronts(x,end,L,D,r0,v0):
    # x returns signed right member offset from the reflection center.
    anc=r0-D*v0;ext=math.ceil((end+D)/L)+1
    transverse=Counter(a*a+b*b for a in range(-ext,ext+1) for b in range(-ext,ext+1))
    roots=[]
    for sign in (1,-1):
        for nx in range(-ext,ext+1):
            for m,mult in transverse.items():
                if sign==1 and nx==m==0:continue
                def F(t):return t+D-math.hypot(float(x(t))-sign*anc-L*nx,L*math.sqrt(m))
                if F(0)>=0 or F(end)<=0:continue
                t=brentq(F,0,end);d=t+D;norm=(float(x(t))-sign*anc-L*nx)/d
                row=sign*mult*d*norm/(1+d*d)**1.5;transmit=1-sign*norm*v0
                roots.append(dict(t=t,sign=sign,nx=nx,transverse_square=m,multiplicity=mult,ax_jump=row*(1/transmit-1)))
    return sorted(roots,key=lambda a:a['t'])


def load_trajectory(path,r0,v0,L):
    if path.suffix=='.json':
        raw=json.loads(path.read_text());t=np.r_[0,[q['t'] for q in raw]];x=np.r_[r0,[q['x']-L/2 for q in raw]];v=np.r_[v0,[q['vx'] for q in raw]];acc=None
    else:
        all=np.genfromtxt(path,names=True,delimiter=',');r=all[all['site']==0];t=r['t'];x=r['x']-L/2;v=r['vx'];acc=r['ax']
    return CubicHermiteSpline(t,x,v),t,acc


def run(path,L,D,r0,v0):
    curve,times,acc=load_trajectory(path,r0,v0,L);rows=fronts(curve,times[-1],L,D,r0,v0)
    if acc is not None:
        for q in rows:
            i=np.searchsorted(times,q['t'])-1
            if i<1 or i+2>=len(times):continue
            # Extrapolate each signed acceleration to the front from its own
            # side, suppressing the smooth transit variation to second order.
            dt=times[i+1]-times[i];w=(q['t']-times[i])/dt
            lo=acc[i]+w*(acc[i]-acc[i-1]);hi=acc[i+1]-(1-w)*(acc[i+2]-acc[i+1]);q['observed_jump']=hi-lo
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:
        # At x=1 with source anchor -1, the other central image's first front
        # arrives at t=2-.75=1.25. Source v=.2, negative row.
        q=fronts(lambda t:1,2,10,.75,.85,-.2);q=next(v for v in q if v['sign']==-1 and v['nx']==v['transverse_square']==0)
        assert abs(q['t']-1.25)<1e-13 and abs(q['ax_jump']+2/(5*math.sqrt(5))*.25)<1e-13
        print('Known arrival time and initial acceleration jump recovered.')
    else:
        r=run(a.input,4,.75,.97,-.08)
        with a.out.open('x') as f:json.dump(r,f,indent=2)
