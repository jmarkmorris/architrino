"""Bounded staged shoot for a larger limiting incoming inclination of the separated receiver."""
import argparse
import csv
import io
import json
import math
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.stats import qmc

# Each tuple fixes one pair reflection. Bounds below apply only to the tested sampling family.
CASES=[(2.2,3.75),(2.4,4.),(2.05,4.5),(1.85,8.),(1.65,14.),(1.5,24.),(2.7,4.5),(3.,5.5)]
FOCUSED=[(1.9,4.5),(1.95,3.5),(2.,3.25),(2.,4.),(2.05,3.),(2.05,4.5),(2.1,3.25),(2.2,3.75),(1.8,7.),(1.7,10.)]

def shots(u,H,n,idx,focused=False):
    vals=qmc.Sobol(d=6,scramble=True,seed=11937+idx).random_base2(n)
    out=[]
    for i,(z0,z1,z2,z3,z4,z5) in enumerate(vals):
        t=0 if i%4 else round((z5-.5)*24,1)
        g=round((2.5+12*z0)*32)/32
        r=round((g/u)*(.35+.6*z1)*64)/64
        p=round((-.65+1.4*z2)*64)/64
        v=round((-.39+.78*z3)*64)/64
        L=1.125 if i%2 else round((.65+1.55*z4)*32)/32
        if focused:
            # Include both simple roots with forward axial normals, and choose
            # the input phase on either side of the leading-pair turnaround.
            t=0 if i%3==0 else round(35*z5-8,1)
            g=round(32*(3+23*z0))/32
            r=round(64*g*(.54+.75*z1)/math.sqrt(u*u-1))/64
            p=round(64*(-.12+1.34*z2))/64
            v=round(64*(-.13+.94*z3))/64
            L=round(32*(.8+3.75*z4))/32
        # Decimal serialization is the specified input to the Cartesian screen.
        out.append((t,g,r,p,v,L/r))
    return out

def evaluate(binary,u,H,T,h,rows,mode=3):
    if not rows:return []
    command=[str(binary),str(u),str(H),str(h),str(T),str(len(rows)),str(mode),'0']
    inp=''.join(' '.join(format(float(x),'.16g') for x in data)+'\n' for data in rows)
    out=subprocess.check_output(command,input=inp,text=True)
    return [{k:float(v) for k,v in q.items()} for q in csv.DictReader(io.StringIO(out))]

def select(q,gap,emin):
    return q['inFlag']==q['outFlag']==0 and q['inGap']>gap and q['inP']<-.04 and q['inE']>emin and q['outE']<-.004 and q['outGap']<70

def angle(q):
    return math.degrees(math.atan2(q['inVt'],q['inVx']))

def serialize(q):return tuple(q[k] for k in ('t0','g0','rho','p0','vr','vt'))

def first(a,u,H,n,idx):
    launches=shots(u,H,n,idx,a.focused);stats=[]
    for j,(T,h,D,E) in enumerate([(96,.125,8,.0005),(768,.0625,45,.003),(8192,.0625,150,.004)]):
        rows=evaluate(a.binary,u,H,T,h,launches)
        retained=[q for q in rows if select(q,D,E)]
        for q in retained:
            q['angle']=angle(q);q['L']=q['rho']*q['vt']
        stats.append(dict(T=T,attempted=len(rows),simple_finite=sum(q['inFlag']==q['outFlag']==0 for q in rows),selected=len(retained),
                          above_one=sum(q['angle']>=1 for q in retained),above_five=sum(q['angle']>=5 for q in retained)))
        with (a.out/f'scan-{idx}-{j}.json').open('x') as f:json.dump(retained,f)
        launches=list(map(serialize,retained))
    print(u,H,stats,flush=True)
    return dict(U=u,H=H,stages=stats,high=sorted(retained,key=angle,reverse=True)[:10])

def controls(a):
    q=evaluate(a.binary,2.2,3.75,4096,.03125,[(0,7,2.25,-.1,0,.5)])[0]
    assert select(q,100,.001) and abs(q['inGap']-685.7249428)<1e-6 and abs(q['outE']+.1242879035)<1e-8
    assert abs(angle(dict(inVx=math.sqrt(3),inVt=1))-30)<1e-10
    assert not select(dict(q,inFlag=1),100,.001)
    print('Known rational separated capture reproduced at ±4096; acute-angle and rejected-sheet controls passed.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=Path);p.add_argument('--out',type=Path);p.add_argument('--controls',action='store_true');p.add_argument('--focused',action='store_true');p.add_argument('--power',type=int,default=12);p.add_argument('--workers',type=int,default=4);a=p.parse_args()
    if a.controls:controls(a)
    else:
        with ThreadPoolExecutor(a.workers) as pool:
            out=list(pool.map(lambda pair:first(a,*pair[1],a.power,pair[0]),enumerate(FOCUSED if a.focused else CASES)))
        with (a.out/'summary.json').open('x') as f:json.dump(out,f,indent=2)
