"""Measured winding, radial extrema and axial extrema of the Cartesian capture trace."""
import argparse
import csv
import io
import json
import math
import subprocess
from pathlib import Path
import numpy as np


def metrics(rows,lo,hi):
    part=[a for a in rows if lo<=a['time']<=hi]
    a=np.array([[q[k] for k in ('time','D','p','y','vy','z','vz')] for q in part])
    tau,D,p,y,vy,z,vz=a.T
    r=np.sqrt(y*y+z*z)
    turn=np.unwrap(np.arctan2(z,y))
    dr=(y*vy+z*vz)/r
    def extrema(series,speed):
        mins=[];maxs=[]
        for i in range(len(speed)-1):
            if speed[i]==0 or speed[i]*speed[i+1]>=0:continue
            h=tau[i+1]-tau[i];frac=-speed[i]/(speed[i+1]-speed[i])
            # Cubic endpoint interpolation, using both actual speeds.
            val=(1+2*frac)*(1-frac)**2*series[i]+frac*(1-frac)**2*h*speed[i]+frac**2*(3-2*frac)*series[i+1]-frac**2*(1-frac)*h*speed[i+1]
            (mins if speed[i]<0 else maxs).append(val)
        return dict(minima=len(mins),maxima=len(maxs),smallest_min=min(mins,default=None),largest_max=max(maxs,default=None))
    return dict(time=[lo,hi],turns=(turn[-1]-turn[0])/(2*math.pi),axial=extrema(D,p),radial=extrema(r,dr),separation_sample_range=[np.hypot(D,r).min(),np.hypot(D,r).max()])


def controls():
    t=np.linspace(0,4*math.pi,1001)
    rows=[dict(time=x,D=2+math.cos(x+.2),p=-math.sin(x+.2),y=math.cos(x),vy=-math.sin(x),z=math.sin(x),vz=math.cos(x)) for x in t]
    q=metrics(rows,0,t[-1])
    assert abs(q['turns']-2)<1e-10 and q['axial']['minima']==2 and q['axial']['maxima']==2 and abs(q['axial']['largest_max']-3)<1e-8
    print('Two full turns and both pairs of analytic cosine extrema recovered.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:controls()
    else:
        result=[]
        for h in ['.0625','.03125','.015625']:
            trace=subprocess.check_output([str(a.binary),'--trace',h,'4096'],text=True)
            rows=sorted(({k:float(v) for k,v in row.items()} for row in csv.DictReader(io.StringIO(trace))),key=lambda z:z['time'])
            result.append(dict(step=h,metrics=[metrics(rows,lo,hi) for lo,hi in [(0,180),(0,300),(96,384),(96,4096)]]))
        with a.out.open('x') as f:json.dump(result,f,indent=2)
        print(json.dumps(result[-1]))
