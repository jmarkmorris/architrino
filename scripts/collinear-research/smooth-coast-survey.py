"""Parallel finite-coasting release sweep and mesh refinements of retained turning points."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import io
import json
from math import ceil, floor, log2, pi, sqrt
from pathlib import Path
import subprocess
import time
from scipy.optimize import brentq


def family(U,fraction):
    a,b=U-1,U+1
    A,B=a**(2/3),b**(2/3)
    equilibrium=sqrt(A*B*(A+B))
    def V(d):
        return 1/sqrt(1+(d/a)**2)-1/sqrt(1+(d/b)**2)
    bottom=V(equilibrium)
    energy=bottom+fraction*min(-bottom,a*a/2)
    low=brentq(lambda d:V(d)-energy,0,equilibrium)
    high=2*equilibrium
    while V(high)<energy:high*=2
    high=brentq(lambda d:V(d)-energy,equilibrium,high)
    spring=3*equilibrium**2*(a/(a*a+equilibrium**2)**2.5-b/(b*b+equilibrium**2)**2.5)
    return low,high,2*pi/sqrt(spring)


def run(params):
    binary,U,F,clear,steps,periods,directory=params
    low,high,T=family(U,F)
    lagcap=1.6*high
    L=ceil(clear*(lagcap+1+U)/(U-1))
    h=2**floor(log2(min(T/steps,low/(5*(U+1)))))
    stop=periods*T
    res=subprocess.run([str(binary.resolve()),str(U),str(L),str(low),str(h),str(stop),str(lagcap),
                        str(max(1,round(stop/(48*h))))],capture_output=True,text=True)
    rows=list(csv.DictReader(io.StringIO(res.stdout)))
    if not rows: raise RuntimeError(res.stderr)
    last=rows[-1]
    return dict(U=U,F=F,clear=clear,L=L,initial=low,unperturbed_outer=high,h=h,Tlinear=T,requested_end=stop,
                exit_code=res.returncode,stop_message=res.stderr.strip(),sampled_leader_integral_max=max(abs(float(r['leader_integral_defect'])) for r in rows),
                first_energy=float(rows[0]['relative_energy']),**{k:float(v) for k,v in last.items()})


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--binary',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,default=5)
    p.add_argument('--U',type=float,nargs='+',default=[1.1,1.25,1.5,2.,3.,5.,8.])
    p.add_argument('--fraction',type=float,nargs='+',default=[.02,.1,.25,.5,.8])
    p.add_argument('--clear',type=float,nargs='+',default=[1.25,2.,5.,16.])
    p.add_argument('--steps',type=int,nargs='+',default=[512,1024])
    p.add_argument('--periods',type=int,default=500)
    a=p.parse_args()
    if a.controls:
        lo,hi,T=family(2.,.1)
        assert abs(lo-1.6431157622)<1e-9 and abs(hi-4.0073738759)<1e-9 and T>0
        print('Both independent quadrature-reference U=2 turning points reproduced');return
    jobs=[(a.binary,U,F,c,h,a.periods,a.out.parent)
          for U in a.U for F in a.fraction for c in a.clear for h in a.steps]
    start=time.monotonic()
    with a.out.open('x') as out,ThreadPoolExecutor(max_workers=a.workers) as pool:
        for i,row in enumerate(pool.map(run,jobs),1):
            print(json.dumps(row,separators=(',',':')),file=out,flush=True)
            if i%10==0 or i==len(jobs):print(f'{i}/{len(jobs)} after {time.monotonic()-start:.1f}s',flush=True)


if __name__=='__main__':main()
